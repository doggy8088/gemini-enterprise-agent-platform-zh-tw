---
title: "Terraform"
original_title: "Terraform"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/instances/terraform"
lastmod: "2026-11-20T00:25:09+00:00"
---

HashiCorp Terraform 是一種基礎架構即程式碼 (IaC) 工具，可讓您
佈建及管理雲端基礎架構。Terraform 提供名為
*providers* 的外掛程式，讓您可以與雲端供應商和其他 API 互動。您可以使用
*Terraform provider for Google Cloud* 來佈建及管理
Google Cloud 資源，包括 Agent Platform Workbench。

本頁將介紹如何在 Agent Platform Workbench 中使用 Terraform，包括
介紹 Terraform 的運作方式，以及一些可協助您開始在
Google Cloud 上使用 Terraform 的資源。您還可以找到 Agent Platform Workbench 的 Terraform 參考文件連結、
程式碼範例，以及使用 Terraform 佈建
Agent Platform Workbench 資源的指南。

如需瞭解如何在 Google Cloud 上開始使用 Terraform，請參閱
[安裝及設定 Terraform](https://docs.cloud.google.com/docs/terraform/install-configure-terraform.md.txt)，或
[Terraform for Google Cloud 快速入門](https://docs.cloud.google.com/docs/terraform/create-vm-instance.md.txt)。

## Terraform 的運作方式

Terraform 採用宣告式和設定導向的語法，您可以
使用該語法來描述要在
Google Cloud 專案中佈建的基礎架構。撰寫一或多個
Terraform 設定檔來描述這項設定後，您可以使用 Terraform CLI 將此
設定套用至 Agent Platform Workbench 資源。

下列步驟說明 Terraform 的運作方式：

1. 您在 *Terraform 設定檔*中描述要佈建的基礎架構。您不需要撰寫程式碼來說明如何佈建基礎架構，Terraform 會為您佈建基礎架構。
2. 您執行 `terraform plan` 指令，該指令會評估您的設定並產生執行計畫。您可以檢視計畫，並視需要進行變更。
3. 您執行 `terraform apply` 指令，該指令會執行下列
   動作：

   1. 透過在背景呼叫對應的 Agent Platform Workbench API，根據執行計畫佈建您的基礎架構。
   2. 建立 *Terraform 狀態檔案*，這是一個 JSON 檔案，會將設定檔中的資源對應到實際基礎架構中的資源。Terraform 使用此檔案來記錄基礎架構的最新狀態，並判斷何時建立、更新和刪除資源。
   3. 當您執行 `terraform apply` 時，Terraform 會使用狀態檔案中的對應關係，將現有基礎架構與程式碼進行比較，並視需要進行更新：

      - 如果資源物件已在設定檔中定義，但不存在於狀態檔案中，Terraform 會建立該資源。
      - 如果資源物件存在於狀態檔案中，但設定與您的設定檔不同，Terraform 會更新資源以符合您的設定檔。
      - 如果狀態檔案中的資源物件與您的設定檔相符，Terraform 會保持資源不變。

## Agent Platform Workbench 的 Terraform 資源

*資源*是 Terraform 語言中的基本元素。每個資源區塊描述一或多個基礎架構物件，例如虛擬網路或運算執行個體。

下表列出適用於
Agent Platform Workbench 的 Terraform 資源：


| 服務 | Terraform 資源 | 資料來源 |
|---|---|---|
| Agent Platform Workbench | - [`google_workbench_instance`](https://registry.terraform.io/providers/hashicorp/google/latest/docs/resources/workbench_instance) - [`google_workbench_instance_iam`](https://registry.terraform.io/providers/hashicorp/google/latest/docs/resources/workbench_instance_iam) | [`google_workbench_instance_iam_policy`](https://registry.terraform.io/providers/hashicorp/google/latest/docs/data-sources/workbench_instance_iam_policy) |

<br />

## Agent Platform Workbench 的 Terraform 指南

下表列出以 Terraform 為基礎的操作指南和教學課程，適用於
Agent Platform Workbench：


| **指南** | **詳細資料** |
|---|---|
| [建立 Agent Platform Workbench 執行個體](https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/instances/create.md.txt#terraform) | 使用基本設定建立 Agent Platform Workbench 執行個體。 |
| [在 Terraform 上管理閒置關機](https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/instances/idle-shutdown.md.txt#terraform) | 設定 Agent Platform Workbench 執行個體的閒置關機設定。 |
| [升級自訂容器](https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/instances/create-custom-container.md.txt#upgrade-container) | 變更 Terraform 設定中的 `container_image` 欄位，以更新容器承載。 |
| [使用特定中繼資料建立執行個體](https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/instances/manage-metadata.md.txt#terraform) | 使用特定中繼資料建立 Agent Platform Workbench 執行個體。 |

<br />

## Agent Platform Workbench 的 Terraform 模組和藍圖

模組和藍圖可協助您大規模自動佈建和管理
Google Cloud 資源。*模組*是
一組可重複使用的 Terraform 設定檔，可建立 Terraform 資源的邏輯抽象化。*藍圖*是一組可部署且可重複使用的模組，以及實作並記錄特定解決方案的政策。

下表列出與
Agent Platform Workbench 相關的模組和藍圖：


| 模組或藍圖 | 詳細資料 |
|---|---|
| [`ai-notebook`](https://github.com/GoogleCloudPlatform/notebooks-blueprint-security) | 此模組示範如何在 Agent Platform Workbench 執行個體中保護機密資料。 |

<br />

## 後續步驟

- [Agent Platform Workbench 的 Terraform 程式碼範例](https://docs.cloud.google.com/docs/samples.md.txt?language=terraform)
- [Google Cloud 上的 Terraform 文件](https://docs.cloud.google.com/docs/terraform.md.txt)
- [HashiCorp 上的 Google Cloud 供應商文件](https://registry.terraform.io/providers/hashicorp/google/latest/docs)
- [Google Cloud 的基礎架構即程式碼](https://docs.cloud.google.com/docs/terraform/iac-overview.md.txt)
