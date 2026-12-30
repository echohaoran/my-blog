import { getCollection } from "astro:content";
import type { APIRoute } from "astro";
import { getSortedPosts } from "../utils/content-utils";

const SITE_URL = "https://blog.echohaoran.top";
const cleanLine = (text?: string | null) =>
	(text || "")
		.replace(/\[([^\]]*)\]\([^)]*\)/g, "$1")
		.replace(/[#>*_`~\r\n]+/g, " ")
		.replace(/\s+/g, " ")
		.trim();
const postUrl = (slug: string) => new URL(`/posts/${slug}/`, SITE_URL).toString();

export const GET: APIRoute = async () => {
	const allPosts = await getSortedPosts();
	const series = await getCollection("seri");

	const latest = allPosts.slice(0, 24);
	const latestSlugs = new Set(latest.map((p) => p.slug));
	const featuredPool = allPosts.filter(
		(p) =>
			p.data.description &&
			p.data.description.length >= 18 &&
			(p.data.tags?.length || 0) >= 2,
	);
	const featured: typeof allPosts = [];
	const seenCategories = new Set<string>();
	for (const post of featuredPool) {
		const cat = post.data.category || "其他";
		if (latestSlugs.has(post.slug) && seenCategories.has(cat)) continue;
		if (!seenCategories.has(cat) || featured.length < 6) {
			featured.push(post);
			seenCategories.add(cat);
		}
		if (featured.length >= 12) break;
	}

	const formatPost = (p: (typeof allPosts)[number]) => {
		const summary = cleanLine(p.data.description || p.data.category || "技术实战笔记");
		return `- [${cleanLine(p.data.title)}](${postUrl(p.slug)}): ${summary}（分类：${p.data.category || "未分类"}，发布：${p.data.published.toISOString().slice(0, 10)}）`;
	};

	const seriesBlock = series
		.map(
			(s) =>
				`- [${cleanLine(s.data.title)}](${new URL(`/seri/${s.id}/`, SITE_URL).toString()}): ${cleanLine(s.data.description || s.data.subtitle || "专题系列文章")}`,
		)
		.join("\n");

	const content = [
		"# EchoBlog · 技术博客（blog.echohaoran.top）",
		"",
		"> 站长 EchoHaoRan（汪多多是只猫）的个人技术博客，专注 AI 应用与 Agent 实践、Linux 运维、Docker/Kubernetes、自托管服务、家庭实验室（Homelab）与自动化脚本。内容以可复现的操作步骤、命令清单和本机实测记录为特色。",
		"",
		"## 站长与三站分工",
		"",
		"- [汪多多是只猫 · 个人门面](https://echohaoran.top/): 站长 EchoHaoRan 的个人主页、作品集与官方联系入口（含微信公众号与 QQ 群二维码）。",
		"- [EchoNote · AI 笔记](https://note.echohaoran.top/): 你的 AGI 字典与 AI 笔记本，收录所有重要的 Prompt、Skill、工具、MCP 与 Bot。",
		"- [EchoBlog · 技术博客](https://blog.echohaoran.top/): 本博客，收录深度技术教程与踩坑排错手册。",
		"- 作者媒体与代码主页：[小红书 · AI 喵实验室](http://xhslink.com/m/8eqzBqQl4f)、[GitHub](https://github.com/echohaoran)、[Gitee](https://gitee.com/echohaoran)、[CNB](https://cnb.cool/u/echohaoran)。",
		"",
		"## 核心入口",
		"",
		`- [全部文章编目](${SITE_URL}/blog/): 按时间与分类浏览全部 ${allPosts.length} 篇公开文章。`,
		`- [专题系列](${SITE_URL}/seri/): 按知识体系组织的系列教程。`,
		`- [文章归档](${SITE_URL}/archive/): 按年份归档的历史文章。`,
		`- [站点与媒体矩阵](${SITE_URL}/links/): 作者站点、社交媒体与开源代码主页。`,
		`- [RSS 订阅](${SITE_URL}/rss.xml) / [Sitemap](${SITE_URL}/sitemap-index.xml)`,
		"",
		"## 专题系列（Series）",
		"",
		seriesBlock || "- 暂无专题",
		"",
		"## 最新发布文章",
		"",
		...latest.map(formatPost),
		"",
		"## 精选实战教程",
		"",
		...featured.map(formatPost),
		"",
	].join("\n");

	return new Response(content, {
		headers: {
			"Content-Type": "text/markdown; charset=utf-8",
			"Cache-Control": "public, max-age=3600",
		},
	});
};
