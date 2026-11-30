---
title: "PSCAutomationConfig"
original_title: "PSCAutomationConfig"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/PSCAutomationConfig"
lastmod: "2026-06-09T17:56:58+00:00"
---

# PSCAutomationConfig

用於在使用者專案中自動建立 PSC 端點的 PSC 設定。
欄位 `projectId` `string` 必填。用於建立轉送規則的專案 ID。
`network` `string` 必填。Google Compute Engine [網路](https://cloud.google.com/compute/docs/networks-and-firewalls#networks) 的完整名稱。[格式](https://cloud.google.com/compute/docs/reference/rest/v1/networks/get)：`projects/{project}/global/networks/{network}`。
`ipAddress` `string` 僅供輸出。PSC 服務自動化所建立的 IP 位址規則。
`forwardingRule` `string` 僅供輸出。PSC 服務自動化所建立的轉送規則。
`state` ``enum (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/PSCAutomationConfig#PSCAutomationState`)`` 僅供輸出。PSC 服務自動化的狀態。
`errorMessage` `string` 僅供輸出。若 PSC 服務自動化失敗，顯示錯誤訊息。

| JSON 表示法 |
|---|
| ``` { "projectId": string, "network": string, "ipAddress": string, "forwardingRule": string, "state": enum (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/PSCAutomationConfig#PSCAutomationState`), "errorMessage": string } ``` |

## PSCAutomationState

PSC 服務自動化的狀態。

| 列舉 ||
|---|---|
| `PSC_AUTOMATION_STATE_UNSPECIFIED` | 不應使用。 |
| `PSC_AUTOMATION_STATE_SUCCESSFUL` | PSC 服務自動化已成功。 |
| `PSC_AUTOMATION_STATE_FAILED` | PSC 服務自動化已失敗。 |
