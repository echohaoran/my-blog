#!/usr/bin/env python3
"""Bounded public GET recheck for failed or missing canonical migration targets."""
import concurrent.futures, hashlib, json, os, re, subprocess, tempfile, time
from pathlib import Path
from urllib.parse import quote
ROOT=Path(__file__).resolve().parents[1]
CANON=ROOT/'r2-image-canonical-manifest.json'; MERGED=ROOT/'r2-image-merged-verification.json'; OUT=ROOT/'r2-image-targeted-recheck.json'
BASE='https://images.echohaoran.top/'; UA='Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/126.0.0.0 Safari/537.36'
def identify(b):
 if b.startswith(b'\x89PNG\r\n\x1a\n'): return 'png'
 if b.startswith(b'\xff\xd8\xff'): return 'jpeg'
 if b.startswith((b'GIF87a',b'GIF89a')): return 'gif'
 if b.startswith(b'RIFF') and b[8:12]==b'WEBP': return 'webp'
 if len(b)>=12 and b[4:8]==b'ftyp':
  brand=b[8:12]; return 'avif' if brand in (b'avif',b'avis') else 'heif'
 if b.lstrip().startswith(b'<svg') or (b.lstrip().startswith(b'<?xml') and b'<svg' in b[:2048]): return 'svg'
 if b.startswith(b'BM'): return 'bmp'
 if b.startswith((b'II*\x00',b'MM\x00*')): return 'tiff'
 return None
def run(entry):
 target=entry['target']; url=BASE+quote(target,safe='/')
 with tempfile.NamedTemporaryFile() as f:
  cmd=['curl','--silent','--show-error','--location','--retry','2','--retry-all-errors','--retry-delay','1','--connect-timeout','10','--max-time','60','--user-agent',UA,'--output',f.name,'--write-out','%{http_code}\t%{content_type}\t%{size_download}\t%{url_effective}',url]
  p=subprocess.run(cmd,capture_output=True,text=True)
  data=Path(f.name).read_bytes(); fields=p.stdout.strip().split('\t')
  status=int(fields[0]) if fields and fields[0].isdigit() else 0
  mime=fields[1] if len(fields)>1 else ''; n=len(data); magic=identify(data[:4096]); digest=hashlib.sha256(data).hexdigest() if data else None
  same_len=entry.get('bytes')==n if entry.get('bytes') is not None else None
  same_hash=entry.get('sha256')==digest if entry.get('sha256') else None
  return {'target':target,'source':entry.get('source'),'http_status':status,'curl_exit':p.returncode,'content_type':mime,'bytes':n,'magic_format':magic,'sha256':digest,'expected_bytes':entry.get('bytes'),'expected_sha256':entry.get('sha256'),'length_matches':same_len,'sha256_matches':same_hash,'conversion_suspected':bool(status==200 and data and same_hash is False),'curl_stderr':p.stderr.strip()[:1000]}
def main():
 c=json.loads(CANON.read_text()); old=json.loads(MERGED.read_text()); todo=sorted(set(old['failed_targets'])|set(old['missing_targets']))
 by={x['target']:x for x in c['targets']}; entries=[by[x] for x in todo]
 print(f'recheck targets={len(entries)} workers=4 connect_timeout=10s max_time=60s retries=2',flush=True)
 with concurrent.futures.ThreadPoolExecutor(max_workers=4) as pool: results=list(pool.map(run,entries))
 out={'canonical_sha256':c['canonical_sha256'],'target_count':len(results),'workers':4,'connect_timeout_seconds':10,'max_time_seconds':60,'curl_retries':2,'completed_at':time.strftime('%FT%T%z'),'results':results,'http_200':sum(x['http_status']==200 for x in results),'format_detected':sum(bool(x['magic_format']) for x in results),'exact_sha256':sum(x['sha256_matches'] is True for x in results),'sha256_mismatch':sum(x['sha256_matches'] is False for x in results),'failed':sum(x['http_status']!=200 or not x['magic_format'] for x in results)}
 OUT.write_text(json.dumps(out,ensure_ascii=False,indent=2)+'\n'); print(json.dumps({k:out[k] for k in ('target_count','http_200','format_detected','exact_sha256','sha256_mismatch','failed')})); print('report:',OUT.name)
if __name__=='__main__': main()
