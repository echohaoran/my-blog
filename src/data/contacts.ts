import { siteYaml } from "../config";

interface ContactLink {
  name: string;
  favicon: string;
  url: string;
  image?: string;
}

export const contactLinks: readonly ContactLink[] = [
  { name: "微信公众号", favicon: "https://images.echohaoran.top/my-blog/favicon-weixin.png", image: "https://images.echohaoran.top/my-blog/wechat-public.png", url: "http://weixin.qq.com/r/mp/aS_zq0-E-xKArQvI93p7" },
  { name: "小红书", favicon: "https://images.echohaoran.top/my-blog/favicon-xiaohongshu.png", image: "https://images.echohaoran.top/my-blog/xiaohongshu.png", url: "http://xhslink.com/m/8eqzBqQl4f" },
  { name: "QQ群", favicon: "https://images.echohaoran.top/my-blog/favicon-qq.png", image: "https://images.echohaoran.top/my-blog/qq-group.png", url: "https://qm.qq.com/q/bdXbdLscDK" },
  { name: "X", favicon: "https://images.echohaoran.top/my-blog/favicon-x.png", url: "https://x.com/echohaoran_1130" },
  { name: "CNB", favicon: "https://images.echohaoran.top/my-blog/favicon-cnb.png", url: "https://cnb.cool/u/echohaoran" },
  { name: "GitHub", favicon: "https://images.echohaoran.top/my-blog/favicon-github.png", url: "https://github.com/echohaoran?tab=repositories" },
  { name: "Gitee", favicon: "https://images.echohaoran.top/my-blog/favicon-gitee.png", url: "https://gitee.com/echohaoran" },
  { name: "Email", favicon: "https://images.echohaoran.top/my-blog/favicon-gmail.png", url: `mailto:${siteYaml.site.email}` },
];
