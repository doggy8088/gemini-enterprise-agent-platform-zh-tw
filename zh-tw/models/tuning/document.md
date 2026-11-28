---
title: "文件"
original_title: "Document"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/tuning/document"
lastmod: "2026-11-20T00:25:30+00:00"
---

本頁提供使用監督式學習，針對文件資料微調 Gemini 模型的前置需求與詳細操作說明。

## 使用案例

微調能讓您依自身需求客製化強大的語言模型。以下列舉幾個關鍵使用案例，說明使用您自己的 PDF 集合進行微調，如何顯著提升模型成效：

- **內部知識庫**：將內部文件轉換為 AI 驅動的知識庫，即時提供答案與洞見。例如，業務代表可以立即從過往的訓練教材中取得產品規格與價格詳情。
- **研究助理**：建立能分析研究論文、文章與書籍集合的研究助理。研究氣候變遷的研究人員可以快速分析科學論文，找出海平面上升的趨勢，或評估不同減緩策略的成效。
- **法律或法規遵循**：針對法律文件微調，有助於自動化合約審查，標示潛在的不一致或風險區域，讓法律專業人員能專注於更高層次的工作，同時確保遵循法規。
- **自動化報告產生**：自動分析複雜的財務報告，擷取關鍵績效指標，並為利害關係人產生摘要。相較於人工分析，這能節省時間並降低錯誤風險。
- **內容摘要與分析**：摘要冗長的 PDF 文件、擷取關鍵洞見並分析趨勢。例如，市場研究團隊可以分析大量顧客問卷，找出關鍵主題與情緒傾向。
- **文件比對與版本控制**：比對文件的不同版本，找出變更並追蹤修訂歷程。這在多位作者共同參與一份文件的協作環境中特別實用。

## 限制

在資料集中納入 PDF 時，有以下限制：

- **每個範例的 PDF 頁數上限**：300
- **每個範例的 PDF 檔案數上限**：4
- **PDF 檔案大小上限**：20MB

如要進一步瞭解文件理解的需求，請參閱[文件理解](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/document-understanding.md.txt#document-requirements)。

## 資料集格式

資料集的 `fileUri` 可以是 Cloud Storage 值區中檔案的 URI，也可以是公開可用的 HTTP 或 HTTPS 網址。

如要查看通用格式範例，請參閱 [Gemini 資料集範例](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/tuning/supervised-tuning/prepare-data.md.txt#dataset-example)。

以下是一個文件資料集的範例。

```json
{
  "contents": [
    {
      "role": "user",
      "parts": [
        {
          "fileData": {
            "mimeType": "application/pdf",
            "fileUri": "gs://cloud-samples-data/generative-ai/pdf/2403.05530.pdf"
            }
        },
        {
          "text": "You are a very professional document summarization specialist. Please summarize the given document."
        }
      ]
    },
    {
      "role": "model",
      "parts": [
        {
          "text": "The report introduces Gemini 2.0 Flash, a multimodal AI model developed by Google DeepMind. The report positions Gemini 2.0 Flash as a significant advancement in multimodal AI, pushing the boundaries of long-context understanding and opening new avenues for future research and applications."
        }
      ]
    }
  ]
}
```

（僅限 Gemini 3 及後續模型）自 Gemini 3 模型起，您也可以[為個別媒體 `Part` 設定媒體解析度](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/start/get-started-with-gemini-3.md.txt#media-resolution-by-part)。如此一來，您可以在資料集中混合不同的解析度（例如，為某個項目設定 `MEDIA_RESOLUTION_HIGH`，為另一個項目設定 `MEDIA_RESOLUTION_LOW`）。

`Part` 層級的媒體解析度設定優先於全域設定。

如果您未為特定媒體指定媒體 `Part`，預設值會與服務端的預設值相同。如要進一步瞭解 Part 層級解析度及其對應的 token 數量，請參閱[媒體解析度](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/start/get-started-with-gemini-3#media-resolution)。

以下範例資料集同時在 `Part` 層級與全域層級設定媒體解析度：

```json
{
  "contents": [
    {
      "role": "user",
      "parts": [
        {
          "fileData": {
            "mimeType": "application/pdf",
            "fileUri": "gs://cloud-samples-data/generative-ai/pdf/2403.05530.pdf"
          }
        },
        {
          "fileData": {
            "mimeType": "application/pdf",
            "fileUri": "gs://<path to another PDF>"
          },
          "mediaResolution": {
            "level": "MEDIA_RESOLUTION_HIGH"
          }
        },
        {
          "text": "Describe these documents in detail."
        }
      ]
    },
    {
      "role": "model",
      "parts": [
        {
          "text": "PDF 1 is low resolution while PDF 2 is sharp and clear"
        }
      ]
    }
  ],
  "generationConfig": {
    "mediaResolution": "MEDIA_RESOLUTION_LOW"
  }
}
```

## 後續步驟

- 如要進一步瞭解 Gemini 模型的文件理解能力，請參閱[文件理解](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/document-understanding.md.txt)總覽。
- 如要開始微調，請參閱[使用監督式微調來微調 Gemini 模型](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/tuning/supervised-tuning/use.md.txt)
