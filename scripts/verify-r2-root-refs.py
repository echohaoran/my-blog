#!/usr/bin/env python3
"""GET-check flat my-blog root URLs used by the built site."""
import concurrent.futures, hashlib, html, importlib.util, json, re, subprocess, tempfile, time
from pathlib import Path
from urllib.parse import quote, unquote
ROOT=Path(__file__).resolve().parents[1]
spec=importlib.util.spec_from_file_location('target_recheck',ROOT/'scripts'/'recheck-r2-targets.py')
check=importlib.util.module_from_spec(spec); spec.loader.exec_module(check)
CANON=json.loads((ROOT/'r2-image-canonical-manifest.json').read_text())
MERGED=json.loads((ROOT/'r2-image-merged-verification.json').read_text())
RECHECK=json.loads((ROOT/'r2-image-targeted-recheck.json').read_text())
VERIFIED=set(MERGED['success_targets'])|{x['target'] for x in RECHECK['results'] if x['http_status']==200 and x['magic_format'] and x['sha256_matches'] is True}
URL=re.compile(r'https://images\.echohaoran\.top/[^\s"<>]+')
def get_keys():
 keys=set()
 for p in (ROOT/'dist').rglob('*.html'):
  for url in URL.findall(html.unescape(p.read_text(errors='ignore'))):
   key=unquote(url.split('images.echohaoran.top/',1)[1].split('?',1)[0].split('#',1)[0].rstrip('.,;\\\"\'`'))
   if key.startswith('my-blog/') and key not in VERIFIED: keys.add(key)
 return sorted(keys)
def fetch(key):
 with tempfile.NamedTemporaryFile() as f:
  p=subprocess.run(['curl','--silent','--show-error','--location','--retry','2','--retry-all-errors','--retry-delay','1','--connect-timeout','10','--max-time','60','--user-agent',check.UA,'--output',f.name,'--write-out','%{http_code}\t%{content_type}','https://images.echohaoran.top/'+quote(key,safe='/')],capture_output=True,text=True)
  b=Path(f.name).read_bytes(); a=p.stdout.split('\t'); status=int(a[0]) if a and a[0].isdigit() else 0
  return {'target':key,'http_status':status,'content_type':a[1] if len(a)>1 else '', 'bytes':len(b),'magic_format':check.identify(b[:4096]),'sha256':hashlib.sha256(b).hexdigest() if b else None,'curl_exit':p.returncode,'error':p.stderr.strip()[:400]}
def main():
 keys=get_keys(); print(f'GET check root references={len(keys)} workers=4',flush=True)
 with concurrent.futures.ThreadPoolExecutor(max_workers=4) as pool: rows=list(pool.map(fetch,keys))
 out={'canonical_sha256':CANON['canonical_sha256'],'kind':'built-site-existing-flat-root-references','checked':len(rows),'workers':4,'completed_at':time.strftime('%FT%T%z'),'success':sum(1 for x in rows if x['http_status']==200 and bool(x['magic_format'])),'failure':sum(1 for x in rows if x['http_status']!=200 or not x['magic_format']),'results':rows}
 (ROOT/'r2-image-root-reference-verification.json').write_text(json.dumps(out,ensure_ascii=False,indent=2)+'\n')
 print(json.dumps({k:out[k] for k in ('checked','success','failure')}))
if __name__=='__main__':main()
