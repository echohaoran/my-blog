#!/usr/bin/env python3
"""r2migrate 测试: 离线单元 + 全流程集成（fake S3 client，绝不连真实 bucket）。"""

import hashlib
import importlib.util
import json
import shutil
import subprocess
import sys
import tempfile
import unittest
import urllib.parse
from pathlib import Path

TOOL = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location("r2migrate", TOOL / "r2migrate.py")
rm = importlib.util.module_from_spec(spec)
spec.loader.exec_module(rm)


class FakeS3:
    """内存 S3：list/head/get/copy/delete。"""

    def __init__(self, objects: dict[str, tuple[int, str, str]]):
        # key -> (body, content_type, last_modified)
        self.objects = {}
        for k, (size, etag, ctype) in objects.items():
            body = (k[::-1] + "x" * max(0, size - len(k)))[:size].encode("utf-8", "ignore")
            self.objects[k] = {"body": body, "type": ctype,
                               "etag": etag or hashlib.md5(body).hexdigest()}

    def list_objects_v2(self, Bucket, MaxKeys=1000, ContinuationToken=None):
        keys = sorted(self.objects)
        start = int(ContinuationToken or 0)
        page = keys[start:start + MaxKeys]
        truncated = start + MaxKeys < len(keys)
        r = {"Contents": [{"Key": k, "Size": len(self.objects[k]["body"]),
                           "ETag": '"' + self.objects[k]["etag"] + '"'} for k in page],
             "IsTruncated": truncated}
        if truncated:
            r["NextContinuationToken"] = str(start + MaxKeys)
        return r

    def head_object(self, Bucket, Key):
        o = self.objects[Key]
        return {"ContentLength": len(o["body"]), "ContentType": o["type"],
                "ETag": '"' + o["etag"] + '"'}

    def get_object(self, Bucket, Key):
        class B:
            def read(self): return self.objects[Key]["body"]
        return {"Body": B()}

    def copy_object(self, Bucket, Key, CopySource, ContentType=None):
        src = self.objects.get(CopySource["Key"])
        if src is None:
            raise RuntimeError("NoSuchKey")
        import copy as _c
        o = _c.copy(src)
        if ContentType:
            o["type"] = ContentType
        self.objects[Key] = o

    def delete_objects(self, Bucket, Delete):
        errs = []
        for obj in Delete["Objects"]:
            k = obj["Key"]
            if k in self.objects:
                del self.objects[k]
        return {"Errors": errs}


class Env:
    """临时 repo + .env + fake client 注入。"""

    def __init__(self, objects):
        self.dir = Path(tempfile.mkdtemp(prefix="r2mtest-"))
        self.ctx = rm.Ctx(repo=self.dir, work=self.dir / "work")
        self.ctx.work.mkdir()
        (self.dir / ".env").write_text(
            "R2_ACCESS_KEY_ID=testkey\nR2_SECRET_ACCESS_KEY=testsecret\n"
            "R2_ENDPOINT=https://TESTACCOUNTID.r2.cloudflarestorage.com\n"
            "R2_BUCKET=testbucket\n")
        self.objects = objects
        self.client = FakeS3(objects)
        self._orig_http_get = rm._http_get
        rm._http_get = self._fake_http_get

    def _fake_http_get(self, url, timeout=30):
        # 本地桩: 从 FakeS3 取内容，绝不联网
        path = urllib.parse.unquote(urllib.parse.urlparse(url).path.lstrip("/"))
        o = self.client.objects.get(path)
        if o is not None:
            return 200, o["body"]
        return 404, b""

    def write_post(self, rel: str, text: str):
        p = self.dir / rel
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(text)

    def init_git(self, files: list[str]):
        subprocess.run(["git", "init", "-q"], cwd=self.dir, check=True)
        subprocess.run(["git", "config", "user.email", "t@t"], cwd=self.dir, check=True)
        subprocess.run(["git", "config", "user.name", "t"], cwd=self.dir, check=True)
        subprocess.run(["git", "add", "."], cwd=self.dir, check=True)
        subprocess.run(["git", "commit", "-qm", "init"], cwd=self.dir, check=True)

    def tearDown_cleanup(self):
        pass

    def cleanup(self):
        rm._http_get = self._orig_http_get
        shutil.rmtree(self.dir, ignore_errors=True)


