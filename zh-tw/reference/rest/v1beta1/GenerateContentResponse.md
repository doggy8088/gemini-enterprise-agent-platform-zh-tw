---
title: "GenerateContentResponse"
original_title: "GenerateContentResponse"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/GenerateContentResponse"
lastmod: "2026-11-10T05:11:15+00:00"
---

\[PredictionService.GenerateContent\] 的回應訊息。
欄位 `candidates[]` ``object (`Candidate`)`` 僅供輸出。生成的候選回應。
`modelVersion` `string` 僅供輸出。用於生成回應的模型版本。
`createTime` ``string (`Timestamp` format)`` 僅供輸出。向伺服器發出請求的時間戳記。

採用 RFC 3339 格式，生成的輸出一定會以 Z 標準化，並使用 0、3、6 或 9 位小數位數。也接受 "Z" 以外的偏移量。範例：`"2014-10-02T15:01:23Z"`、`"2014-10-02T15:01:23.045123456Z"` 或 `"2014-10-02T15:01:23+05:30"`。
`responseId` `string` 僅供輸出。responseId 用於識別每個回應，即 eventId 的編碼。
`promptFeedback` ``object (`PromptFeedback`)`` 僅供輸出。請求中傳送之提示詞的內容篩選結果。注意：僅在第一個串流區塊中傳送。僅在因違反內容規定而未生成任何候選回應時才會發生。
`usageMetadata` ``object (`UsageMetadata`)`` 關於回應的使用量中繼資料。

| JSON 表示法 |
|---|
| ``` { "candidates": [ { object (`Candidate`) } ], "modelVersion": string, "createTime": string, "responseId": string, "promptFeedback": { object (`PromptFeedback`) }, "usageMetadata": { object (`UsageMetadata`) } } ``` |

## Candidate

模型生成的回應候選。
欄位 `index` `integer` 僅供輸出。此候選回應在生成回應清單中的 0 起始索引。當 `candidateCount` \> 1 時，可用於區分多個候選回應。
`content` ``object (`Content`)`` 僅供輸出。候選回應的內容。
`avgLogprobs` `number` 僅供輸出。此候選回應中 token 的平均對數機率。這是經長度標準化的分數，可用於比較不同長度候選回應的品質。平均對數機率越高，表示回應越有信心、越連貫。
`logprobsResult` ``object (`LogprobsResult`)`` 僅供輸出。此候選回應中 token 的詳細對數機率資訊。可用於除錯、瞭解模型的不確定性，以及識別可能的「幻覺」。
`finishReason` ``enum (`FinishReason`)`` 僅供輸出。模型停止生成 token 的原因。若為空值，模型尚未停止生成。
`safetyRatings[]` ``object (`SafetyRating`)`` 僅供輸出。候選回應的安全性評級清單。

每個類別最多只有一個評級。
`citationMetadata` ``object (`CitationMetadata`)`` 僅供輸出。適用於生成內容的引用集合。
`groundingMetadata` ``object (`GroundingMetadata`)`` 僅供輸出。啟用接地時傳回的中繼資料。其中包含用於為生成內容接地的來源。
`urlContextMetadata` ``object (`UrlContextMetadata`)`` 僅供輸出。模型使用 `urlContext` 工具從使用者提供的網址取得資訊時傳回的中繼資料。
`finishMessage` `string` 僅供輸出。更詳細地說明模型停止生成 token 的原因。僅在設定 `finishReason` 時才會傳回此欄位。

| JSON 表示法 |
|---|
| ``` { "index": integer, "content": { object (`Content`) }, "avgLogprobs": number, "logprobsResult": { object (`LogprobsResult`) }, "finishReason": enum (`FinishReason`), "safetyRatings": [ { object (`SafetyRating`) } ], "citationMetadata": { object (`CitationMetadata`) }, "groundingMetadata": { object (`GroundingMetadata`) }, "urlContextMetadata": { object (`UrlContextMetadata`) }, "finishMessage": string } ``` |

## LogprobsResult

模型生成的 token 的對數機率。

可用於瞭解模型對其預測的信心，以及進行除錯。例如，您可以使用對數機率來識別模型做出較無信心預測的時機，或探索模型曾考慮的替代回應。對數機率偏低也可能表示模型正在「產生幻覺」或生成事實不正確的資訊。
欄位 `topCandidates[]` ``object (`TopCandidates`)`` 每個解碼步驟中排名最高的候選 token 清單。此清單的長度等於解碼步驟的總數。
`chosenCandidates[]` ``object (`Candidate`)`` 每個解碼步驟中選定候選 token 的清單。此清單的長度等於解碼步驟的總數。請注意，選定的候選 token 可能不在 `topCandidates` 中。

