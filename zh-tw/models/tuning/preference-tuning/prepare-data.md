---
title: "準備資料"
original_title: "Prepare Data"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/tuning/preference-tuning/prepare-data"
lastmod: "2026-11-20T00:25:30+00:00"
---

本文件說明如何為 Gemini 模型定義偏好微調資料集。

## 關於偏好微調資料集

偏好微調資料集旨在運用按讚／倒讚、成對比較與評分回饋等訊號，擷取人類偏好。

## 準備自訂偏好微調資料

在本範例中：

一個 `example` 由輸入與一對 `completions` 欄位組成。

輸入包含 `contents` 與選用的 `system_instruction`。輸入 token 數量上限與完成內容 token 數量上限的總和必須 \<= 128K。

`contents` 欄位採用與[監督式微調相同的格式](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/tuning/supervised-tuning/prepare-data.md.txt#example-contents)。它支援多輪文字資料，且必須以使用者輪次結尾。它不支援多模態資料。

`completions` 欄位由一對完成內容及其分數組成。這一對內容必須包含一個偏好的完成內容與一個不偏好的完成內容。

`completion` 是單一模型輪次，代表模型回應。`score` 欄位表示該完成內容是偏好還是不偏好。唯一可能的值是零或一。零代表不偏好的完成內容，一代表偏好的完成內容。

我們只會針對每個 `example` 的 `completions` 輪次進行訓練。

## Gemini 的資料集範例

```json
{
  "system_instruction": {
    "parts": [
      {
        "text": "You are a chat bot."
      }
    ]
  },
  "contents": [
    {
      "role": "user",
      "parts": [
        {
          "text": "What is my favorite fruit?"
        }
      ]
    }
  ],
  "completions": [
    {
      "score": 1,
      "completion": {
        "role": "model",
        "parts": [
          {
            "text": "Apple! Apple! Apple!"
          }
        ]
      }
    },
    {
      "score": 0,
      "completion": {
        "role": "model",
        "parts": [
          {
            "text": "Your favorite fruit is apple."
          }
        ]
      }
    }
  ]
}
```

## 後續步驟

- [使用偏好微調來微調 Gemini 模型](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/tuning/preference-tuning/use.md.txt)。
