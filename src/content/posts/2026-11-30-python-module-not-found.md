---
title: "装好了，脚本还是找不到"
published: '2026-11-30T20:00:00+08:00'
updated: '2026-11-30'
category: "Python学习"
series: "Python学习"
draft: false
tags:
- Python
- 虚拟环境
- pip
- ModuleNotFoundError
- AI 编程
lang: zh-CN
description: AI 已经把环境装好了，你运行脚本却报 ModuleNotFoundError。这篇带读者走四步，查出是哪个 Python 在跑脚本、包装进了哪个文件夹，并用两套真实环境复现和修好。
source_urls:
  - https://docs.python.org/3/library/venv.html
  - https://docs.python.org/3/library/site.html
  - https://pip.pypa.io/en/stable/user_guide/
image: https://images.echohaoran.top/my-blog/cover-wide-python-module-not-found-20261130.png
image_portrait: https://images.echohaoran.top/my-blog/cover-portrait-python-module-not-found-20261130.png
image_square: https://images.echohaoran.top/my-blog/cover-square-python-module-not-found-20261130.png
image_wechat: https://images.echohaoran.top/my-blog/cover-wechat-python-module-not-found-20261130.png
---

用AI搞了个读取网页的脚本。环境已经完全装好了，但是为什么在执行时出现了报错：“ModuleNotFoundError: No module named 'requests'。”

大家好，我是多多。这篇带你把这句话查到底。你跟着走四步，就能自己找到包在哪儿。

## 这行错误只说了半句

`ModuleNotFoundError` 说的是：正在跑脚本的这个 Python，没找到 `requests`。

它没有告诉你另一半。你的电脑上很可能已经装了 `requests`，只是装给了另一个 Python。

Python 的包没有统一仓库。每个 Python 都有自己的一个文件夹。包装进谁的文件夹，就只有谁能 import。

这句话是全文的地基。你记住它，后面都好办。

## 先自己造一次错误

你可以在一个空目录里做这个实验。两条命令各建一套环境。

```bash
python3 -m venv env-a
python3 -m venv env-b
```

建好以后，只往 A 里装包。

```bash
./env-a/bin/python -m pip install requests
```

接着建一个脚本，叫 `check.py`。

```python
import requests

resp = requests.get("https://example.com", timeout=5)
print("拿到页面，状态码", resp.status_code)
```

现在让 A 跑一次，再让 B 跑一次。下面就是这两个结果。

> 我这台机器新建的虚拟环境没带 pip。我先补装了一次 pip，才做上面的实验。你自己执行时，通常不用这一步。

## 两个环境，同一份脚本（本机实测）

先让 B 跑。

```
$ ./env-b/bin/python check.py
Traceback (most recent call last):
  File "/tmp/pkgdemo/check.py", line 1, in <module>
    import requests
ModuleNotFoundError: No module named 'requests'
```

再让 A 跑同一个文件。

```
$ ./env-a/bin/python check.py
拿到页面，状态码 200
```

两个环境装的都是 Python 3.12.3。脚本是同一个文件。结果正好相反。

差别只有一条。`requests` 住在 A 的文件夹里。

