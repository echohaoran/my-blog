import type { APIRoute } from "astro";

export const GET: APIRoute = async ({ site }) => {
	const siteUrl = (site?.toString() || "https://blog.echohaoran.top/").replace(/\/$/, "");
	const xml = `<?xml version="1.0" encoding="UTF-8"?>
<sitemapindex xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">
  <sitemap><loc>${siteUrl}/sitemap-pages.xml</loc></sitemap>
  <sitemap><loc>${siteUrl}/sitemap-posts.xml</loc></sitemap>
  <sitemap><loc>${siteUrl}/sitemap-series.xml</loc></sitemap>
  <sitemap><loc>${siteUrl}/sitemap-taxonomies.xml</loc></sitemap>
</sitemapindex>`;
	return new Response(xml, {
		headers: { "Content-Type": "application/xml; charset=utf-8" },
	});
};