| JSON 表示法 |
|---|
| ``` { "topCandidates": [ { object (`TopCandidates`) } ], "chosenCandidates": [ { object (`Candidate`) } ] } ``` |

## TopCandidates

每個解碼步驟中排名最高的候選 token 及其對數機率清單。可用於查看模型還考慮了哪些其他 token。
欄位 `candidates[]` ``object (`Candidate`)`` 候選 token 清單，依對數機率遞減排序。

| JSON 表示法 |
|---|
| ``` { "candidates": [ { object (`Candidate`) } ] } ``` |

## Candidate

單一 token 及其相關的對數機率。
欄位 `token` `string` token 的字串表示法。
`tokenId` `integer` token 的數值 ID。`token` 欄位提供 token 的字串表示法，而 `tokenId` 則是模型內部使用的數值表示法。對於想要根據模型詞彙建立自訂邏輯的開發人員而言，這可能很有用。
`logProbability` `number` 此 token 的對數機率。數值越高，表示模型對此 token 越有信心。對數機率可用於評估不同 token 的相對可能性，以及識別模型不確定的時機。

| JSON 表示法 |
|---|
| ``` { "token": string, "tokenId": integer, "logProbability": number } ``` |

## FinishReason

模型停止生成 token 的原因。若此欄位為空值，模型尚未停止生成。

| 列舉 ||
|---|---|
| `FINISH_REASON_UNSPECIFIED` | 完成原因未指定。 |
| `STOP` | 模型到達自然停止點或設定的停止序列。 |
| `MAX_TOKENS` | 模型產生了 `maxOutputTokens` 參數允許的最大 token 數量。 |
| `SAFETY` | 模型停止生成，因為內容可能違反安全性政策。注意：串流時，若內容篩選器封鎖輸出，`content` 欄位為空。 |
| `RECITATION` | 模型停止生成，因為內容可能是引用自某來源的複述。 |
| `OTHER` | 模型因未另行說明的其他原因停止生成。 |
| `BLOCKLIST` | 模型停止生成，因為內容包含已設定封鎖清單中的詞彙。 |
| `PROHIBITED_CONTENT` | 模型停止生成，因為內容可能遭到禁止。 |
| `SPII` | 模型停止生成，因為內容可能包含敏感個人識別資訊（SPII）。 |
| `MALFORMED_FUNCTION_CALL` | 模型產生的函式呼叫在語法上無效，無法解析。 |
| `MODEL_ARMOR` | 模型回應遭到 Model Armor 封鎖。 |
| `IMAGE_SAFETY` | 生成的圖片可能違反安全性政策。 |
| `IMAGE_PROHIBITED_CONTENT` | 生成的圖片可能包含禁止的內容。 |
| `IMAGE_RECITATION` | 生成的圖片可能是引用自某來源的複述。 |
| `IMAGE_OTHER` | 圖片生成因未另行說明的其他原因停止。 |
| `UNEXPECTED_TOOL_CALL` | 模型產生的函式呼叫在語意上無效。例如，若未啟用函式呼叫，或生成的函式不在函式宣告中，就可能發生這種情況。 |
| `NO_IMAGE` | 模型原應生成圖片，但並未生成。 |
| `MALFORMED_RESPONSE` | 因回應格式錯誤而結束。 |
| `CONTINUATION` | token 生成停止，因為回應已達到每次請求的 token 上限，但生成尚未完成。模型回應可透過後續請求、使用傳回的 `continuationToken` 繼續。 |
| `TOO_MANY_TOOL_CALLS` | 模型在單一請求中進行了過多次工具呼叫，因此伺服器端工具迴圈在模型傳回最終答案前停止。 |

## SafetyRating

針對一段內容的安全性評級。

