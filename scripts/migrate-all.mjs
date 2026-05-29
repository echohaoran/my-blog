#!/usr/bin/env node

/**
 * Full migration: copies all Obsidian vault articles to blog
 * - Series (multi-article dirs) → posts/ + seri/ metadata
 * - Singles → posts/
 * - Images → public/images/posts/<slug>/
 */
import fs from "node:fs";
import path from "node:path";
import { fileURLToPath } from "node:url";
import yaml from "js-yaml";

const __dirname = path.dirname(fileURLToPath(import.meta.url));

const VAULT_DIR = "/Users/echowang/Documents/Obsidian-Vault/echohaoran-database";
const POSTS_DIR = path.resolve(__dirname, "../src/content/posts");
const SERI_DIR = path.resolve(__dirname, "../src/content/seri");
const PUBLIC_IMAGES_DIR = path.resolve(__dirname, "../public/images/posts");

// Directories to skip entirely
const SKIP_DIRS = ["00_模板", "07_个人与创作", ".obsidian", ".claude", "assets"];

// Already-migrated articles (skip these)
const SKIP_EXISTING = new Set(fs.readdirSync(POSTS_DIR)
  .filter(f => f.endsWith(".md") && f !== ".gitkeep")
  .map(f => f.replace(/\.md$/, "")));

// ========== Frontmatter parsing ==========

function parseFrontmatter(content) {
  const match = content.match(/^---\n([\s\S]*?)\n---\n?/);
  if (!match) return { frontmatter: {}, body: content };
  const rawFM = match[1];
  const body = content.slice(match[0].length);
  try {
    return { frontmatter: yaml.load(rawFM) || {}, body };
  } catch (_e) {
    return { frontmatter: parseFrontmatterLenient(rawFM), body };
  }
}

function parseFrontmatterLenient(raw) {
  const fm = {};
  for (const [key, regex] of Object.entries({
    type: /^type:\s*(.+)$/m,
    title: /^title:\s*(.+)$/m,
    permalink: /^permalink:\s*(.+)$/m,
    date: /^date:\s*(.+)$/m,
    updated: /^updated:\s*(.+)$/m,
    description: /^description:\s*(.+)$/m,
    excerpt: /^excerpt:\s*(.+)$/m,
  })) {
    const m = raw.match(regex);
    if (m) fm[key] = m[1].trim();
  }
  const tagsMatch = raw.match(/^tags:\s*\n([\s\S]*?)(?=\n\S|$)/m);
  if (tagsMatch) {
    fm.tags = tagsMatch[1].split("\n").map(l => l.replace(/^\s*-\s*/, "").trim()).filter(Boolean);
  }
  return fm;
}

// ========== Helpers ==========

function stripNumberPrefix(name) {
  return name.replace(/^\d+_/, "");
}

function getSlug(filename) {
  return stripNumberPrefix(filename).replace(/\.md$/, "").replace(/\s+/g, "-");
}

function getDirDisplayName(dirName) {
  // "10_Linux命令系列" → "Linux命令系列"
  return stripNumberPrefix(dirName);
}

// ========== Image handling ==========

function findAssetDirs(articleDir) {
  const assetsBase = path.join(articleDir, "assets");
  if (!fs.existsSync(assetsBase)) return [];
  const dirs = [];
  for (const entry of fs.readdirSync(assetsBase)) {
    const fullPath = path.join(assetsBase, entry);
    if (fs.statSync(fullPath).isDirectory()) dirs.push(fullPath);
  }
  return dirs;
}

function extractImageRefs(body) {
  const refs = [];
  const regex = /!\[([^\]]*)\]\(([^)]+)\)/g;
  let match;
  while ((match = regex.exec(body)) !== null) {
    refs.push({ full: match[0], alt: match[1], file: match[2] });
  }
  return refs;
}

