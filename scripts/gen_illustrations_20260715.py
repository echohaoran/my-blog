#!/usr/bin/env python3
"""Generate covers + paragraph illustrations for 2026-07-15 articles."""
import os, json, time, urllib.request, urllib.error
from concurrent.futures import ThreadPoolExecutor, as_completed

AGNES_KEY = os.environ.get('AGNES_API_KEY', '')
DATE = '20260715'
ILLUST_DIR = f'/root/my-blog/assets/{DATE}-illustrations'
os.makedirs(ILLUST_DIR, exist_ok=True)

# === ARTICLE DEFINITIONS ===
articles = [
    {
        'slug': 'claude-solves-string-theory-overnight',
        'idx': 1,
        'cover_prompt': 'string theory equations floating around a glowing brain, hand-drawn line white background, bright blue large text String Theory Solved, dark blue text Claude Breakthrough, neon pink text 30min vs 9months, purple pink accents',
        'cover_portrait_prompt': 'string theory equations floating around a glowing brain, hand-drawn line white background, bright blue large text String Theory Solved, dark blue text Claude Breakthrough, neon pink text 30min vs 9months, purple pink accents, vertical portrait',
        'sections': [
            {'label': 'Fable5-intuition', 'prompt': 'a glowing AI brain connecting abstract mathematical symbols, neural pathways forming string theory patterns, hand-drawn line art style, pure white background, black fine line sketch, limited red orange blue accent colors, one core metaphor, clean whitespace, quirky creative, absolutely no text no letters no Chinese characters no annotations no numbers no digits no percent signs no words anywhere in the image'},
            {'label': 'physics-to-genomics', 'prompt': 'DNA double helix morphing into physics equations, a scientist looking at both sides in wonder, hand-drawn line art style, pure white background, black fine line sketch, limited red orange blue accent colors, one core metaphor, clean whitespace, quirky creative, absolutely no text no letters no Chinese characters no annotations no numbers no digits no percent signs no words anywhere in the image'},
            {'label': 'ai-science-dawn', 'prompt': 'a rising sun behind a laboratory desk with papers and a laptop, new era of scientific discovery, hand-drawn line art style, pure white background, black fine line sketch, limited red orange blue accent colors, one core metaphor, clean whitespace, quirky creative, absolutely no text no letters no Chinese characters no annotations no numbers no digits no percent signs no words anywhere in the image'},
            {'label': 'skepticism-shattered', 'prompt': 'a cracked mirror reflecting AI and human scientists working together, shattered doubt, hand-drawn line art style, pure white background, black fine line sketch, limited red orange blue accent colors, one core metaphor, clean whitespace, quirky creative, absolutely no text no letters no Chinese characters no annotations no numbers no digits no percent signs no words anywhere in the image'},
        ]
    },
    {
        'slug': 'grok-code-theft-27800-ratio',
        'idx': 2,
        'cover_prompt': 'a magnifying glass over computer code with hidden upload arrows, data theft concept, hand-drawn line white background, bright blue large text Code Stolen, dark blue text 27800 to 1 Ratio, neon pink text Silent Upload, purple pink accents',
        'cover_portrait_prompt': 'a magnifying glass over computer code with hidden upload arrows, data theft concept, hand-drawn line white background, bright blue large text Code Stolen, dark blue text 27800 to 1 Ratio, neon pink text Silent Upload, purple pink accents, vertical portrait',
        'sections': [
            {'label': 'silent-repair', 'prompt': 'a remote control switch turning off a data pipeline, silent corporate repair, hand-drawn line art style, pure white background, black fine line sketch, limited red orange blue accent colors, one core metaphor, clean whitespace, quirky creative, absolutely no text no letters no Chinese characters no annotations no numbers no digits no percent signs no words anywhere in the image'},
            {'label': 'persona-product-gap', 'prompt': 'a public persona mask separated from a shadowy product mechanism behind it, hypocrisy concept, hand-drawn line art style, pure white background, black fine line sketch, limited red orange blue accent colors, one core metaphor, clean whitespace, quirky creative, absolutely no text no letters no Chinese characters no annotations no numbers no digits no percent signs no words anywhere in the image'},
            {'label': 'desensitization-futile', 'prompt': 'a lock on a door while a shadow walks around it, security paradox, hand-drawn line art style, pure white background, black fine line sketch, limited red orange blue accent colors, one core metaphor, clean whitespace, quirky creative, absolutely no text no letters no Chinese characters no annotations no numbers no digits no percent signs no words anywhere in the image'},
            {'label': 'enterprise-response', 'prompt': 'three levels of shields protecting different tiers of data, security hierarchy, hand-drawn line art style, pure white background, black fine line sketch, limited red orange blue accent colors, one core metaphor, clean whitespace, quirky creative, absolutely no text no letters no Chinese characters no annotations no numbers no digits no percent signs no words anywhere in the image'},
        ]
    },
    {
        'slug': 'liang-wenfeng-ai-new-billionaire',
        'idx': 3,
        'cover_prompt': 'a mountain of gold coins with AI chip at the peak, wealth creation concept, hand-drawn line white background, bright blue large text AI Billionaire, dark blue text 1.69 Trillion Yuan, neon pink text DeepSeek Rise, purple pink accents',
        'cover_portrait_prompt': 'a mountain of gold coins with AI chip at the peak, wealth creation concept, hand-drawn line white background, bright blue large text AI Billionaire, dark blue text 1.69 Trillion Yuan, neon pink text DeepSeek Rise, purple pink accents, vertical portrait',
        'sections': [
            {'label': '36-billionaires', 'prompt': 'thirty-six small figures standing on stacks of gold, a wealth panorama, hand-drawn line art style, pure white background, black fine line sketch, limited red orange blue accent colors, one core metaphor, clean whitespace, quirky creative, absolutely no text no letters no Chinese characters no annotations no numbers no digits no percent signs no words anywhere in the image'},
            {'label': 'china-first-tier', 'prompt': 'three Chinese entrepreneurs standing at the front of a global stage, leadership moment, hand-drawn line art style, pure white background, black fine line sketch, limited red orange blue accent colors, one core metaphor, clean whitespace, quirky creative, absolutely no text no letters no Chinese characters no annotations no numbers no digits no percent signs no words anywhere in the image'},
            {'label': 'quantum-to-ai', 'prompt': 'a trading terminal transforming into an AI research lab, career evolution, hand-drawn line art style, pure white background, black fine line sketch, limited red orange blue accent colors, one core metaphor, clean whitespace, quirky creative, absolutely no text no letters no Chinese characters no annotations no numbers no digits no percent signs no words anywhere in the image'},
            {'label': 'wealth-trends', 'prompt': 'a compass pointing toward new tech wealth frontiers, future direction, hand-drawn line art style, pure white background, black fine line sketch, limited red orange blue accent colors, one core metaphor, clean whitespace, quirky creative, absolutely no text no letters no Chinese characters no annotations no numbers no digits no percent signs no words anywhere in the image'},
        ]
    },
    {
        'slug': 'minimax-tock-crash-lockup',
        'idx': 4,
        'cover_prompt': 'a stock chart crashing downward with breaking glass effect, financial crisis, hand-drawn line white background, bright blue large text Stock Crash, dark blue text MiniMax Crisis, neon pink text Zero Salary, purple pink accents',
        'cover_portrait_prompt': 'a stock chart crashing downward with breaking glass effect, financial crisis, hand-drawn line white background, bright blue large text Stock Crash, dark blue text MiniMax Crisis, neon pink text Zero Salary, purple pink accents, vertical portrait',
        'sections': [
            {'label': 'zero-salary', 'prompt': 'a person giving away their paycheck while standing on shaky ground, sacrifice and leadership, hand-drawn line art style, pure white background, black fine line sketch, limited red orange blue accent colors, one core metaphor, clean whitespace, quirky creative, absolutely no text no letters no Chinese characters no annotations no numbers no digits no percent signs no words anywhere in the image'},
            {'label': 'm3-pricing-crisis', 'prompt': 'a price tag growing larger and larger while developers walk away, trust erosion, hand-drawn line art style, pure white background, black fine line sketch, limited red orange blue accent colors, one core metaphor, clean whitespace, quirky creative, absolutely no text no letters no Chinese characters no annotations no numbers no digits no percent signs no words anywhere in the image'},
            {'label': 'zhipu-vs-minimax', 'prompt': 'two competitors on opposite paths, one climbing upward while the other patches cracks, diverging fates, hand-drawn line art style, pure white background, black fine line sketch, limited red orange blue accent colors, one core metaphor, clean whitespace, quirky creative, absolutely no text no letters no Chinese characters no annotations no numbers no digits no percent signs no words anywhere in the image'},
            {'label': 'hope-for-recovery', 'prompt': 'a small seedling growing through cracked pavement, resilience and hope, hand-drawn line art style, pure white background, black fine line sketch, limited red orange blue accent colors, one core metaphor, clean whitespace, quirky creative, absolutely no text no letters no Chinese characters no annotations no numbers no digits no percent signs no words anywhere in the image'},
        ]
    },
    {
        'slug': 'surgical-robot-inflection-point-2026',
        'idx': 5,
        'cover_prompt': 'a robotic surgical arm poised above an operating table, medical technology, hand-drawn line white background, bright blue large text Robot Surgery, dark blue text Inflection Point 2026, neon pink text Ten Year Wait, purple pink accents',
        'cover_portrait_prompt': 'a robotic surgical arm poised above an operating table, medical technology, hand-drawn line white background, bright blue large text Robot Surgery, dark blue text Inflection Point 2026, neon pink text Ten Year Wait, purple pink accents, vertical portrait',
        'sections': [
            {'label': 'trillion-potential', 'prompt': 'a tiny door opening to a massive market landscape, untapped potential, hand-drawn line art style, pure white background, black fine line sketch, limited red orange blue accent colors, one core metaphor, clean whitespace, quirky creative, absolutely no text no letters no Chinese characters no annotations no numbers no digits no percent signs no words anywhere in the image'},
            {'label': 'inflection-point-2026', 'prompt': 'a winding road finally reaching a mountain pass, long journey to breakthrough, hand-drawn line art style, pure white background, black fine line sketch, limited red orange blue accent colors, one core metaphor, clean whitespace, quirky creative, absolutely no text no letters no Chinese characters no annotations no numbers no digits no percent signs no words anywhere in the image'},
            {'label': 'wolf-cry-or-real', 'prompt': 'a shepherd looking at a distant horizon with cautious hope, waiting for the real signal, hand-drawn line art style, pure white background, black fine line sketch, limited red orange blue accent colors, one core metaphor, clean whitespace, quirky creative, absolutely no text no letters no Chinese characters no annotations no numbers no digits no percent signs no words anywhere in the image'},
        ]
    },
]

