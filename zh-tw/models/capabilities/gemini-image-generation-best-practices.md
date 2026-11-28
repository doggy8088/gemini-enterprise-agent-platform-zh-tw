---
title: "Gemini 圖像生成最佳做法"
original_title: "Gemini Image Generation Best Practices"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/gemini-image-generation-best-practices"
lastmod: "2026-11-20T00:25:09+00:00"
---

若要改善圖像生成結果，請遵循下列最佳做法：

- **具體明確：** 細節越多，您能掌控的程度就越高。例如，與其只說
  "fantasy armor"，不如試著寫「ornate elven plate armor, etched with silver leaf
  patterns, with a high collar and pauldrons shaped like falcon wings」。

- **提供背景與意圖：** 說明圖像的用途，幫助模型理解脈絡。例如，「Create a logo for a high-end,
  minimalist skincare brand」的效果會比「Create a logo」更好。

- **反覆迭代與調整：** 不要期待第一次嘗試就能得到完美的圖像。
  使用後續提示詞進行小幅修改，例如「Make the lighting
  warmer」或「Change the character's expression to be more serious」。

- **使用逐步指示：** 對於複雜場景，將您的請求拆解為多個步驟。例如：「First, create a background of a serene, misty
  forest at dawn. Then, in the foreground, add a moss-covered ancient stone
  altar. Finally, place a single, glowing sword on top of the altar.」

- **描述您想要的內容，而非不想要的內容：** 與其說「no cars」，
  不如以正面的方式描述場景，例如「an empty, deserted street with no
  signs of traffic」。

- **掌控鏡頭：** 引導鏡頭視角。使用攝影與
  電影相關術語來描述構圖，例如「wide-angle shot」、
  「macro shot」或「low-angle perspective」。

- **以提示詞要求圖像：** 使用「create
  an image of」或「generate an image of」等措辭來描述意圖。否則，多模態模型
  可能會以文字而非圖像回應。

- **傳遞 [Thought Signatures](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/thinking/thought-signatures.md.txt)：** 使用
  Gemini 時，建議您在多輪圖像建立與編輯過程中，將 thought signatures
  傳回給模型。這能讓您
  在多次互動之間保留推理脈絡。與使用 Gemini 進行多輪圖像編輯相關的程式碼範例，請參閱 [Example
  of multi-turn image editing using thought
  signatures](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/thinking/thought-signatures#multi-turn-image-editing)。

## 後續步驟

如要進一步瞭解 Gemini 圖像
生成，請參閱下列連結：

- [使用
  Gemini 產生圖像](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/image-generation)

- [使用
  Gemini 編輯圖像](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/gemini-edit-images)

- [Gemini 圖像生成
  限制](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/gemini-image-generation-limitations)

- [Gemini 圖像生成與負責任 AI](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/gemini-image-responsible-ai.md.txt)
