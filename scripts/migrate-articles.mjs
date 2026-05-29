#!/usr/bin/env node

import fs from "node:fs";
import path from "node:path";
import { fileURLToPath } from "node:url";
import yaml from "js-yaml";

const __dirname = path.dirname(fileURLToPath(import.meta.url));

const SOURCE_DIR = "/Users/echowang/Documents/Obsidian-Vault/echohaoran-database/01_AI技术栈";
const POSTS_DIR = path.resolve(__dirname, "../src/content/posts");
const PUBLIC_IMAGES_DIR = path.resolve(__dirname, "../public/images/posts");

// Map parent directory names to categories
const DIR_CATEGORY_MAP = {
  "10_AI核心基础": "AI核心基础",
  "20_Dify平台": "Dify平台",
  "30_OpenClaw": "OpenClaw",
  "40_阿里CoPaw": "阿里CoPaw",
  "50_Ollama本地模型": "Ollama本地模型",
  "60_AI开发工具": "AI开发工具",
};

function parseFrontmatter(content) {
  const match = content.match(/^---\n([\s\S]*?)\n---\n?/);
  if (!match) return { frontmatter: {}, body: content };

  const rawFM = match[1];
  const body = content.slice(match[0].length);

  // Try standard YAML parsing first
  try {
    const fm = yaml.load(rawFM);
    return { frontmatter: fm || {}, body };
  } catch (_e) {
    // Fall back to regex-based extraction for malformed frontmatter
    return { frontmatter: parseFrontmatterLenient(rawFM), body };
  }
}

function parseFrontmatterLenient(raw) {
  const fm = {};

  // Extract single-line scalar fields
  const singleLineFields = {
    type: /^type:\s*(.+)$/m,
    title: /^title:\s*(.+)$/m,
    permalink: /^permalink:\s*(.+)$/m,
    date: /^date:\s*(.+)$/m,
    updated: /^updated:\s*(.+)$/m,
  };

  for (const [key, regex] of Object.entries(singleLineFields)) {
    const m = raw.match(regex);
    if (m) fm[key] = m[1].trim();
  }

  // Extract description (single-line only, since multi-line is malformed)
  const descMatch = raw.match(/^description:\s*(.+)$/m);
  if (descMatch) fm.description = descMatch[1].trim();

  // Extract excerpt (single-line only)
  const excerptMatch = raw.match(/^excerpt:\s*(.+)$/m);
  if (excerptMatch) fm.excerpt = excerptMatch[1].trim();

  // Extract tags array
  const tagsMatch = raw.match(/^tags:\s*\n([\s\S]*?)(?=\n\S|$)/m);
  if (tagsMatch) {
    const tagLines = tagsMatch[1].split("\n");
    fm.tags = tagLines
      .map((l) => l.replace(/^\s*-\s*/, "").trim())
      .filter(Boolean);
  }

  return fm;
}

function stripNumberPrefix(filename) {
  // Remove leading number prefix like "01_", "02_" etc.
  return filename.replace(/^\d+_/, "");
}

function getArticleSlug(filename) {
  // e.g., "01_OpenClaw搭建教程.md" -> "OpenClaw搭建教程"
  const name = stripNumberPrefix(filename);
  // Replace spaces with hyphens for URL-safe slugs
  return name.replace(/\.md$/, "").replace(/\s+/g, "-");
}

function convertFrontmatter(frontmatter, category, articleSlug) {
  const tags = (frontmatter.tags || [])
    .filter((t) => t !== "Posts")
    .filter(Boolean);

  const converted = {
    title: stripNumberPrefix(frontmatter.title || articleSlug),
    published: frontmatter.date ? new Date(frontmatter.date) : new Date(),
    description: frontmatter.description || "",
    tags: tags,
    category: category,
    lang: "zh",
    draft: false,
  };

  if (frontmatter.excerpt) {
    converted.excerpt = frontmatter.excerpt;
  }

  if (frontmatter.updated) {
    converted.updated = new Date(frontmatter.updated);
  }

  return converted;
}

