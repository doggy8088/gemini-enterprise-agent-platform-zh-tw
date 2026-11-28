---
title: "LoRA 與 QLoRA"
original_title: "LoRA QLoRA"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/model-garden/lora-qlora"
lastmod: "2026-11-20T00:24:58+00:00"
---

本頁提供在 Gemini Enterprise Agent Platform 上使用 [Low-Rank Adaptation of Large Language Models (LoRA)](https://arxiv.org/abs/2106.09685) 及其更節省記憶體的版本 [QLoRA](https://arxiv.org/abs/2305.14314) 調校大型語言模型（LLM）的設定建議。

## 調校建議

下表彙整了使用 LoRA 或 QLoRA 調校 LLM 的建議：

| Specification | Recommended | Details |
|---|---|---|
| GPU memory efficiency | QLoRA | QLoRA 的 GPU 記憶體尖峰用量比 LoRA 約少 75%。 |
| Speed | LoRA | 就調校速度而言，LoRA 比 QLoRA 約快 66%。 |
| Cost efficiency | LoRA | 雖然兩種方法的成本都相對低廉，LoRA 的成本比 QLoRA 最多低 40%。 |
| Higher max sequence length | QLoRA | 較高的最大序列長度會增加 GPU 記憶體消耗。QLoRA 使用的 GPU 記憶體較少，因此能支援更高的最大序列長度。 |
| Accuracy improvement | Same | 兩種方法提供的準確率提升幅度相近。 |
| Higher batch size | QLoRA | QLoRA 支援高得多的批次大小。例如，以下是在下列 GPU 上調校 openLLaMA-7B 的批次大小建議： - 1 x A100 40G： - LoRA：建議批次大小為 2。 - QLoRA：建議批次大小為 24。 - 1 x L4： - LoRA：批次大小為 1 會因記憶體不足錯誤（OOM）而失敗。 - QLoRA：建議批次大小為 12。 - 1 x V100： - LoRA：批次大小為 1 會因記憶體不足錯誤（OOM）而失敗。 - QLoRA：建議批次大小為 8。 |

<br />
