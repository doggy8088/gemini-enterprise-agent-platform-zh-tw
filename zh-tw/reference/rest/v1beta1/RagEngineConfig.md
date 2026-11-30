---
title: "RagEngineConfig"
original_title: "RagEngineConfig"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/RagEngineConfig"
lastmod: "2026-09-01T18:06:28+00:00"
---

RagEngine 的設定。
欄位 `name` `string` 識別碼。RagEngineConfig 的名稱。格式：`projects/{project}/locations/{location}/ragEngineConfig`
`ragManagedDbConfig` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/RagEngineConfig#RagManagedDbConfig`)`` RagEngine 所使用的 RagManagedDb 的設定。

| JSON 表示法 |
|---|
| ``` { "name": string, "ragManagedDbConfig": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/RagEngineConfig#RagManagedDbConfig`) } } ``` |

## RagManagedDbConfig

RagEngine 所使用的 RagManagedDb 的設定訊息。
欄位 `tier` `Union type` RagManagedDb 的層級。以下為互斥欄位清單。在回應中最多只會設定其中一個欄位： `enterprise
(deprecated)` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/RagEngineConfig#Enterprise`)``

> [!WARNING]
> This item is deprecated!

將 RagManagedDb 設為 Enterprise 層級。
`scaled
(deprecated)` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/RagEngineConfig#Scaled`)``

> [!WARNING]
> This item is deprecated!

已淘汰：請改用 `mode` 在 Spanner 下設定層級。將 RagManagedDb 設為 Scaled 層級。
`basic
(deprecated)` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/RagEngineConfig#Basic`)``

> [!WARNING]
> This item is deprecated!

已淘汰：請改用 `mode` 在 Spanner 下設定層級。將 RagManagedDb 設為 Basic 層級。
`unprovisioned
(deprecated)` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/RagEngineConfig#Unprovisioned`)``

> [!WARNING]
> This item is deprecated!

已淘汰：請改用 `mode` 在 Spanner 下設定層級。將 RagManagedDb 設為 Unprovisioned 層級。
互斥欄位清單結束。 `mode` `Union type` 您 RagEngine 的後端選擇。以下為互斥欄位清單。在回應中最多只會設定其中一個欄位： `serverless` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/RagEngineConfig#Serverless`)`` 將後端設為 RAG Engine 提供的無伺服器模式。
`spanner` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/RagEngineConfig#Spanner`)`` 將 RAG Engine 後端設為 RagManagedDb（建置於 Spanner 之上）。

注意：若未明確選擇，這是預設模式（使用 Basic 層級）。
互斥欄位清單結束。

| JSON 表示法 |
|---|
| ``` { // tier "enterprise": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/RagEngineConfig#Enterprise`) }, "scaled": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/RagEngineConfig#Scaled`) }, "basic": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/RagEngineConfig#Basic`) }, "unprovisioned": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/RagEngineConfig#Unprovisioned`) } // Union type // mode "serverless": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/RagEngineConfig#Serverless`) }, "spanner": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/RagEngineConfig#Spanner`) } // Union type } ``` |

## Enterprise

此類型沒有欄位。

> [!WARNING]
> This item is deprecated!

Enterprise 層級提供生產等級的效能與自動擴縮功能。適合資料量龐大或對效能敏感的工作負載的客戶。

## Scaled

此類型沒有欄位。
Scaled 層級提供生產等級的效能與自動擴縮功能。適合資料量龐大或對效能敏感的工作負載的客戶。

## Basic

此類型沒有欄位。
Basic 層級是具成本效益的低運算層級，適合下列情況： \* 使用 RagManagedDb 進行實驗。 \* 資料量小。 \* 對延遲不敏感的工作負載。 \* 僅搭配外部向量資料庫使用 RAG Engine。

注意：若未明確選擇，這是 Spanner 模式下的預設層級。

## Unprovisioned

此類型沒有欄位。
停用 RAG Engine 服務，並刪除您存放在此服務中的所有資料。這會停止該服務的計費。

注意：資料一旦刪除便無法復原。如要再次使用 RAG Engine，您需要呼叫 UpdateRagEngineConfig API 來更新層級。

## Serverless

此類型沒有欄位。
設定 RAG Engine 所提供無伺服器模式的訊息。

## Spanner

設定 RagManagedDb 所使用 Spanner 資料庫的訊息。
欄位 `tier` `Union type` 建置於 Spanner 之上的 RagManagedDb 的層級。以下為互斥欄位清單。在回應中最多只會設定其中一個欄位： `scaled` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/RagEngineConfig#Scaled`)`` 將 RagManagedDb 設為 Scaled 層級。
`basic` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/RagEngineConfig#Basic`)`` 將 RagManagedDb 設為 Basic 層級。若未明確選擇，這是 Spanner 模式的預設層級。
`unprovisioned` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/RagEngineConfig#Unprovisioned`)`` 將 RagManagedDb 設為 Unprovisioned 層級。
互斥欄位清單結束。

| JSON 表示法 |
|---|
| ``` { // tier "scaled": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/RagEngineConfig#Scaled`) }, "basic": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/RagEngineConfig#Basic`) }, "unprovisioned": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/RagEngineConfig#Unprovisioned`) } // Union type } ``` |