<svg viewBox="0 0 760 300" width="100%" role="img" aria-label="动画示意：同一份脚本先后被两个 Python 读取，只有装了包的那个能跑通"><defs><path id="toB" d="M186 136 H326 Q358 136 358 108 V96 H406"/><path id="toA" d="M186 164 H326 Q358 164 358 192 V204 H406"/></defs><rect x="0.5" y="0.5" width="759" height="299" rx="16" fill="#FBF9F5" stroke="#E6E2DA"/><rect x="46" y="104" width="140" height="92" rx="10" fill="#FFFFFF" stroke="#CFC9BC" stroke-width="2"/><text x="116" y="140" text-anchor="middle" font-family="Noto Sans CJK SC, sans-serif" font-size="16" fill="#5C574C">check.py</text><text x="116" y="166" text-anchor="middle" font-family="Noto Sans CJK SC, sans-serif" font-size="13" fill="#9A9488">一份脚本</text><path d="M186 136 H326 Q358 136 358 108 V96 H406" fill="none" stroke="#C9C3B6" stroke-width="2" stroke-dasharray="6 6"/><path d="M186 164 H326 Q358 164 358 192 V204 H406" fill="none" stroke="#C9C3B6" stroke-width="2" stroke-dasharray="6 6"/><rect x="406" y="56" width="304" height="80" rx="10" fill="#FFFFFF" stroke="#D8A9A2" stroke-width="2"/><text x="558" y="88" text-anchor="middle" font-family="Noto Sans CJK SC, sans-serif" font-size="15" fill="#5C574C">环境 B · Python 3.12.3</text><text x="558" y="114" text-anchor="middle" font-family="Noto Sans CJK SC, sans-serif" font-size="14" fill="#C0392B">import 失败</text><rect x="406" y="164" width="304" height="80" rx="10" fill="#FFFFFF" stroke="#A9C7B7" stroke-width="2"/><text x="558" y="196" text-anchor="middle" font-family="Noto Sans CJK SC, sans-serif" font-size="15" fill="#5C574C">环境 A · Python 3.12.3</text><text x="558" y="222" text-anchor="middle" font-family="Noto Sans CJK SC, sans-serif" font-size="14" fill="#2E7D5B">跑通，返回 200</text><circle r="6" fill="#C0392B"><animateMotion dur="3.4s" repeatCount="indefinite"><mpath href="#toB"/></animateMotion></circle><circle r="6" fill="#2E7D5B"><animateMotion dur="3.4s" begin="0.7s" repeatCount="indefinite"><mpath href="#toA"/></animateMotion></circle></svg>

*动画示意：同一个文件被两个 Python 读过。装了包的那个，才能 import。*

## 第一步：查谁在跑你的脚本

在终端里敲这一行。

```bash
python3 -c "import sys; print(sys.executable)"
```

它打印出来的那一行，就是真正干活的 Python。路径里常能看到 `env`、`venv`、`conda` 这些字眼。

我在这个项目里问了两套环境。答案不一样。

```
$ python3 -c "import sys; print(sys.executable)"
/usr/bin/python3

$ ./env-b/bin/python -c "import sys; print(sys.executable)"
/tmp/pkgdemo/env-b/bin/python
```

第二条打印出来的 Python，住在项目目录里。

你从哪个 Python 跑脚本，就归哪个 Python 管包。

Windows 上把 `python3` 换成 `python`，或者改用 `py`。macOS 和 Linux 用 `python3` 就行。

## 第二步：查包装进了哪个文件夹

接着让同一个 Python 打印 `requests` 的位置。

```bash
python3 -c "import requests; print(requests.__file__)"
```

跑通了，它就打印包的位置。跑不通，屏幕上还是那行红字。装没装，一跑就知道。

再让 pip 自己报一下身份。

```bash
python3 -m pip -V
```

我这两套环境在同一台机器上，报出来的目录却不同。

```
$ python3 -m pip -V
pip 26.3 from /data/.local/lib/python3.12/site-packages/pip (python 3.12)

$ ./env-b/bin/python -m pip -V
pip 26.3 from /tmp/pkgdemo/env-b/lib/python3.12/site-packages/pip (python 3.12)
```

`-m pip` 的意思是：用这个 Python，去叫它自己的 pip。

版本号一样，目录不一样。目录决定了包装到哪儿。

