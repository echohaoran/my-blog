#!/usr/bin/env node
import fs from "node:fs";
import path from "node:path";
import { fileURLToPath } from "node:url";

const root = path.resolve(path.dirname(fileURLToPath(import.meta.url)), "..");
const postsDir = path.join(root, "src/content/posts");
const seriesDir = path.join(root, "src/content/seri");
const removed = new Set();
const allowedSeries = new Set(["AI基础", "AI应用", "Linux和命令行", "系统运维与自动化", "Python", "前端开发", "网络安全", "容器、自部署", "桌面和操作系统", "效率工具", "资讯", "其他"]);
const parse = (text) => Object.fromEntries((text.match(/^---\n([\s\S]*?)\n---/)?.[1] ?? "").split("\n").flatMap(line => { const m = line.match(/^(title|published|category|series):\s*["']?([^"']+?)["']?\s*$/); return m ? [[m[1], m[2].trim()]] : []; }));
const posts = fs.readdirSync(postsDir).filter(f => /\.mdx?$/.test(f));
const groups = new Map();
for (const file of posts) {
  const p = path.join(postsDir, file); const text = fs.readFileSync(p, "utf8"); const fm = parse(text);
  const series = fm.series;
  if (!series || removed.has(series) || !allowedSeries.has(series)) continue;
  groups.set(series, [...(groups.get(series) ?? []), fm]);
}
fs.mkdirSync(seriesDir, { recursive: true });
for (const [name, entries] of groups) {
  const slug = name.replace(/\s+/g, "-"); const target = path.join(seriesDir, `${slug}.md`);
  if (fs.existsSync(target)) continue;
  const earliest = entries.map(e => e.published).filter(Boolean).sort()[0] || "2026-01-01";
  fs.writeFileSync(target, `---\ntitle: "${name}"\nsubtitle: "${name}"\ndescription: "${name}系列文章"\npublished: ${earliest}\nfilter:\n  series: "${name}"\n---\n\n# ${name}\n\n${name}系列文章\n`);
}
for (const file of fs.readdirSync(seriesDir)) {
  const p = path.join(seriesDir, file); const fm = parse(fs.readFileSync(p, "utf8"));
  if (removed.has(fm.title) || (fm.title && !groups.has(fm.title))) fs.unlinkSync(p);
}
console.log(`Synced ${groups.size} series from ${posts.length} posts.`);
