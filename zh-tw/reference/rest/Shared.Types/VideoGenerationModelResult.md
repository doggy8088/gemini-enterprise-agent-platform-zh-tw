---
title: "VideoGenerationModelResult"
original_title: "VideoGenerationModelResult"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/VideoGenerationModelResult"
lastmod: "2026-06-09T17:56:17+00:00"
---

# VideoGenerationModelResult

影片產生模型的預測結果。當您向影片產生模型請求預測時，模型會根據您的輸入產生影片，並傳回這些影片在 Google Cloud Storage 中的 URI。
欄位 `gcsUris[]` `string` 產生影片的 Google Cloud Storage URI 清單。對於預測請求中的每個輸入執行個體，模型可能會產生一部或多部影片。這個欄位提供這些影片各自的 Google Cloud Storage URI。

| JSON 表示法 |
|---|
| ``` { "gcsUris": [ string ] } ``` |