<svg viewBox="0 0 760 320" width="100%" role="img" aria-label="动画示意：装包的人和跑脚本的人走向两个文件夹，包放进了一边，运行时读的是另一边"><defs><path id="installPath" d="M214 96 H420"/></defs><rect x="0.5" y="0.5" width="759" height="319" rx="16" fill="#FBF9F5" stroke="#E6E2DA"/><rect x="46" y="60" width="168" height="72" rx="10" fill="#FFFFFF" stroke="#CFC9BC" stroke-width="2"/><text x="130" y="92" text-anchor="middle" font-family="Noto Sans CJK SC, sans-serif" font-size="14" fill="#5C574C">pip install</text><text x="130" y="114" text-anchor="middle" font-family="Noto Sans CJK SC, sans-serif" font-size="12" fill="#9A9488">装包的那一套</text><rect x="420" y="42" width="292" height="108" rx="10" fill="#FFFFFF" stroke="#A9C7B7" stroke-width="2"/><text x="566" y="70" text-anchor="middle" font-family="Noto Sans CJK SC, sans-serif" font-size="14" fill="#5C574C">env-a / site-packages</text><rect x="470" y="86" width="118" height="34" rx="6" fill="#EAF3EE" stroke="#A9C7B7"/><text x="529" y="108" text-anchor="middle" font-family="Noto Sans CJK SC, sans-serif" font-size="13" fill="#2E7D5B">requests</text><path d="M214 96 H420" fill="none" stroke="#C9C3B6" stroke-width="2" stroke-dasharray="6 6"/><rect x="46" y="212" width="168" height="72" rx="10" fill="#FFFFFF" stroke="#CFC9BC" stroke-width="2"/><text x="130" y="244" text-anchor="middle" font-family="Noto Sans CJK SC, sans-serif" font-size="14" fill="#5C574C">python check.py</text><text x="130" y="266" text-anchor="middle" font-family="Noto Sans CJK SC, sans-serif" font-size="12" fill="#9A9488">跑脚本的这一套</text><rect x="420" y="194" width="292" height="108" rx="10" fill="#FFFFFF" stroke="#D8A9A2" stroke-width="2"/><text x="566" y="222" text-anchor="middle" font-family="Noto Sans CJK SC, sans-serif" font-size="14" fill="#5C574C">env-b / site-packages</text><rect x="470" y="238" width="118" height="34" rx="6" fill="#FBF9F5" stroke="#E6E2DA" stroke-dasharray="4 5"/><text x="529" y="260" text-anchor="middle" font-family="Noto Sans CJK SC, sans-serif" font-size="13" fill="#9A9488">空的</text><g><animate attributeName="opacity" values="0.35;1;0.35" dur="2.4s" repeatCount="indefinite"/><text x="566" y="292" text-anchor="middle" font-family="Noto Sans CJK SC, sans-serif" font-size="13" fill="#C0392B">跑脚本时找不到</text></g><circle r="6" fill="#2E7D5B"><animateMotion dur="2.8s" repeatCount="indefinite"><mpath href="#installPath"/></animateMotion></circle></svg>

*动画示意：装包的人去了 A，跑脚本的人去了 B。两扇门都关上以后，红字就出来了。*

## 裸 `pip` 装到了别处

`pip` 这个命令本身是个小脚本。它的第一行写着由谁来执行。

```
$ head -1 "$(which pip)"
#!/usr/bin/python3
```

这一行把 `pip` 绑在某一个 Python 上。

你在项目里敲 `pip install requests`，它可能把包装给系统那个 Python。你的脚本却由环境里的 Python 跑。

系统那边说装好了。你的环境里还是空的。两边都没有说谎。

这也是 AI 常踩的坑。它照着自己记住的写法跑 `pip install`，装的常常是另一个环境。

## 第三步：用同一个 Python 装包

修法就在报错的那行命令里。你把 `pip` 换成 `python3 -m pip`，让装包的人和跑脚本的人是同一个。

```bash
./env-b/bin/python -m pip install requests
```

我在这台机器上跑了一次。

