---
title: "準備資料"
original_title: "Prepare Data"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/tuning/translation/prepare-data"
lastmod: "2026-11-20T00:24:58+00:00"
---

本文件說明如何為 Translation LLM
模型定義監督式微調資料集。您可以調整文字資料類型。

## 關於監督式微調資料集

監督式微調資料集用於將預先訓練的模型微調至特定領域。輸入資料應與您預期模型在實際使用時會遇到的資料相似。輸出標籤應代表每個輸入的正確答案或結果。

**訓練資料集**

如要調整模型，您需要提供*訓練資料集*。為獲得最佳結果，建議您從 100 個範例開始。如有需要，可以擴增至數千個範例。資料集的品質遠比數量重要。

限制：

- 每個範例的輸入與輸出 token 上限：1,000
- 訓練資料集檔案大小上限：JSONL 最高 1GB。

**驗證資料集**

強烈建議您提供驗證資料集。驗證資料集可協助您衡量調整工作的成效。

限制：

- 每個範例的輸入與輸出 token 上限：1,000
- 驗證資料集的範例數量上限：1024
- 訓練資料集檔案大小上限：JSONL 最高 1GB。

### 資料集格式

您的模型調整資料集必須採用 [JSON Lines](https://jsonlines.org/) (JSONL) 格式，其中每一行包含一個調整範例。
在調整模型之前，您必須
[將資料集上傳至 Cloud Storage 值區](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/tuning/translation/prepare-data.md.txt#upload-datasets)。請務必上傳至 us-central1。

```javascript
{
  "contents": [
    {
      "role": string,
      "parts": [
        {
          "text": string,
        }
      ]
    }
  ]
}
```

### 參數

此範例包含具有下列參數的資料：

| Parameters ||
|---|---|
| `contents` | Required: `Content` 目前與模型對話的內容。對於單輪查詢，這是單一執行個體。 |

## `translation-llm-002` 的資料集範例

```javascript
{
  "contents": [
    {
      "role": "user",
      "parts": [
        {
          "text": "English: Hello. Spanish:",
        }
      ]
    }
    {
      "role": "model"",
      "parts": [
        {
          "text": "Hola.",
        }
      ]
    }
  ]
}
```

### Contents

包含訊息多部分內容的基礎結構化資料類型。

這個類別由兩個主要屬性組成：`role` 與 `parts`。`role` 屬性表示產生內容的個體，而 `parts` 屬性包含多個元素，每個元素代表訊息中的一段資料。

| Parameters ||
|---|---|
| `role` | Optional: `string` 建立訊息的實體身分。支援下列值： - `user`：表示訊息由真人傳送，通常是使用者產生的訊息。 - `model`：表示訊息由模型產生。 |
| `parts` | `part` 組成單一訊息的排序部分清單。如需瞭解輸入的限制（例如 token 數量上限或圖片數量），請參閱 [Google 模型](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models.md.txt) 頁面上的模型規格。如要計算請求中的 token 數量，請參閱[取得 token 數量](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/get-token-count.md.txt)。 |

### Parts

一種資料類型，包含屬於多部分 `Content` 訊息一部分的媒體。

| Parameters ||
|---|---|
| `text` | Optional: `string` 文字提示詞或程式碼片段。 |

### 將調整資料集上傳至 Cloud Storage

如要執行調整工作，您需要將一或多個資料集上傳至
Cloud Storage 值區。您可以
[建立新的 Cloud Storage 值區](https://docs.cloud.google.com/storage/docs/creating-buckets.md.txt#create_a_new_bucket)
或使用現有的值區來儲存資料集檔案。值區的區域並不重要，但建議您使用與您計畫調整模型的同一個 Google Cloud 專案中的值區。

值區準備就緒後，
將您的資料集檔案[上傳](https://docs.cloud.google.com/storage/docs/uploading-objects.md.txt#uploading-an-object)
至該值區。

## 準備資料的筆記本範例

以下是一些 Colab 筆記本範例，可協助您開始使用。

### AutoML Translation 資料集

如果您已將 Translation 資料集上傳至 AutoML Translation，可以按照 Colab 範例將其匯出以進行調整。

|---|---|---|
| [![](https://cloud.google.com/ml-engine/images/colab-logo-32px.png) Run in Colab](https://colab.research.google.com/github/GoogleCloudPlatform/python-docs-samples/blob/cloud_translation_docs/translate/samples/notebooks/custom_translation_llm/tuning_custom_llm_translation_dataset.ipynb) | [![](https://lh3.googleusercontent.com/JmcxdQi-qOpctIvWKgPtrzZdJJK-J3sWE1RsfjZNwshCFgE_9fULcNpuXYTilIR2hjwN) Run in Colab Enterprise](https://console.cloud.google.com/agent-platform/colab/import/https:%2F%2Fraw.githubusercontent.com%2FGoogleCloudPlatform%2Fpython-docs-samples%2Fcloud_translation_docs%2Ftranslate%2Fsamples%2Fnotebooks%2Fcustom_translation_llm%2Ftuning_custom_llm_translation_dataset.ipynb) | [![](https://cloud.google.com/ml-engine/images/github-logo-32px.png) View on GitHub](https://github.com/GoogleCloudPlatform/python-docs-samples/tree/cloud_translation_docs/translate/samples/notebooks/custom_translation_llm/tuning_custom_llm_translation_dataset.ipynb) |

### 本機資料集

如果您的資料在本機是 TSV、CSV 或 TMX 格式，可以將其上傳至
Colab 進行調整。

|---|---|---|
| [![](https://cloud.google.com/ml-engine/images/colab-logo-32px.png) Run in Colab](https://colab.research.google.com/github/GoogleCloudPlatform/python-docs-samples/blob/cloud_translation_docs/translate/samples/notebooks/custom_translation_llm/tuning_custom_llm_upload_dataset.ipynb) | [![](https://lh3.googleusercontent.com/JmcxdQi-qOpctIvWKgPtrzZdJJK-J3sWE1RsfjZNwshCFgE_9fULcNpuXYTilIR2hjwN) Run in Colab Enterprise](https://console.cloud.google.com/agent-platform/colab/import/https:%2F%2Fraw.githubusercontent.com%2FGoogleCloudPlatform%2Fpython-docs-samples%2Fcloud_translation_docs%2Ftranslate%2Fsamples%2Fnotebooks%2Fcustom_translation_llm%2Ftuning_custom_llm_upload_dataset.ipynb) | [![](https://cloud.google.com/ml-engine/images/github-logo-32px.png) View on GitHub](https://github.com/GoogleCloudPlatform/python-docs-samples/tree/cloud_translation_docs/translate/samples/notebooks/custom_translation_llm/tuning_custom_llm_upload_dataset.ipynb) |

## 後續步驟

- 執行[監督式微調工作](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/tuning/translation/use.md.txt)。