function findAssetDir(articleDir, articleName) {
  // articleName is the filename without .md but WITH number prefix (e.g., "13_OpenClaw保姆级部署教程")
  // The assets directory uses the article title (without number prefix)
  const baseTitle = stripNumberPrefix(articleName);

  // Search in the article's parent directory for assets/<title>/
  const assetsBase = path.join(articleDir, "assets");
  if (!fs.existsSync(assetsBase)) return [];

  const dirs = [];
  const entries = fs.readdirSync(assetsBase);
  for (const entry of entries) {
    const fullPath = path.join(assetsBase, entry);
    if (fs.statSync(fullPath).isDirectory()) {
      // Match the asset directory to the article title
      // The asset dir might be named after the article title (without number prefix)
      const assetBaseName = entry.replace(/ \d+$/, ""); // remove trailing " 1" if exists
      if (assetBaseName === baseTitle || entry.startsWith(baseTitle)) {
        dirs.push(fullPath);
      }
    }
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

function processArticle(filePath, relativePath) {
  const content = fs.readFileSync(filePath, "utf-8");
  const { frontmatter, body } = parseFrontmatter(content);

  const articleFilename = path.basename(filePath);
  const slug = getArticleSlug(articleFilename);
  const articleDir = path.dirname(filePath);
  const dirName = path.basename(articleDir);
  const category = DIR_CATEGORY_MAP[dirName] || "";

  console.log(`Processing: ${relativePath} -> ${slug}`);

  // Find image assets
  const assetDirs = findAssetDir(articleDir, articleFilename.replace(/\.md$/, ""));

  let updatedBody = body;
  const imageRefs = extractImageRefs(body);

  if (imageRefs.length > 0 && assetDirs.length > 0) {
    const targetImageDir = path.join(PUBLIC_IMAGES_DIR, slug);
    fs.mkdirSync(targetImageDir, { recursive: true });

    // Build a map of image filename -> actual file path
    const imageFileMap = new Map();
    for (const assetDir of assetDirs) {
      const files = fs.readdirSync(assetDir);
      for (const f of files) {
        // Normalize: handle URL-encoded spaces (%20) and real spaces
        const normalized = f.replace(/ /g, " "); // Keep as-is for matching
        imageFileMap.set(f, path.join(assetDir, f));
      }
    }

    for (const ref of imageRefs) {
      let imageFile = ref.file;

      // The image file might be referenced as "file-xxx.png" or "file-xxx%201.png"
      // Look for the file in the asset dirs
      let sourceImagePath = imageFileMap.get(imageFile);

      if (!sourceImagePath) {
        // Try URL-decoded version
        const decoded = decodeURIComponent(imageFile);
        sourceImagePath = imageFileMap.get(decoded);
      }

      if (!sourceImagePath) {
        // Try with space replaced
        const spaceVersion = imageFile.replace(/%20/g, " ");
        sourceImagePath = imageFileMap.get(spaceVersion);
      }

      if (sourceImagePath) {
        const targetFilename = path.basename(sourceImagePath);
        const targetPath = path.join(targetImageDir, targetFilename);

        if (!fs.existsSync(targetPath)) {
          fs.copyFileSync(sourceImagePath, targetPath);
        }

        // Update the image reference in the body
        const newRef = `![](/images/posts/${slug}/${targetFilename})`;
        updatedBody = updatedBody.replace(ref.full, newRef);
      } else {
        console.warn(`  WARNING: Image not found: ${imageFile} for article ${slug}`);
      }
    }
  }

  // Build new frontmatter
  const newFM = convertFrontmatter(frontmatter, category, slug);

  // Build new markdown content
  const lines = [];
  lines.push("---");
  lines.push(`title: "${newFM.title}"`);
  lines.push(`published: ${newFM.published.toISOString().split("T")[0]}`);
  if (newFM.updated) {
    lines.push(`updated: ${newFM.updated.toISOString().split("T")[0]}`);
  }
  lines.push(`description: "${(newFM.description || "").replace(/"/g, '\\"')}"`);
  if (newFM.excerpt) {
    lines.push(`excerpt: "${newFM.excerpt.replace(/"/g, '\\"')}"`);
  }
  lines.push(`category: "${newFM.category}"`);
  lines.push(`lang: "${newFM.lang}"`);
  lines.push("draft: false");
  if (newFM.tags.length > 0) {
    lines.push("tags:");
    for (const tag of newFM.tags) {
      lines.push(`  - "${tag}"`);
    }
  }
  lines.push("---");
  lines.push("");

  const outputPath = path.join(POSTS_DIR, `${slug}.md`);
  fs.writeFileSync(outputPath, lines.join("\n") + updatedBody, "utf-8");

  return { slug, imageCount: imageRefs.length };
}

function main() {
  console.log("=== Article Migration Script ===\n");

  // Ensure output directories exist
  fs.mkdirSync(POSTS_DIR, { recursive: true });
  fs.mkdirSync(PUBLIC_IMAGES_DIR, { recursive: true });

  const results = [];
  const subdirs = fs.readdirSync(SOURCE_DIR).filter((d) => {
    const fullPath = path.join(SOURCE_DIR, d);
    return fs.statSync(fullPath).isDirectory() && !d.startsWith(".");
  });

  for (const subdir of subdirs) {
    const dirPath = path.join(SOURCE_DIR, subdir);
    const files = fs.readdirSync(dirPath).filter((f) => f.endsWith(".md"));

    for (const file of files) {
      const filePath = path.join(dirPath, file);
      const relativePath = path.join(subdir, file);
      try {
        const result = processArticle(filePath, relativePath);
        results.push(result);
      } catch (e) {
        console.error(`  ERROR processing ${relativePath}: ${e.message}`);
      }
    }
  }

  console.log(`\n=== Done! ===`);
  console.log(`Total articles processed: ${results.length}`);
  const withImages = results.filter((r) => r.imageCount > 0);
  console.log(`Articles with images: ${withImages.length}`);
  if (withImages.length > 0) {
    for (const r of withImages) {
      console.log(`  - ${r.slug}: ${r.imageCount} images`);
    }
  }
}

main();
