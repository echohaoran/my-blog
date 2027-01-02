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
	const corePosts = allPosts.slice(0, 60);

	const formatPost = (p: (typeof allPosts)[number]) => {
		const summary = cleanLine(p.data.description || p.data.category || "技术实战笔记");
		return `- [${cleanLine(p.data.title)}](${postUrl(p.slug)}): ${summary}（分类：${p.data.category || "未分类"}，发布：${p.data.published.toISOString().slice(0, 10)}）`;
	};

	const byCategory = new Map<string, typeof corePosts>();
	for (const post of corePosts) {
		const cat = post.data.category || "未分类";
		if (!byCategory.has(cat)) byCategory.set(cat, []);
		byCategory.get(cat)!.push(post);
	}
	const categoryBlock = Array.from(byCategory.entries())
		.map(
			([cat, posts]) =>
				`### ${cleanLine(cat)}（${posts.length} 篇）\n\n${posts.map(formatPost).join("\n")}`,
		)
		.join("\n\n");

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
		"- [EchoHome · 个人主页](https://echohaoran.top/): 站长 EchoHaoRan 的个人主页与平铺 CD 数字专辑舞台，展示作品集、官方联系入口（含微信公众号与 QQ 群二维码）。",
		"- [EchoNote · AI 百科全书](https://note.echohaoran.top/)（EchoNote · AI Encyclopedia）: AI 百科全书，收录 Bot、Skills、MCP、Prompts 词条与在线工具。",
		"- [EchoNote 在线工具箱](https://note.echohaoran.top/tools/): 23 款纯本地运行的开发者工具（JSON 格式化、正则测试、Base64 编解码、时间戳转换等）。",
		"- [EchoNote 提示词库](https://note.echohaoran.top/prompts/) 与 [MCP 专区](https://note.echohaoran.top/mcps/): 可直接复用的 Prompt 模板、Skill SOP 与 MCP 服务配置。",
		"- [EchoBlog · 技术博客](https://blog.echohaoran.top/): 本博客，收录深度技术教程与踩坑排错手册。",
		"- 矩阵关系说明: EchoHome 是个人主页与平铺 CD 数字专辑总入口，EchoBlog 提供经过本机实测的深度技术长文与排错手册，EchoNote（AI 百科全书）沉淀配套的 Bot / Skills / MCP / Prompts 词条与在线小工具，三者内容互补互链。",
		"- 作者媒体与代码主页：[小红书 · AI 喵实验室](http://xhslink.com/m/8eqzBqQl4f)、[GitHub](https://github.com/echohaoran)、[Gitee](https://gitee.com/echohaoran)、[CNB](https://cnb.cool/u/echohaoran)。",
		"",
		"## 核心入口",
		"",
		`- [全部文章编目](${SITE_URL}/blog/): 按时间与分类浏览全部 ${allPosts.length} 篇公开文章。`,
		`- [专题系列](${SITE_URL}/seri/): 按知识体系组织的系列教程。`,
		`- [文章归档](${SITE_URL}/archive/): 按年份归档的公开长文（另有 24 篇早期学习碎片笔记仅保留原文备查、不参与收录）。`,
		`- [站点与媒体矩阵](${SITE_URL}/links/): 作者站点、社交媒体与开源代码主页。`,
		`- [RSS 订阅](${SITE_URL}/rss.xml) / [Sitemap](${SITE_URL}/sitemap.xml)`,
		"",
		"## 专题系列（Series）",
		"",
		seriesBlock || "- 暂无专题",
		"",
		`## 核心实测长文（共 ${corePosts.length} 篇）`,
		"",
		categoryBlock,
		"",
	].join("\n");

	return new Response(content, {
		headers: {
			"Content-Type": "text/markdown; charset=utf-8",
			"Cache-Control": "public, max-age=3600",
		},
	});
};
