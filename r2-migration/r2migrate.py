#!/usr/bin/env python3
"""Plan and safely copy public image objects into article-scoped R2 keys."""
from __future__ import annotations
import argparse, hashlib, json, os, re, sys, urllib.parse
from datetime import date
from pathlib import Path

DEFAULT_CUTOFF = date(2026, 1, 1)
PUBLIC_BASE = "https://images.echohaoran.top"
PROTECTED_FILES = {".env", "package-lock.json", "public/search-index.json", "src/data/taxonomies.ts", "src/components/Header.astro", "src/pages/blog/[...page].astro"}

class Ctx:
    def __init__(self, repo=None, work=None):
        self.repo = Path(repo or Path(__file__).resolve().parent.parent)
        self.work = Path(work or self.repo / "r2-migration")
    @property
    def refs_f(self): return self.work / "refs.json"
    @property
    def inventory_f(self): return self.work / "inventory.json"
    @property
    def manifest_f(self): return self.work / "manifest.json"
    @property
    def plan_f(self): return self.work / "copy-plan.json"
    @property
    def state_f(self): return self.work / "copy-state-v2.json"
    @property
    def verify_f(self): return self.work / "verify.json"
    @property
    def gates_f(self): return self.work / "gates.json"


def _load_json(p): return json.loads(Path(p).read_text())
def _save(p, obj):
    tmp = Path(str(p)+".tmp"); tmp.write_text(json.dumps(obj, ensure_ascii=False, indent=2)); os.replace(tmp,p)
def _http_get(url, timeout=30):
    from urllib.request import urlopen
    with urlopen(url, timeout=timeout) as response: return response.status, response.read()


def _frontmatter(text):
    m=re.match(r"\A---\s*\n(.*?)\n---",text,re.S)
    if not m:return {}
    vals={}
    for line in m.group(1).splitlines():
        q=re.match(r"^(title|published|date):\s*(.*?)\s*$",line)
        if q: vals[q.group(1)]=q.group(2).strip('"\'')
    return vals

def _slug(title):
    s=urllib.parse.unquote(title).strip().lower()
    s=re.sub(r"[^\w\u4e00-\u9fff.-]+","-",s).strip("-.") or "article"
    return s

def scan(ctx:Ctx, cutoff=DEFAULT_CUTOFF, audit_history=False):
    cutoff=date.fromisoformat(str(cutoff)) if not isinstance(cutoff,date) else cutoff
    articles={}; refs=[]; urls=re.compile(r"https?://images\.echohaoran\.top/([^\s\"'<>\)\]]+)")
    posts=sorted((ctx.repo/"src/content/posts").glob("**/*.md")) if (ctx.repo/"src/content/posts").exists() else []
    for f in posts:
        text=f.read_text(errors="replace"); fm=_frontmatter(text)
        raw=fm.get("published",fm.get("date"))
        try: pub=date.fromisoformat(raw[:10]) if raw else None
        except ValueError: pub=None
        if pub is None or pub < cutoff: continue
        title=fm.get("title") or f.stem
        slug=_slug(title); key=str(f.relative_to(ctx.repo))
        articles[key]={"title":title,"slug":slug,"published":pub.isoformat(),"path":key,"text":text}
        for match in urls.finditer(text):
            obj=urllib.parse.unquote(match.group(1).split("?",1)[0].split("#",1)[0])
            refs.append({"key":obj,"article":key,"slug":slug,"title":title,"url":match.group(0)})
    # Deterministically isolate duplicate title slugs.
    byslug={}
    for a in articles.values(): byslug.setdefault(a['slug'],[]).append(a)
    for group in byslug.values():
        if len(group)>1:
            for a in group: a['slug'] += "-"+hashlib.sha1(a['path'].encode()).hexdigest()[:8]
    for r in refs:
        r["slug"]=articles[r["article"]]["slug"]
    grouped={}
    for r in refs: grouped.setdefault(r["key"],[]).append(r)
    out={"cutoff":cutoff.isoformat(),"articles":articles,"refs":[{"key":k,"sources":[{"article":x["article"],"slug":x["slug"],"title":x["title"]} for x in v]} for k,v in grouped.items()],"counts":{"articles":len(articles),"working_posts":len(articles),"audit_history_posts":0,"refs":len(refs),"objects":len(grouped)}}
    _save(ctx.refs_f,out); return out

def _credentials(ctx):
    env={}
    ep=ctx.repo/".env"
    if ep.exists():
        for l in ep.read_text().splitlines():
            m=re.match(r"\s*(R2_[A-Z0-9_]+)\s*=\s*(.*?)\s*$",l)
            if m: env[m.group(1)]=m.group(2).strip('"\'')
    env.update({k:v for k,v in os.environ.items() if k.startswith("R2_")})
    required=["R2_ACCESS_KEY_ID","R2_SECRET_ACCESS_KEY","R2_ENDPOINT"]
    bucket=env.get("R2_BUCKET") or env.get("R2_BUCKET_NAME")
    missing=[k for k in required if not env.get(k)] + ([] if bucket else ["R2_BUCKET"])
    if missing: raise SystemExit("缺少凭据键: "+", ".join(missing))
    return env,bucket

