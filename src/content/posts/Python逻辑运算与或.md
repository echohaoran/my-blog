---
title: "逻辑运算(与,或)"
published: 2026-04-08
category: "Python学习"
lang: "zh"
draft: false
tags:
  - "Python"
  - "编程基础"
series: "Python"
description: "逻辑运算符 我们还应该学习的一件事是逻辑运算符。 逻辑运算符 , 也称为布尔运算符,结合并评估两个条件。他们是 and , or , 和 not 运营商: …"
legacyNote: true
---

## [#](https://www.codedex.io/python/15-the-cyclone#logical-operators) 逻辑运算符

我们还应该学习的一件事是逻辑运算符。

**逻辑运算符**, 也称为布尔运算符,结合并评估两个条件。他们是 `and`, `or`, 和 `not` 运营商:

- `and` 返回 `True` 如果两个条件都是 `True`, 并返回 `False` 否则。
- `or` 返回 `True` 如果至少一个条件是 `True`, 和 `False` 否则。
- `not` 返回 `True` 如果条件是 `False`, 反之亦然。

以下是一些示例:

```py
if hunger > 4 and anger > 1:
  print('Hangry')
```

如果 `hunger` 变量大于 4 _和_ 的 `anger` 变量大于1,则程序打印“Hangry”。

```py
if coffee > 0 or bubble_tea > 0:
  print('😊')
```

如果 `coffee` 变量大于 0 _或者_ 的 `bubble_tea` 变量大于 0,则程序会打印笑脸。

```py
if not tired:
  print('Time to code!')
```

如果 `tired` 变量是 _不是_ `True`, 然后程序打印“是时候编码了！”

所以你可能想知道: `and` 和 `or` 非常相似,我怎么记得两者之间的区别？让我们以表格形式将其分解:

|一个|溴|A和B|A或B|
|---|---|---|---|
|`False`|`False`|`False`|`False`|
|`False`|`True`|`False`|`True`|
|`True`|`False`|`False`|`True`|
|`True`|`True`|`True`|`True`|