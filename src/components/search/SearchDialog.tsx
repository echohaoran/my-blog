import { useStore } from "@nanostores/react";
import { useCallback, useEffect, useRef, useState } from "react";
import { $isSearchOpen } from "../../store/app";

interface SearchItem {
	slug: string;
	title: string;
	category: string;
	published: string;
	excerpt: string;
	url: string;
}

let cachedIndex: SearchItem[] | null = null;

async function loadIndex(): Promise<SearchItem[]> {
	if (cachedIndex) return cachedIndex;
	const resp = await fetch("/search-index.json");
	cachedIndex = await resp.json();
	return cachedIndex!;
}

function searchItems(items: SearchItem[], query: string): SearchItem[] {
	const q = query.toLowerCase().trim();
	if (!q) return [];

	const scored = items
		.map((item) => {
			const title = item.title.toLowerCase();
			const excerpt = item.excerpt.toLowerCase();
			const category = item.category.toLowerCase();
			let score = 0;

			// Exact match in title
			if (title.includes(q)) score += 100;
			// Category match
			if (category.includes(q)) score += 50;
			// Content match
			if (excerpt.includes(q)) score += 20;
			// Starts with query
			if (title.startsWith(q)) score += 30;

			// Multi-character Chinese search: check each char
			if (q.length >= 2) {
				const chars = [...q].filter((c) => c.trim());
				const allCharsMatch = chars.every(
					(c) => title.includes(c) || excerpt.includes(c),
				);
				if (allCharsMatch) score += 15;
			}

			return { item, score };
		})
		.filter((s) => s.score > 0)
		.sort((a, b) => b.score - a.score)
		.slice(0, 10)
		.map((s) => s.item);

	return scored;
}

export default function SearchDialog() {
	const isOpen = useStore($isSearchOpen);
	const [query, setQuery] = useState("");
	const [results, setResults] = useState<SearchItem[]>([]);
	const [loading, setLoading] = useState(false);
	const [indexReady, setIndexReady] = useState(false);
	const [index, setIndex] = useState<SearchItem[]>([]);
	const inputRef = useRef<HTMLInputElement>(null);

	// Load index on mount
	useEffect(() => {
		loadIndex()
			.then((idx) => {
				setIndex(idx);
				setIndexReady(true);
			})
			.catch(() => setIndexReady(true)); // show empty state even on error
	}, []);

	useEffect(() => {
		if (isOpen) {
			document.body.style.overflow = "hidden";
			setTimeout(() => inputRef.current?.focus(), 100);
		} else {
			document.body.style.overflow = "";
			setQuery("");
			setResults([]);
		}
		return () => {
			document.body.style.overflow = "";
		};
	}, [isOpen]);

	useEffect(() => {
		const handleKey = (e: KeyboardEvent) => {
			if (e.key === "Escape") $isSearchOpen.set(false);
			if ((e.ctrlKey || e.metaKey) && e.key === "k") {
				e.preventDefault();
				$isSearchOpen.set(true);
			}
		};
		window.addEventListener("keydown", handleKey);
		return () => window.removeEventListener("keydown", handleKey);
	}, []);

	const doSearch = useCallback(
		(q: string) => {
			if (!q.trim() || index.length === 0) {
				setResults([]);
				return;
			}
			setLoading(true);
			// Small delay for responsiveness
			const items = searchItems(index, q);
			setResults(items);
			setLoading(false);
		},
		[index],
	);

	useEffect(() => {
		const timer = setTimeout(() => doSearch(query), 150);
		return () => clearTimeout(timer);
	}, [query, doSearch]);

	const handleOverlayClick = (e: React.MouseEvent) => {
		if (e.target === e.currentTarget) $isSearchOpen.set(false);
	};

	if (!isOpen) return null;

	return (
		<div
			className="fixed inset-0 z-[99999] flex items-start justify-center pt-[15vh]"
			onClick={handleOverlayClick}
		>
			<div className="absolute inset-0 bg-lt-ink/80 backdrop-blur-sm" />

			<div className="relative z-10 w-full max-w-[640px] mx-4 bg-lt-bg paper-texture shadow-2xl border border-lt-border/20">
				{/* Search input */}
				<div className="flex items-center gap-3 px-6 py-4 border-b border-lt-border/20">
					<svg
						className="w-5 h-5 text-lt-muted shrink-0"
						viewBox="0 0 24 24"
						fill="none"
						stroke="currentColor"
						strokeWidth="2"
					>
						<circle cx="11" cy="11" r="8" />
						<path d="m21 21-4.3-4.3" />
					</svg>
					<input
						ref={inputRef}
						type="text"
						value={query}
						onChange={(e) => setQuery(e.target.value)}
						placeholder="搜索文章..."
						className="flex-1 bg-transparent text-lt-ink text-[15px] font-cn outline-none placeholder:text-lt-ghost"
					/>
					{loading && (
						<span className="font-mono text-[10px] text-lt-muted animate-pulse">
							搜索中
						</span>
					)}
					<button
						onClick={() => $isSearchOpen.set(false)}
						className="text-lt-ghost hover:text-lt-ink transition-colors shrink-0"
						type="button"
					>
						<svg
							className="w-5 h-5"
							viewBox="0 0 24 24"
							fill="none"
							stroke="currentColor"
							strokeWidth="2"
						>
							<path d="M18 6 6 18M6 6l12 12" />
						</svg>
					</button>
				</div>

				{/* Results area */}
				<div className="max-h-[420px] overflow-y-auto">
					{!indexReady && (
						<div className="px-6 py-12 text-center">
							<p className="font-cn text-[14px] text-lt-muted">
								加载搜索索引...
							</p>
						</div>
					)}

					{indexReady && query && results.length === 0 && !loading && (
						<div className="px-6 py-12 text-center">
							<p className="font-cn text-[14px] text-lt-muted">
								未找到相关文章
							</p>
						</div>
					)}

					{indexReady && !query && (
						<div className="px-6 py-12 text-center">
							<p className="font-mono text-[11px] text-lt-ghost uppercase tracking-widest">
								输入关键词开始搜索
							</p>
						</div>
					)}

					{results.length > 0 && (
						<ul className="divide-y divide-lt-border/10">
							{results.map((r) => (
								<li key={r.slug}>
									<a
										href={r.url}
										onClick={() => $isSearchOpen.set(false)}
										className="block px-6 py-4 hover:bg-lt-surface/50 transition-colors group"
									>
										<div className="flex items-center gap-2 mb-1">
											<span className="font-mono text-[9px] text-lt-ghost uppercase tracking-wider">
												{r.category}
											</span>
										</div>
										<h3 className="font-cn text-[15px] font-bold text-lt-ink group-hover:text-lt-accent transition-colors leading-snug mb-1">
											{r.title}
										</h3>
										<p className="font-cn text-[12px] text-lt-muted leading-relaxed line-clamp-2">
											{r.excerpt}
										</p>
									</a>
								</li>
							))}
						</ul>
					)}
				</div>

				{/* Footer */}
				<div className="px-6 py-3 border-t border-lt-border/20 flex justify-between items-center">
					<span className="font-mono text-[9px] text-lt-ghost uppercase tracking-widest">
						{results.length > 0
							? `${results.length} 条结果`
							: `${index.length} 篇文章已索引`}
					</span>
					<div className="flex items-center gap-2">
						<kbd className="font-mono text-[9px] text-lt-ghost bg-lt-surface px-1.5 py-0.5 border border-lt-border/30">
							ESC
						</kbd>
						<span className="text-[9px] text-lt-ghost">关闭</span>
					</div>
				</div>
			</div>
		</div>
	);
}
