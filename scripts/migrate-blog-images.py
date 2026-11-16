#!/usr/bin/env python3
"""Safe, resumable flat-key migration for this Astro site's image assets."""
from __future__ import annotations
import argparse, hashlib, json, mimetypes, os, re, subprocess, sys, time
from pathlib import Path
from urllib.parse import quote, unquote, urlparse

ROOT = Path(__file__).resolve().parents[1]
STATE = ROOT / "r2-image-migration-state.json"
BASE = "https://images.echohaoran.top/"
IGNORE = {"node_modules", ".git", "dist", ".astro", ".alma-snapshots", "venv"}


def log(stage, **data): print(json.dumps({"time": time.strftime("%FT%T%z"), "stage": stage, **data}, ensure_ascii=False), flush=True)

def load_env():
    for line in (ROOT / ".env").read_text().splitlines():
        if "=" in line and not line.lstrip().startswith("#"):
            k,v=line.split("=",1); os.environ.setdefault(k.strip(),v.strip().strip('"').strip("'"))
    needed=["R2_ENDPOINT","R2_BUCKET","R2_ACCESS_KEY_ID","R2_SECRET_ACCESS_KEY"]
    missing=[k for k in needed if not os.environ.get(k)]
    if missing: raise RuntimeError("Missing configuration: " + ", ".join(missing))
    import boto3
    return boto3.client("s3", endpoint_url=os.environ["R2_ENDPOINT"], aws_access_key_id=os.environ["R2_ACCESS_KEY_ID"], aws_secret_access_key=os.environ["R2_SECRET_ACCESS_KEY"], region_name="auto", config=__import__('botocore.config',fromlist=['Config']).Config(connect_timeout=20,read_timeout=60,retries={"max_attempts":5,"mode":"standard"}))

def walk_files():
    for base, dirs, files in os.walk(ROOT):
        dirs[:] = [d for d in dirs if d not in IGNORE]
        for name in files: yield Path(base)/name

def source_files():
    for p in walk_files():
        if p.suffix.lower() in {".md",".mdx",".astro",".html",".css",".scss",".js",".jsx",".ts",".tsx",".yml",".yaml"}:
            yield p

def scan_local():
    refs=[]; patterns=[re.compile(r'''(?:(?:src|href|poster)\s*=\s*["']|url\(\s*["']?)([^\s)'"<>]+)''',re.I)]
    for p in source_files():
        try: text=p.read_text(encoding="utf-8")
        except (UnicodeError,OSError): continue
        # Ignore fenced code examples and inline code before extracting references.
        text=re.sub(r"```.*?```|~~~.*?~~~", "", text, flags=re.S)
        text=re.sub(r"(?<!`)`[^`\\n]*`(?!`)", "", text)
        # Markdown destinations may contain spaces when the URL is not angle-bracketed.
        matches=[(m.group(1),m.start()) for m in patterns[0].finditer(text)]
        for m in re.finditer(r'''(?:image|avatar|logo|favicon|og_image|banner)\s*:\s*["']([^"']+)["']''', text, re.I):
            matches.append((m.group(1),m.start()))
        for m in re.finditer(r'!\[([^]]*)\]\(([^)]+)\)', text):
            dest=m.group(2).strip()
            if dest.startswith('<') and '>' in dest: dest=dest[1:dest.index('>')]
            if re.search(r"\.(?:avif|bmp|gif|ico|jpe?g|png|svg|webp|tiff?)(?:$|[?#])",dest,re.I):
                matches.append((dest,m.start()))
        seen=set()
        for raw, start in matches:
            raw=raw.strip().rstrip(",;")
            if raw in seen: continue
            seen.add(raw)
            if not raw or raw.startswith(("data:","http:","https:","//","#","mailto:","javascript:")): continue
            raw=raw.split("?",1)[0].split("#",1)[0]
            if not re.search(r"\.(?:avif|bmp|gif|ico|jpe?g|png|svg|webp|tiff?)(?:$|[?#])",raw,re.I): continue
            decoded=unquote(raw)
            if decoded.startswith("/"): candidates=[ROOT/"public"/decoded.lstrip("/")]
            else: candidates=[p.parent/decoded, ROOT/"public"/decoded]
            actual=next((x.resolve() for x in candidates if x.is_file()),None)
            refs.append({"file":str(p.relative_to(ROOT)),"url":raw,"local":str(actual.relative_to(ROOT)) if actual and ROOT in actual.parents else None,"line":text.count("\n",0,start)+1})
    return refs