```
$ ./env-b/bin/python -m pip install requests
Using cached idna-3.20-py3-none-any.whl (69 kB)
Using cached urllib3-2.8.0-py3-none-any.whl (135 kB)
Using cached certifi-2026.11.20-py3-none-any.whl (127 kB)
Installing collected packages: urllib3, idna, charset_normalizer, certifi, requests

Successfully installed certifi-2026.11.20 charset_normalizer-3.5.3 idna-3.20 requests-2.34.2 urllib3-2.8.0
```

装完立刻再跑一遍脚本。

```
$ ./env-b/bin/python check.py
拿到页面，状态码 200
```

红字没了。整个过程没有改一行代码。

用虚拟环境的人，还有一条更省事的写法。先激活环境，之后 `python` 和 `pip` 都指向它。

```bash
source ./env-b/bin/activate
python -m pip install requests
```

Windows 的激活命令不一样，是 `.\env-b\Scripts\activate`。

<svg viewBox="0 0 760 260" width="100%" role="img" aria-label="动画示意：python3 带着自己的 pip 把包装进自己的目录，裸 pip 可能指向另一个 Python"><defs><path id="chainPath" d="M198 104 H300"/><path id="chainPath2" d="M456 104 H556"/><path id="strayPath" d="M198 196 H300"/></defs><rect x="0.5" y="0.5" width="759" height="259" rx="16" fill="#FBF9F5" stroke="#E6E2DA"/><rect x="60" y="72" width="138" height="64" rx="10" fill="#FFFFFF" stroke="#CFC9BC" stroke-width="2"/><text x="129" y="110" text-anchor="middle" font-family="Noto Sans CJK SC, sans-serif" font-size="15" fill="#5C574C">python3</text><rect x="300" y="72" width="156" height="64" rx="10" fill="#FFFFFF" stroke="#CFC9BC" stroke-width="2"/><text x="378" y="110" text-anchor="middle" font-family="Noto Sans CJK SC, sans-serif" font-size="15" fill="#5C574C">它自己的 pip</text><rect x="556" y="60" width="150" height="88" rx="10" fill="#FFFFFF" stroke="#A9C7B7" stroke-width="2"/><text x="631" y="96" text-anchor="middle" font-family="Noto Sans CJK SC, sans-serif" font-size="13" fill="#5C574C">site-packages</text><text x="631" y="120" text-anchor="middle" font-family="Noto Sans CJK SC, sans-serif" font-size="13" fill="#2E7D5B">装对了</text><path d="M198 104 H300" fill="none" stroke="#2E7D5B" stroke-width="2.5"/><path d="M456 104 H556" fill="none" stroke="#2E7D5B" stroke-width="2.5"/><g><animate attributeName="opacity" values="0;1;1;0" keyTimes="0;0.2;0.85;1" dur="2.6s" repeatCount="indefinite"/><circle r="6" fill="#2E7D5B"><animateMotion dur="2.6s" repeatCount="indefinite"><mpath href="#chainPath"/></animateMotion></circle></g><g><animate attributeName="opacity" values="0;1;1;0" keyTimes="0;0.2;0.85;1" dur="2.6s" begin="0.5s" repeatCount="indefinite"/><circle r="6" fill="#2E7D5B"><animateMotion dur="2.6s" begin="0.5s" repeatCount="indefinite"><mpath href="#chainPath2"/></animateMotion></circle></g><rect x="60" y="164" width="200" height="64" rx="10" fill="#FFFFFF" stroke="#D8A9A2" stroke-width="2"/><text x="160" y="202" text-anchor="middle" font-family="Noto Sans CJK SC, sans-serif" font-size="14" fill="#5C574C">裸 pip</text><path d="M198 196 H260 Q300 196 300 172" fill="none" stroke="#C9C3B6" stroke-width="2" stroke-dasharray="5 6"/><text x="430" y="200" text-anchor="start" font-family="Noto Sans CJK SC, sans-serif" font-size="13" fill="#C0392B">可能跟到别的 Python 上</text><text x="129" y="252" text-anchor="middle" font-family="Noto Sans CJK SC, sans-serif" font-size="12" fill="#9A9488">带上 -m，链条才对得上</text></svg>

