---
title: "127.0.0.1:80 是什么？为什么本地能打开、发给朋友却打不开"
published: '2026-11-27T10:30:00+08:00'
updated: '2026-11-27'
category: 网络与安全
series: 网络安全
draft: false
tags:
  - "127.0.0.1"
  - "回环地址"
  - "端口"
  - "Vibe Coding"
  - "内网穿透"
  - "网络基础"
lang: zh-CN
description: "用 AI 做完网页，工具给的是 http://127.0.0.1:80。自己打开很顺，发给朋友却打不开。这一期讲怎么把监听改到 0.0.0.0，查出局域网 IP，让朋友直接访问。"
source_urls:
  - https://www.rfc-editor.org/rfc/rfc1122.txt
  - https://www.rfc-editor.org/rfc/rfc6890.txt
  - https://www.rfc-editor.org/rfc/rfc1918.txt
  - https://www.rfc-editor.org/rfc/rfc6761.txt
  - https://www.rfc-editor.org/rfc/rfc6335.txt
  - https://www.iana.org/assignments/service-names-port-numbers/service-names-port-numbers.csv
  - https://vite.dev/config/server-options
  - https://w3c.github.io/webappsec-secure-contexts/
image: https://images.echohaoran.top/my-blog/cover-wide-127-0-0-1-80-20261127.png
image_portrait: https://images.echohaoran.top/my-blog/cover-portrait-127-0-0-1-80-20261127.png
image_square: https://images.echohaoran.top/my-blog/cover-square-127-0-0-1-80-20261127.png
image_wechat: https://images.echohaoran.top/my-blog/cover-wechat-127-0-0-1-80-20261127.png
featured: true
featuredOrder: 1
---

你使用 AI 制作了一个网页。在开发中，工具会自动打开侧边栏。里面的 `http://127.0.0.1:80` 地址就是你的网页。这时候你兴高采烈的复制下地址发送给朋友。朋友回你一句："打不开啊。"

知道为什么打不开吗？朋友怎样可以访问？大家好，我是多多。这期内容来解答这些问题。