def list_all(s3,bucket):
    out=[]; paginator=s3.get_paginator("list_objects_v2")
    for page in paginator.paginate(Bucket=bucket): out.extend(page.get("Contents",[]))
    return out

def content_hash(data):
    return hashlib.sha256(data).hexdigest()

def unique_target(source_key, digest, used):
    name = Path(source_key).name
    stem, suffix = Path(name).stem, Path(name).suffix
    key = f"my-blog/{stem}-{digest[:12]}{suffix}"
    n = 2
    while key in used:
        key = f"my-blog/{stem}-{digest[:12]}-{n}{suffix}"
        n += 1
    return key

def key_for(path, used):
    p = Path(path)
    return unique_target(str(path), content_hash(p.read_bytes()), used) if "my-blog/"+p.name in used else "my-blog/"+p.name

def head_matches(head, size, content_type=None, etag=None):
    if head.get("ContentLength") != size: return False
    if content_type and head.get("ContentType", "") != content_type: return False
    actual = head.get("ETag", "").strip('"')
    return not etag or actual == etag.strip('"')

def sha256_object(s3, bucket, key):
    body = s3.get_object(Bucket=bucket, Key=key)["Body"]
    digest = hashlib.sha256()
    try:
        for chunk in iter(lambda: body.read(1024*1024), b""): digest.update(chunk)
    finally: body.close()
    return digest.hexdigest()