*动画示意：`python3 -m pip` 一路用同一套 Python。裸 `pip` 从哪条路走，要看它的第一行。*

## 第四步：装完马上验一遍

装完别急着往下写代码。先确认包落对了地方。

```bash
python3 -m pip show requests
```

找到了，它会打印版本和位置。

```
$ ./env-b/bin/python -m pip show requests
Name: requests
Version: 2.34.2
```

换个还没装的环境再问一次，它会直说没有。

```
$ ./env-c/bin/python -m pip show requests
WARNING: Package(s) not found: requests
```

这句 `WARNING` 说明这个 Python 里还没有这个包。剩下只差装一次。

<svg viewBox="0 0 760 240" width="100%" role="img" aria-label="动画示意：修好之前终端显示红色报错，修好之后同一个脚本返回 200"><rect x="0.5" y="0.5" width="759" height="239" rx="16" fill="#FBF9F5" stroke="#E6E2DA"/><rect x="44" y="44" width="316" height="152" rx="10" fill="#FFFFFF" stroke="#D8A9A2" stroke-width="2"/><text x="64" y="76" font-family="Noto Sans CJK SC, sans-serif" font-size="13" fill="#9A9488">装包之前</text><text x="64" y="110" font-family="Fira Code, monospace" font-size="13" fill="#C0392B">ModuleNotFoundError</text><text x="64" y="136" font-family="Fira Code, monospace" font-size="13" fill="#C0392B">No module named 'requests'</text><text x="64" y="172" font-family="Noto Sans CJK SC, sans-serif" font-size="12" fill="#9A9488">脚本跑不动</text><line x1="374" y1="120" x2="416" y2="120" stroke="#8A8578" stroke-width="2.5"/><path d="M406 112 L418 120 L406 128" fill="none" stroke="#8A8578" stroke-width="2.5" stroke-linecap="round"/><rect x="430" y="44" width="286" height="152" rx="10" fill="#FFFFFF" stroke="#A9C7B7" stroke-width="2"/><text x="450" y="76" font-family="Noto Sans CJK SC, sans-serif" font-size="13" fill="#9A9488">装包之后</text><g><animate attributeName="opacity" values="0;0;1;1" keyTimes="0;0.35;0.5;1" dur="4s" repeatCount="indefinite"/><text x="450" y="110" font-family="Fira Code, monospace" font-size="13" fill="#2E7D5B">$ python check.py</text><text x="450" y="136" font-family="Fira Code, monospace" font-size="13" fill="#2E7D5B">拿到页面，状态码 200</text><text x="450" y="172" font-family="Noto Sans CJK SC, sans-serif" font-size="12" fill="#9A9488">代码一行没改</text></g><g><animate attributeName="opacity" values="1;1;0;0" keyTimes="0;0.35;0.5;1" dur="4s" repeatCount="indefinite"/><text x="450" y="110" font-family="Noto Sans CJK SC, sans-serif" font-size="13" fill="#9A9488">还在等装包</text></g></svg>

*动画示意：同一份脚本，换对 Python 装包，输出从红字变成 200。*

## 编辑器里选错解释器，症状一样

VS Code 右下角显示着当前的 Python 版本。点它，它会列出这台机器上的解释器。你选中带 `env` 的那个，终端里的 Python 才和编辑器一致。

PyCharm 在设置里找「Python 解释器」。选项目目录下的虚拟环境就行。

选完记得关掉旧终端。旧终端还记着之前那个 Python。

## 三条命令带走

| 要查的内容 | 命令 | 看的结果 |
| --- | --- | --- |
| 正在运行的 Python | `python3 -c "import sys; print(sys.executable)"` | 打印出来的路径 |
| 包所在的目录 | `python3 -c "import 包名; print(包名.__file__)"` | 打印出来的路径，报错就是没装 |
| pip 归属的 Python | `python3 -m pip -V` | `from` 后面的目录 |

