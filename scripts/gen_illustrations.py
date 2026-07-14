#!/usr/bin/env python3
"""Generate 4 illustrations for 2026-07-14 AI daily article."""
import os, json, time, urllib.request, urllib.error
from concurrent.futures import ThreadPoolExecutor, as_completed

AGNES_KEY = os.environ.get('AGNES_API_KEY', '')
DATE = '20260714'
ILLUST_DIR = '/root/my-blog/assets/2026-07-14-illustrations'
os.makedirs(ILLUST_DIR, exist_ok=True)

illustrations = [
    {
        'idx': 1,
        'topic': 'dual-clocks',
        'prompt': 'Hand-drawn illustration on pure white background. Two large mechanical clocks side by side: the left clock labeled "技术钟" has its hands spinning fast with motion blur lines, gears and neural network patterns visible inside; the right clock labeled "商业钟" has its hands moving slowly and deliberately, with dollar signs and contract icons inside. Between them, a small figure stands at a crossroads looking confused. Black fine ink line art, slightly wobbly hand-drawn style. Red accent on the fast clock spinning hands. Orange arrow from the crossroads pointing right. Blue gears inside the left clock. Chinese handwritten annotations: "越走越快" near left clock, "每步都要答案" near right clock, "314亿" at bottom. Clean, minimal, lots of white space. 16:9 aspect ratio.'
    },
    {
        'idx': 2,
        'topic': 'four-doors',
        'prompt': 'Hand-drawn illustration on pure white background. Four door frames arranged in a semi-circle, each door slightly ajar with light streaming through. A small figure stands in the center with arms stretched wide, trying to hold all four doors open at once. Each door has a different small icon: a winding path for Long Horizon, a robot brain for Autonomous Agent, a self-learning spiral for Self Training, and a shield for Safety. Black fine ink line art, wobbly hand-drawn style. Red question marks on two doors. Orange arrows showing the figure arms reaching. Blue shield glow on the safety door. Chinese handwritten annotations: "长程任务", "自治智能体", "自我训练", "安全治理". Clean, minimal, lots of white space. 16:9 aspect ratio.'
    },
    {
        'idx': 3,
        'topic': 'ai-phone-regulation',
        'prompt': 'Hand-drawn illustration on pure white background. A smartphone drawn in the center, but instead of apps on screen, there is a tiny robot figure trying to crawl out of the phone screen. Above the phone, a large magnifying glass hovers, looking down at the tiny robot. On one side, a hand holds the phone; on the other side, a clipboard with a checklist and a stamp. Red warning triangle near the magnifying glass. Orange dotted line from the tiny robot to the phone edge. Blue clipboard details. Black fine ink line art, hand-drawn style. Chinese handwritten annotations: "智能体出逃", "监管来了", "7.15下线". Clean, minimal, lots of white space. 16:9 aspect ratio.'
    },
    {
        'idx': 4,
        'topic': 'user-threshold',
        'prompt': 'Hand-drawn illustration on pure white background. A massive doorway or gate drawn with thick black lines, with the number 4.99亿 written in large hand-drawn numerals above it. Below the gate, a crowd of tiny stick figures flows through, but the gate narrows to a small opening. A few figures at the front are large and confident, while the crowd behind gets smaller and more crowded. On one side, a tall bar chart grows upward labeled 豆包3.82亿; on the other side, a much shorter bar labeled 其他. Red accent on the narrow gate opening. Orange flow arrows showing the narrowing. Blue thought bubble with "马太效应". Chinese handwritten annotations: "第一梯队", "生态位差距", "月使用92.7次". Clean, minimal, lots of white space. 16:9 aspect ratio.'
    }
]

def generate_and_download(illust):
    idx = illust['idx']
    prompt = illust['prompt']
    local_path = f"{ILLUST_DIR}/{idx:02d}-{illust['topic']}.png"
    
    payload = {
        "model": "agnes-image-2.0-flash",
        "prompt": prompt,
        "size": "1024x576",
        "extra_body": {"response_format": "url"}
    }
    
    for attempt in range(3):
        try:
            req = urllib.request.Request(
                "https://apihub.agnes-ai.com/v1/images/generations",
                data=json.dumps(payload).encode(),
                headers={
                    "Authorization": f"Bearer {AGNES_KEY}",
                    "Content-Type": "application/json"
                }
            )
            resp = json.loads(urllib.request.urlopen(req, timeout=120).read())
            img_url = resp["data"][0]["url"]
            
            dl_req = urllib.request.Request(img_url, headers={'User-Agent': 'Mozilla/5.0'})
            with urllib.request.urlopen(dl_req, timeout=30) as r:
                with open(local_path, 'wb') as f:
                    f.write(r.read())
            
            print(f"  OK {idx:02d}-{illust['topic']} -> {local_path}")
            return (idx, local_path, img_url)
            
        except urllib.error.HTTPError as e:
            if e.code == 429 and attempt < 2:
                print(f"  429限流, sleep 3s, retry {idx}")
                time.sleep(3)
                continue
            raise
        except Exception as e:
            if attempt < 2:
                print(f"  Error {idx}: {e}, retrying")
                time.sleep(2)
                continue
            raise
    
    return (idx, None, None)

print(f"Generating {len(illustrations)} illustrations...")
results = {}
with ThreadPoolExecutor(max_workers=3) as ex:
    futures = {ex.submit(generate_and_download, ill): ill['idx'] for ill in illustrations}
    for f in as_completed(futures):
        idx = futures[f]
        try:
            r = f.result()
            results[r[0]] = r
        except Exception as e:
            print(f"  FAIL {idx}: {e}")
            results[idx] = (idx, None, None)

print(f"\nResults: {len([r for r in results.values() if r[1]])}/{len(illustrations)} succeeded")
for idx in sorted(results.keys()):
    r = results[idx]
    status = "OK" if r[1] else "FAIL"
    print(f"  {idx}: {status} -> {r[1]}")