function copyImages(body, assetDirs, slug, articleTitle) {
  if (assetDirs.length === 0) return body;

  const imageRefs = extractImageRefs(body);
  if (imageRefs.length === 0) return body;

  const targetImageDir = path.join(PUBLIC_IMAGES_DIR, slug);
  fs.mkdirSync(targetImageDir, { recursive: true });

  // Build file map
  const imageFileMap = new Map();
  for (const assetDir of assetDirs) {
    for (const f of fs.readdirSync(assetDir)) {
      imageFileMap.set(f, path.join(assetDir, f));
    }
  }

  let updatedBody = body;
  let copied = 0;

  for (const ref of imageRefs) {
    let imageFile = ref.file;
    let sourcePath = imageFileMap.get(imageFile)
      || imageFileMap.get(decodeURIComponent(imageFile))
      || imageFileMap.get(imageFile.replace(/%20/g, " "));

    if (sourcePath) {
      const targetFilename = path.basename(sourcePath);
      const targetPath = path.join(targetImageDir, targetFilename);
      if (!fs.existsSync(targetPath)) {
        fs.copyFileSync(sourcePath, targetPath);
        copied++;
      }
      updatedBody = updatedBody.replace(ref.full, `![](/images/posts/${slug}/${targetFilename})`);
    } else {
      console.warn(`  WARNING: Image not found for ${slug}: ${imageFile}`);
    }
  }

  if (copied > 0) console.log(`  Copied ${copied} images`);
  return updatedBody;
}

// ========== Article processing ==========

function processArticle(filePath, category, seriesSlug) {
  const content = fs.readFileSync(filePath, "utf-8");
  const { frontmatter, body } = parseFrontmatter(content);

  const filename = path.basename(filePath);
  const slug = getSlug(filename);

  // Skip if already migrated
  if (SKIP_EXISTING.has(slug)) {
    console.log(`  SKIP (exists): ${slug}`);
    return null;
  }

  // Find and copy images
  const articleDir = path.dirname(filePath);
  const articleTitle = filename.replace(/\.md$/, "");
  const assetDirs = findAssetDirs(articleDir)
    .filter(d => {
      const dn = path.basename(d);
      return dn === stripNumberPrefix(articleTitle) || dn.startsWith(stripNumberPrefix(articleTitle));
    });
  let updatedBody = copyImages(body, assetDirs, slug, articleTitle);

  // Convert frontmatter
  const tags = (frontmatter.tags || []).filter(t => t !== "Posts").filter(Boolean);
  const useCategory = seriesSlug || category;

  const lines = ["---"];
  lines.push(`title: "${stripNumberPrefix(frontmatter.title || slug)}"`);
  lines.push(`published: ${frontmatter.date ? frontmatter.date.slice(0, 10) : "2026-01-01"}`);
  lines.push(`category: "${useCategory}"`);
  lines.push(`lang: "zh"`);
  lines.push(`draft: false`);
  if (tags.length > 0) {
    lines.push("tags:");
    for (const t of tags) lines.push(`  - "${t}"`);
  }
  lines.push("---");
  lines.push("");

  const outputPath = path.join(POSTS_DIR, `${slug}.md`);
  fs.writeFileSync(outputPath, lines.join("\n") + updatedBody, "utf-8");
  return slug;
}

// ========== Seri entry creation ==========

function createSeriEntry(seriesName, description, category, existingPosts) {
  const slug = seriesName.replace(/\s+/g, "-");
  const seriPath = path.join(SERI_DIR, `${slug}.md`);

  if (fs.existsSync(seriPath)) {
    console.log(`  Seri exists: ${slug}`);
    return;
  }

  // Find the earliest post date for this series
  const existingFiles = fs.readdirSync(POSTS_DIR).filter(f => f.endsWith(".md"));
  let earliestDate = "2026-01-01";
  for (const f of existingFiles) {
    const content = fs.readFileSync(path.join(POSTS_DIR, f), "utf-8");
    const m = content.match(/^category:\s*"([^"]+)"/m);
    if (m && m[1] === category) {
      const dm = content.match(/^published:\s*(\S+)/m);
      if (dm && dm[1] < earliestDate) earliestDate = dm[1];
    }
  }

  const lines = ["---"];
  lines.push(`title: "${seriesName}"`);
  lines.push(`subtitle: "${seriesName}"`);
  lines.push(`description: "${description}"`);
  lines.push(`published: ${earliestDate}`);
  lines.push("filter:");
  lines.push(`  category: "${category}"`);
  lines.push(`sortOrder: "asc"`);
  lines.push("---");
  lines.push("");
  lines.push(`# ${seriesName}`);
  lines.push("");
  lines.push(`${description}`);

  fs.writeFileSync(seriPath, lines.join("\n"), "utf-8");
  console.log(`  Created seri: ${slug}`);
}