装包的时候，让 `python` 和 `pip` 出自同一套环境。这一条能省掉大半的「明明装好了」。

<svg viewBox="0 0 760 210" width="100%" role="img" aria-label="动画示意：三步排查依次亮起，谁在跑、装在哪、用同一个装"><rect x="0.5" y="0.5" width="759" height="209" rx="16" fill="#FBF9F5" stroke="#E6E2DA"/><rect x="40" y="58" width="212" height="94" rx="10" fill="#FFFFFF" stroke="#CFC9BC" stroke-width="2"/><text x="146" y="88" text-anchor="middle" font-family="Noto Sans CJK SC, sans-serif" font-size="13" fill="#9A9488">第一步</text><text x="146" y="114" text-anchor="middle" font-family="Noto Sans CJK SC, sans-serif" font-size="15" fill="#5C574C">谁在跑脚本</text><text x="146" y="138" text-anchor="middle" font-family="Noto Sans CJK SC, sans-serif" font-size="12" fill="#9A9488">sys.executable</text><rect x="274" y="58" width="212" height="94" rx="10" fill="#FFFFFF" stroke="#CFC9BC" stroke-width="2"/><text x="380" y="88" text-anchor="middle" font-family="Noto Sans CJK SC, sans-serif" font-size="13" fill="#9A9488">第二步</text><text x="380" y="114" text-anchor="middle" font-family="Noto Sans CJK SC, sans-serif" font-size="15" fill="#5C574C">包装在哪里</text><text x="380" y="138" text-anchor="middle" font-family="Noto Sans CJK SC, sans-serif" font-size="12" fill="#9A9488">&#95;&#95;file&#95;&#95;</text><rect x="508" y="58" width="212" height="94" rx="10" fill="#FFFFFF" stroke="#CFC9BC" stroke-width="2"/><text x="614" y="88" text-anchor="middle" font-family="Noto Sans CJK SC, sans-serif" font-size="13" fill="#9A9488">第三步</text><text x="614" y="114" text-anchor="middle" font-family="Noto Sans CJK SC, sans-serif" font-size="15" fill="#5C574C">用同一套装</text><text x="614" y="138" text-anchor="middle" font-family="Noto Sans CJK SC, sans-serif" font-size="12" fill="#9A9488">python -m pip</text><circle cx="41" cy="105" r="5" fill="#2E7D5B"><animate attributeName="opacity" values="0.2;1;0.2" dur="3.6s" repeatCount="indefinite"/></circle><circle cx="275" cy="105" r="5" fill="#2E7D5B"><animate attributeName="opacity" values="0.2;1;0.2" dur="3.6s" begin="1.2s" repeatCount="indefinite"/></circle><circle cx="509" cy="105" r="5" fill="#2E7D5B"><animate attributeName="opacity" values="0.2;1;0.2" dur="3.6s" begin="2.4s" repeatCount="indefinite"/></circle><text x="380" y="186" text-anchor="middle" font-family="Noto Sans CJK SC, sans-serif" font-size="12" fill="#9A9488">三步走完，红字就剩不下几种可能</text></svg>

*动画示意：按这个顺序查，每一步都有能直接看见的结果。*

## 收尾

`ModuleNotFoundError` 出现时，先别急着重装。你先看清两件事：谁在跑脚本，包装进了哪个文件夹。

两边一对，答案就出来了。

要是这篇帮你止住了一次抓狂，点个赞。下一篇想看哪个报错，我在评论区等你的原文。

关注我，看懂更多AI背后的秘密

## 参考来源

- [Python 文档 · venv：创建虚拟环境](https://docs.python.org/3/library/venv.html)
- [Python 文档 · site：包的搜索路径](https://docs.python.org/3/library/site.html)
- [pip 文档 · 用户指南](https://pip.pypa.io/en/stable/user_guide/)
- 本机实测：Python 3.12.3、pip 26.3，命令输出见正文