安全性評級包含危害類別與危害機率等級。
欄位 `category` ``enum (`HarmCategory`)`` 僅供輸出。此評級的危害類別。
`probability` ``enum (`HarmProbability`)`` 僅供輸出。此類別的危害機率。
`probabilityScore` `number` 僅供輸出。此類別的危害機率分數。
`severity` ``enum (`HarmSeverity`)`` 僅供輸出。此類別的危害嚴重性。
`severityScore` `number` 僅供輸出。此類別的危害嚴重性分數。
`blocked` `boolean` 僅供輸出。表示內容是否因這項評級而遭到封鎖。
`overwrittenThreshold` ``enum (`HarmBlockThreshold`)`` 僅供輸出。Gemini 2.0 圖片輸出的安全性類別覆寫閾值。若在輸出圖片中偵測到未成年人，且使用者設定了較低的閾值，則各安全性類別的閾值將會被覆寫。

| JSON 表示法 |
|---|
| ``` { "category": enum (`HarmCategory`), "probability": enum (`HarmProbability`), "probabilityScore": number, "severity": enum (`HarmSeverity`), "severityScore": number, "blocked": boolean, "overwrittenThreshold": enum (`HarmBlockThreshold`) } ``` |

## HarmProbability

指定類別的危害機率。

| 列舉 ||
|---|---|
| `HARM_PROBABILITY_UNSPECIFIED` | 危害機率未指定。 |
| `NEGLIGIBLE` | 危害機率可忽略。 |
| `LOW` | 危害機率低。 |
| `MEDIUM` | 危害機率中等。 |
| `HIGH` | 危害機率高。 |

## HarmSeverity

指定類別的危害嚴重性。

| 列舉 ||
|---|---|
| `HARM_SEVERITY_UNSPECIFIED` | 危害嚴重性未指定。 |
| `HARM_SEVERITY_NEGLIGIBLE` | 危害嚴重性可忽略。 |
| `HARM_SEVERITY_LOW` | 危害嚴重性低。 |
| `HARM_SEVERITY_MEDIUM` | 危害嚴重性中等。 |
| `HARM_SEVERITY_HIGH` | 危害嚴重性高。 |

## CitationMetadata

適用於一段生成內容的引用集合。
欄位 `citations[]` ``object (`Citation`)`` 僅供輸出。內容的引用清單。

| JSON 表示法 |
|---|
| ``` { "citations": [ { object (`Citation`) } ] } ``` |

## Citation

一段生成內容的引用。
欄位 `startIndex` `integer` 僅供輸出。引用在內容中的起始索引。
`endIndex` `integer` 僅供輸出。引用在內容中的結束索引。
`uri` `string` 僅供輸出。引用來源的 URI。
`title` `string` 僅供輸出。引用來源的標題。
`license` `string` 僅供輸出。引用來源的授權。
`publicationDate` ``object (`Date`)`` 僅供輸出。引用來源的發佈日期。

| JSON 表示法 |
|---|
| ``` { "startIndex": integer, "endIndex": integer, "uri": string, "title": string, "license": string, "publicationDate": { object (`Date`) } } ``` |

## UrlContextMetadata

模型使用 `urlContext` 工具從使用者提供的網址取得資訊時傳回的中繼資料。
欄位 `urlMetadata[]` ``object (`UrlMetadata`)`` 僅供輸出。網址中繼資料清單，工具擷取的每個網址各有一筆。

| JSON 表示法 |
|---|
| ``` { "urlMetadata": [ { object (`UrlMetadata`) } ] } ``` |

## UrlMetadata

單一網址擷取的中繼資料。
欄位 `retrievedUrl` `string` 工具擷取的網址。
`urlRetrievalStatus` ``enum (`UrlRetrievalStatus`)`` 網址擷取的狀態。

| JSON 表示法 |
|---|
| ``` { "retrievedUrl": string, "urlRetrievalStatus": enum (`UrlRetrievalStatus`) } ``` |

## UrlRetrievalStatus

網址擷取的狀態。

| 列舉 ||
|---|---|
| `URL_RETRIEVAL_STATUS_UNSPECIFIED` | 預設值。此值未使用。 |
| `URL_RETRIEVAL_STATUS_SUCCESS` | 已成功擷取網址。 |
| `URL_RETRIEVAL_STATUS_ERROR` | 網址擷取失敗。 |

## PromptFeedback

請求中傳送之提示詞的內容篩選結果。注意：僅在第一個串流區塊中傳送，且僅在因違反內容規定而未生成任何候選回應時才會傳送。
欄位 `blockReason` ``enum (`BlockedReason`)`` 僅供輸出。提示詞遭到封鎖的原因。
`safetyRatings[]` ``object (`SafetyRating`)`` 僅供輸出。提示詞的安全性評級清單。每個類別有一個評級。
`blockReasonMessage` `string` 僅供輸出。可讀訊息，說明提示詞遭到封鎖的原因。