OBJS = {
    # 归属文章 A：a-cover.png 被 A、B 共享；a-solo.png 只被 A 引用
    "assets/a-cover.png": (1200, "", "image/png"),
    "assets/a-solo.png": (800, "", "image/jpeg"),
    "shared/logo (1).png": (100, "", "image/png"),        # 含空格和括号，需 URL 编码处理
    "legacy/deep/中文名.png": (300, "", "image/png"),  # 文章里以 %E4%B8%AD… 编码引用
    "legacy/orphan.bin": (50, "", "application/octet-stream"),  # 未归属
    "legacy/sub/extra.dat": (70, "", "application/octet-stream"),  # 未归属
    "my-blog/already-in-place.png": (200, "", "image/png"),   # 已在 my-blog/
    "my-blog/nested/keep.png": (150, "", "image/png"),
    "public/rocks.png": (40, "", "image/png"),
}

A = "src/content/posts/post-a.md"
B = "src/content/posts/post-b.md"

POST_A = """---
title: 文章A 测试
date: 2026-01-01
---

![cover](https://images.echohaoran.top/assets/a-cover.png)
![solo](https://images.echohaoran.top/assets/a-solo.png)
<img src="https://images.echohaoran.top/shared/logo%20%281%29.png">
中文引用 https://images.echohaoran.top/legacy/deep/%E4%B8%AD%E6%96%87%E5%90%8D.png
"""

POST_B = """---
title: 文章B 测试
---

共享封面 ![c](https://images.echohaoran.top/assets/a-cover.png)
"""


class TestOffline(unittest.TestCase):
    def setUp(self):
        self.e = Env(OBJS)
        self.e.write_post(A, POST_A)
        self.e.write_post(B, POST_B)

    def tearDown(self):
        self.e.cleanup()

    def test_url_decode_and_extract(self):
        self.e.ctx.scan_ref_count = None
        d = rm.scan(self.e.ctx)
        keys = {r["key"] for r in d["refs"]}
        self.assertIn("assets/a-cover.png", keys)
        self.assertIn("shared/logo (1).png", keys)  # %20 %28 %29 解码
        self.assertIn("legacy/deep/中文名.png", keys)  # %E4%B8%AD… 解码
        self.assertEqual(d["counts"]["articles"], 2)

    def test_shared_ref_multi_article(self):
        d = rm.scan(self.e.ctx)
        ref = next(r for r in d["refs"] if r["key"] == "assets/a-cover.png")
        self.assertEqual(len(ref["sources"]), 2)

    def test_manifest_copies_per_article(self):
        rm.scan(self.e.ctx)
        rm.inventory(self.e.ctx, client=self.e.client, head=True)
        m = rm.manifest(self.e.ctx)
        self.assertEqual(m["counts"]["objects"], len(OBJS))
        # 共享资源两篇文章各一份 → a-cover 出现在两个文章目录
        entries = {e["key"]: e for e in m["entries"]}
        self.assertEqual(entries["assets/a-cover.png"]["action"], "copy")
        self.assertEqual(len(entries["assets/a-cover.png"]["targets"]), 2)
        slugs = {t.split("/")[1] for t in entries["assets/a-cover.png"]["targets"]}
        self.assertEqual(len(slugs), 2)
        # 未归属保持原路径于隔离目录
        self.assertEqual(entries["legacy/orphan.bin"]["targets"][0],
                         "my-blog/_unassigned/legacy/orphan.bin")
        # 即使源已在 my-blog/，范围内文章仍获得标题目录副本
        self.assertEqual(entries["my-blog/already-in-place.png"]["action"], "copy")
        # 全覆盖且所有未归属对象都进入隔离目录
        self.assertEqual({e["key"] for e in m["entries"]}, set(OBJS))
        self.assertTrue(all(e["targets"][0].startswith("my-blog/_unassigned/")
                            for e in m["entries"] if e["action"] == "unassigned-copy"))

    def test_slug_conflict_hash(self):
        self.e.write_post("src/content/posts/other.md", "---\ntitle: 文章A 测试\n---\nx")
        d = rm.scan(self.e.ctx)
        slugs = [a["slug"] for a in d["articles"].values()]
        self.assertEqual(len(slugs), len(set(slugs)))

    def test_protected_files_never_touched(self):
        for rel in rm.PROTECTED_FILES - {".env"}:
            f = self.e.dir / rel
            f.parent.mkdir(parents=True, exist_ok=True)
            f.write_text("https://images.echohaoran.top/assets/a-cover.png\n")
        rm.scan(self.e.ctx)
        rm.inventory(self.e.ctx, client=self.e.client, head=True)
        rm.manifest(self.e.ctx)
        rm.copy_cmd(self.e.ctx, apply=True, client=self.e.client)
        rm.verify_cmd(self.e.ctx, client=self.e.client)
        r = rm.update_refs(self.e.ctx, apply=True)
        for rel in rm.PROTECTED_FILES - {".env"}:
            self.assertEqual((self.e.dir / rel).read_text(),
                             "https://images.echohaoran.top/assets/a-cover.png\n",
                             f"受保护文件被改: {rel}")
        # .env 只能是 Env 写入的凭据，绝不能被引用替换改写
        self.assertIn("R2_ACCESS_KEY_ID", (self.e.dir / ".env").read_text())

    def test_missing_object_is_unresolved(self):
        self.e.write_post("src/content/posts/ghost.md",
                          "![g](https://images.echohaoran.top/ghost/missing.png)")
        rm.scan(self.e.ctx)
        rm.inventory(self.e.ctx, client=self.e.client, head=True)
        m = rm.manifest(self.e.ctx)
        self.assertEqual(m["counts"]["unresolved_refs"], 1)
        # 有 unresolved 时 update-refs 拒绝执行
        rm.copy_cmd(self.e.ctx, apply=True, client=self.e.client)
        rm.verify_cmd(self.e.ctx, client=self.e.client)
        r = rm.update_refs(self.e.ctx, apply=True)
        self.assertFalse(r["applied"])