def save(state): STATE.write_text(json.dumps(state,ensure_ascii=False,indent=2)+"\n")
def main():
    ap=argparse.ArgumentParser(); ap.add_argument("stage",choices=["scan","inventory","copy","verify","rewrite","cleanup","status"]); ap.add_argument("--apply",action="store_true"); ap.add_argument("--confirm",default=""); ap.add_argument("--deployed",action="store_true"); a=ap.parse_args()
    if a.stage=="status":
        print(STATE.read_text() if STATE.exists() else "No migration state yet"); return
    s3=load_env(); bucket=os.environ.get("R2_BUCKET") or os.environ.get("R2_BUCKET_NAME")
    state=json.loads(STATE.read_text()) if STATE.exists() else {"version":1,"bucket":bucket,"assets":[],"remote":[],"rewrites":[],"deleted":[]}
    if a.stage in ("scan","inventory"):
        refs=scan_local(); state["refs"]=refs
        if a.stage=="inventory":
            objects=list_all(s3,bucket); state["inventory"]=[{"key":o["Key"],"size":o["Size"],"etag":o["ETag"].strip('"')} for o in objects]
            log("inventory",count=len(objects),prefixes=len({o['Key'].split('/')[0] for o in objects}))
        missing=[r for r in refs if not r["local"]]
        found={r["local"] for r in refs if r["local"]}
        state["assets"]=[{"path":x,"sha256":hashlib.sha256((ROOT/x).read_bytes()).hexdigest(),"target":None,"uploaded":False} for x in sorted(found)]
        save(state); log("scan",references=len(refs),local_assets=len(found),missing=len(missing),missing_refs=missing)
        return
    if not state.get("inventory") or "refs" not in state: raise RuntimeError("Run scan and inventory first")
    objects={x["key"]:x for x in state["inventory"]}; used=set(objects); used.update(x["target"] for x in state["remote"]); refs=state["refs"]
    if a.stage=="copy":
        # Repair duplicate historical mappings before resuming ordinary copies.
        from collections import defaultdict
        groups=defaultdict(list)
        for entry in state["remote"]:
            if entry.get("target"): groups[entry["target"]].append(entry)
        duplicate_groups={k:v for k,v in groups.items() if len(v)>1}
        actual={x["Key"]:x for x in list_all(s3,bucket)}
        used=set(actual)
        for rows in duplicate_groups.values():
            target=rows[0]["target"]
            current=actual.get(target)
            owner=None
            if current:
                matches=[r for r in rows if (src:=objects.get(r["source"])) and src.get("etag") and src["etag"]==current.get("ETag","").strip('"') and src.get("size")==current.get("Size")]
                if matches: owner=matches[0]
            if owner is None:
                # If no source matches the existing object, preserve it untouched and
                # assign every source a new content-addressed target.
                rows_to_move=rows
            else:
                rows_to_move=[r for r in rows if r is not owner]
            for r in rows_to_move:
                src=r["source"]
                digest=sha256_object(s3,bucket,src)
                new=unique_target(src,digest,used); used.add(new)
                r["target"]=new; r["copied"]=False; r["sha256"]=digest
                state.pop("verified",None)
                if isinstance(state.get("verification"),dict): state.pop("verification",None)
                save(state)
                log("duplicate-remapped",source=src,old_target=target,new_target=new,duplicate_group_size=len(rows))
        objects={x["key"]:x for x in state["inventory"]}; refs=state["refs"]
        for asset in state["assets"]:
            if asset["target"] is None: asset["target"]=key_for(asset["path"],used); used.add(asset["target"])
            local=ROOT/asset["path"]; ctype=mimetypes.guess_type(local.name)[0] or "application/octet-stream"
            try: head=s3.head_object(Bucket=bucket,Key=asset["target"])
            except Exception: head=None
            if head:
                if not head_matches(head,local.stat().st_size,ctype):
                    asset["target"]=unique_target(asset["path"],asset["sha256"],used); used.add(asset["target"]); head=None
                else:
                    if sha256_object(s3,bucket,asset["target"])!=asset["sha256"]: raise RuntimeError("Existing target content mismatch: "+asset["target"])
                    asset["uploaded"]=True; continue
            if not a.apply: log("copy-dry-run",source=asset["path"],target=asset["target"],bytes=local.stat().st_size); continue
            s3.upload_file(str(local),bucket,asset["target"],ExtraArgs={"ContentType":ctype})
            h=s3.head_object(Bucket=bucket,Key=asset["target"])
            if not head_matches(h,local.stat().st_size,ctype) or sha256_object(s3,bucket,asset["target"])!=asset["sha256"]: raise RuntimeError("Upload verification failed: "+asset["target"])
            asset["uploaded"]=True; log("uploaded",target=asset["target"],bytes=h["ContentLength"]); save(state)
        from concurrent.futures import ThreadPoolExecutor, as_completed
        def copy_one(entry):
            src,target=entry["source"],entry["target"]
            source_head=s3.head_object(Bucket=bucket,Key=src)
            ctype=source_head.get("ContentType",mimetypes.guess_type(Path(src).name)[0] or "application/octet-stream")
            try: dest_head=s3.head_object(Bucket=bucket,Key=target)
            except Exception: dest_head=None
            if dest_head:
                if not head_matches(dest_head,source_head["ContentLength"],ctype,source_head.get("ETag")):
                    raise RuntimeError("Existing target content differs; refusing overwrite: "+target)
            else:
                s3.copy_object(Bucket=bucket,Key=target,CopySource={"Bucket":bucket,"Key":src},MetadataDirective="COPY")
                dest_head=s3.head_object(Bucket=bucket,Key=target)
            if not head_matches(dest_head,source_head["ContentLength"],ctype,source_head.get("ETag")):
                raise RuntimeError("Copy metadata verification failed: "+target)
            digest=sha256_object(s3,bucket,src)
            if sha256_object(s3,bucket,target)!=digest: raise RuntimeError("Copy SHA-256 mismatch: "+target)
            return {**entry,"size":source_head["ContentLength"],"etag":source_head.get("ETag","").strip('"'),"content_type":ctype,"sha256":digest,"copied":True}
        jobs=[x for x in state["remote"] if not x.get("copied") or not x.get("sha256")]
        if a.apply:
            with ThreadPoolExecutor(max_workers=8) as pool:
                futures=[pool.submit(copy_one,x) for x in jobs]
                for future in as_completed(futures):
                    entry=future.result()
                    old=next(i for i,x in enumerate(state["remote"]) if x["source"]==entry["source"] and x["target"]==entry["target"])
                    state["remote"][old]=entry; save(state); log("copied-verified",source=entry["source"],target=entry["target"])
        else:
            for x in jobs: log("copy-dry-run",source=x["source"],target=x["target"],bytes=x["size"])
        manifest_payload={"inventory":state["inventory"],"remote":[{k:x.get(k) for k in ("source","target","size","etag")} for x in sorted(state["remote"],key=lambda x:x["source"])],"assets":[{k:x.get(k) for k in ("path","target","sha256")} for x in sorted(state["assets"],key=lambda x:x["path"])]}
        state["manifest_fingerprint"]=hashlib.sha256(json.dumps(manifest_payload,sort_keys=True,separators=(",",":")).encode()).hexdigest()
        for x in state["remote"]: x["manifest_fingerprint"]=state["manifest_fingerprint"]
        save(state); log("copy-manifest-bound",fingerprint=state["manifest_fingerprint"],remote=len(state["remote"]),assets=len(state["assets"])); return
    if a.stage=="verify":
        manifest_payload={"inventory":state["inventory"],"remote":[{k:x.get(k) for k in ("source","target","size","etag")} for x in sorted(state["remote"],key=lambda x:x["source"])],"assets":[{k:x.get(k) for k in ("path","target","sha256")} for x in sorted(state["assets"],key=lambda x:x["path"])]}
        current_fingerprint=hashlib.sha256(json.dumps(manifest_payload,sort_keys=True,separators=(",",":")).encode()).hexdigest()
        if state.get("manifest_fingerprint")!=current_fingerprint or any(x.get("manifest_fingerprint")!=current_fingerprint for x in state["remote"]): raise RuntimeError("Manifest fingerprint mismatch; rerun copy stage")
        failures=[]
        for x in state["assets"]:
            if not x.get("uploaded"): failures.append(x["target"]); continue
            h=s3.head_object(Bucket=bucket,Key=x["target"]); p=ROOT/x["path"]
            if h["ContentLength"]!=p.stat().st_size: failures.append(x["target"])
        source_map={o["key"]:o for o in state["inventory"]}
        from concurrent.futures import ThreadPoolExecutor, as_completed
        def verify_remote(x):
            source=source_map.get(x["source"])
            if not source or not x.get("copied") or x.get("size")!=source["size"] or x.get("etag")!=source["etag"]:
                return x["target"]+":manifest"
            h=s3.head_object(Bucket=bucket,Key=x["target"])
            if h["ContentLength"]!=source["size"] or h.get("ETag","").strip('"')!=source["etag"]:
                return x["target"]+":metadata"
            digest=sha256_object(s3,bucket,x["source"])
            if x.get("sha256")!=digest or sha256_object(s3,bucket,x["target"])!=digest:
                return x["target"]+":sha256"
            return None
        log("verify-remote-start",count=len(state["remote"]),workers=16)
        with ThreadPoolExecutor(max_workers=16) as pool:
            futures=[pool.submit(verify_remote,x) for x in state["remote"]]
            for done,future in enumerate(as_completed(futures),1):
                result=future.result()
                if result: failures.append(result)
                if done%50==0 or done==len(futures): log("verify-remote-progress",completed=done,total=len(futures),failures=len(failures))
        for x in state["assets"]:
            if not x.get("uploaded"): continue
            body=s3.get_object(Bucket=bucket,Key=x["target"])["Body"]
            digest=hashlib.sha256()
            for chunk in iter(lambda:body.read(1024*1024),b""): digest.update(chunk)
            body.close()
            if digest.hexdigest()!=x["sha256"]: failures.append(x["target"]+":sha256")
        if failures: raise RuntimeError("Verification failed: "+json.dumps(failures))
        # Verify every mapped new URL via curl GET (urllib can be rejected by the CDN).
        from concurrent.futures import ThreadPoolExecutor, as_completed
        keys=sorted({x["target"] for x in state["assets"]}|{x["target"] for x in state["remote"]})
        url_failures=[]
        log("verify-public-start",count=len(keys),workers=16,request_timeout_seconds=45,retries=4)
        def check_public(key):
            url=BASE+quote(key,safe="/")
            result=subprocess.run(["curl","--silent","--show-error","--location","--retry","4","--retry-all-errors","--retry-delay","1","--max-time","45","--user-agent","Mozilla/5.0 (compatible; image-migration-verifier/1.0)","--output","/dev/null","--write-out","%{http_code} %{content_type} %{size_download}",url],capture_output=True,text=True)
            fields=result.stdout.strip().split()
            if result.returncode or len(fields)!=3 or fields[0]!="200" or not fields[1].startswith("image/") or int(fields[2])<=0:
                return {"key":key,"curl_exit":result.returncode,"result":result.stdout.strip(),"error":result.stderr.strip()}
            return None
        with ThreadPoolExecutor(max_workers=16) as pool:
            futures=[pool.submit(check_public,key) for key in keys]
            for done,future in enumerate(as_completed(futures),1):
                failure=future.result()
                if failure: url_failures.append(failure)
                if done%50==0 or done==len(futures): log("verify-public-progress",completed=done,total=len(futures),failures=len(url_failures))
        if url_failures: raise RuntimeError("Public URL failures: "+json.dumps(url_failures[:30],ensure_ascii=False))
        state["verified"]=True; state["verification"]={"manifest_fingerprint":current_fingerprint,"verified_at":time.strftime("%FT%T%z"),"assets":len(state["assets"]),"remote":len(state["remote"]),"urls_checked":len(keys)}; save(state); log("verify",assets=len(state["assets"]),remote=len(state["remote"]),urls_checked=len(keys)); return
    if a.stage=="rewrite":
        canonical_path=ROOT/"r2-image-canonical-manifest.json"
        merged_path=ROOT/"r2-image-merged-verification.json"
        recheck_path=ROOT/"r2-image-targeted-recheck.json"
        canonical=json.loads(canonical_path.read_text())
        merged=json.loads(merged_path.read_text())
        recheck=json.loads(recheck_path.read_text())
        if canonical.get("migration_manifest_fingerprint")!=state.get("manifest_fingerprint"):
            raise RuntimeError("Canonical target manifest does not match migration state")
        if merged.get("canonical_sha256")!=canonical.get("canonical_sha256") or recheck.get("canonical_sha256")!=canonical.get("canonical_sha256"):
            raise RuntimeError("Verification evidence is not bound to the canonical manifest")
        verified=set(merged.get("success_targets",[]))
        verified.update(x["target"] for x in recheck.get("results",[]) if x.get("http_status")==200 and x.get("magic_format") and x.get("sha256_matches") is True)
        expected={x["target"] for x in canonical.get("targets",[])}
        if verified!=expected:
            raise RuntimeError(f"Canonical verification coverage mismatch: missing={len(expected-verified)}, extra={len(verified-expected)}")
        if recheck.get("failed") or len(recheck.get("results",[]))!=len(merged.get("failed_targets",[]))+len(merged.get("missing_targets",[])):
            raise RuntimeError("Targeted recheck contains failures or incomplete coverage")
        state["verified"]=True
        state["verification"]={"manifest_fingerprint":state["manifest_fingerprint"],"canonical_sha256":canonical["canonical_sha256"],"verified_at":recheck.get("completed_at"),"assets":len(state["assets"]),"remote":len(state["remote"]),"urls_checked":len(expected),"evidence":"merged public GET shards + exact SHA-256 targeted recheck"}
        bypath={x["path"]:BASE+quote(x["target"],safe="/") for x in state["assets"]}
        changes={}
        for ref in refs:
            if ref["local"] in bypath:
                p=ROOT/ref["file"]; old=changes.get(p,p.read_text()); raw=ref["url"]
                # Replace encoded/unencoded URL occurrence preserving Markdown/HTML wrapper.
                changes[p]=old.replace(raw,bypath[ref["local"]])
        # Rewrite exact URLs for old remote keys using the recorded source-to-flat map.
        keymap={x["source"]:x["target"] for x in state["remote"]}
        url_re=re.compile(r'https://images\.echohaoran\.top/[^\s)"<>]+')
        for p in source_files():
            original=changes.get(p,p.read_text(encoding="utf-8"))
            rewritten=original
            for old_url in url_re.findall(original):
                clean=old_url.rstrip(".,;\\\"'`")
                key=unquote(urlparse(clean).path.lstrip("/"))
                if key in keymap:
                    rewritten=rewritten.replace(clean,BASE+quote(keymap[key],safe="/"))
            if rewritten!=original: changes[p]=rewritten
        if not a.apply:
            log("rewrite-dry-run",files=len(changes),references=sum(x["local"] in bypath for x in refs)); return
        for p,text in changes.items(): p.write_text(text); log("rewritten",file=str(p.relative_to(ROOT)))
        state["rewrites"]=[str(p.relative_to(ROOT)) for p in changes]; save(state); return
    if a.stage=="cleanup":
        verification=state.get("verification",{})
        if not state.get("verified") or not state.get("rewrites"): raise RuntimeError("verified copy and rewrite required")
        if verification.get("manifest_fingerprint")!=state.get("manifest_fingerprint"): raise RuntimeError("verification is not bound to the current manifest")
        if not a.deployed: raise RuntimeError("--deployed confirmation required after both production consumers are checked")
        sources=[x["source"] for x in state["remote"] if x.get("copied") and x["target"].startswith("my-blog/")]
        if a.confirm!="delete-listed-sources": raise RuntimeError("Pass --confirm delete-listed-sources after reviewing state")
        current={x["Key"]:x for x in list_all(s3,bucket)}
        inventory_keys={x["key"] for x in state["inventory"]}
        destinations={x["target"] for x in state["remote"]}|{x["target"] for x in state["assets"]}
        unexpected=sorted(set(current)-inventory_keys-destinations)
        if unexpected: raise RuntimeError("New unmanifested objects appeared; preserve and re-inventory first: "+json.dumps(unexpected[:30],ensure_ascii=False))
        missing=[k for k in sources if k not in current]
        if missing: raise RuntimeError("Manifest source disappeared; refresh inventory before cleanup: "+json.dumps(missing[:30],ensure_ascii=False))
        canonical_path=ROOT/"r2-image-canonical-manifest.json"
        if not canonical_path.exists(): raise RuntimeError("Canonical manifest is missing")
        canonical=json.loads(canonical_path.read_text())
        if verification.get("canonical_sha256")!=canonical.get("canonical_sha256"):
            raise RuntimeError("Deployment evidence is not bound to the canonical manifest")
        production_path=ROOT/"r2-image-production-audit.json"
        if not production_path.exists(): raise RuntimeError("Production image audit is missing")
        production=json.loads(production_path.read_text())
        if production.get("canonical_sha256")!=canonical.get("canonical_sha256") or not production.get("production_ok"):
            raise RuntimeError("Production pages do not prove canonical image coverage")
        local_proof_path=ROOT/"r2-image-local-target-verification.json"
        if not local_proof_path.exists(): raise RuntimeError("Local target SHA-256 audit is missing")
        local_proof=json.loads(local_proof_path.read_text())
        if local_proof.get("canonical_sha256")!=canonical.get("canonical_sha256") or local_proof.get("checked")!=len(state["assets"]) or local_proof.get("success")!=len(state["assets"]) or local_proof.get("failure"):
            raise RuntimeError("Local target hashes are not fully verified against the canonical manifest")
        local_hashes={x["target"]:x.get("sha256") for x in local_proof.get("results",[]) if x.get("http_status")==200 and x.get("magic_format") and x.get("sha256_matches")}
        if any(local_hashes.get(x["target"])!=x.get("sha256") for x in state["assets"]):
            raise RuntimeError("Local target public SHA-256 evidence does not match migration state")
        canonical_targets={x["target"] for x in canonical.get("targets",[])}
        verified_targets=set(json.loads((ROOT/"r2-image-merged-verification.json").read_text()).get("success_targets",[]))
        verified_targets.update(x["target"] for x in json.loads((ROOT/"r2-image-targeted-recheck.json").read_text()).get("results",[]) if x.get("http_status")==200 and x.get("magic_format") and x.get("sha256_matches") is True)
        verified_roots={x["target"] for x in json.loads((ROOT/"r2-image-root-reference-verification.json").read_text()).get("results",[]) if x.get("http_status")==200 and x.get("magic_format")}
        if set(production.get("image_keys",[]))-verified_targets-verified_roots:
            raise RuntimeError("Production references include unverified image keys")
        audited_commit=production.get("commit")
        if not audited_commit: raise RuntimeError("Production audit has no source commit")
        if subprocess.run(["git","merge-base","--is-ancestor",audited_commit,"HEAD"],cwd=ROOT).returncode:
            raise RuntimeError("Production audit source commit is not in the current branch")
        later_content=subprocess.run(["git","diff","--name-only",f"{audited_commit}..HEAD","--","src/content/posts"],cwd=ROOT,capture_output=True,text=True,check=True).stdout.strip()
        if later_content: raise RuntimeError("Article content changed after production audit; rerun audit first")
        sources=[x["source"] for x in state["remote"] if x.get("copied") and x["target"].startswith("my-blog/")]
        if len(sources)!=len(state["remote"]): raise RuntimeError("Not every remote source has a verified destination")
        if a.confirm!="delete-listed-sources": raise RuntimeError("Pass --confirm delete-listed-sources after reviewing the canonical manifest")
        current={x["Key"]:x for x in list_all(s3,bucket)}
        inventory_keys={x["key"] for x in state["inventory"]}
        destinations={x["target"] for x in state["remote"]}|{x["target"] for x in state["assets"]}
        unexpected=sorted(set(current)-inventory_keys-destinations)
        if unexpected: raise RuntimeError("New unmanifested objects appeared; preserve and re-inventory first: "+json.dumps(unexpected[:30],ensure_ascii=False))
        missing=[k for k in sources if k not in current]
        if missing: raise RuntimeError("Manifest source disappeared; refresh inventory before cleanup: "+json.dumps(missing[:30],ensure_ascii=False))
        missing_destinations=sorted(destinations-set(current))
        if missing_destinations: raise RuntimeError("A verified destination is missing: "+json.dumps(missing_destinations[:30],ensure_ascii=False))
        inventory={x["key"]:x for x in state["inventory"]}
        source_mismatches=[]
        for x in state["remote"]:
            live=current.get(x["source"]); expected=inventory.get(x["source"])
            if not live or not expected or live["Size"]!=x.get("size") or live["ETag"].strip('"')!=x.get("etag","").strip('"') or expected["size"]!=x.get("size") or expected["etag"]!=x.get("etag"):
                source_mismatches.append(x["source"])
        if source_mismatches: raise RuntimeError("Source object version changed since the canonical manifest: "+json.dumps(source_mismatches[:30],ensure_ascii=False))
        # Reuse recorded SHA-256 only after bounded concurrent HEAD checks confirm the same target versions.
        from concurrent.futures import ThreadPoolExecutor
        def check_remote_version(x):
            h=s3.head_object(Bucket=bucket,Key=x["target"])
            if h.get("ContentLength")!=x.get("size") or h.get("ETag","").strip('"')!=x.get("etag","").strip('"'):
                return x["target"]
            return None
        with ThreadPoolExecutor(max_workers=8) as pool:
            changed=list(pool.map(check_remote_version,state["remote"]))
        changed=[x for x in changed if x]
        if changed: raise RuntimeError("Destination version changed since SHA-256 verification: "+json.dumps(changed[:30],ensure_ascii=False))
        for x in state["assets"]:
            h=s3.head_object(Bucket=bucket,Key=x["target"])
            if not x.get("uploaded") or h.get("ContentLength")!=(ROOT/x["path"]).stat().st_size or sha256_object(s3,bucket,x["target"])!=x.get("sha256"):
                raise RuntimeError("Local asset destination changed since verification: "+x["target"])
        before_nonmyblog=sum(not k.startswith("my-blog/") for k in current)
        before_nested=sum(k.startswith("my-blog/") and k.count("/")>1 for k in current)
        source_manifest_sha256=hashlib.sha256(json.dumps(sorted(sources),separators=(",",":")).encode()).hexdigest()
        if not a.apply:
            log("cleanup-dry-run",source_count=len(sources),source_bytes=sum(current[k]["Size"] for k in sources),source_manifest_sha256=source_manifest_sha256,before=len(current),before_nonmyblog=before_nonmyblog,before_myblog_nested=before_nested,after=len(current)-len(sources),canonical_targets=len(destinations))
            return
        deleted=0
        batch_size=100
        for start in range(0,len(sources),batch_size):
            batch=sources[start:start+batch_size]
            response=s3.delete_objects(Bucket=bucket,Delete={"Objects":[{"Key":src} for src in batch],"Quiet":False})
            deleted_keys=[x["Key"] for x in response.get("Deleted",[])]
            state["deleted"].extend(deleted_keys); deleted+=len(deleted_keys); save(state)
            errors=response.get("Errors",[])
            if errors or set(deleted_keys)!=set(batch):
                raise RuntimeError("Batch source deletion incomplete: "+json.dumps({"deleted":len(deleted_keys),"requested":len(batch),"errors":errors[:20]},ensure_ascii=False))
            log("delete-progress",deleted=deleted,total=len(sources))
        final_objects=list_all(s3,bucket); final={x["Key"] for x in final_objects}
        missing_destinations=sorted(destinations-final)
        after_nonmyblog=sum(not k.startswith("my-blog/") for k in final)
        after_nested=sum(k.startswith("my-blog/") and k.count("/")>1 for k in final)
        state["cleanup_result"]={"deleted":deleted,"deleted_sources":state["deleted"],"source_manifest_sha256":source_manifest_sha256,"before":len(current),"after":len(final),"before_nonmyblog":before_nonmyblog,"after_nonmyblog":after_nonmyblog,"before_myblog_nested":before_nested,"after_myblog_nested":after_nested,"canonical_targets":len(destinations),"missing_targets":missing_destinations,"remaining_prefixes":sorted({k.split("/")[0] for k in final})}
        if after_nonmyblog or after_nested or missing_destinations:
            raise RuntimeError("Final bucket audit failed: "+json.dumps({"nonmyblog":after_nonmyblog,"nested_myblog":after_nested,"missing_targets":missing_destinations[:30]},ensure_ascii=False))
        save(state); log("cleanup-complete",deleted=deleted,before=len(current),after=len(final),before_nonmyblog=before_nonmyblog,after_nonmyblog=after_nonmyblog,before_myblog_nested=before_nested,after_myblog_nested=after_nested,canonical_targets=len(destinations)); return
if __name__=="__main__":
    try: main()
    except Exception as e: log("error",error=f"{type(e).__name__}: {e}"); sys.exit(1)
