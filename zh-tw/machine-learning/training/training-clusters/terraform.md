---
title: "使用 Terraform 佈建 Managed Training Clusters 資源"
original_title: "Provision Managed Training Clusters resources with Terraform"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/training-clusters/terraform"
lastmod: "2026-11-20T07:32:32+00:00"
---

* [Home](https://docs.cloud.google.com/)
* [Documentation](https://docs.cloud.google.com/docs)
* [AI and ML](https://docs.cloud.google.com/docs/ai-ml)
* [Gemini Enterprise Agent Platform](https://docs.cloud.google.com/gemini-enterprise-agent-platform)
* [Models](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models)

提供意見回饋

# 使用 Terraform 佈建 Managed Training Clusters 資源 Stay organized with collections Save and categorize content based on your preferences.



如果您有興趣使用 Gemini Enterprise Agent Platform 上的 Managed Training Clusters，請聯絡您的業務代表以取得存取權。

您可以使用 Terraform 建立、更新、匯入及刪除 Managed Training Clusters 中的 Slurm 叢集。`google_vertex_ai_model_development_cluster` 資源適用於 `google-beta` 供應器 8.11.0 以上版本。

HashiCorp Terraform 是一種基礎架構即程式碼 (IaC) 工具，可讓您佈建及管理雲端基礎架構。Terraform 提供稱為「供應器」(providers) 的外掛程式，可讓您與雲端供應商及其他 API 互動。您可以使用 *Terraform provider for Google Cloud* 來佈建及管理 Google Cloud 資源，包括 Managed Training Clusters。

本頁將介紹如何在 Managed Training Clusters 中使用 Terraform，包括 Terraform 運作方式的簡介，以及可協助您開始在 Google Cloud 上使用 Terraform 的資源。您也會找到 Managed Training Clusters 的 Terraform 參考文件連結、程式碼範例，以及使用 Terraform 佈建 Managed Training Clusters 資源的指南。

如需瞭解如何在 Google Cloud 上開始使用 Terraform，請參閱[安裝及設定 Terraform](/docs/terraform/install-configure-terraform)或 [Terraform for Google Cloud 快速入門](/docs/terraform/create-vm-instance)。

## Terraform 的運作方式

Terraform 具有宣告式且以設定為導向的語法，可用來描述您要在 Google Cloud 專案中佈建的基礎架構。在一或多個 Terraform 設定檔中撰寫此設定後，您可以使用 Terraform CLI 將此設定套用至 Managed Training Clusters 資源。

以下步驟說明 Terraform 的運作方式：

1. 您可以在 *Terraform 設定檔*中描述要佈建的基礎架構。您無需撰寫說明如何佈建基礎架構的程式碼。Terraform 會為您佈建基礎架構。
2. 執行 `terraform plan` 指令，該指令會評估您的設定並產生執行計畫。您可以檢閱計畫並視需要進行變更。
3. 執行 `terraform apply` 指令，該指令會執行下列動作：

   1. 透過在背景呼叫對應的 Managed Training Clusters API，根據執行計畫佈建基礎架構。
   2. 建立 *Terraform 狀態檔案*，這是一個 JSON 檔案，可將設定檔中的資源對應至實際基礎架構中的資源。Terraform 會使用此檔案記錄基礎架構的最新狀態，並判斷何時建立、更新及刪除資源。
   3. 執行 `terraform apply` 時，Terraform 會使用狀態檔案中的對應關係，將現有基礎架構與程式碼進行比較，並視需要進行更新：

      * 如果設定檔中定義了資源物件，但狀態檔案中不存在，Terraform 會建立該資源。
      * 如果狀態檔案中存在資源物件，但其設定與設定檔不同，Terraform 會更新資源以符合設定檔。
      * 如果狀態檔案中的資源物件與設定檔相符，Terraform 會保持資源不變。

## Managed Training Clusters 的 Terraform 資源

*資源*是 Terraform 語言中的基本元素。每個資源區塊會描述一或多個基礎架構物件，例如虛擬網路或運算執行個體。

下表列出 Managed Training Clusters 適用的 Terraform 資源：

| 服務 | Terraform 資源 | 資料來源 |
| --- | --- | --- |
| Managed Training Clusters (Slurm 叢集) | [`google_vertex_ai_model_development_cluster`](https://registry.terraform.io/providers/hashicorp/google-beta/latest/docs/resources/vertex_ai_model_development_cluster) | None |

## 後續步驟

* [Google Cloud 上的 Terraform 文件](/docs/terraform)
* [HashiCorp 的 Google Cloud 供應器文件](https://registry.terraform.io/providers/hashicorp/google/latest/docs)
* [Google Cloud 的基礎架構即程式碼](/docs/terraform/iac-overview)




提供意見回饋
