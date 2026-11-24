import type { APIRoute } from "astro";
import { getPostCover, getSortedPostsList } from "../utils/content-utils";

export const GET: APIRoute = async () => {
	const posts = await getSortedPostsList();
	const previews = Object.fromEntries(posts
		.filter(({ data }) => !data.draft)
		.map(({ slug, data }) => [slug, {
			title: data.title,
			description: (data.description || "").trim(),
			image: getPostCover(data.image),
			tags: data.tags,
		}]));

	return new Response(JSON.stringify(previews), {
		headers: { "Content-Type": "application/json; charset=utf-8" },
	});
};
