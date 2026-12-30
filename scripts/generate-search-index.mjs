#!/usr/bin/env node
/**
 * Generates search-index.json from all posts in src/content/posts/
 * Run during build and dev startup.
 */
import fs from "node:fs";
import path from "node:path";
import { fileURLToPath } from "node:url";

const __dirname = path.dirname(fileURLToPath(import.meta.url));
const POSTS_DIR = path.resolve(__dirname, "../src/content/posts");
const OUTPUT = path.resolve(__dirname, "../public/search-index.json");
const BASE = "";  // Cloudflare Pages root path

function parsePost(filePath) {
  const content = fs.readFileSync(filePath, "utf-8");
  const match = content.match(/^---\n([\s\S]*?)\n---\n?/);
  const body = match ? content.slice(match[0].length) : content;

  const fm = {};
  if (match) {
    for (const line of match[1].split("\n")) {
      const kv = line.match(/^(\w+):\s*(.+)$/);
      if (kv) fm[kv[1]] = kv[2].replace(/^"(.*)"$/, "$1");
    }
  }

  const slug = path.basename(filePath, ".md");

  // Strip markdown and HTML from body for plain text excerpt
  const plainText = body
    .replace(/^#+\s+/gm, "")
    .replace(/!\[.*?\]\(.*?\)/g, "")
    .replace(/\[([^\]]*)\]\(.*?\)/g, "$1")
    .replace(/[*_~`>#|-]/g, "")
    .replace(/<[^>]+>/g, "")
    .replace(/\n+/g, " ")
    .replace(/\s+/g, " ")
    .trim();

  const tagsBlock = match ? match[1].match(/^tags:\s*\n((?:\s+-\s+.*\n?)+)/m) : null;
  const tags = tagsBlock
    ? (tagsBlock[1].match(/-\s+["']?([^"'\n]+)["']?/g) || []).map(s => s.replace(/^-\s+["']?/, '').replace(/["']?$/, '').trim()).filter(Boolean)
    : [];

  return {
    slug,
    title: fm.title || slug,
    category: fm.category || "",
    tags,
    description: fm.description || "",
    published: fm.published || "",
    excerpt: plainText.slice(0, 200),
    url: `${BASE}/posts/${encodeURIComponent(slug)}/`,
  };
}

function main() {
  const files = fs.readdirSync(POSTS_DIR).filter((f) => f.endsWith(".md"));
  const index = files.map((f) => parsePost(path.join(POSTS_DIR, f)));

  // Sort by date descending
  index.sort((a, b) => (b.published || "").localeCompare(a.published || ""));

  fs.writeFileSync(OUTPUT, JSON.stringify(index, null, 2), "utf-8");
  console.log(`[search-index] Generated index with ${index.length} posts`);
}

main();
