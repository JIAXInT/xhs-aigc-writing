# 去AI味开源方案（候选）

> 用于参考或二次改写，按需要集成。

## 高赞/成熟
- **blader/humanizer**（Claude Code skill）
  - 基于 Wikipedia “Signs of AI writing” 清理 AI 痕迹
  - 适合做“二次清理 + 审计”流程

## 实用工具
- **conorbronsdon/avoid-ai-writing**（Claude Code skill）
  - 识别 AI-isms 并解释原因，二次审计

- **DadaNanjesha/AI-Text-Humanizer-App**（Streamlit）
  - 适合学术/正式文本，规则+同义替换

- **Firdavs-coder/ai_humanizer**（Streamlit + phi3）
  - 提供 humanize + AI detection tab

## 说明
- 如果只需要“更像人”，优先用：**规则改写 + AI-isms 清理**
- 如果要规模化，可把以上工具接入批处理
