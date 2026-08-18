# AI 新闻修订审查 — 2026-08-18

## 修订范围

- 国内稿：`src/content/posts/2026-08-18-china-ai-models-five-releases-silicon-valley-switch.md`
- 国际稿：`src/content/posts/2026-08-18-openai-gpt56-sol-ultrafast-cerebras.md`
- 研究记录：`docs/ai-news-research-20260818.md`

## 内容修订

- 国内稿不再把 OpenRouter 调用量解释为硅谷企业整体迁移，也不再引用无法从斯坦福官方材料核验的 2026 报告结论。
- 国际稿保留 OpenAI/Cerebras 早期预览、最高每秒 750 Token、44 GB SRAM 和有限预览等一手来源可支持的信息；删除“比 Standard 快 14 倍”、股价涨幅、750 MW 协议和推测性定价策略。
- 标题、摘要、正文、Markdown 图片 alt 和 frontmatter 均使用真实 UTF-8 文本。

## 图片修订

- 当前环境已验证并使用 Codex 内置 OpenAI 图像生成入口。
- 新图：`public/images/ai-news-20260818/china-models-codex.png`
- 新图：`public/images/ai-news-20260818/openai-ultrafast-codex.png`
- 两篇文章的封面与正文均只引用上述新图。
- 原 Agnes 图片仍作为未引用的历史资产留在仓库中，未伪装成 Codex/OpenAI 产物；后续不得重新引用。未执行远端图片上传。

## 禁止操作确认

本次修订未执行微信发布或草稿更新、R2/其他远端上传、`git commit` 或 `git push`。

## 验证

最终命令结果记录在 `/tmp/codex-news-repair-report.md`。
