#!/usr/bin/env python3
"""Freeze the migration target set and reconcile legacy public GET shards by key."""
import hashlib, json
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
STATE=ROOT/'r2-image-migration-state.json'
CANON=ROOT/'r2-image-canonical-manifest.json'
REPORT=ROOT/'r2-image-merged-verification.json'

def dump(path, data): path.write_text(json.dumps(data,ensure_ascii=False,indent=2)+'\n')
def main():
 s=json.loads(STATE.read_text())
 targets={}
 for x in s.get('remote',[]):
  targets[x['target']]={'target':x['target'],'source':x['source'],'bytes':x.get('size'),'sha256':x.get('sha256'),'etag':x.get('etag'),'kind':'remote'}
 for x in s.get('assets',[]):
  targets[x['target']]={'target':x['target'],'source':x['path'],'bytes':(ROOT/x['path']).stat().st_size if (ROOT/x['path']).is_file() else None,'sha256':x.get('sha256'),'etag':None,'kind':'local'}
 rows=[targets[k] for k in sorted(targets)]
 payload={'schema_version':1,'bucket':s.get('bucket'),'migration_manifest_fingerprint':s.get('manifest_fingerprint'),'targets':rows}
 payload['canonical_sha256']=hashlib.sha256(json.dumps(payload,sort_keys=True,separators=(',',':'),ensure_ascii=False).encode()).hexdigest()
 if CANON.exists():
  old=json.loads(CANON.read_text())
  if old.get('canonical_sha256')!=payload['canonical_sha256']: raise SystemExit('Canonical manifest already exists and differs; refusing to replace it')
 else: dump(CANON,payload)
 canonical=json.loads(CANON.read_text()); known={x['target'] for x in canonical['targets']}
 by_target={}; raw_counts={}; claimed={}
 for i in range(4):
  d=json.loads((ROOT/f'r2-image-verify-shard-{i}.json').read_text()); results=d.get('results',[])
  # The filename is the source of the shard index; records are reconciled solely by target.
  for r in results:
   t=r.get('target')
   if not t: continue
   raw_counts[t]=raw_counts.get(t,0)+1
   claimed.setdefault(t,set()).add(i)
   val=r.get('ok')
   if val is None: val=r.get('result') in ('success','ok') or r.get('status') in ('success','ok',200,'200')
   by_target.setdefault(t,[]).append({'shard_file':i,'ok':bool(val),'record':r})
 success=set(); failed=set(); missing=known-set(by_target); unknown=set(by_target)-known
 for t, recs in by_target.items():
  if t in known and any(x['ok'] for x in recs): success.add(t)
  elif t in known: failed.add(t)
 duplicate={t for t,n in raw_counts.items() if n>1}
 success_rows=[]; failure_rows=[]
 for t in sorted(success): success_rows.append({'target':t,'records':by_target[t]})
 for t in sorted(failed|missing): failure_rows.append({'target':t,'records':by_target.get(t,[])})
 report={'schema_version':1,'canonical_sha256':canonical['canonical_sha256'],'canonical_target_count':len(known),'shard_declared_counts':[json.loads((ROOT/f'r2-image-verify-shard-{i}.json').read_text()).get('target_total',json.loads((ROOT/f'r2-image-verify-shard-{i}.json').read_text()).get('target_count')) for i in range(4)],'shard_record_counts':[len(json.loads((ROOT/f'r2-image-verify-shard-{i}.json').read_text()).get('results',[])) for i in range(4)],'success_count':len(success),'failure_count':len(failed),'missing_count':len(missing),'duplicate_target_count':len(duplicate),'unknown_target_count':len(unknown),'duplicate_targets':sorted(duplicate),'unknown_targets':sorted(unknown),'success_targets':sorted(success),'failed_targets':sorted(failed),'missing_targets':sorted(missing),'results':success_rows+failure_rows}
 dump(REPORT,report)
 print(json.dumps({k:report[k] for k in ('canonical_sha256','canonical_target_count','shard_declared_counts','shard_record_counts','success_count','failure_count','missing_count','duplicate_target_count','unknown_target_count')},ensure_ascii=False))
 print('canonical:',CANON.name,'report:',REPORT.name)
if __name__=='__main__': main()
