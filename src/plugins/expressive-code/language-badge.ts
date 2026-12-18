import type { ExpressiveCodePlugin } from "@expressive-code/core";
import { h } from "hastscript";

export function pluginLanguageBadge(): ExpressiveCodePlugin {
	return {
		name: "Code language",
		baseStyles: `
			.rhine-badge {
				display: flex;
				align-items: center;
				gap: .75rem;
				padding-inline: 1rem 6rem;
				height: 44px;
				background: #242528;
				border-bottom: 1px solid #ffffff24;
				font: 500 12px var(--font-mono);
				color: white;
				letter-spacing: .08em;
			}
			.rhine-badge::before {
				content: '';
				width: 14px;
				height: 9px;
				transform: skew(-25deg);
				background: var(--signal);
			}
		`,
		hooks: {
			postprocessRenderedBlock: ({ renderData, codeBlock }) => {
				const lang = codeBlock.language.toUpperCase() || "PLAINTEXT";
				renderData.blockAst.children.unshift(h("div", { class: "rhine-badge" }, lang));
			},
		},
	};
}
