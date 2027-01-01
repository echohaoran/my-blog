---
title: "random随机数"
published: 2026-04-08
category: "Python学习"
lang: "zh"
draft: false
tags:
  - "Python"
  - "编程基础"
series: "Python"
description: "随机的 在 Python 中,模块是 。py 包含可在另一个 Python 程序中导入的 Python 代码的文件。Python 标准库包含我们可以使用的 …"
legacyNote: true
---

## [#](https://www.codedex.io/python/14-magic-8-ball#random) 随机的

在 Python 中,模块是 **。py** 包含可在另一个 Python 程序中导入的 Python 代码的文件。Python 标准库包含我们可以使用的 200 多个模块。

我们可以使用 `.randint()` 来自模块的函数 `random` 从某个范围生成一个随机数。

但首先,让我们导入这个模块,以便我们可以使用它的功能。

```py
import random
```

接下来,我们将创建一个变量来存储随机生成的值。声明一个称为的变量 `num`, 并将其分配给函数调用:

```py
num = random.randint(1, 9)
```

这将生成 1 到 9 之间的随机数（包括两者）。

代码合起来如下:

```py
import random

num = random.randint(1, 9)

print(num)
```

尝试运行此代码！☝️

每次运行时输出应该不同:2、8、5、9、2、1、3……
