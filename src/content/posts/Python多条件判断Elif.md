---
title: "Elif"
published: 2026-04-08
category: "Python学习"
lang: "zh"
draft: false
tags:
  - "Python"
  - "编程基础"
series: "Python"
description: "一个或多个 elif 语句(“else if”的缩写）可以选择性地添加到 if 和 else 提供额外的条件来检查。有时两个根本不够。 py if grad…"
legacyNote: true
---

一个或多个 `elif` 语句(“else if”的缩写）可以选择性地添加到 `if` 和 `else` 提供额外的条件来检查。有时两个根本不够。

```py
if grade > 90:
  print('A')
elif grade > 80:
  print('B')
elif grade > 70:
  print('C')
elif grade > 60:
  print('D')
else:
  print('F')
```

**注:** 这些选项中只有其中一个会执行。