class TestFullFlow(unittest.TestCase):
    def setUp(self):
        self.e = Env(OBJS)
        self.e.write_post(A, POST_A)
        self.e.write_post(B, POST_B)

    def tearDown(self):
        self.e.cleanup()

    def test_copy_verify_update(self):
        rm.scan(self.e.ctx)
        rm.inventory(self.e.ctx, client=self.e.client, head=True)
        rm.manifest(self.e.ctx)
        c = rm.copy_cmd(self.e.ctx, apply=True, client=self.e.client)
        self.assertEqual(c["failed"], 0)
        v = rm.verify_cmd(self.e.ctx, client=self.e.client)
        self.assertTrue(v["summary"]["all_ok"], v["failed"])
        # 副本内容与源一致
        fake = self.e.client
        src = fake.objects["assets/a-solo.png"]["body"]
        targets = None
        plan = json.loads(self.e.ctx.plan_f.read_text())
        targets = [p["target_key"] for p in plan if p["source_key"] == "assets/a-solo.png"]
        for t in targets:
            self.assertEqual(fake.objects[t]["body"], src)
            self.assertEqual(fake.objects[t]["type"], "image/jpeg")
        # 引用更新（dry-run 不写，--apply 才写）
        dry = rm.update_refs(self.e.ctx, apply=False)
        self.assertEqual(dry["replacements"], 5)
        self.assertEqual((self.e.dir / A).read_text(), POST_A)
        real = rm.update_refs(self.e.ctx, apply=True)
        self.assertEqual(real["replacements"], 5)
        new_a = (self.e.dir / A).read_text()
        self.assertNotIn("/assets/a-cover.png", new_a)
        self.assertIn("my-blog/", new_a)
        self.assertEqual(real["files"], 2)  # post-a.md + post-b.md
        # verify 后门控自动置位
        gates = rm.load_gates(self.e.ctx)
        self.assertTrue(gates["copy_verified"])

    def test_delete_gates_hard(self):
        rm.scan(self.e.ctx)
        rm.inventory(self.e.ctx, client=self.e.client, head=True)
        rm.manifest(self.e.ctx)
        rm.copy_cmd(self.e.ctx, apply=True, client=self.e.client)
        rm.verify_cmd(self.e.ctx, client=self.e.client)
        rm.update_refs(self.e.ctx, apply=True)  # 真实流程: 引用先切到 my-blog/
        # 未 mark-deployed → 阻止
        with self.assertRaises(SystemExit):
            rm.delete_cmd(self.e.ctx, apply=True, confirm="x", client=self.e.client)
        rm.mark_deployed(self.e.ctx, "deploy-switched")
        # 未先 dry-run / 错误短语 → 拒绝（指纹短语）
        with self.assertRaises(SystemExit):
            rm.delete_cmd(self.e.ctx, apply=True, confirm="WRONG", client=self.e.client)
        # dry-run 先行，短语含源对象指纹（非 my-blog 部分）
        dry = rm.delete_cmd(self.e.ctx, apply=False, confirm="", client=self.e.client)
        inv = json.loads((self.e.ctx.work / "inventory.json").read_text())
        phrase = rm.delete_confirm_phrase(inv["source_fingerprint"])
        self.assertEqual(dry["confirm_phrase"], phrase)
        # 正确短语 → 执行
        r = rm.delete_cmd(self.e.ctx, apply=True, confirm=phrase, client=self.e.client)
        self.assertFalse(r["data_loss"])
        # 非 my-blog 全部删除；my-blog 原对象仍在
        remaining = set(self.e.client.objects)
        self.assertTrue(all(k.startswith("my-blog/") for k in remaining
                            if k in OBJS and k.startswith("my-blog/")))
        for k in OBJS:
            if k.startswith("my-blog/"):
                self.assertIn(k, remaining)
        for k in OBJS:
            if not k.startswith("my-blog/"):
                self.assertNotIn(k, remaining)
        # 数据无丢失: 每个被删源对象的内容都能从某个存留副本取回
        for k in OBJS:
            if k.startswith("my-blog/"):
                continue
            src_body = FakeS3(OBJS).objects[k]["body"]
            self.assertTrue(any(o["body"] == src_body for o in self.e.client.objects.values()),
                            f"删除后无副本存留: {k}")
        for k in ("legacy/orphan.bin", "legacy/sub/extra.dat", "public/rocks.png"):
            un = "my-blog/_unassigned/" + k
            self.assertIn(un, self.e.client.objects)
            self.assertEqual(self.e.client.objects[un]["body"],
                             FakeS3(OBJS).objects[k]["body"])

    def test_inventory_change_blocks_delete(self):
        rm.scan(self.e.ctx)
        rm.inventory(self.e.ctx, client=self.e.client, head=True)
        rm.manifest(self.e.ctx)
        rm.copy_cmd(self.e.ctx, apply=True, client=self.e.client)
        rm.verify_cmd(self.e.ctx, client=self.e.client)
        rm.mark_deployed(self.e.ctx, "deploy-switched")
        # 模拟并发变化: 直接改 bucket
        self.e.client.objects["legacy/concurrent-new.bin"] = {
            "body": b"z", "type": "application/octet-stream",
            "etag": hashlib.md5(b"z").hexdigest()}
        with self.assertRaises(SystemExit):
            rm.delete_cmd(self.e.ctx, apply=True, confirm="whatever", client=self.e.client)

    def test_unresolved_refs_block_delete(self):
        self.e.write_post("src/content/posts/ghost.md",
                          "![g](https://images.echohaoran.top/ghost/missing.png)")
        rm.scan(self.e.ctx)
        rm.inventory(self.e.ctx, client=self.e.client, head=True)
        rm.manifest(self.e.ctx)
        rm.copy_cmd(self.e.ctx, apply=True, client=self.e.client)
        rm.verify_cmd(self.e.ctx, client=self.e.client)
        rm.mark_deployed(self.e.ctx, "deploy-switched")
        with self.assertRaises(SystemExit):
            rm.delete_cmd(self.e.ctx, apply=True, confirm="whatever", client=self.e.client)