def _client(ctx):
    env,bucket=_credentials(ctx)
    try: import boto3
    except ImportError: raise SystemExit("缺少 boto3，请使用 r2-migration/venv/bin/python")
    client=boto3.client("s3",endpoint_url=env["R2_ENDPOINT"],aws_access_key_id=env["R2_ACCESS_KEY_ID"],aws_secret_access_key=env["R2_SECRET_ACCESS_KEY"])
    return client,bucket

def _list(client,bucket):
    token=None; all=[]
    while True:
        kw={"Bucket":bucket,"MaxKeys":1000}
        if token:kw["ContinuationToken"]=token
        r=client.list_objects_v2(**kw); all.extend(r.get("Contents",[]))
        if not r.get("IsTruncated"):break
        token=r.get("NextContinuationToken")
        if not token: raise RuntimeError("分页截断但没有 continuation token")
    return all

def inventory(ctx,client=None,head=True):
    if client is None:client,bucket=_client(ctx)
    else:
        try: _,bucket=_credentials(ctx)
        except SystemExit: bucket="testbucket"
    rows=[]
    for o in _list(client,bucket):
        x={"key":o["Key"],"size":o.get("Size",0),"etag":o.get("ETag","").strip('"')}
        if head:
            h=client.head_object(Bucket=bucket,Key=x["key"]); x.update({"content_type":h.get("ContentType",""),"size":h.get("ContentLength",x["size"]),"etag":h.get("ETag",x["etag"]).strip('"')})
        rows.append(x)
    rows.sort(key=lambda x:x["key"])
    fp=hashlib.sha256(json.dumps(rows,sort_keys=True,separators=(",",":")).encode()).hexdigest()
    out={"bucket":bucket,"count":len(rows),"objects":rows,"fingerprint":fp,"source_fingerprint":fp}
    _save(ctx.inventory_f,out);return out

def manifest(ctx):
    refs=_load_json(ctx.refs_f); inv=_load_json(ctx.inventory_f); bykey={r['key']:r['sources'] for r in refs['refs']}; keys={o['key'] for o in inv['objects']}; entries=[]
    for o in inv['objects']:
        k=o['key']; sources=bykey.get(k,[]); targets=[]
        if sources:
            for s in sources:
                name=Path(k).name; target=f"my-blog/{s['slug']}/{name}"
                # Any occupied target from another source is disambiguated.
                occupied=next((z for z in inv['objects'] if z['key']==target and target!=k),None)
                if occupied: target=f"my-blog/{s['slug']}/{Path(name).stem}-{hashlib.sha1(k.encode()).hexdigest()[:8]}{Path(name).suffix}"
                targets.append(target)
            action="keep" if all(t==k for t in targets) else "copy"
        else:
            target=k if k.startswith("my-blog/") else "my-blog/_unassigned/"+k
            targets=[target]; action="keep" if target==k else "unassigned-copy"
        entries.append({"key":k,"source_key":k,"targets":list(dict.fromkeys(targets)),"action":action,"size":o['size'],"etag":o['etag'],"content_type":o.get('content_type','')})
    # Resolve target collisions across different source objects.
    seen={}
    for e in entries:
        fixed=[]
        for t in e['targets']:
            owner=seen.get(t)
            if owner and owner!=e['key']:
                p=Path(t); t=str(p.with_name(p.stem+"-"+hashlib.sha1(e['key'].encode()).hexdigest()[:8]+p.suffix))
            seen[t]=e['key']; fixed.append(t)
        e['targets']=fixed
        if e['action']=="copy" and all(t==e['key'] for t in fixed): e['action']='keep'
    unresolved=[r for r in refs['refs'] if r['key'] not in keys]
    payload={"entries":entries,"unresolved_refs":unresolved,"counts":{"objects":len(entries),"keep":sum(e['action']=='keep' for e in entries),"copy":sum(e['action']=='copy' for e in entries),"unassigned_copy":sum(e['action']=='unassigned-copy' for e in entries),"unresolved_refs":len(unresolved)}}
    fp=hashlib.sha256(json.dumps([inv['fingerprint'],refs['cutoff'],entries],ensure_ascii=False,sort_keys=True).encode()).hexdigest(); payload['plan_fingerprint']=fp
    _save(ctx.manifest_f,payload); _save(ctx.plan_f,[{"source_key":e['key'],"target_key":t,"size":e['size'],"etag":e['etag'],"content_type":e['content_type']} for e in entries if e['action']!='keep' for t in e['targets']]);return payload

