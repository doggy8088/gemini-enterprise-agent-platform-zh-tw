---
title: "搭配 Terraform 使用 Vertex AI"
original_title: "Use Terraform with Vertex AI"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/start/use-terraform-vertex-ai"
lastmod: "2026-11-20T00:25:38+00:00"
---

Terraform 是一種基礎架構即程式碼 (IaC) 工具，可用來
為多項 Google Cloud 服務佈建資源與權限，
包括 Gemini Enterprise Agent Platform。

Terraform 採用宣告式且以設定為導向的語法，
您可以用來描述想要佈建的基礎架構，
佈建於您的 Agent Platform 專案中。在一或多個 Terraform 設定檔中撰寫此設定後，您可以使用 Terraform CLI 將此設定套用至您的 Agent Platform 資源。

假設您想將標準化設定套用至
特定類型的多項 Gemini Enterprise Agent Platform 資源。使用
Terraform，您可以簡化整個流程，如下所示：

- 在 Terraform 設定檔中描述所選的基礎架構。
  您不需要撰寫程式碼，描述如何使用 Agent Platform API 的物件與方法來佈建此設定。

- 使用 Terraform 評估您的 Terraform 設定並產生
  執行計畫。Terraform 會根據此設定指出
  它計畫對 Agent Platform 基礎架構進行哪些變更。

- 使用 Terraform 套用執行計畫中的變更。
  Terraform 會在背景呼叫 Agent Platform API 來套用
  計畫的變更。

  - 如果 Terraform 設定中定義的 Agent Platform 資源或基礎架構物件不存在，Terraform 會建立它。

  - 如果 Agent Platform 資源或基礎架構物件已存在，但
    設定不同，Terraform 會將其更新為符合您的
    Terraform 設定。

  - 如果任何 Agent Platform 資源或基礎架構物件符合您的 Terraform 設定，Terraform 會保持不變。

## 適用於 Agent Platform 的 Terraform 資源

[Terraform 資源](https://developer.hashicorp.com/terraform/language/resources)代表基礎架構物件。下表列出適用於 Agent Platform 產品與服務的 Terraform 資源，以及 Terraform 設定範例的連結：

| Agent Platform 產品或服務 | Terraform 資源 | Terraform 設定範例 |
|---|---|---|
| [Agent Runtime on Gemini Enterprise Agent Platform](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/use-terraform.md.txt) | [`google_vertex_ai_reasoning_engine`](https://registry.terraform.io/providers/hashicorp/google/latest/docs/resources/vertex_ai_reasoning_engine) | [查看文件](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/use-terraform.md.txt) |
| [Agent Platform Workbench](https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/introduction.md.txt) | [`google_workbench_instance`](https://registry.terraform.io/providers/hashicorp/google/latest/docs/resources/workbench_instance) | [在 GitHub 上查看](https://github.com/terraform-google-modules/terraform-docs-samples/blob/main/vertex_ai/workbench/main.tf) |
| [Agent Platform 代管資料集](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/datasets/overview.md.txt) | [`google_vertex_ai_dataset`](https://registry.terraform.io/providers/hashicorp/google/latest/docs/resources/vertex_ai_dataset) | [在 GitHub 上查看](https://github.com/terraform-google-modules/terraform-docs-samples/blob/main/vertex_ai/dataset/main.tf) |
| [線上推論 (AutoML 與自訂訓練)](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/predictions.md.txt) | [`google_vertex_ai_endpoint`](https://registry.terraform.io/providers/hashicorp/google/latest/docs/resources/vertex_ai_endpoint) | [在 GitHub 上查看](https://github.com/terraform-google-modules/terraform-docs-samples/blob/main/vertex_ai/endpoint/main.tf) |
| [Model Garden](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/model-garden/explore-models.md.txt) | [`google_vertex_ai_endpoint_with_model_garden_deployment`](https://registry.terraform.io/providers/hashicorp/google/latest/docs/resources/vertex_ai_endpoint_with_model_garden_deployment) |
| [Agent Platform Feature Store](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/featurestore/latest/overview.md.txt) | [`google_vertex_ai_feature_group`](https://registry.terraform.io/providers/hashicorp/google/latest/docs/resources/vertex_ai_feature_group) |   |
| [Agent Platform Feature Store](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/featurestore/latest/overview.md.txt) | [`google_vertex_ai_feature_group_feature`](https://registry.terraform.io/providers/hashicorp/google/latest/docs/resources/vertex_ai_feature_group_feature) |   |
| [Agent Platform Feature Store](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/featurestore/latest/overview.md.txt) | [`google_vertex_ai_feature_online_store`](https://registry.terraform.io/providers/hashicorp/google/latest/docs/resources/vertex_ai_feature_online_store) |   |
| [Agent Platform Feature Store](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/featurestore/latest/overview.md.txt) | [`google_vertex_ai_feature_online_store_featureview`](https://registry.terraform.io/providers/hashicorp/google/latest/docs/resources/vertex_ai_feature_online_store_featureview) |   |
| [Vertex ML Metadata](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/ml-metadata/introduction.md.txt) | [`google_vertex_ai_metadata_store`](https://registry.terraform.io/providers/hashicorp/google/latest/docs/resources/vertex_ai_metadata_store) | [在 GitHub 上查看](https://github.com/terraform-google-modules/terraform-docs-samples/blob/main/vertex_ai/metadata_store_cmek/main.tf) |
| [Vector Search](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search/overview.md.txt) | [`google_vertex_ai_index`](https://registry.terraform.io/providers/hashicorp/google/latest/docs/resources/vertex_ai_index) | [在 GitHub 上查看](https://github.com/terraform-google-modules/terraform-docs-samples/blob/main/vertex_ai/index/main.tf) |
| [Vector Search](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search/overview.md.txt) | [`google_vertex_ai_index_endpoint`](https://registry.terraform.io/providers/hashicorp/google/latest/docs/resources/vertex_ai_index_endpoint) |   |
| [Vector Search](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search/overview.md.txt) | [`google_vertex_ai_index_endpoint_deployed_index`](https://registry.terraform.io/providers/hashicorp/google/latest/docs/resources/vertex_ai_index_endpoint_deployed_index) |   |
| [Vertex AI TensorBoard](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/experiments/tensorboard-introduction.md.txt) | [`google_vertex_ai_tensorboard`](https://registry.terraform.io/providers/hashicorp/google/latest/docs/resources/vertex_ai_tensorboard) | [在 GitHub 上查看](https://github.com/terraform-google-modules/terraform-docs-samples/blob/main/vertex_ai/tensorboard/main.tf) |

## 進一步瞭解 Terraform

- [使用 Terraform 佈建代理程式](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/use-terraform.md.txt)

- [Terraform 開發人員網站](https://developer.hashicorp.com/terraform/)

- [什麼是 Terraform？](https://developer.hashicorp.com/terraform/intro)

- [Terraform 語言文件](https://developer.hashicorp.com/terraform/language)

- [Terraform CLI 文件](https://developer.hashicorp.com/terraform/cli)

- [Terraform 登錄檔](https://registry.terraform.io/providers/hashicorp/google/latest/docs/)
