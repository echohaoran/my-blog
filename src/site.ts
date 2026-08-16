// Lonetrail site config — loaded from src/site.yml.
import siteYaml from "./site.yml";

export type SiteYaml = typeof siteYaml;
export const site = siteYaml;

export function getSiteConfig(): SiteYaml {
	return site;
}
