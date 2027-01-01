import { profileConfig, siteConfig, siteYaml } from "@/config";
import { blogDescription } from "./meta";

interface JsonLdProps {
	siteUrl: string;
	canonicalURL: string;
	title?: string;
	metaDescription?: string;
	siteLang?: string;
	isHomePage?: boolean;
	isPostPage?: boolean;
	published?: Date;
	updated?: Date;
	ogImage?: string;
	tags?: string[];
	category?: string;
	wordCount?: number;
	entities?: Record<string, unknown>[];
	citations?: string[];
	currentPath: string;
}

export const PERSON_SAME_AS = [
	"https://echohaoran.top/",
	"https://note.echohaoran.top/",
	"https://blog.echohaoran.top/",
	"https://github.com/echohaoran",
	"https://gitee.com/echohaoran",
	"https://cnb.cool/u/echohaoran",
	"http://xhslink.com/m/8eqzBqQl4f",
];

export function generateJsonLd({
	siteUrl,
	canonicalURL,
	title,
	metaDescription,
	isHomePage,
	isPostPage,
	published,
	updated,
	ogImage,
	tags,
	category,
	wordCount,
	entities,
	citations,
	currentPath,
}: JsonLdProps): { "@context": string; "@graph": Record<string, unknown>[] } {
	const base = siteUrl.replace(/\/$/, "");
	const personId = `${base}/#person`;
	const websiteId = `${base}/#website`;

	const schemaType: string | string[] = isPostPage
		? ["BlogPosting", "TechArticle"]
		: isHomePage
			? ["Blog", "CollectionPage"]
			: currentPath.includes("/about/")
				? "AboutPage"
				: currentPath.includes("/links/") || currentPath.includes("/blog/")
					? "CollectionPage"
					: "WebPage";

	const sameAs = Array.from(
		new Set([
			...PERSON_SAME_AS,
			...(siteYaml.seo?.same_as || []),
			...(profileConfig.links?.map((l) => l.url) || []),
		]),
	).filter((url) => !url.includes("ChongxiSama") && !url.includes("Lonetrail") && !url.includes("astro.build"));

	const mainEntity: Record<string, unknown> = {
		"@type": schemaType,
		"@id": `${canonicalURL}#main-entity`,
		url: canonicalURL,
		name: title || siteConfig.title,
		description: metaDescription,
		isPartOf: { "@id": websiteId },
		relatedLink: [
			"https://echohaoran.top/",
			"https://note.echohaoran.top/",
			"https://note.echohaoran.top/tools/",
			"https://note.echohaoran.top/prompts/",
			"https://note.echohaoran.top/mcps/",
		],
		inLanguage: "zh-CN",
	};

	const graph: Record<string, unknown>[] = [
		mainEntity,
		{
			"@type": "WebSite",
			"@id": websiteId,
			url: `${base}/`,
			name: siteConfig.title,
			alternateName: "EchoBlog · 汪多多是只猫",
			description: blogDescription,
			inLanguage: "zh-CN",
			publisher: { "@id": personId },
			author: { "@id": personId },
			relatedLink: [
				"https://echohaoran.top/",
				"https://note.echohaoran.top/",
				"https://note.echohaoran.top/tools/",
			],
		},
		{
			"@type": "Person",
			"@id": personId,
			name: "Echo HaoRan",
			alternateName: ["汪多多是只猫", "EchoHaoRan", profileConfig.name].filter(
				(v, i, arr) => v && arr.indexOf(v) === i,
			),
			url: "https://echohaoran.top/",
			image: {
				"@type": "ImageObject",
				url: new URL(profileConfig.avatar || "/brand/lihua-mascot-avatar.webp", base).toString(),
			},
			description: "热爱 AI 应用、Linux 运维与自托管实践的技术创作者 EchoHaoRan。",
			sameAs,
		},
	];

	if (isPostPage) {
		mainEntity.headline = title || siteConfig.title;
		mainEntity.author = {
			"@type": "Person",
			"@id": personId,
			name: "Echo HaoRan",
			url: "https://echohaoran.top/",
		};
		mainEntity.publisher = {
			"@type": "Person",
			"@id": personId,
			name: "Echo HaoRan",
			url: "https://echohaoran.top/",
		};
		mainEntity.datePublished = published?.toISOString();
		mainEntity.dateModified = (updated || published)?.toISOString();
		mainEntity.image = ogImage;
		mainEntity.keywords = Array.from(new Set([...(tags || []), ...(category ? [category] : [])]));
		mainEntity.articleSection = category;
		mainEntity.wordCount = wordCount;
		mainEntity.inLanguage = "zh-CN";
		mainEntity.mainEntityOfPage = { "@type": "WebPage", "@id": canonicalURL };
	} else {
		mainEntity.about = { "@id": personId };
	}

	if (isPostPage && entities && entities.length > 0) {
		mainEntity.about = entities.map((e) => ({
			"@type": (e["@type"] as string) || "Thing",
			name: e.name as string,
			description: e.description as string,
			sameAs: (e.sameAs || e.url) as string | undefined,
		}));
	}
	if (isPostPage && citations && citations.length > 0) {
		mainEntity.citation = citations;
	}

	return {
		"@context": "https://schema.org",
		"@graph": graph,
	};
}
