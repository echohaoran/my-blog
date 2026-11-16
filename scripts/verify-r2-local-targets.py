#!/usr/bin/env python3
"""GET-check locally uploaded image targets against their local SHA-256."""
import concurrent.futures, hashlib, importlib.util, json, subprocess, tempfile
from pathlib import Path
from urllib.parse import quote
ROOT=Path(__file__).resolve().parents[1]
BASE='https://images.echohaoran.top/'
STATE=json.loads((ROOT/'r2-image-migration-state.json').read_text())
CANON=json.loads((ROOT/'r2-image-canonical-manifest.json').read_text())
spec=importlib.util.spec_from_file_location('recheck',ROOT/'scripts'/'recheck-r2-targets.py')
recheck=importlib.util.module_from_spec(spec); spec.loader.exec_module(recheck)
def fetch(asset):
 target=asset['target']; expected=asset['sha256']
 with tempfile.NamedTemporaryFile() as f:
  p=subprocess.run(['curl','--silent','--show-error','--location','--retry','2','--retry-all-errors','--retry-delay','1','--connect-timeout','10','--max-time','60','--user-agent',recheck.UA,'--output',f.name,'--write-out','%{http_code}\t%{content_type}',BASE+quote(target,safe='/')],capture_output=True,text=True)
  body=Path(f.name).read_bytes();fields=p.stdout.split('\t');status=int(fields[0]) if fields and fields[0].isdigit() else 0;digest=hashlib.sha256(body).hexdigest() if body else None
  return {'target':target,'source':asset['path'],'http_status':status,'content_type':fields[1] if len(fields)>1 else '', 'bytes':len(body),'magic_format':recheck.identify(body[:4096]),'expected_bytes':(ROOT/asset['path']).stat().st_size,'expected_sha256':expected,'sha256':digest,'sha256_matches':digest==expected,'curl_exit':p.returncode,'error':p.stderr.strip()[:400]}
def main():
 with concurrent.futures.ThreadPoolExecutor(max_workers=4) as pool: rows=list(pool.map(fetch,STATE['assets']))
 ok=all(x['http_status']==200 and x['magic_format'] and x['sha256_matches'] and x['bytes']==x['expected_bytes'] for x in rows)
 report={'canonical_sha256':CANON['canonical_sha256'],'checked':len(rows),'success':sum(1 for x in rows if x['http_status']==200 and x['magic_format'] and x['sha256_matches'] and x['bytes']==x['expected_bytes']),'failure':sum(1 for x in rows if not (x['http_status']==200 and x['magic_format'] and x['sha256_matches'] and x['bytes']==x['expected_bytes'])),'results':rows}
 (ROOT/'r2-image-local-target-verification.json').write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n')
 print(json.dumps({k:report[k] for k in ('checked','success','failure')}));print('report: r2-image-local-target-verification.json')
 if not ok: raise SystemExit(1)
if __name__=='__main__':main()