class TestGitHistory(unittest.TestCase):
    def setUp(self):
        self.e = Env({"assets/hist-only.png": (600, "", "image/png"),
                      "my-blog/keep.png": (10, "", "image/png")})
        self.e.init_git([])

    def tearDown(self):
        self.e.cleanup()

    def test_deleted_post_refs_excluded_by_default(self):
        p = self.e.dir / "src/content/posts"
        p.mkdir(parents=True)
        f = p / "old-post.md"
        f.write_text("---\ntitle: 历史文章 已删除\npublished: 2026-02-01\n---\n![](https://images.echohaoran.top/assets/hist-only.png)")
        subprocess.run(["git", "add", "."], cwd=self.e.dir, check=True)
        subprocess.run(["git", "commit", "-qm", "add old"], cwd=self.e.dir, check=True)
        f.unlink()
        subprocess.run(["git", "add", "-A"], cwd=self.e.dir, check=True)
        subprocess.run(["git", "commit", "-qm", "del old"], cwd=self.e.dir, check=True)
        d = rm.scan(self.e.ctx)
        keys = {r["key"] for r in d["refs"]}
        self.assertNotIn("assets/hist-only.png", keys)
        self.assertEqual(d["counts"]["working_posts"], 0)
        self.assertEqual(d["counts"]["audit_history_posts"], 0)


if __name__ == "__main__":
    unittest.main(verbosity=2)
