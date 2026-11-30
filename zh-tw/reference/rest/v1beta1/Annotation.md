---
title: "Annotation"
original_title: "Annotation"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/Annotation"
lastmod: "2026-10-09T20:56:34+00:00"
---

模型產生內容的引用資訊。
欄位 `startIndex` `integer` 歸屬於此來源的回應片段開頭。

索引表示片段的開頭，以位元組為單位。
`endIndex` `integer` 歸屬片段的結尾（不含）。
`type` `Union type` 註解的類型。以下為互斥欄位清單。在回應中最多只會設定其中一個欄位： `urlCitation` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/Annotation#UrlCitation`)`` 注意：基於歷史原因，我們使用這些欄位而非 Citation 訊息。URL 引用註解。
`fileCitation` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/Annotation#FileCitation`)`` 檔案引用註解。
`placeCitation` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/Annotation#PlaceCitation`)`` 地點引用註解。
`wordInfo` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/Annotation#WordInfo`)`` 字詞層級 ASR 註解，包含時間資訊與說話者資訊。
互斥欄位結束。

| JSON representation |
|---|
| ``` { "startIndex": integer, "endIndex": integer, // type "urlCitation": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/Annotation#UrlCitation`) }, "fileCitation": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/Annotation#FileCitation`) }, "placeCitation": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/Annotation#PlaceCitation`) }, "wordInfo": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/Annotation#WordInfo`) } // Union type } ``` |

## UrlCitation

URL 引用註解。
欄位 `url` `string` 該 URL。
`title` `string` 該 URL 的標題。

| JSON representation |
|---|
| ``` { "url": string, "title": string } ``` |

## FileCitation

檔案引用註解。
欄位 `documentUri` `string` 檔案的 URI。
`fileName` `string` 檔案的名稱。
`source` `string` 文字中某部分的歸屬來源。
`customMetadata` ``object (`https://protobuf.dev/reference/protobuf/google.protobuf#struct` format)`` 使用者提供的擷取上下文中繼資料。
`pageNumber` `integer` 引用文件的頁碼（若適用）。
`mediaId` `string` 圖片引用時的媒體 ID（若適用）。

| JSON representation |
|---|
| ``` { "documentUri": string, "fileName": string, "source": string, "customMetadata": { object }, "pageNumber": integer, "mediaId": string } ``` |

## PlaceCitation

地點引用註解。
欄位 `placeId` `string` 地點的 ID，格式為 `places/{placeId}`。
`name` `string` 地點的標題。
`url` `string` 地點的 URI 參照。
`reviewSnippets[]` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/ReviewSnippet`)`` 用於產生 Google 地圖上特定地點相關特色回答的評論摘要。

| JSON representation |
|---|
| ``` { "placeId": string, "name": string, "url": string, "reviewSnippets": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/ReviewSnippet`) } ] } ``` |

## WordInfo

轉錄輸出的字詞層級 ASR 註解。包含字詞文字、選填的時間資訊，以及選填的說話者歸屬。
欄位 `text` `string` 轉錄的字詞。
`startOffset` ``string (`https://protobuf.dev/reference/protobuf/google.protobuf#duration` format)`` 字詞相對於音訊開頭的時間起始偏移量。當 timestampGranularities 包含 "word" 時會出現。

以秒為單位的持續時間，最多九位小數，以 '`s`' 結尾。範例：`"3.5s"`。
`endOffset` ``string (`https://protobuf.dev/reference/protobuf/google.protobuf#duration` format)`` 字詞相對於音訊開頭的時間結束偏移量。當 timestampGranularities 包含 "word" 時會出現。

以秒為單位的持續時間，最多九位小數，以 '`s`' 結尾。範例：`"3.5s"`。
`speaker` `string` 選填。此字詞的說話者標籤（例如 "spk_1"、"spk_2"）。當 TranscriptionConfig 中設定了 diarizationMode 時會出現。

| JSON representation |
|---|
| ``` { "text": string, "startOffset": string, "endOffset": string, "speaker": string } ``` |
