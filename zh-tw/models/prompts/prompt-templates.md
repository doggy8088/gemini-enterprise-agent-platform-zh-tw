---
title: "提示詞範本"
original_title: "Prompt templates"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/prompts/prompt-templates"
lastmod: "2026-11-20T00:25:30+00:00"
---

本文說明如何使用提示詞範本。提示詞範本是一種含有可替換變數的提示詞。提示詞範本讓您能測試不同的提示詞格式搭配不同提示詞資料時的表現，無須逐一撰寫多個獨立的提示詞。

提示詞範本變數必須符合下列要求：

- 變數必須以大括號包住。
- 變數名稱不得包含空格。

舉例來說，請看以下提示詞與其對應的系統指示：

- **系統指示**：簡潔地回答問題。
- **提示詞**：
  - Do coyotes eat berries?
  - Do eagles swim?
  - Do squirrels dig holes?

對應的提示詞範本會類似如下：

- **提示詞範本**：`Do {animal_name} {animal_activity}?`
- **變數替換**：

  | `animal_name` 替換值 | `animal_activity` 替換值 |
  |---|---|
  | Coyotes | eat berries |
  | Eagles | swim |
  | Squirrels | dig holes |

## 限制

- 系統指示不支援作為提示詞範本中的可替換變數。
- 提示詞範本不支援多模態提示詞。

## 後續步驟

- 在 [Agent Studio](https://console.cloud.google.com/agent-platform/studio/multimodal;mode=prompt) 中開始撰寫提示詞。
- 進一步瞭解[提示詞策略](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/prompts/prompt-design-strategies.md.txt)。
- 瞭解[負責任 AI 最佳做法與 Agent Platform 的安全篩選器](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/responsible-ai.md.txt)。
