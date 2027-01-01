---
title: "If"
published: 2026-04-08
category: "Python学习"
lang: "zh"
draft: false
tags:
  - "Python"
  - "编程基础"
series: "Python"
description: "如果声明 安 if 语句用于测试真值条件: 如果条件评估为 True , 代码在 if 部分已执行。 如果条件评估为 False , 代码被跳过。 py i…"
legacyNote: true
---

## [#](https://www.codedex.io/python/12-grades#if-statement) 如果声明

安 `if` 语句用于测试真值条件:

- 如果条件评估为 `True`, 代码在 `if` 部分已执行。
- 如果条件评估为 `False`, 代码被跳过。

```py
if condition:
  # code inside
```

例如,如果 `grade` 变量大于 60:

```py
if grade > 60:
  print('You passed!')
```

代码“内部” `if` 语句必须缩进（最好是 2 个空格）。

## [#](https://www.codedex.io/python/12-grades#else) 否则

安 `else` 子句可以选择性地添加到 a 中 `if` 陈述。

- 如果条件评估为 `True`, 代码在 `if` 部分已执行。
- 如果条件评估为 `False`, 代码在 `else` 部分已执行。

```py
if grade > 60:
  print('You passed.')
else:
  print('You failed.')
```

代码“内部” `else` 条款也必须缩进。

