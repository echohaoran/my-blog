import { siteYaml } from "../config";

interface ContactLink {
  name: string;
  iconUrl: string;
  url: string;
  image?: string;
}

export const contactLinks: readonly ContactLink[] = [
  { name: "微信公众号", iconUrl: "https://api.iconify.design/fa6-brands/weixin.svg?color=%2307a94f", image: "https://images.echohaoran.top/my-blog/wechat-public.png", url: "http://weixin.qq.com/r/mp/aS_zq0-E-xKArQvI93p7" },
  { name: "小红书", iconUrl: "https://api.iconify.design/simple-icons/xiaohongshu.svg?color=%23ff2442", image: "https://images.echohaoran.top/my-blog/xiaohongshu.png", url: "http://xhslink.com/m/8eqzBqQl4f" },
  { name: "QQ群", iconUrl: "https://api.iconify.design/fa6-brands/qq.svg?color=%23818a98", image: "https://images.echohaoran.top/my-blog/qq-group.png", url: "https://qm.qq.com/q/bdXbdLscDK" },
  { name: "CNB", iconUrl: "https://docs.cnb.cool/images/logo/svg/Symbol-Color.svg", url: "https://cnb.cool/u/echohaoran" },
  { name: "GitHub", iconUrl: "https://api.iconify.design/fa6-brands/github.svg?color=%23818a98", url: "https://github.com/echohaoran?tab=repositories" },
  { name: "Gitee", iconUrl: "https://api.iconify.design/simple-icons/gitee.svg?color=%23c71d23", url: "https://gitee.com/echohaoran" },
  { name: "Email", iconUrl: "https://api.iconify.design/fa6-regular/envelope.svg?color=%23818a98", url: `mailto:${siteYaml.site.email}` },
];
