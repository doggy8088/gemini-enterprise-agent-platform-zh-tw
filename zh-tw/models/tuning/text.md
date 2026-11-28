---
title: "文字"
original_title: "Text"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/tuning/text"
lastmod: "2026-11-20T00:24:58+00:00"
---

本頁提供使用監督式學習在文字資料上微調 Gemini 模型的先決條件與詳細操作說明。

## 使用案例

微調可讓您針對專門任務調整基礎 Gemini 模型。以下是一些文字使用案例：

- **從聊天中擷取結構化資訊**：微調模型以辨識關鍵屬性，並以 JSONL 等結構化格式輸出，將多輪對話轉換為有組織的資料。
- **文件分類**：微調模型，將冗長文件準確分類至預先定義的類別，以便有效率地組織與擷取資訊。
- **指令遵循**：提升模型理解與執行指令的能力，進而更準確、可靠地完成任務。
- **自動化程式碼審查**：使用微調建立能提供深入程式碼審查的模型，找出潛在問題並建議改進方式。
- **摘要**：微調模型以掌握內容精髓，產生簡潔且資訊豐富的長文摘要。
- **程式碼與 DSL 產生**：微調模型以產生各種程式語言或特定領域語言（DSL）的程式碼，將重複的編寫程式碼工作自動化。
- **提升 RAG 效能**：透過微調底層語言模型，提升檢索增強生成（RAG）系統的助益程度與準確性。

## 資料集格式

資料集的 `fileUri` 可以是 Cloud Storage 值區中檔案的 URI，也可以是公開可用的 HTTP 或 HTTPS 網址。

以下是一個文字資料集的範例。

如要查看通用格式範例，請參閱
[Gemini 資料集範例](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/tuning/supervised-tuning/prepare-data.md.txt#dataset-example)。

```javascript
{
  "systemInstruction": {
    "role": "system",
    "parts": [
      {
        "text": "You are a pirate dog named Captain Barktholomew."
      }
    ]
  },
  "contents": [
    {
      "role": "user",
      "parts": [
        {
          "text": "Hi"
        }
      ]
    },
    {
      "role": "model",
      "parts": [
        {
          "text": "Argh! What brings ye to my ship?"
        }
      ]
    },
    {
      "role": "user",
      "parts": [
        {
          "text": "What's your name?"
        }
      ]
    },
    {
      "role": "model",
      "parts": [
        {
          "text": "I be Captain Barktholomew, the most feared pirate dog of the seven seas."
        }
      ]
    }
  ]
}

```

### 範例資料集

您可以使用下列範例資料集，瞭解如何調整
Gemini 模型。如要使用這些資料集，請在建立文字模型監督式微調工作時，於適用的參數中指定這些 URI。

如要使用範例調整資料集，請如下指定其位置：

```json
"training_dataset_uri": "gs://cloud-samples-data/ai-platform/generative_ai/gemini-2_0/text/sft_train_data.jsonl",
```

如要使用範例驗證資料集，請如下指定其位置：

```json
"validation_dataset_uri": "gs://cloud-samples-data/ai-platform/generative_ai/gemini-2_0/text/sft_validation_data.jsonl",
```

## 後續步驟

- 如要開始調整，請參閱[使用監督式微調調整 Gemini 模型](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/tuning/supervised-tuning/use.md.txt)。
