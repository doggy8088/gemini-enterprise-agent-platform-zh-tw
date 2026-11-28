---
title: "音訊"
original_title: "Audio"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/tuning/audio"
lastmod: "2026-11-20T00:25:38+00:00"
---

本頁提供使用監督式學習在音訊資料上微調 Gemini 模型的先決條件與詳細操作說明。

## 使用案例

微調音訊模型能針對特定需求量身打造，提升其效能。這包括改善不同口音的語音辨識、微調音樂類型分類、優化聲音事件偵測、客製化音訊生成、適應吵雜環境、改善音訊品質，以及個人化音訊體驗。以下是一些常見的音訊微調使用案例：

- **強化語音助理**：

  - 語音點餐：開發語音啟動的系統，實現流暢的點餐與外送。
- **音訊內容分析**：

  - 自動轉錄：即使在吵雜環境中，也能產生高度準確的轉錄稿。
  - 音訊摘要：彙整 Podcast 或有聲書的重點。
  - 音樂分類：依類型、情緒或其他特徵將音樂分類。
- **無障礙與輔助技術**：

  - 即時字幕：為活動或視訊通話提供即時字幕。
  - 語音控制應用程式：開發完全以語音控制的應用程式。
  - 語言學習：建立能針對發音提供個人化回饋的工具。

## 限制

### Gemini 2.5 模型

| 規格 | 值 |
|---|---|
| 每個範例的音訊長度上限 | 60 分鐘 |
| 每個範例的音訊檔案數上限 | 1 |
| 音訊檔案大小上限 | 100MB |

如需音訊範例需求的詳細資訊，請參閱[音訊理解（僅語音）](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/audio-understanding.md.txt#audio-requirements)頁面。

## 資料集格式

資料集的 `fileUri` 可以是 Cloud Storage 值區中檔案的 URI，也可以是公開的 HTTP 或 HTTPS URL。

如需通用格式範例，請參閱
[Gemini 資料集範例](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/tuning/supervised-tuning/prepare-data.md.txt#dataset-example)。

以下是一個音訊資料集的範例。

```json
{
  "contents": [
    {
      "role": "user",
      "parts": [
        {
          "fileData": {
            "mimeType": "audio/mpeg",
            "fileUri": "gs://cloud-samples-data/generative-ai/audio/pixel.mp3"
            }
        },
        {
          "text": "Please summarize the conversation in one sentence."
        }
      ]
    },
    {
      "role": "model",
      "parts": [
        {
          "text": "The podcast episode features two product managers for Pixel devices discussing the new features coming to Pixel phones and watches."
        }
      ]
    }
  ]
}
```

## 後續步驟

- 如需 Gemini 音訊理解模型的詳細資訊，請參閱[音訊理解（僅語音）](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/audio-understanding.md.txt)。
- 如要開始微調，請參閱[使用監督式微調微調 Gemini 模型](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/tuning/supervised-tuning/use.md.txt)。
