---
title: "選擇端點類型"
original_title: "Choose endpoint type"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/predictions/choose-endpoint-type"
lastmod: "2026-11-20T00:25:30+00:00"
---

如要部署模型以進行線上推論，您需要一個端點。端點可分為下列類型：

- *公開端點*可透過公開網際網路存取。由於不需要私人網路基礎架構，因此使用上較為容易。公開端點有兩種類型：專用與共用。*專用公開端點*是速度較快的端點，可提供正式環境隔離、支援較大的承載大小，且請求逾時較長，相較於*共用公開端點*更具優勢。此外，當您向專用公開端點傳送推論請求時，請求會與其他使用者的流量隔離。基於這些原因，建議將專用公開端點做為最佳做法。

- *使用 Private Service Connect 的專用私人端點*可為內部部署環境與 Google Cloud 之間的私人通訊提供安全連線。您可以使用這些端點，透過 Private Service Connect API 控制 Google API 流量。建議將其做為最佳做法。

- *私人端點*同樣可為您的模型提供安全連線，也可用於內部部署環境與 Google Cloud 之間的私人通訊。它們透過 [VPC 網路對等互連](https://docs.cloud.google.com/vpc/docs/vpc-peering.md.txt)連線使用 [私人服務存取](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/predictions/using-private-endpoints.md.txt)。

> [!NOTE]
> **注意：**經過微調的 Gemini 模型只能部署至共用公開端點。

如要進一步瞭解如何將模型部署至端點，請參閱 [將模型部署至端點](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/deployment.md.txt#deploy_a_model_to_an_endpoint)。

下表比較了支援的端點類型，可用於提供 Gemini Enterprise Agent Platform 線上推論。

> [!NOTE]
> **注意：**Gemini Enterprise Agent Platform 專用線上推論也支援 [Chat Completions API](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/migrate/openai/overview.md.txt)。

|   | [專用公開端點（建議）](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/predictions/create-public-endpoint.md.txt#create_a_dedicated_public_endpoint_recommended) | [共用公開端點](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/predictions/create-public-endpoint.md.txt#create_a_shared_public_endpoint) | [使用 Private Service Connect 的專用私人端點（建議）](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/predictions/private-service-connect.md.txt) | [私人端點](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/predictions/using-private-endpoints.md.txt) |
|---|---|---|---|---|
| 用途 | 預設網路體驗。可從公開網際網路提交請求。 | 預設網路體驗。可從公開網際網路提交請求。 | 建議用於正式環境的企業應用程式。透過確保請求與回應以私人方式傳輸，可改善網路延遲與安全性。 | 建議用於正式環境的企業應用程式。透過確保請求與回應以私人方式傳輸，可改善網路延遲與安全性。 |
| 網路存取 | 使用專用網路平面，透過公開網際網路存取 | 使用共用網路平面，透過公開網際網路存取 | 使用 Private Service Connect 端點的私人網路 | 使用私人服務存取 (VPC 網路對等互連) 的私人網路 |
| VPC Service Controls | 不支援。請改用專用私人端點。 | 支援 | 支援 | 支援 |
| 費用 | [Vertex AI Inference](https://cloud.google.com/products/gemini-enterprise-agent-platform/pricing#prediction-prices) | [Vertex AI Inference](https://cloud.google.com/products/gemini-enterprise-agent-platform/pricing#prediction-prices) | [Vertex AI Inference](https://cloud.google.com/products/gemini-enterprise-agent-platform/pricing#prediction-prices) + [Private Service Connect 端點](https://docs.cloud.google.com/vpc/network-pricing#vpc-pricing) | [Vertex AI Inference](https://docs.cloud.google.com/vpc/pricing#psa-pricing) + [私人服務存取](https://docs.cloud.google.com/vpc/network-pricing#vpc-pricing)（請參閱：「使用 Private Service Connect 端點 (轉送規則) 存取已發佈的服務」） |
| 網路延遲 | 已最佳化 | 未最佳化 | 已最佳化 | 已最佳化 |
| 傳輸中加密 | 使用 CA 簽署憑證的 TLS | 使用 CA 簽署憑證的 TLS | 選用使用自行簽署憑證的 TLS | 無 |
| 推論逾時 | 可設定，最長 1 小時 | 60 秒 | 可設定，最長 1 小時 | 60 秒 |
| 承載大小上限 | 10 MB | 1.5 MB | 10 MB | 10 MB |
| QPM 配額 | 無限制 | 30,000 | 無限制 | 無限制 |
| 通訊協定支援 | HTTP 或 gRPC | HTTP | HTTP 或 gRPC | HTTP |
| 串流支援 | 是 (SSE) | 否 | 是 (SSE) | 否 |
| 流量分配 | 是 | 是 | 是 | 否 |
| 請求與回應記錄 | 是 | 是 | 是 | 否 |
| 存取記錄 | 是 | 是 | 是 | 否 |
| 經過微調的 Gemini 模型部署 | 否 | 是 | 否 | 否 |
| AutoML 模型與可解釋性 | 否 | 是 | 否 | 否 |
| 支援的用戶端程式庫 | [Agent Platform SDK for Python](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/start/install-sdk.md.txt) | [Gemini Enterprise Agent Platform 用戶端程式庫](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/start/client-libraries.md.txt)、[Agent Platform SDK for Python](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/start/install-sdk.md.txt) | [Agent Platform SDK for Python](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/start/install-sdk.md.txt) | [Agent Platform SDK for Python](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/start/install-sdk.md.txt) |

## 後續步驟

- 進一步瞭解 [將模型部署至端點](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/deployment.md.txt)。
