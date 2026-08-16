import type { AstroIntegration } from "@swup/astro";
declare global {
	interface Window {
		swup: AstroIntegration;
		rainEngine: {
			start: () => void;
			stop: (withRipples?: boolean) => void;
			freeze: () => void;
		};
	}
}

declare module "*.yml" {
	const content: any;
	export default content;
}
