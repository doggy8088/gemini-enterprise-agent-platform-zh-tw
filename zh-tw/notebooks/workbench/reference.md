---
title: "參考文件"
original_title: "Reference"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference"
lastmod: "2026-11-20T00:25:24+00:00"
---

本指南概略說明如何使用 Notebooks API 及其參考文件。

## REST、gRPC 和用戶端程式庫


您可以透過 REST、gRPC 或其中一個提供的用戶端程式庫（以 gRPC 為基礎建構）存取 API。

### 用戶端程式庫


Google 提供[用戶端程式庫](https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/libraries.md.txt)，可透過多種熱門程式語言存取此 API。如果您想要使用的程式語言有用戶端程式庫支援，建議您使用這個選項。

| 優點 | 缺點 |
|---|---|
| 由 Google 維護。內建[驗證](https://docs.cloud.google.com/docs/authentication.md.txt)。內建重試機制。符合各語言的慣用風格。效率良好的 [protocol buffer](https://developers.google.com/protocol-buffers) HTTP 要求主體。 | 並非所有程式語言都有提供。 |

### REST


此 API 支援 [REST](https://en.wikipedia.org/wiki/Representational_state_transfer)。請參閱此 API 的 [REST 參考資料](https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest.md.txt)。另請參閱[如何呼叫 Google API：REST 版](https://googleapis.github.io/HowToREST)。

| 優點 | 缺點 |
|---|---|
| 簡單的 JSON 介面。獲得眾多 Google 和第三方工具與程式庫的良好支援。 | 您必須自行建構用戶端。您必須[實作驗證](https://developers.google.com/identity/protocols/OAuth2)。您必須實作重試機制。效率較差的 JSON HTTP 要求主體。 <br /> 此 API 不支援 REST 串流。 |

### gRPC


此 API 支援 [gRPC](https://grpc.io/)。請參閱此 API 的 [RPC 參考資料](https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rpc.md.txt)，其中概括說明了為 gRPC 程式庫產生的類型、方法和欄位。另請參閱[如何呼叫 Google API：RPC 版](https://googleapis.github.io/HowToRPC.html)。

| 優點 | 缺點 |
|---|---|
| 支援[多種程式語言](https://grpc.io/docs/reference/)。效率良好的 [protocol buffer](https://developers.google.com/protocol-buffers) HTTP 要求主體。 | 您必須根據 Google 提供的 protocol buffer 自行產生用戶端。您必須[實作驗證](https://grpc.io/docs/guides/auth.html)。您必須實作重試機制。 |

## 類型、方法和欄位名稱


視您使用的是用戶端程式庫、REST 或 gRPC 而定，API 的類型、方法和欄位名稱會略有不同：

- REST 是依資源階層及其方法來安排。
- 用戶端程式庫和 gRPC 是依服務及其方法來安排。
- REST 欄位名稱使用駝峰式大小寫，不過 API 服務接受駝峰式大小寫或蛇形大小寫。
- gRPC 欄位名稱使用蛇形大小寫。
- 用戶端程式庫欄位名稱視語言慣用名稱而定，使用標題大小寫、駝峰式大小寫或蛇形大小寫。

## Protocol Buffers


無論您使用的是用戶端程式庫、REST 或 gRPC，底層服務都是使用 [protocol buffers](https://developers.google.com/protocol-buffers) 定義。具體來說，該服務使用 [proto3](https://developers.google.com/protocol-buffers/docs/proto3)。


呼叫 API 時，部分要求或回應欄位可能需要您對 [protocol buffer 知名類型](https://developers.google.com/protocol-buffers/docs/reference/google.protobuf)有基本的瞭解。


此外，呼叫 REST API 時，protocol buffer 的[預設值](https://developers.google.com/protocol-buffers/docs/proto3#default)行為可能會導致 JSON 回應中缺少欄位。這些欄位只是設定為預設值，因此不會包含在回應中。

## API 版本


可用的 API 版本如下：

- **v2**（[正式發布](https://cloud.google.com/products#product-launch-stages)）適用於管理 Gemini Enterprise Agent Platform Workbench 執行個體。
