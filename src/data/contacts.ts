import { siteYaml } from "../config";

interface ContactLink {
  name: string;
  icon: string;
  url: string;
  image?: string;
}

export const contactLinks: readonly ContactLink[] = [
  { name: "微信公众号", icon: "fa6-brands:weixin", image: "https://images.echohaoran.top/my-blog/wechat-public.png", url: "http://weixin.qq.com/r/mp/aS_zq0-E-xKArQvI93p7" },
  { name: "小红书", icon: "xiaohongshu", image: "https://images.echohaoran.top/my-blog/xiaohongshu.png", url: "http://xhslink.com/m/8eqzBqQl4f" },
  { name: "QQ群", icon: "fa6-brands:qq", image: "https://images.echohaoran.top/my-blog/qq-group.png", url: "https://qm.qq.com/q/bdXbdLscDK" },
  { name: "CNB", icon: "fa6-solid:code", url: "https://cnb.cool/u/echohaoran" },
  { name: "GitHub", icon: "fa6-brands:github", url: "https://github.com/echohaoran?tab=repositories" },
  { name: "Gitee", icon: "fa6-solid:code-branch", url: "https://gitee.com/echohaoran" },
  { name: "Email", icon: "fa6-regular:envelope", url: `mailto:${siteYaml.site.email}` },
];