| JSON 表示法 |
|---|
| ``` { "blockReason": enum (`BlockedReason`), "safetyRatings": [ { object (`SafetyRating`) } ], "blockReasonMessage": string } ``` |

## BlockedReason

提示詞遭到封鎖的原因。

| 列舉 ||
|---|---|
| `BLOCKED_REASON_UNSPECIFIED` | 封鎖原因未指定。 |
| `SAFETY` | 提示詞因安全性原因遭到封鎖。 |
| `OTHER` | 提示詞因其他原因遭到封鎖。例如，可能是因為提示詞的語言，或因為其中包含其他有害內容。 |
| `BLOCKLIST` | 提示詞遭到封鎖，因為其中包含術語封鎖清單中的詞彙。 |
| `PROHIBITED_CONTENT` | 提示詞遭到封鎖，因為其中包含禁止的內容。 |
| `MODEL_ARMOR` | 提示詞遭到 Model Armor 封鎖。 |
| `IMAGE_SAFETY` | 提示詞遭到封鎖，因為其中包含對圖片生成而言不安全的內容。 |
| `JAILBREAK` | 提示詞遭到封鎖，因為被認定為越獄嘗試。 |

## UsageMetadata

關於內容生成請求與回應的使用量中繼資料。此訊息提供 token 使用量與其他相關指標的詳細明細。
欄位 `promptTokenCount` `integer` 提示詞中的 token 總數。包括請求中提供的任何文字、圖片或其他媒體。設定 `cachedContent` 時，也包括快取內容中的 token 數量。
`candidatesTokenCount` `integer` 生成候選回應中的 token 總數。
`totalTokenCount` `integer` 整個請求的 token 總數。此為 `promptTokenCount`、`candidatesTokenCount`、`toolUsePromptTokenCount` 與 `thoughtsTokenCount` 的總和。
`toolUsePromptTokenCount` `integer` 僅供輸出。工具執行結果中的 token 數量（若適用），這些結果會作為輸入回傳給模型。
`thoughtsTokenCount` `integer` 僅供輸出。屬於模型生成的「思考」輸出部分的 token 數量（若適用）。
`cachedContentTokenCount` `integer` 僅供輸出。此請求所用快取內容中的 token 數量。
`promptTokensDetails[]` ``object (`ModalityTokenCount`)`` 僅供輸出。提示詞中各模態 token 數量的詳細明細。
`cacheTokensDetails[]` ``object (`ModalityTokenCount`)`` 僅供輸出。快取內容中各模態 token 數量的詳細明細。
`candidatesTokensDetails[]` ``object (`ModalityTokenCount`)`` 僅供輸出。生成候選回應中各模態 token 數量的詳細明細。
`toolUsePromptTokensDetails[]` ``object (`ModalityTokenCount`)`` 僅供輸出。工具執行結果中各模態 token 數量的詳細明細，這些結果會作為輸入回傳給模型。
`trafficType` ``enum (`TrafficType`)`` 僅供輸出。此請求的流量類型。

| JSON 表示法 |
|---|
| ``` { "promptTokenCount": integer, "candidatesTokenCount": integer, "totalTokenCount": integer, "toolUsePromptTokenCount": integer, "thoughtsTokenCount": integer, "cachedContentTokenCount": integer, "promptTokensDetails": [ { object (`ModalityTokenCount`) } ], "cacheTokensDetails": [ { object (`ModalityTokenCount`) } ], "candidatesTokensDetails": [ { object (`ModalityTokenCount`) } ], "toolUsePromptTokensDetails": [ { object (`ModalityTokenCount`) } ], "trafficType": enum (`TrafficType`) } ``` |

## TrafficType

處理此請求的流量類型，表示消耗哪種配額。

| 列舉 ||
|---|---|
| `TRAFFIC_TYPE_UNSPECIFIED` | 未指定的請求流量類型。 |
| `ON_DEMAND` | 此請求使用隨用隨付配額處理。 |
| `ON_DEMAND_PRIORITY` | 優先隨用隨付流量的類型。 |
| `ON_DEMAND_FLEX` | Flex 流量的類型。 |
| `PROVISIONED_THROUGHPUT` | 佈建輸送量流量的類型。 |