![在 AI 工具里预览，浏览器打开 127.0.0.1，页面正常](https://images.echohaoran.top/my-blog/illus-127-0-0-1-80-20261127-04.png)

*本机实测截图：左边是 AI 工具。右边浏览器里就是它。*

## 先认识这栋楼

我们把这件事放进一栋楼里看。整栋房子就是局域网。你的房间就是自己的电脑。音响就是你的网站。

一个房间里还摆着别的设备。耳机、电视、微波炉、煤气灶，各自干各自的活。它们就是端口。

`http://127.0.0.1:80` 这个写法里，`127.0.0.1` 是房间，`80` 是房间里那台音响。

## `127.0.0.1`：音响只在你屋里响

`127.0.0.1` 说的就是"我自己这间屋子"。你敲它，声音只在你房间里打转。

标准规定，这类地址不得出现在房间之外。声音走不出门。隔壁房间听不见，楼里的人更听不见。

朋友点开你的链接，他敲的是他自己那间屋子。你的音响压根没有响过。

<svg viewBox="0 0 760 320" width="100%" role="img" aria-label="动画示意：声音只在自己房间里绕圈，往隔壁走的路被拦下"><defs><path id="loopA" d="M250 148 m-44 0 a44 44 0 1 0 88 0 a44 44 0 1 0 -88 0"/></defs><rect x="0.5" y="0.5" width="759" height="319" rx="16" fill="#FBF9F5" stroke="#E6E2DA"/><rect x="120" y="66" width="280" height="150" rx="10" fill="#FFFFFF" stroke="#CFC9BC" stroke-width="2"/><rect x="104" y="216" width="312" height="12" rx="6" fill="#E8E3D8"/><path d="M250 148 m-44 0 a44 44 0 1 0 88 0 a44 44 0 1 0 -88 0" fill="none" stroke="#BBD9CB" stroke-width="2" stroke-dasharray="5 6"/><circle r="7" fill="#2E7D5B"><animateMotion dur="3s" repeatCount="indefinite" rotate="auto"><mpath href="#loopA"/></animateMotion></circle><text x="250" y="243" text-anchor="middle" font-family="Noto Sans CJK SC, sans-serif" font-size="15" fill="#5C574C">声音在屋里打转</text><line x1="412" y1="150" x2="462" y2="150" stroke="#8A8578" stroke-width="2.5"/><g><animate attributeName="opacity" values="0.45;1;0.45" dur="2.2s" repeatCount="indefinite"/><line x1="470" y1="138" x2="494" y2="162" stroke="#C0392B" stroke-width="4" stroke-linecap="round"/><line x1="494" y1="138" x2="470" y2="162" stroke="#C0392B" stroke-width="4" stroke-linecap="round"/></g><text x="482" y="192" text-anchor="middle" font-family="Noto Sans CJK SC, sans-serif" font-size="14" fill="#C0392B">出不去</text><line x1="506" y1="150" x2="548" y2="150" stroke="#C9C3B6" stroke-width="2" stroke-dasharray="4 7"/><rect x="560" y="96" width="112" height="196" rx="18" fill="#FFFFFF" stroke="#CFC9BC" stroke-width="2"/><rect x="576" y="112" width="80" height="150" rx="6" fill="#F4F1EA"/><text x="616" y="285" text-anchor="middle" font-family="Noto Sans CJK SC, sans-serif" font-size="15" fill="#5C574C">隔壁房间</text><text x="616" y="180" text-anchor="middle" font-family="Noto Sans CJK SC, sans-serif" font-size="13" fill="#9A9488">什么都没有收到</text><text x="196" y="292" text-anchor="middle" font-family="Noto Sans CJK SC, sans-serif" font-size="15" fill="#5C574C">你的房间</text></svg>

*动画示意：声音只在你屋里打转。往隔壁走的路，被拦了下来。*

`localhost` 是这间屋子的外号。和 `127.0.0.1`一样，按惯例，它永远指向自己。回环地址还有 IPv6 的写法，叫做 `::1`。它自己带有冒号，所以要套上方括号，写成 `http://[::1]:80 `。

## 房间里的设备：端口

音响、耳机、电视、微波炉都在一个房间里。你用 `3楼201:耳机` 找耳机，用 `3楼201:微波炉` 找微波炉。门牌写错一位，你就敲到别的设备上。

端口就是房间里的设备编号。它从 0 到 65535，分成三段。

| 数字范围 | 名称 | 怎么用 | 常见例子 |
| --- | --- | --- | --- |
| 0–1023 | 系统端口 | 早就分好，规矩固定 | 22 远程登录、80 网页 |
| 1024–49151 | 用户端口 | 登记以后使用 | 3389 远程桌面、3306 数据库 |
| 49152–65535 | 动态端口 | 系统临时分配 | 浏览器随手占用的那个 |

你有几个常用号码可以记住。`80` 是音响，你的网页摆在它这里。`22` 是对讲机，远程登录走它。`3389` 是 Windows 远程桌面。`3306` 是 MySQL 数据库。

端口要是写错了，请求就送到别的设备上。你满心等着网页，结果收到一堆看不懂的内容。你可不想微波炉突然响起一段强劲的 BGM 吧。

## 把门打开：`0.0.0.0`

开发工具默认只听本机。门关着，隔壁房间进不来。这就是朋友打不开的直接原因。

你只要给 AI 发一句话："监听端口绑到 0.0.0.0"。它会自己改好配置，重新启动服务。

`0.0.0.0` 的意思是"这间屋子的门全都打开"。音响还摆在原位。整栋楼的人都能走进来听。

<svg viewBox="0 0 760 300" width="100%" role="img" aria-label="动画示意：门关着时楼里的人被拦住，门打开后他进来听音响">
<rect x="0.5" y="0.5" width="759" height="299" rx="16" fill="#FBF9F5" stroke="#E6E2DA"/>
<rect x="90" y="70" width="290" height="170" rx="10" fill="#FFFFFF" stroke="#CFC9BC" stroke-width="2"/>
<line x1="380" y1="70" x2="380" y2="138" stroke="#CFC9BC" stroke-width="2"/>
<line x1="380" y1="212" x2="380" y2="240" stroke="#CFC9BC" stroke-width="2"/>
<text x="235" y="266" text-anchor="middle" font-family="Noto Sans CJK SC, sans-serif" font-size="14" fill="#5C574C">你的房间</text>
<text x="528" y="266" text-anchor="middle" font-family="Noto Sans CJK SC, sans-serif" font-size="14" fill="#5C574C">楼道</text>
<rect x="150" y="150" width="58" height="46" rx="6" fill="#EFE9DB" stroke="#C9BFA8" stroke-width="2"/>
<circle cx="188" cy="173" r="9" fill="#C9BFA8"/>
<g stroke="#2E7D5B" fill="none" stroke-width="2.5" stroke-linecap="round">
<g><animate attributeName="opacity" values="0.25;0.85;0.25" dur="2.2s" repeatCount="indefinite"/><path d="M214 158 a20 20 0 0 1 0 30"/></g>
<g><animate attributeName="opacity" values="0.15;0.6;0.15" dur="2.2s" begin="0.5s" repeatCount="indefinite"/><path d="M224 148 a34 34 0 0 1 0 50"/></g>
</g>
<g><animateTransform attributeName="transform" type="rotate" values="0 380 138;0 380 138;0 380 138;-74 380 138;-74 380 138;0 380 138" keyTimes="0;0.42;0.5;0.62;0.94;1" dur="7s" repeatCount="indefinite"/>
<rect x="380" y="138" width="11" height="74" rx="3" fill="#FFFFFF" stroke="#9E9787" stroke-width="2"/>
<circle cx="386" cy="196" r="2.6" fill="#C9A227"/></g>
<g stroke="#C0392B" stroke-width="3.5" stroke-linecap="round"><animate attributeName="opacity" values="0;0;1;1;0;0" keyTimes="0;0.34;0.4;0.52;0.58;1" dur="7s" repeatCount="indefinite"/><line x1="398" y1="160" x2="414" y2="188"/><line x1="414" y1="160" x2="398" y2="188"/></g>
<g stroke="#2E7D5B" stroke-width="4" fill="none" stroke-linecap="round"><animate attributeName="opacity" values="0;0;1;1;0" keyTimes="0;0.84;0.9;0.97;1" dur="7s" repeatCount="indefinite"/><path d="M320 186 l10 10 l18 -20"/></g>
<g><animateTransform attributeName="transform" type="translate" values="0 0;0 0;-176 0;-176 0;-176 0;-268 0;-268 0" keyTimes="0;0.06;0.34;0.5;0.6;0.82;1" dur="7s" repeatCount="indefinite"/>
<circle cx="600" cy="158" r="11" fill="#DCD5C6" stroke="#B9B2A2" stroke-width="2"/>
<rect x="588" y="172" width="24" height="34" rx="8" fill="#DCD5C6" stroke="#B9B2A2" stroke-width="2"/>
</g>
<text x="380" y="228" text-anchor="middle" font-family="Noto Sans CJK SC, sans-serif" font-size="12" fill="#9A9488">门</text>
<text x="380" y="40" text-anchor="middle" font-family="DejaVu Sans Mono, monospace" font-size="17" fill="#6B6558">0.0.0.0</text>
</svg>

*动画示意：门关着的时候，楼里的人被拦在门外。门一打开，他就能进来听音响。*

你改完以后重新启动服务。终端会多出一行地址，格式是 `http://192.168.x.x:80`。这一行就是给朋友用的房间号。

## 查一下自己的房间号

`192.168.x.x` 就是你这间屋子在楼里的编号。楼道里的路由器负责分配它。同一栋楼的设备都认得这个编号。

你在 Linux 下打开终端，敲 `ip -4 addr show`。你找 `192.168` 开头的那一行。macOS 用 `ipconfig getifaddr en0`。Windows 打开命令提示符，敲 `ipconfig`，看"IPv4 地址"那一项。

你查到以后，把编号和音响拼起来。比如 `http://192.168.1.23:80`。这一整串就是给朋友的完整地址。

## 把房间号发给朋友

朋友得跟你住同一栋楼。他和你连同一个 Wi-Fi，才算进了这栋楼。手机开热点连上，也算同一栋。

你把 `http://192.168.1.23:80` 发给他。他照着敲进浏览器，就走进你的房间，听见你那台音响。

<svg viewBox="0 0 760 300" width="100%" role="img" aria-label="动画示意：朋友从隔壁房间经楼道走进你的房间，听到音响"><defs><path id="lanPath" d="M300 150 H 470"/></defs><rect x="0.5" y="0.5" width="759" height="299" rx="16" fill="#FBF9F5" stroke="#E6E2DA"/><rect x="110" y="86" width="190" height="120" rx="10" fill="#FFFFFF" stroke="#CFC9BC" stroke-width="2"/><rect x="96" y="210" width="218" height="12" rx="6" fill="#E8E3D8"/><rect x="372" y="118" width="98" height="64" rx="10" fill="#FFFFFF" stroke="#CFC9BC" stroke-width="2"/><line x1="392" y1="118" x2="378" y2="94" stroke="#CFC9BC" stroke-width="2.5"/><line x1="450" y1="118" x2="464" y2="94" stroke="#CFC9BC" stroke-width="2.5"/><circle cx="378" cy="92" r="3.5" fill="#CFC9BC"/><circle cx="464" cy="92" r="3.5" fill="#CFC9BC"/><rect x="560" y="86" width="104" height="180" rx="16" fill="#FFFFFF" stroke="#CFC9BC" stroke-width="2"/><rect x="574" y="102" width="76" height="140" rx="6" fill="#F4F1EA"/><path d="M300 150 H 470" fill="none" stroke="#C9C3B6" stroke-width="2" stroke-dasharray="6 7"/><circle r="7" fill="#2E7D5B"><animateMotion dur="2.6s" repeatCount="indefinite"><mpath href="#lanPath"/></animateMotion></circle><g stroke="#2E7D5B" stroke-width="4" fill="none" stroke-linecap="round"><animate attributeName="opacity" values="0;1;1;0" keyTimes="0;0.55;0.9;1" dur="2.6s" repeatCount="indefinite"/><path d="M600 178 l9 9 l16 -18"/></g><text x="205" y="264" text-anchor="middle" font-family="Noto Sans CJK SC, sans-serif" font-size="14" fill="#5C574C">你的房间</text><text x="421" y="264" text-anchor="middle" font-family="Noto Sans CJK SC, sans-serif" font-size="14" fill="#5C574C">楼道</text><text x="612" y="286" text-anchor="middle" font-family="Noto Sans CJK SC, sans-serif" font-size="14" fill="#5C574C">朋友的房间</text></svg>

*动画示意：请求从朋友的房间出发，经过楼道，进了你的房间。*

我在本机试过一次。门打开以后，用房间编号访问，出来就是正常页面。

## 朋友还是敲不开门

你先检查他住哪一栋。两台设备要连同一个 Wi-Fi。公司网络和访客网络常常分楼隔离。

你再检查门禁。Windows 会弹出允许访问的提示，你点允许就行。Ubuntu 可以用 `sudo ufw allow 80/tcp` 放行。macOS 也会弹窗询问。

还有一种情况看着通了，其实不通。楼里有传达室代收，或者他装了网络代理、抓包工具。这些东西会改写请求。中间有代理的时候，浏览器会返回 502。

## 下期引入

局域网这种方式有个限制。朋友的手机必须和你住同一栋楼，连接同一个网络。

想知道如何让你的服务走出单元门、走出小区、走向世界。朋友在任何地方，都能打开你的网页。

有兴趣点个赞。点赞过 500，我后面出详细教程。

关注我，看懂更多AI背后的秘密

## 参考来源

- [Vite — server options](https://vite.dev/config/server-options)