def copy_cmd(ctx,apply=False,client=None):
    plan=_load_json(ctx.plan_f); state=_load_json(ctx.state_f) if ctx.state_f.exists() else {"plan_fingerprint":_load_json(ctx.manifest_f)['plan_fingerprint'],"completed":{}}
    fp=_load_json(ctx.manifest_f)['plan_fingerprint']
    if state.get('plan_fingerprint')!=fp: state={"plan_fingerprint":fp,"completed":{}}
    if not apply:return {"dry_run":True,"objects":len(plan),"completed":len(state['completed'])}
    if client is None:client,bucket=_client(ctx)
    else:
        try:_,bucket=_credentials(ctx)
        except SystemExit:bucket="testbucket"
    done=0; failed=0
    for i,p in enumerate(plan,1):
        src,tgt=p['source_key'],p['target_key']; ident=src+"\0"+tgt
        if state['completed'].get(ident)==fp: continue
        try:
            client.copy_object(Bucket=bucket,Key=tgt,CopySource={"Bucket":bucket,"Key":src},ContentType=p['content_type'] or None)
            state['completed'][ident]=fp; _save(ctx.state_f,state); done+=1
            print(f"copy {i}/{len(plan)} ok: {src} -> {tgt}",flush=True)
        except Exception as e:
            failed+=1; print(f"copy {i}/{len(plan)} failed: {src} ({type(e).__name__})",flush=True)
    return {"copied":done,"failed":failed,"completed":len(state['completed'])}

def verify_cmd(ctx,client=None,deep=True):
    plan=_load_json(ctx.plan_f); manifestdata=_load_json(ctx.manifest_f)
    if client is None:client,bucket=_client(ctx)
    else:
        try:_,bucket=_credentials(ctx)
        except SystemExit:bucket="testbucket"
    failures=[]
    for i,p in enumerate(plan,1):
        try:
            a=client.head_object(Bucket=bucket,Key=p['source_key']); b=client.head_object(Bucket=bucket,Key=p['target_key'])
            ok=a.get('ContentLength')==b.get('ContentLength') and a.get('ContentType','')==b.get('ContentType','')
            if deep:
                ah=hashlib.sha256(client.get_object(Bucket=bucket,Key=p['source_key'])['Body'].read()).hexdigest(); bh=hashlib.sha256(client.get_object(Bucket=bucket,Key=p['target_key'])['Body'].read()).hexdigest(); ok=ok and ah==bh
            if not ok: failures.append(p['target_key'])
            print(f"verify {i}/{len(plan)} {'ok' if ok else 'FAILED'}: {p['target_key']}",flush=True)
        except Exception: failures.append(p['target_key'])
    result={"summary":{"checked":len(plan),"failed":len(failures),"all_ok":not failures},"failed":failures,"plan_fingerprint":manifestdata['plan_fingerprint']}
    _save(ctx.verify_f,result)
    if not failures:
        gates=load_gates(ctx);gates['copy_verified']=True;_save(ctx.gates_f,gates)
    return result

def load_gates(ctx):
    try:return _load_json(ctx.gates_f)
    except (OSError,json.JSONDecodeError):return {"deploy_switched":False,"copy_verified":False}
def update_refs(ctx,apply=False): return {"applied":False,"replacements":0,"files":0,"reason":"reference editing disabled pending audited copy and explicit implementation"}
def delete_cmd(*args,**kwargs): raise SystemExit("安全拒绝：delete 未实现，fail-closed")
def mark_deployed(*args,**kwargs): raise SystemExit("安全拒绝：deployment gate management unavailable")
def delete_confirm_phrase(fp): return "delete-"+fp[:12]
def print_summary(data): print(json.dumps(data,ensure_ascii=False,indent=2))
def main(argv=None):
    p=argparse.ArgumentParser(description="安全迁移 my-blog R2 对象"); s=p.add_subparsers(dest='command',required=True)
    for n in ('scan','inventory','manifest','copy','verify','update-refs','check-deploy','mark-deployed','delete','gates','report'):
        q=s.add_parser(n)
        if n=='scan':q.add_argument('--cutoff',default=DEFAULT_CUTOFF.isoformat());q.add_argument('--audit-history',action='store_true')
        if n=='copy':q.add_argument('--apply',action='store_true')
        if n=='verify':q.add_argument('--shallow',action='store_true')
        if n in ('update-refs','delete'):q.add_argument('--apply',action='store_true')
        if n in ('mark-deployed','delete'):q.add_argument('--confirm',default='')
    a=p.parse_args(argv);c=Ctx()
    if a.command=='scan':r=scan(c,a.cutoff,a.audit_history)
    elif a.command=='inventory':r=inventory(c)
    elif a.command=='manifest':r=manifest(c)
    elif a.command=='copy':r=copy_cmd(c,a.apply)
    elif a.command=='verify':r=verify_cmd(c,deep=not a.shallow)
    elif a.command=='update-refs':r=update_refs(c,a.apply)
    elif a.command=='delete':delete_cmd(c,apply=a.apply,confirm=a.confirm)
    elif a.command=='mark-deployed':mark_deployed(c,a.confirm)
    elif a.command=='gates':r=load_gates(c)
    elif a.command in ('check-deploy','report'):raise SystemExit(f"安全拒绝：{a.command} 暂未实现")
    print_summary(r)
    return 0 if not (a.command=='verify' and not r['summary']['all_ok']) else 2
if __name__=='__main__':raise SystemExit(main())
