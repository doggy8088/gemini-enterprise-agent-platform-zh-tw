---
title: "準備資料"
original_title: "Prepare Data"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/tuning/supervised-tuning/prepare-data"
lastmod: "2026-11-20T00:24:58+00:00"
---

本文件說明如何為 Gemini 模型定義監督式微調資料集。你可以微調 [text](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/tuning/text.md.txt)、
[image](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/tuning/image.md.txt)、
[audio](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/tuning/audio.md.txt)、
[video](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/tuning/video.md.txt) 與
[document](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/tuning/document.md.txt) 資料類型。

## About supervised fine-tuning datasets

監督式微調資料集用於將預先訓練的模型微調至特定任務或領域。輸入資料應與你預期模型在實際使用時會遇到的資料相似。輸出標籤應代表每個輸入的正確答案或結果。

**Training dataset**

如要微調模型，你需要提供*訓練資料集*。為了獲得最佳結果，建議你從 100 個範例開始。如有需要，你可以擴充至數千個範例。資料集的品質遠比數量重要。

**Validation dataset**

我們強烈建議你提供驗證資料集。驗證資料集有助於你衡量微調工作的成效。

**Limitations**

如需資料集的限制（例如輸入與輸出 token 上限、驗證資料集大小上限與訓練資料集檔案大小上限），請參閱 [About
supervised fine-tuning for Gemini
models](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/tuning/supervised-tuning#limitations)。

### Dataset format

我們支援下列資料格式：

- [Multimodal dataset on Gemini Enterprise Agent Platform (preview)](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/datasets.md.txt)。

- [JSON Lines](https://jsonlines.org/) (JSONL) 格式，其中每一行包含一個微調範例。
  在微調模型之前，你必須
  [將資料集上傳至 Cloud Storage 值區](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/tuning/supervised-tuning/prepare-data.md.txt#upload-datasets)。

## Dataset example for Gemini

```json
{
  "systemInstruction": {
    "role": string,
    "parts": [
      {
        "text": string
      }
    ]
  },
  "contents": [
    {
      "role": string,
      "parts": [
        {
          // Union field data can be only one of the following:
          "text": string,
          "fileData": {
            "mimeType": string,
            "fileUri": string
          }
        }
      ]
    }
  ]
}
```

### Parameters

此範例包含具有下列參數的資料：

| Parameters ||
|---|---|
| `contents` | Required: `Content` 目前與模型對話的內容。對於單輪查詢，這是單一執行個體。對於多輪查詢，這是包含對話記錄與最新請求的重複欄位。 |
| `systemInstruction` | Optional: `Content` 請參閱 [Supported models](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/tuning/supervised-tuning/use.md.txt#supported_models)。用於引導模型達到更佳效能的指示。例如「Answer as concisely as possible」或「Don't use technical terms in your response」。`text` 字串會計入 token 限制。`systemInstruction` 的 `role` 欄位會被忽略，不影響模型的效能。 > [!NOTE] > **Note:** Only `text` should be used in `parts` and content in each `part` should be in a separate paragraph. |
| `tools` | Optional. 一段程式碼，讓系統能與外部系統互動，以執行模型知識與範圍之外的動作或一組動作。請參閱 [Function calling](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/models/function-calling.md.txt)。 |

### Contents

包含訊息多部分內容的基礎結構化資料類型。

此類別由兩個主要屬性組成：`role` 與 `parts`。`role` 屬性表示產生內容的個體，而 `parts` 屬性包含多個元素，每個元素代表訊息中的一個資料區段。

| Parameters ||
|---|---|
| `role` | Optional: `string` 建立訊息的實體身分。支援下列值： - `user`：表示訊息由真人傳送，通常是使用者生成的訊息。 - `model`：表示訊息由模型生成。`model` 值用於在多輪對話期間，將模型的訊息插入對話中。對於非多輪對話，此欄位可以留空或不設定。 |
| `parts` | `part` 組成單一訊息的有序部分清單。不同部分可能有不同的 [IANA MIME types](https://www.iana.org/assignments/media-types/media-types.xml)。如需輸入的限制（例如 token 數上限或圖片數量），請參閱 [Google models](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/google-models.md.txt) 頁面上的模型規格。如要計算請求中的 token 數，請參閱 [Get token count](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/get-token-count.md.txt)。 |

### Parts

一種資料類型，包含屬於多部分 `Content` 訊息一部分的媒體。

| Parameters ||
|---|---|
| `text` | Optional: `string` 文字提示詞或程式碼片段。 |
| `fileData` | Optional: `fileData` 儲存在檔案中的資料。 |
| `functionCall` | Optional: `FunctionCall`. 它包含一個代表 `FunctionDeclaration.name` 欄位的字串，以及一個包含模型所預測函式呼叫任何參數的結構化 JSON 物件。請參閱 [Function calling](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/models/function-calling.md.txt)。 |
| `functionResponse` | Optional: `FunctionResponse`. `FunctionCall` 的結果輸出，包含一個代表 `FunctionDeclaration.name` 欄位的字串，以及一個包含函式呼叫任何輸出的結構化 JSON 物件。它會作為上下文提供給模型。請參閱 [Function calling](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/models/function-calling.md.txt)。 |

## Best practices

下列各節概述準備監督式微調資料的最佳做法。

### Maintain consistency with production data

資料集中的範例應與你預期的正式環境流量相符。如果資料集包含特定的格式、關鍵字、指示或資訊，正式環境資料也應以相同方式格式化，並包含相同的指示。

例如，如果資料集中的範例包含 `"question:"` 與
`"context:"`，正式環境流量也應格式化為包含
`"question:"` 與 `"context:"`，且順序與資料集範例中出現的順序相同。如果你排除上下文，即使資料集的某個範例中曾出現完全相同的問題，模型也無法辨識該模式。

### Upload tuning datasets to Cloud Storage

如要執行微調工作，你需要將一或多個資料集上傳至
Cloud Storage 值區。你可以
[建立新的 Cloud Storage 值區](https://docs.cloud.google.com/storage/docs/creating-buckets.md.txt#create_a_new_bucket)，或使用現有的值區來儲存資料集檔案。值區的區域並不重要，但我們建議你使用與你計畫微調模型的 Google Cloud 專案相同的值區。

值區準備就緒後，將你的資料集檔案
[上傳](https://docs.cloud.google.com/storage/docs/uploading-objects.md.txt#uploading-an-object)
至該值區。

### Follow the best practice of prompt design

備妥訓練資料集並訓練好模型後，接著就是設計提示詞。在訓練資料集中遵循[提示詞設計最佳做法](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/prompts/prompt-design-strategies.md.txt)很重要，如此才能詳細描述要執行的任務，以及輸出應呈現的樣貌。

## What's next

- 選擇一個區域來[微調模型](https://docs.cloud.google.com/gemini-enterprise-agent-platform/resources/locations.md.txt)。
