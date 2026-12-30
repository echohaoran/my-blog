import type { ExpressiveCodePlugin } from "@expressive-code/core";
import { h } from "hastscript";

export function pluginCustomCopyButton(): ExpressiveCodePlugin {
	return {
		name: "Copy code",
		baseStyles: `
			.rhine-copy-btn {
				position: absolute;
				top: 0;
				right: 0;
				padding-inline: 1rem;
				height: 44px;
				background: transparent;
				color: white;
				font: 600 12px var(--font-mono);
				cursor: pointer;
				border: none;
			}
			.rhine-copy-btn:is(:hover,:focus-visible,.success) {
				background: var(--signal);
				color: #ffffff;
			}
		`,
		hooks: {
			postprocessRenderedBlock: ({ renderData }) => {
				renderData.blockAst.children.push(
					h("button", { class: "rhine-copy-btn copy-btn", type: "button", "aria-label": "复制代码" }, [
						h("span", { class: "rhine-copy-text" }, "COPY"),
					]),
				);
			},
		},
	};
}