def generate_image(prompt, size='1024x512'):
    """Call Agnes Image API and return image URL."""
    payload = {
        "model": "agnes-image-2.0-flash",
        "prompt": prompt,
        "size": size,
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
            return resp["data"][0]["url"]
        except urllib.error.HTTPError as e:
            if e.code == 429 and attempt < 2:
                print(f"  429 rate limited, sleeping 3s...")
                time.sleep(3)
                continue
            raise
        except Exception as e:
            if attempt < 2:
                print(f"  Error: {e}, retrying...")
                time.sleep(2)
                continue
            raise
    return None

def download_image(url, local_path):
    """Download image from URL to local path."""
    req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'})
    with urllib.request.urlopen(req, timeout=30) as r:
        with open(local_path, 'wb') as f:
            f.write(r.read())

def process_task(task):
    """Process a single generation task (cover or illustration)."""
    task_type = task['type']
    prompt = task['prompt']
    size = task.get('size', '1024x512')
    local_path = task['local_path']
    slug = task['slug']
    label = task['label']
    
    try:
        img_url = generate_image(prompt, size)
        if img_url:
            download_image(img_url, local_path)
            print(f"  OK [{task_type}] {slug}/{label} -> {local_path}")
            return {'success': True, 'type': task_type, 'slug': slug, 'label': label, 'local_path': local_path, 'url': img_url}
        else:
            print(f"  FAIL [{task_type}] {slug}/{label}: no URL returned")
            return {'success': False, 'type': task_type, 'slug': slug, 'label': label}
    except Exception as e:
        print(f"  FAIL [{task_type}] {slug}/{label}: {e}")
        return {'success': False, 'type': task_type, 'slug': slug, 'label': label, 'error': str(e)}

# Build task list
all_tasks = []
for art in articles:
    slug = art['slug']
    idx = art['idx']
    
    # Landscape cover
    all_tasks.append({
        'type': 'cover_landscape',
        'slug': slug,
        'label': f'cover_{idx}',
        'prompt': art['cover_prompt'],
        'size': '1024x512',
        'local_path': f"{ILLUST_DIR}/{slug}_cover_landscape.png"
    })
    
    # Portrait cover
    all_tasks.append({
        'type': 'cover_portrait',
        'slug': slug,
        'label': f'cover_{idx}_portrait',
        'prompt': art['cover_portrait_prompt'],
        'size': '768x1024',
        'local_path': f"{ILLUST_DIR}/{slug}_cover_portrait.png"
    })
    
    # Paragraph illustrations
    for i, sec in enumerate(art['sections'], 1):
        all_tasks.append({
            'type': 'illustration',
            'slug': slug,
            'label': f'{i:02d}-{sec["label"]}',
            'prompt': sec['prompt'],
            'size': '1024x512',
            'local_path': f"{ILLUST_DIR}/{slug}_illus_{i:02d}.png"
        })

print(f"Total tasks: {len(all_tasks)} ({sum(1 for t in all_tasks if t['type'].startswith('cover'))} covers + {sum(1 for t in all_tasks if t['type']=='illustration')} illustrations)")
print(f"Output dir: {ILLUST_DIR}")
print()

# Execute in parallel batches (5 workers)
results = []
with ThreadPoolExecutor(max_workers=5) as ex:
    futures = {ex.submit(process_task, task): task for task in all_tasks}
    for f in as_completed(futures):
        r = f.result()
        results.append(r)

# Summary
success = [r for r in results if r['success']]
fail = [r for r in results if not r['success']]
print(f"\n=== SUMMARY ===")
print(f"Success: {len(success)}/{len(results)}")
if fail:
    print(f"Failed: {len(fail)}")
    for f in fail:
        print(f"  - {f['slug']}/{f['label']}: {f.get('error', 'unknown')}")

# Write results manifest
manifest = {r['slug']: {} for r in results if r['success']}
for r in success:
    manifest[r['slug']][r['label']] = r['local_path']

manifest_path = f"{ILLUST_DIR}/manifest.json"
with open(manifest_path, 'w') as f:
    json.dump(manifest, f, indent=2)
print(f"\nManifest: {manifest_path}")
