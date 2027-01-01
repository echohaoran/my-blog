#!/usr/bin/env node
/**
 * Generates search-index.json from all posts in src/content/posts/
 * Run during build and dev startup.
 */
import fs from "node:fs";
import path from "node:path";
import yaml from "js-yaml";
import { fileURLToPath } from "node:url";

const __dirname = path.dirname(fileURLToPath(import.meta.url));
const POSTS_DIR = path.resolve(__dirname, "../src/content/posts");
const OUTPUT = path.resolve(__dirname, "../public/search-index.json");
const BASE = "";  // Cloudflare Pages root path

function parsePost(filePath) {
  const content = fs.readFileSync(filePath, "utf-8");
  const match = content.match(/^---\n([\s\S]*?)\n---\n?/);
  const body = match ? content.slice(match[0].length) : content;

  const fm = match ? (yaml.load(match[1]) || {}) : {};
  if (fm.legacyNote || fm.noindex || fm.draft) return null;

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

  const tags = Array.isArray(fm.tags) ? fm.tags : [];

  return {
    slug,
    title: fm.title || slug,
    category: fm.category || "",
    tags,
    description: fm.description || "",
    published: fm.published ? new Date(fm.published).toISOString().slice(0, 10) : "",
    excerpt: plainText.slice(0, 200),
    url: `${BASE}/posts/${encodeURIComponent(slug)}/`,
  };
}

function main() {
  const files = fs.readdirSync(POSTS_DIR).filter((f) => f.endsWith(".md"));
  const index = files.map((f) => parsePost(path.join(POSTS_DIR, f))).filter(Boolean);

  // Sort by date descending
  index.sort((a, b) => (b.published || "").localeCompare(a.published || ""));

  fs.writeFileSync(OUTPUT, JSON.stringify(index, null, 2), "utf-8");
  console.log(`[search-index] Generated index with ${index.length} posts`);
}

main();
