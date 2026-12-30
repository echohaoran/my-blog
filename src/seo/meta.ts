import { siteConfig } from "@/config";
import {
	MAX_META_DESCRIPTION_LENGTH,
	META_DESCRIPTION_TRUNCATE_AT,
} from "./config";

export const blogDescription = "Linux 运维、自托管、编程与 AI 开发实践";

export function getMetaDescription(description?: string): string {
	const raw = description || blogDescription;
	return raw.length > MAX_META_DESCRIPTION_LENGTH
		? `${raw.substring(0, META_DESCRIPTION_TRUNCATE_AT)}...`
		: raw;
}

export function getPageTitle(title?: string, pathname = "/"): string {
	const cleanTitle = (title || "")
		.replace(` - ${siteConfig.title}`, "")
		.replace(siteConfig.title, "")
		.replace(/^EchoBlog\s*·\s*/, "")
		.trim();
	if (pathname === "/" || /^\/\d+\/?$/.test(pathname)) return "EchoBlog";
	if (pathname.startsWith("/posts/")) return `EchoBlog · ${cleanTitle || "Article"}`;
	if (pathname.startsWith("/blog")) return "EchoBlog · Articles";
	if (pathname.startsWith("/seri")) return "EchoBlog · Series";
	if (pathname.startsWith("/archive")) return "EchoBlog · Archive";
	if (pathname.startsWith("/about")) return "EchoBlog · About";
	if (pathname.startsWith("/links")) return "EchoBlog · Links";
	if (pathname.startsWith("/privacy")) return "EchoBlog · Privacy";
	return cleanTitle ? `EchoBlog · ${cleanTitle}` : "EchoBlog";
}
