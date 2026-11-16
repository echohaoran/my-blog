#!/usr/bin/env python3
"""Audit production article HTML against the frozen image verification sets."""
import concurrent.futures, html, json, re, subprocess, tempfile, time
from pathlib import Path
from urllib.parse import unquote
ROOT=Path(__file__).resolve().parents[1]
BASE='https://blog.echohaoran.top'
IMG='https://images.echohaoran.top/'
UA='Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/126.0.0.0 Safari/537.36'
OUT=ROOT/'r2-image-production-audit.json'
# Use files to keep body bytes separate from curl's status trailer.
def fetch(url):
 with tempfile.NamedTemporaryFile() as f:
  p=subprocess.run(['curl','--silent','--show-error','--location','--retry','2','--retry-all-errors','--retry-delay','1','--connect-timeout','10','--max-time','30','--user-agent',UA,'--output',f.name,'--write-out','%{http_code}\t%{content_type}',url],capture_output=True,text=True)
  body=Path(f.name).read_bytes(); parts=p.stdout.split('\t'); status=int(parts[0]) if parts and parts[0].isdigit() else 0
  return {'url':url,'http_status':status,'content_type':parts[1] if len(parts)>1 else '', 'bytes':len(body),'body':body.decode('utf-8','replace') if status==200 else '', 'curl_exit':p.returncode,'error':p.stderr.strip()[:500]}
def main():
 s=json.loads((ROOT/'r2-image-canonical-manifest.json').read_text()); merged=json.loads((ROOT/'r2-image-merged-verification.json').read_text()); recheck=json.loads((ROOT/'r2-image-targeted-recheck.json').read_text()); roots=json.loads((ROOT/'r2-image-root-reference-verification.json').read_text())
 canonical={x['target'] for x in s['targets']}; verified=set(merged['success_targets'])|{x['target'] for x in recheck['results'] if x['http_status']==200 and x['magic_format'] and x['sha256_matches'] is True}; root_verified={x['target'] for x in roots['results'] if x['http_status']==200 and x['magic_format']}
 sm=fetch(BASE+'/sitemap-index.xml')
 sitemap_urls=re.findall(r'<loc>(.*?)</loc>',sm['body']) if sm['http_status']==200 else []
 sitemaps=[]
 if sm['http_status']==200:
  with concurrent.futures.ThreadPoolExecutor(max_workers=4) as pool: sitemaps=list(pool.map(fetch,sorted(set(sitemap_urls))))
 post_urls=[]
 for sitemap in sitemaps:
  if sitemap['http_status']==200: post_urls.extend(re.findall(r'<loc>(.*?)</loc>',sitemap['body']))
 urls=sorted(set(post_urls+[BASE+'/']))
 print(f'Fetching production pages={len(urls)} sitemaps={len(sitemaps)} workers=8',flush=True)
 with concurrent.futures.ThreadPoolExecutor(max_workers=8) as pool: pages=list(pool.map(fetch,urls))
 page_rows=[]; refs=set()
 for p in pages:
  body=html.unescape(p['body'])
  found=re.findall(r'https://images\.echohaoran\.top/[^\s"<>]+',body)
  keys={unquote(u.split(IMG,1)[1].split('?',1)[0].split('#',1)[0].rstrip('.,;\\\"\'`')) for u in found}
  refs.update(keys); page_rows.append({'url':p['url'],'http_status':p['http_status'],'bytes':p['bytes'],'image_references':len(keys),'error':p['error']})
 mapped=refs&canonical; root_refs=refs-root_verified-canonical
 out={'schema_version':1,'commit':subprocess.check_output(['git','rev-parse','HEAD'],cwd=ROOT,text=True).strip(),'canonical_sha256':s['canonical_sha256'],'checked_at':time.strftime('%FT%T%z'),'sitemap_status':sm['http_status'],'sitemaps_requested':len(sitemaps),'sitemaps_success':sum(x['http_status']==200 for x in sitemaps),'sitemap_failures':[{'url':x['url'],'http_status':x['http_status'],'error':x['error']} for x in sitemaps if x['http_status']!=200],'pages_requested':len(urls),'pages_success':sum(x['http_status']==200 for x in pages),'page_failures':[x for x in page_rows if x['http_status']!=200],'unique_image_keys':len(refs),'canonical_image_keys':len(mapped),'canonical_unverified':sorted(mapped-verified),'verified_root_image_keys':len(refs&root_verified),'unverified_image_keys':sorted(root_refs),'image_keys':sorted(refs),'pages':page_rows}
 out['image_page_failures']=[x for x in page_rows if x['http_status']!=200 and x['image_references']>0]
 out['pages_with_image_references']=sum(1 for x in page_rows if x['image_references']>0)
 out['production_ok']=bool(out['sitemap_status']==200 and out['sitemaps_success']==out['sitemaps_requested'] and not out['image_page_failures'] and not out['canonical_unverified'] and not out['unverified_image_keys'])
 OUT.write_text(json.dumps(out,ensure_ascii=False,indent=2)+'\n')
 print(json.dumps({k:out[k] for k in ('sitemap_status','pages_requested','pages_success','unique_image_keys','canonical_image_keys','verified_root_image_keys','canonical_unverified','unverified_image_keys')},ensure_ascii=False));print('report:',OUT.name)
if __name__=='__main__':main()
