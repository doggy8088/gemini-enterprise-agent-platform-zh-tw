---
title: "SessionEvent"
original_title: "SessionEvent"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/SessionEvent"
lastmod: "2026-06-09T17:57:20+00:00"
---

# SessionEvent

事件代表來自使用者或代理的訊息。
欄位 `name` `string` 識別碼。事件的資源名稱。格式：`projects/{project}/locations/{location}/reasoningEngines/{reasoningEngine}/sessions/{session}/events/{event}`。
`author` `string` 必填。傳送事件的代理名稱，或使用者。
`content` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/Content`)`` 選填。作者提供的事件內容。
`invocationId` `string` 必填。事件的叫用 ID，多個事件可以有相同的叫用 ID。
`actions` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/SessionEvent#EventActions`)`` 選填。代理執行的動作。
`timestamp` ``string (`https://protobuf.dev/reference/protobuf/google.protobuf#timestamp` format)`` 必填。事件在用戶端建立的時間戳記。

使用 RFC 3339，其中產生的輸出一定會經過 Z 正規化，並使用 0、3、6 或 9 位小數位數。除了 "Z" 以外的偏移量也接受。範例：`"2014-10-02T15:01:23Z"`、`"2014-10-02T15:01:23.045123456Z"` 或 `"2014-10-02T15:01:23+05:30"`。
`errorCode` `string` 選填。回應為錯誤時的錯誤代碼。代碼因模型而異。
`errorMessage` `string` 選填。回應為錯誤時的錯誤訊息。
`eventMetadata` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/SessionEvent#EventMetadata`)`` 選填。與此事件相關的中繼資料。
`rawEvent` ``object (`https://protobuf.dev/reference/protobuf/google.protobuf#struct` format)`` 選填。proto struct 格式的弱型別原始事件資料。

| JSON 表示法 |
|---|
| ``` { "name": string, "author": string, "content": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/Content`) }, "invocationId": string, "actions": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/SessionEvent#EventActions`) }, "timestamp": string, "errorCode": string, "errorMessage": string, "eventMetadata": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/SessionEvent#EventMetadata`) }, "rawEvent": { object } } ``` |

## EventActions

動作是事件中由代理執行的部分。
欄位 `skipSummarization` `boolean` 選填。若為 true，將不會呼叫模型來摘要函式回應。僅用於 functionResponse 事件。
`stateDelta` ``object (`https://protobuf.dev/reference/protobuf/google.protobuf#struct` format)`` 選填。表示事件正在以指定的差異更新狀態。
`artifactDelta` `map (key: string, value: integer)` 選填。表示事件正在更新成品。鍵是檔案名稱，值是版本。
`escalate` `boolean` 選填。代理正在升級至更高層級的代理。
`requestedAuthConfigs` ``object (`https://protobuf.dev/reference/protobuf/google.protobuf#struct` format)`` 選填。僅在工具回應表示工具請求 euc 時才會設定。Struct 鍵是函式呼叫 ID，因為一個函式呼叫回應（來自模型）可能對應多個函式呼叫。Struct 值是所需的驗證設定，可以是另一個 struct。
`transferAgent` `string` 選填。若已設定，事件會轉移至指定的代理。

| JSON 表示法 |
|---|
| ``` { "skipSummarization": boolean, "stateDelta": { object }, "artifactDelta": { string: integer, ... }, "escalate": boolean, "requestedAuthConfigs": { object }, "transferAgent": string } ``` |

## EventMetadata

與 LLM 回應事件相關的中繼資料。
欄位 `groundingMetadata` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/GroundingMetadata`)`` 選填。啟用接地時傳回給用戶端的中繼資料。
`partial` `boolean` 選填。表示文字內容是否為未完成文字串流的一部分。僅用於串流模式，且內容為純文字時。
`turnComplete` `boolean` 選填。表示模型的回應是否完整。僅用於串流模式。
`interrupted` `boolean` 選填。表示 LLM 在產生內容時是否遭到中斷的旗標。通常是因為使用者在雙向串流期間中斷。
`longRunningToolIds[]` `string` 選填。長時間執行之函式呼叫的 ID 集合。代理用戶端可從此欄位得知哪個函式呼叫為長時間執行。僅對函式呼叫事件有效。
`branch` `string` 選填。事件的分支。格式如 agent_1.agent_2.agent_3，其中 agent_1 是 agent_2 的父系，agent_2 是 agent_3 的父系。當多個子代理不應看到其同層代理的對話記錄時，會使用分支。
`customMetadata` ``object (`https://protobuf.dev/reference/protobuf/google.protobuf#struct` format)`` LlmResponse 的自訂中繼資料。
`inputTranscription` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/SessionEvent#Transcription`)`` 選填。使用者輸入的音訊轉錄。
`outputTranscription` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/SessionEvent#Transcription`)`` 選填。模型輸出的音訊轉錄。

| JSON 表示法 |
|---|
| ``` { "groundingMetadata": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/GroundingMetadata`) }, "partial": boolean, "turnComplete": boolean, "interrupted": boolean, "longRunningToolIds": [ string ], "branch": string, "customMetadata": { object }, "inputTranscription": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/SessionEvent#Transcription`) }, "outputTranscription": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/SessionEvent#Transcription`) } } ``` |

## Transcription

Server Content 中的音訊轉錄。
欄位 `text` `string` 選填。轉錄文字。
`finished` `boolean` 選填。此布林值表示轉錄結束。

| JSON 表示法 |
|---|
| ``` { "text": string, "finished": boolean } ``` |
