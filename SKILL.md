---
name: xhs-aigc-writing
description: 小红书 AIGC/教程/副业方向内容生成与合规优化。用于生成标题/正文/教程结构、敏感词检测、去AI味改写与输出可发布笔记/报告。触发示例："写小红书教程"、"副业笔记"、"AIGC种草"、"违禁词检查"、"去AI味优化"。
---

# 小红书 AIGC/教程/副业写作与合规优化

## Quick workflow
1) **收集输入**：主题/受众/场景/步骤/成本/周期/结果/禁用词。
2) **选模板**：`references/templates.md`。
3) **生成初稿**：优先信息密度与可操作性。
4) **敏感词检测**：`python scripts/check_sensitive.py --text-file <file> --format md`
5) **去AI味**：
   - 先按 `references/style_de_ai.md`
   - 再按 `references/deai_pipeline.md`
   - 运行：`python scripts/check_aiisms.py --text-file <file> --format md`
6) **交付**：标题清单 + 正文 + 话题/标签 + 检测报告。

## Output checklist
- 标题 6–10 个（至少 2 个数字型、2 个场景型）
- 正文含分段/小标题/emoji（不过度）
- 话题/标签 5–8 个
- 报告：命中词 + 替换建议

## Guardrails
- 避免绝对化/收益承诺/医疗金融教育违规承诺
- 明确“个人体验/仅供参考/因人而异”
- 教程类强调“步骤 + 细节 + 可复现”
- 副业类必须交代投入/周期/风险

## References & scripts
- 模板：`references/templates.md`
- 口语化指南：`references/style_de_ai.md`
- 去AI味流程：`references/deai_pipeline.md`
- AI-isms 词库：`references/aiisms.json`
- 敏感词库：`references/wordlist_base.json`
- 开源方案：`references/opensource.md`
