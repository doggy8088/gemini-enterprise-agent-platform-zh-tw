---
title: "NotebookEucConfig"
original_title: "NotebookEucConfig"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/NotebookEucConfig"
lastmod: "2026-06-09T17:56:36+00:00"
---

# NotebookEucConfig

NotebookRuntimeTemplate 的 EUC 設定。
欄位 `eucDisabled` `boolean` 僅供輸入。是否停用此 NotebookRuntimeTemplate 中的 EUC。在 proto3 中，布林值的預設值為 false。因此，依預設，NotebookRuntimeTemplate 會啟用 EUC。
`bypassActasCheck` `boolean` 僅供輸出。是否略過附加至 VM 的服務帳戶的 ActAs 檢查。若為 false，我們需要對預設 Compute Engine 服務帳戶進行 ActAs 檢查。建立 Runtime 時，系統會使用預設 Compute Engine 服務帳戶配置 VM。任何要求使用此 Runtime 的使用者，都需要對此 SA 具備服務帳戶使用者（ActAs）權限。若為 true，Runtime 擁有者正在使用 EUC，不需要上述權限，因為 VM 不再使用預設 Compute Engine SA，而是使用 P4SA。

| JSON 表示法 |
|---|
| ``` { "eucDisabled": boolean, "bypassActasCheck": boolean } ``` |
