---
title: "方法：operations.wait"
original_title: "Method: operations.wait"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.operations/wait"
lastmod: "2026-06-09T17:56:22+00:00"
---

# 方法：operations.wait

**完整名稱**：projects.locations.operations.wait

等待指定的長時間執行作業完成或達到指定的逾時上限，並傳回最新狀態。若作業已完成，會立即傳回最新狀態。若指定的逾時大於預設的 HTTP/RPC 逾時，則採用 HTTP/RPC 逾時。若伺服器不支援此方法，會傳回 `google.rpc.Code.UNIMPLEMENTED`。請注意，此方法是盡力而為 (best-effort)。它可能會在指定的逾時之前（包括立即）傳回最新狀態，也就是說，即使立即收到回應，也不保證作業已完成。

### 端點

post `https://{service-endpoint}/v1beta1/{name}:wait`   
其中 `{service-endpoint}` 是其中一個[支援的服務端點](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest#rest_endpoints)。

### 路徑參數

`name` `string` 要等待的作業資源名稱。

### 請求主體

請求主體包含以下結構的資料：
欄位 `timeout` ``string (`https://protobuf.dev/reference/protobuf/google.protobuf#duration` format)`` 等候逾時前可等待的最長期間。若留空，等候時間最多為底層 HTTP/RPC 通訊協定允許的時間。若同時指定 RPC 內容期限，則採用較短者。

以秒為單位的期間，最多可有九位小數，以 '`s`' 結尾。範例：`"3.5s"`。

### 回應主體

若成功，回應主體包含 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/ListOperationsResponse#Operation` 的執行個體。