// ========== Main ==========

function main() {
  console.log("=== Full Vault Migration ===\n");
  fs.mkdirSync(POSTS_DIR, { recursive: true });
  fs.mkdirSync(SERI_DIR, { recursive: true });
  fs.mkdirSync(PUBLIC_IMAGES_DIR, { recursive: true });

  const topDirs = fs.readdirSync(VAULT_DIR).filter(d => {
    const fullPath = path.join(VAULT_DIR, d);
    return fs.statSync(fullPath).isDirectory() && !d.startsWith(".") && !SKIP_DIRS.includes(d);
  });

  let totalArticles = 0;
  let totalSkipped = 0;
  const seriInfo = [];

  for (const topDir of topDirs) {
    const topPath = path.join(VAULT_DIR, topDir);
    const parentCategory = getDirDisplayName(topDir.replace(/^\d+_/, ""));

    console.log(`\n📁 ${topDir}`);

    const subdirs = fs.readdirSync(topPath).filter(d => {
      const fullPath = path.join(topPath, d);
      return fs.statSync(fullPath).isDirectory() && !d.startsWith(".") && d !== "assets";
    });

    for (const subdir of subdirs) {
      const subPath = path.join(topPath, subdir);
      const files = fs.readdirSync(subPath).filter(f => f.endsWith(".md")).sort();

      if (files.length === 0) continue;

      const seriesName = getDirDisplayName(subdir);
      const isSeries = files.length >= 2;
      const seriesSlug = isSeries ? seriesName : null;

      console.log(`  📂 ${subdir} (${files.length} articles)${isSeries ? " → SERIES" : ""}`);

      for (const file of files) {
        try {
          const result = processArticle(path.join(subPath, file), parentCategory, seriesSlug);
          if (result) totalArticles++;
          else totalSkipped++;
        } catch (e) {
          console.error(`    ERROR: ${file}: ${e.message}`);
        }
      }

      if (isSeries) {
        seriInfo.push({
          name: seriesName,
          description: `${seriesName}系列文章`,
          category: seriesSlug,
        });
      }
    }
  }

  // Also create seri entries for already-migrated 01_AI技术栈
  const AI_SERIES = [
    { name: "AI核心基础", desc: "大语言模型、Prompt工程、RAG等AI核心基础知识" },
    { name: "Dify平台", desc: "Dify开源AI工作流平台从入门到精通" },
    { name: "OpenClaw", desc: "OpenClaw搭建、配置、优化完整指南" },
    { name: "阿里CoPaw", desc: "阿里CoPaw智能体平台使用教程" },
    { name: "Ollama本地模型", desc: "Ollama本地大模型部署与使用指南" },
    { name: "AI开发工具", desc: "Claude Code、GPT-SoVITS等AI开发工具教程" },
  ];
  for (const s of AI_SERIES) {
    seriInfo.push({ name: s.name, description: s.desc, category: s.name });
  }

  // Create all seri entries
  console.log(`\n📚 Creating seri entries...`);
  for (const s of seriInfo) {
    createSeriEntry(s.name, s.description, s.category);
  }

  console.log(`\n=== Done! ===`);
  console.log(`New articles migrated: ${totalArticles}`);
  console.log(`Skipped (already exist): ${totalSkipped}`);
  console.log(`Seri entries created: ${seriInfo.length}`);
}

main();
