---
title: "Gemini Embedding 2"
original_title: "Gemini Embedding 2"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/embedding-2"
lastmod: "2026-11-24T17:58:53+00:00"
---

Gemini Embedding 2 是 Google 的嵌入生成模型，非常
適合複雜的檢索與分析任務。

Gemini Embedding 2 接受多模態輸入，生成
3072 維向量。它接受圖片、文字、文件、音訊與影片
輸入，並將生成的向量語意對映到統一的語意
空間。如此一來，您就能執行各類任務，例如依據文字描述搜尋
圖片。

Gemini Embedding 2 導入了多項功能，以最佳化
嵌入品質與彈性：

- **自訂任務指令：** 透過指定任務指令（例如
  `task:code retrieval` 或 `task:search result`），針對預期的關係最佳化嵌入，為
  特定目標檢索更準確的結果。

- **可調整的結果大小：** 模型預設生成 3072 維浮點
  向量。不過，您可以指定 `output_dimensionality` 參數，
  取得維度較小的輸出。

- **文件 OCR：** 讀取文件輸入中的 OCR。

- **音軌擷取：** 從影片輸入中擷取音軌，
  並與影片影格交錯排列。

如要進一步瞭解如何使用 Gemini Embedding 2，請參閱 [取得
多模態嵌入](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/embeddings/get-multimodal-embeddings)。


[定價](https://cloud.google.com/gemini-enterprise-agent-platform/generative-ai/pricing)

| 模型 ID | `gemini-embedding-2` ||
| 模態 | 文字 僅輸入 圖片 僅輸入 音訊 僅輸入 影片 僅輸入 嵌入 僅供輸出 ||
| Token 限制 | 輸入 token 上限 | 8,192 |
| Token 限制 | 輸出 token 上限 | N/A |
| 輸出維度 | 最多 3,072（支援 MRL） ||
| 序列長度上限 | 8,192 個 token ||
| 使用選項 | - [Provisioned Throughput](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/provisioned-throughput.md.txt) 不支援 - [批次推論](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/embeddings/batch-prediction-genai-embeddings.md.txt) 支援 - [Pay-as-you-go](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/deploy/consumption-options.md.txt) 支援 Standard PayGo - [固定配額](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/quotas.md.txt) 不支援 ||
| 技術規格 | **文字** | - 輸入 token 上限：8,192 - 每個提示詞的檔案數量上限：1 - 每個檔案的頁數上限（PDF）：6 - 每個檔案的大小上限：N/A - 掃描 PDF 的 OCR：預設不使用 - 支援的 MIME 類型：`text/plain`、`application/pdf` |
| 技術規格 |
| 技術規格 |
| 技術規格 |
|---|---|---|
| **圖片** | - 每個提示詞的圖片數量上限：6 - 內嵌資料或透過主控台直接上傳的每個檔案大小上限：無限制 - 來自 Google Cloud Storage 的每個檔案大小上限：無限制 - 每個提示詞的輸出圖片數量上限：N/A - 支援的 MIME 類型：`image/png`、`image/jpeg`、`image/webp`、`image/bmp`、`image/heic`、`image/heif`、`image/avif` |
| **影片** | - 影片長度上限（含音訊）：80 秒 - 影片長度上限（不含音訊）：120 秒 - 每個提示詞的影片數量上限：1 - 支援的 MIME 類型：`video/mpeg`、`video/mp4` |
| **音訊** | - 每個提示詞的音訊長度上限：180 秒 - 每個提示詞的音訊檔案數量上限：1 - 支援的 MIME 類型：`audio/mp3`、`audio/wav` |
