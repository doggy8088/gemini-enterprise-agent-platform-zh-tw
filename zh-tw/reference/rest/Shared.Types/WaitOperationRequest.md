---
title: "WaitOperationRequest"
original_title: "WaitOperationRequest"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/WaitOperationRequest"
lastmod: "2026-06-09T17:56:17+00:00"
---

# WaitOperationRequest

用於 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.operations/wait#google.longrunning.Operations.WaitOperation` 的請求訊息。
欄位 `name` `string` 要等待的作業資源名稱。
`timeout` ``string (`https://protobuf.dev/reference/protobuf/google.protobuf#duration` format)`` 等待逾時前的最長期間。若留空，等待時間最多為底層 HTTP/RPC 通訊協定允許的時間。若同時指定 RPC 內容期限，則以較短者為準。

以秒為單位的期間，最多可有九位小數，結尾為「`s`」。範例：`"3.5s"`。

| JSON 表示法 |
|---|
| ``` { "name": string, "timeout": string } ``` |
