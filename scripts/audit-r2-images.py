from pathlib import Path
import os,re,json,urllib.parse,hashlib
import boto3

ROOT=Path(__file__).resolve().parents[1]
ENV=ROOT.parent/'.env'
for raw in ENV.read_text().splitlines():
    if '=' in raw and not raw.lstrip().startswith('#'):
        k,v=raw.split('=',1); os.environ.setdefault(k.strip(),v.strip().strip('"').strip("'"))
endpoint=f"https://{os.environ['R2_ACCOUNT_ID']}.r2.cloudflarestorage.com"
s3=boto3.client('s3',endpoint_url=endpoint,aws_access_key_id=os.environ['R2_ACCESS_KEY_ID'],aws_secret_access_key=os.environ['R2_SECRET_ACCESS_KEY'],region_name='auto')
bucket_raw=os.environ['R2_BUCKET_NAME'].strip('/')
bucket,*prefix_parts=bucket_raw.split('/',1)
prefix=(prefix_parts[0].rstrip('/')+'/') if prefix_parts else ''
keys=[]
token=None
while True:
    kw={'Bucket':bucket,'MaxKeys':1000}
    if prefix: kw['Prefix']=prefix
    if token: kw['ContinuationToken']=token
    r=s3.list_objects_v2(**kw); keys += [o['Key'] for o in r.get('Contents',[])]
    if not r.get('IsTruncated'): break
    token=r['NextContinuationToken']
keyset=set(keys)
by_name={}
for k in keys: by_name.setdefault(Path(k).name.lower(),[]).append(k)
url_re=re.compile(r'https://images\.echohaoran\.top/[^\s)"\']+')
md_re=re.compile(r'!\[([^\]]*)\]\((https://images\.echohaoran\.top/[^\s)]+)\)')
report=[]; changes=[]
for p in sorted((ROOT/'src/content/posts').glob('*.md')):
    text=p.read_text(errors='ignore'); original=text
    for alt,url in list(md_re.findall(text)):
        path=urllib.parse.unquote(urllib.parse.urlparse(url).path.lstrip('/'))
        if path in keyset: continue
        name=Path(path).name.lower(); candidates=by_name.get(name,[])
        replacement=None
        exact_suffix=[k for k in candidates if k.endswith('/'+path)]
        retry_suffix=[k for k in candidates if '/ai-news-20260828-retry/' in k and Path(k).name.lower()==name]
        preferred=exact_suffix or retry_suffix
        if len(preferred)==1:
            replacement='https://images.echohaoran.top/'+urllib.parse.quote(preferred[0],safe='/')
            text=text.replace(url,replacement)
            action='replaced'
        elif len(candidates)==1:
            replacement='https://images.echohaoran.top/'+urllib.parse.quote(candidates[0],safe='/')
            text=text.replace(url,replacement)
            action='replaced'
        else:
            text=text.replace(f'![{alt}]({url})','')
            action='removed'
        report.append({'file':p.name,'url':url,'action':action,'replacement':replacement,'candidates':candidates})
    if text!=original:
        p.write_text(text); changes.append(p.name)
(ROOT/'r2-image-audit.json').write_text(json.dumps({'objects':len(keys),'issues':report,'changed_files':changes},ensure_ascii=False,indent=2))
print(json.dumps({'objects':len(keys),'issues':len(report),'replaced':sum(x['action']=='replaced' for x in report),'removed':sum(x['action']=='removed' for x in report),'changed_files':len(changes)},ensure_ascii=False))
