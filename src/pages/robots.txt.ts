import type { APIRoute } from "astro";

export const GET: APIRoute = (context) => {
	const siteUrl = (
		context.site?.toString() || "https://blog.echohaoran.top"
	).replace(/\/$/, "");

	// Explicitly welcome search engines and mainstream AI retrieval crawlers.
	const aiBots = ["OAI-SearchBot", "GPTBot", "ClaudeBot", "PerplexityBot"];
	const botBlocks = aiBots
		.map(
			(bot) => `User-agent: ${bot}
Allow: /
Disallow: /go/`,
		)
		.join("\n\n");

	const robotsTxt = `# ${siteUrl}
# LLM-friendly site index: ${siteUrl}/llms.txt
# Machine-readable Markdown guide for ChatGPT, Claude, Perplexity and DeepSeek.

${botBlocks}

User-agent: *
Allow: /
Disallow: /go/
Disallow: /favicon/
Disallow: /*?tag=*
Disallow: /*?category=*
Disallow: /*?uncategorized=*

Sitemap: ${siteUrl}/sitemap.xml
Sitemap: ${siteUrl}/sitemap-index.xml
`;

	return new Response(robotsTxt, {
		headers: {
			"Content-Type": "text/plain; charset=utf-8",
		},
	});
};
