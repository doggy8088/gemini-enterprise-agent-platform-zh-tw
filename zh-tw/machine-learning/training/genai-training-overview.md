---
title: "生成式 AI 訓練總覽"
original_title: "GenAI Training Overview"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/genai-training-overview"
lastmod: "2026-11-20T00:25:16+00:00"
---
生成式 AI 通常仰賴以大量資料預先訓練的大規模機器學習 (ML) 模型。這些模型稱為基礎模型，可作為各種任務的基礎。您可以使用 Agent Platform 以多種方式自訂基礎模型：

- 微調：微調是指提供模型與所選下游任務相關的特定範例訓練資料集。

  - [監督式微調](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/tuning.md.txt#how-tuning-works)：這種技術會使用標記範例來微調模型。每個範例會示範在推論期間，針對特定輸入所選擇的輸出。監督式微調適用於預期輸出不會過於複雜、且可以明確定義的任務，例如分類、情感分析、實體擷取、較不複雜內容的摘要，以及產生特定領域查詢。您可以使用監督式學習，針對文字、圖片、音訊和文件資料類型進行微調。
  - 人類回饋強化學習 (RLHF) 微調：當所選模型的輸出較為複雜時，適合使用這種方法。RLHF 微調適用於不容易透過監督式微調加以區分的目標，例如問答、複雜內容的摘要，以及創意內容產生。
- 蒸餾：蒸餾通常是指訓練較小的「學生」模型，以模仿較大、能力較強的「教師」模型的行為。

- 轉接器模型訓練：這是指訓練較小的轉接器模型（或層），使其與基礎模型搭配運作，以提升在專門任務上的效能。原始基礎模型的參數通常會保持凍結，在訓練期間只會更新轉接器的權重。

- 接地：雖然接地不是一種訓練方法，但卻是確保生成式 AI 輸出可靠性的關鍵環節。[接地](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/grounding/overview.md.txt)是指將模型的輸出連結到可驗證的資訊來源，以降低產生虛構內容的可能性。這通常是指在推論期間，讓模型能夠存取特定的資料來源。

## 後續步驟

- [Agent Platform 上的生成式 AI 總覽](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models.md.txt)
