---
title: "總覽"
original_title: "Overview"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/featurestore/latest/overview"
lastmod: "2026-11-20T00:25:30+00:00"
---

Gemini Enterprise Agent Platform 上的 Feature Store 是一項代管、雲端原生的特徵商店服務，是 Gemini Enterprise Agent Platform 不可或缺的一部分。它可讓您在 BigQuery 資料表或檢視表中管理特徵資料，簡化 ML 特徵管理與線上供應流程。接著，您就能直接從 BigQuery 資料來源線上供應特徵。

Agent Platform Feature Store 會佈建資源，讓您透過指定特徵資料來源來設定線上供應。接著，它會充當與 BigQuery 資料來源介接的中繼資料層，直接從 BigQuery 供應最新的特徵值，以低延遲進行線上預測。

在 Agent Platform Feature Store 中，包含特徵資料的 BigQuery 資料表或檢視表共同構成「離線商店」。您可以在離線商店中維護特徵值，包括歷史特徵資料。由於所有特徵資料都維護在 BigQuery 中，Agent Platform Feature Store 不需要在 Gemini Enterprise Agent Platform 內另行佈建獨立的離線商店。此外，如果您想使用離線商店中的資料訓練 ML 模型，可以使用 BigQuery 的 API 與功能來匯出或擷取資料。

使用 Agent Platform Feature Store 設定並開始線上供應的工作流程可概述如下：

1. 在 BigQuery 中準備資料來源。

2. 選用：建立特徵群組與特徵來登錄資料來源。

3. 設定線上商店與特徵檢視資源，將特徵資料來源與線上供應叢集連結。

4. 從特徵檢視線上供應最新的特徵值。

## Agent Platform Feature Store 資料模型與資源

本節說明與 Agent Platform Feature Store 下列層面相關的資料模型與資源：

- [在 BigQuery 中準備資料來源](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/featurestore/latest/overview.md.txt#data_source_prep)

- [Feature Registry 設定](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/featurestore/latest/overview.md.txt#feature_registry_setup)

- [線上供應設定](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/featurestore/latest/overview.md.txt#online_serving_setup)

- [線上供應](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/featurestore/latest/overview.md.txt#online_serving)

### 在 BigQuery 中準備資料來源

在線上供應期間，Agent Platform Feature Store 會使用來自 BigQuery 資料來源的特徵資料。在您設定 Feature Registry 或線上供應資源之前，必須先將特徵資料儲存在一或多個 BigQuery 資料表或檢視表中。

在 BigQuery 資料表或檢視表中，每個資料欄代表一個特徵。每一列包含對應不重複 ID 的特徵值。如需瞭解如何在 BigQuery 中準備特徵資料，請參閱[準備資料來源](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/featurestore/latest/prepare-data-source.md.txt)。

舉例來說，在圖 1 中，BigQuery 資料表包含下列資料欄：

- **`f1` 與 `f2`**：特徵資料欄。

- **`entity_id`**：ID 資料欄，包含用來識別每筆特徵記錄的不重複 ID。

- **`feature_timestamp`：** 時間戳記資料欄。

![包含特徵 f1 與 f2 的特徵檢視，採用時間序列格式。](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/featurestore/images/sample-source-table-bq.png) **圖 1.** BigQuery 資料來源範例。

由於您是在 BigQuery 中準備資料來源，而不是在 Gemini Enterprise Agent Platform 中，因此在這個階段不需要建立任何 Gemini Enterprise Agent Platform 資源。

### Feature Registry 設定

在 BigQuery 中準備好資料來源之後，您可以在 Feature Registry 中登錄這些資料來源，包括特定的特徵資料欄。

登錄特徵是選用步驟。即使您未將 BigQuery 資料來源加入 Feature Registry，也可以線上供應特徵。不過，在下列情境中，登錄特徵會更有優勢：

- 您的資料包含同一個實體 ID 的多筆執行個體，且您需要以帶有時間戳記資料欄的時間序列格式準備資料。當您登錄特徵時，Agent Platform Feature Store 會查閱時間戳記，只供應最新的特徵值。

- 您想從資料來源登錄特定的特徵資料欄。

- 您想匯總多個資料來源的特定資料欄，來定義特徵檢視執行個體。

- 您想監控特徵統計資料並偵測特徵漂移。

> [!CAUTION]
> **警告：** 如果您選擇不登錄特徵，必須確保每一列在 `ID` 資料欄中都包含不重複的值。詳情請參閱[資料來源準備指南](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/featurestore/latest/prepare-data-source.md.txt#guidelines)。

Feature Registry 中有兩種類型的 Agent Platform Feature Store 資源：

- [特徵資料的 Feature Registry 資源](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/featurestore/latest/overview.md.txt#feature_registry_resources)

- [特徵監控的 Feature Registry 資源](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/featurestore/latest/overview.md.txt#feature_registry_resources_monitoring)

#### 特徵資料的 Feature Registry 資源

如要在 Feature Registry 中登錄特徵資料，您需要建立下列 Agent Platform Feature Store 資源：

- **特徵群組**（[`FeatureGroup`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.featureGroups.md.txt#resource:-featuregroup)）：
  `FeatureGroup` 資源與特定的 BigQuery 來源資料表或檢視表建立關聯。它代表特徵資料欄的邏輯分組，這些資料欄由 `Feature` 資源表示。
  特徵群組也包含一或多個實體 ID 資料欄，用來識別特徵記錄。如果特徵資料採用時間序列格式，特徵群組也必須包含時間戳記資料欄。如需瞭解如何建立特徵群組，請參閱[建立特徵群組](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/featurestore/latest/create-featuregroup.md.txt)。

- **特徵**（[`Feature`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.featureGroups.features.md.txt#resource:-feature)）：
  `Feature` 資源代表特定的資料欄，其中包含來自與其父項 `FeatureGroup` 資源建立關聯的特徵資料來源的特徵值。如需瞭解如何在特徵群組中建立特徵，請參閱[建立特徵](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/featurestore/latest/create-feature.md.txt)。

舉例來說，圖 2 說明一個特徵群組，其中包含特徵資料欄 `f1` 與 `f2`，來源是與該特徵群組建立關聯的 BigQuery 資料表。BigQuery 資料來源包含四個特徵資料欄，其中兩個資料欄匯總構成特徵群組。特徵群組也包含一個實體 ID 資料欄與一個特徵時間戳記資料欄。
![包含特徵 f1 與 f2 的特徵群組，採用時間序列格式。](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/featurestore/images/sample-source-table-fg.png) **圖 2.** `FeatureGroup` 範例，其中包含兩個來自 BigQuery 資料來源的 `Feature` 資料欄。

#### 特徵監控的 Feature Registry 資源

特徵監控資源可讓您監控使用 `FeatureGroup` 與 `Feature` 資源登錄的特徵資料。您可以建立下列與特徵監控相關的資源：

- **特徵監控器**（[`FeatureMonitor`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.featureGroups.featureMonitors.md.txt#FeatureMonitor)）：
  `FeatureMonitor` 資源與一個 `FeatureGroup` 資源，以及該特徵群組內的一或多個特徵建立關聯。它會指定監控排程。您可以建立多個特徵監控器資源，為特徵群組內的同一組特徵設定不同的監控排程。舉例來說，如果特徵 `f1` 與 `f2` 每小時更新一次，但特徵 `f3` 與 `f4` 每天更新一次，您可以建立兩個特徵監控器資源來有效監控這些特徵：

  - 特徵監控器 `fm1`，每小時對特徵 `f1` 與 `f2` 執行一次監控工作。

  - 特徵監控器 `fm2`，每天對特徵 `f3` 與 `f4` 執行一次監控工作。

- **特徵監控工作**（[`FeatureMonitorJob`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.featureGroups.featureMonitors.featureMonitorJobs.md.txt#FeatureMonitorJob)）：
  `FeatureMonitorJob` 資源包含執行特徵監控工作時擷取的特徵統計資料與資訊。它也可以包含在特徵資料中偵測到的異常資訊，例如特徵漂移。

如需瞭解如何建立特徵監控資源，請參閱
[監控特徵異常](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/featurestore/latest/monitor-features.md.txt)。

### 線上供應設定

如要為線上預測供應特徵，您必須定義並設定至少一個線上供應叢集，並將其與您的特徵資料來源或 Feature Registry 資源建立關聯。在 Agent Platform Feature Store 中，線上供應叢集稱為「線上商店」執行個體。一個線上商店執行個體可以包含多個「特徵檢視」執行個體，其中每個特徵檢視都與一個特徵資料來源建立關聯。

#### 線上供應資源

如要設定線上供應，您必須建立下列 Agent Platform Feature Store 資源：

- **線上商店**（[`FeatureOnlineStore`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.featureOnlineStores.md.txt#resource:-featureOnlineStore)）：
  [`FeatureOnlineStore`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.featureOnlineStores.md.txt#resource:-featureOnlineStore)
  資源代表線上供應叢集執行個體，包含線上供應設定，例如線上供應節點的數量。線上商店執行個體不會指定特徵資料的來源，而是包含 `FeatureView` 資源，由其指定 BigQuery 或 Feature Registry 中的特徵資料來源。如需瞭解如何建立線上商店執行個體，請參閱[建立線上商店執行個體](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/featurestore/latest/create-onlinestore.md.txt)。

- **特徵檢視**（[`FeatureView`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.featureOnlineStores.featureViews.md.txt#resource:-featureView)）：
  [`FeatureView`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.featureOnlineStores.featureViews.md.txt#resource:-featureView)
  資源是線上商店執行個體中特徵的邏輯集合。建立特徵檢視時，您可以透過下列任一方式指定特徵資料來源的位置：

  - 將 Feature Registry 中的一或多個特徵群組與特徵建立關聯。特徵群組會指定 BigQuery 資料來源的位置。特徵群組中的特徵則指向該資料來源中的特定特徵資料欄。

  - 或者，直接關聯 BigQuery 來源資料表或檢視表。

  如需瞭解如何在線上商店中建立特徵檢視執行個體，請參閱[建立特徵檢視](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/featurestore/latest/create-featureview.md.txt)。

舉例來說，圖 3 說明一個特徵檢視，其中包含特徵資料欄 `f2` 與 `f4`，來源是兩個與 BigQuery 資料表建立關聯的不同特徵群組。
![包含特徵 f2 與 f4 的特徵檢視，來源為兩個特徵群組。](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/featurestore/images/sample-source-table-fv.png) **圖 3.** `FeatureView` 範例，其中包含來自兩個不同特徵群組的特徵。

### 線上供應

Agent Platform Feature Store 提供下列類型的線上供應，用於即時線上預測：

- **Bigtable 線上供應**適用於供應大量資料（TB 等級的資料）。Bigtable 線上供應不支援
  [嵌入](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/featurestore/latest/overview.md.txt#embedding)。如果您需要供應經常更新的大量資料，且不需要供應嵌入，請使用 Bigtable 線上供應。

- **Optimized 線上供應（[已淘汰](https://docs.cloud.google.com/vertex-ai/docs/deprecations.md.txt)）**
  可讓您以超低延遲線上供應特徵。
  Optimized 線上供應也支援嵌入管理。

  如要使用 Optimized 線上供應，您需要設定公開端點或專用的 Private Service Connect 端點。

如要瞭解在設定特徵之後，如何在 Agent Platform Feature Store 中設定線上供應，請參閱[線上供應類型](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/featurestore/latest/online-serving-types.md.txt)。

## 用於批次預測或模型訓練的離線供應

由於您不需要將特徵資料從 BigQuery 複製或匯入 Gemini Enterprise Agent Platform 中獨立的離線商店，因此可以使用 BigQuery 的資料管理與匯出功能來進行下列操作：

- 查詢特徵資料，包括[特定時間點的歷史資料](https://docs.cloud.google.com/bigquery/docs/access-historical-data.md.txt#query_data_at_a_point_in_time)。

- [預先處理](https://docs.cloud.google.com/bigquery/docs/preprocess-overview.md.txt)並[匯出](https://docs.cloud.google.com/bigquery/docs/exporting-data.md.txt)特徵資料，用於模型訓練與批次預測。

如需瞭解使用 BigQuery 進行機器學習的詳情，請參閱
[BigQuery ML 簡介](https://docs.cloud.google.com/bigquery/docs/bqml-introduction.md.txt)。

## Agent Platform Feature Store 術語

### 與特徵工程相關的術語


##### **特徵工程**

- 特徵工程是將原始機器學習（ML）資料轉換為可用於訓練 ML 模型或進行推論的特徵的程序。

<br />


##### **特徵**

- 在機器學習（ML）中，特徵是執行個體或實體的一項特性或屬性，用作訓練 ML 模型或進行推論的輸入。

<br />


##### **特徵值**

- 特徵值對應執行個體或實體的某個特徵（屬性）實際且可測量的值。不重複實體的一組特徵值，構成對應該實體的特徵記錄。

<br />


##### **特徵時間戳記**

- 特徵時間戳記表示實體的特定特徵記錄中這組特徵值產生的時間。

<br />


##### **特徵記錄**

- 特徵記錄是描述不重複實體在特定時間點之屬性的所有特徵值的匯總。

<br />

### 與 Feature Registry 相關的術語


##### **特徵登錄庫**

- 特徵登錄庫是記錄您想為線上推論供應之特徵資料來源的中央介面。詳情請參閱 [Feature Registry 設定](https://cloud.google.com/vertex-ai/docs/featurestore/latest/overview#feature_registry_setup)。

<br />


##### **特徵群組**

- 特徵群組是特徵登錄庫資源，對應包含特徵資料的 BigQuery 來源資料表或檢視表。特徵檢視可能包含特徵，可以視為資料來源中特徵資料欄的邏輯分組。

<br />

### 與特徵供應相關的術語


##### **特徵供應**

- 特徵供應是匯出或擷取特徵值以供訓練或推論的程序。在 Vertex AI 中，特徵供應有兩種類型：線上供應與離線供應。線上供應會擷取特徵資料來源子集的最新特徵值，用於線上推論。離線或批次供應則會匯出大量特徵資料（包括歷史資料），用於離線處理，例如 ML 模型訓練。

<br />


##### **離線商店**

- 離線商店是儲存近期與歷史特徵資料的儲存設施，通常用於訓練 ML 模型。離線商店也包含最新的特徵值，您可以將其供應給線上推論使用。

<br />


##### **線上商店**

- 在特徵管理中，線上商店是儲存最新特徵值的儲存設施，用於供應給線上推論使用。

<br />


##### **特徵檢視**

- 特徵檢視是從 BigQuery 資料來源具體化到線上商店執行個體的特徵邏輯集合。特徵檢視會儲存客戶的特徵資料並定期重新整理，這些資料會定期從 BigQuery 來源重新整理。特徵檢視會直接與特徵資料儲存空間建立關聯，或透過與特徵登錄庫資源的關聯建立關聯。

<br />

## 位置限制

所有 Agent Platform Feature Store 資源都必須與您的 BigQuery 資料來源位於相同區域或相同多區域位置。舉例來說，如果特徵資料來源位於 `us-central1`，您就只能在 `us-central1` 或 `US` 多區域位置建立 `FeatureOnlineStore` 執行個體。

> [!CAUTION]
> **警告：** 不支援使用來自雙區域值區的來源資料。

### 特徵標籤

您可以在建立資源期間或之後，為資源加入標籤。如需瞭解如何為現有的 Agent Platform Feature Store 資源加入標籤，請參閱
[更新標籤](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/featurestore/latest/feature-labels.md.txt)。

### 資源版本中繼資料

Agent Platform Feature Store 只支援特徵的版本 `0`。

## 特徵監控

Agent Platform Feature Store 可讓您設定特徵監控，擷取特徵統計資料並偵測特徵資料中的異常。您可以設定監控排程來定期執行監控工作，也可以手動執行監控工作。如需瞭解如何設定特徵監控與執行特徵監控工作，請參閱
[監控特徵異常](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/featurestore/latest/monitor-features.md.txt)。

## 嵌入管理與向量擷取


> [!CAUTION]
>
> Gemini Enterprise Agent Platform Feature Store 的 Optimized 線上供應已淘汰。
> 自 2026 年 5 月 17 日起，將不再加入新功能，只提供重大
> 修補程式。2027 年 2 月 17 日，這項功能將完全
> 停用，API 將不再提供。
>
>
> 如要改善延遲與費用最佳化，請遷移至
> [Bigtable 線上供應](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/featurestore/latest/online-serving-types.md.txt#bigtable_serving)。
> 如要有效儲存與供應嵌入，請使用專用的
> [Vector Search](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search/overview.md.txt)。

<br />

Agent Platform Feature Store 中的 Optimized 線上供應支援嵌入管理。您可以將嵌入以一般 `double` 陣列的形式儲存在 BigQuery 中。使用 Agent Platform Feature Store 的嵌入管理功能，您可以執行向量相似度搜尋，擷取與指定實體或嵌入值近似最近鄰的實體。

如要在 Agent Platform Feature Store 中使用嵌入管理，您需要進行下列操作：

- 設定 BigQuery 資料來源以支援嵌入，方法是加入
  `embedding` 資料欄。您可以視需要加入篩選與 crowding 資料欄。
  詳情請參閱
  [資料來源準備指南](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/featurestore/latest/prepare-data-source.md.txt#guidelines)。

- [建立 Optimized 線上供應的線上商店執行個體。](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/featurestore/latest/create-onlinestore.md.txt#create_fos_optimized)

- 在建立特徵檢視時指定 `embedding` 資料欄。如需瞭解如何建立支援嵌入的特徵檢視，請參閱[為特徵檢視設定向量擷取](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/featurestore/latest/create-featureview.md.txt#configure-vectorretrieval)。

如需瞭解如何在 Agent Platform Feature Store 中執行向量相似度搜尋，請參閱[執行實體的向量搜尋](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/featurestore/latest/embeddings-search.md.txt)。

## 資料保留

Agent Platform Feature Store 會根據資料來源中與特徵值建立關聯的時間戳記，保留不重複 ID 的最新特徵值。線上商店沒有資料保留期限。

由於離線商店是由 BigQuery 佈建，BigQuery 的資料保留限制或配額可能適用於特徵資料來源，包括歷史特徵值。
[進一步瞭解 BigQuery 的配額與限制](https://docs.cloud.google.com/bigquery/quotas.md.txt)。

## 配額與限制

Agent Platform Feature Store 會強制執行配額與限制，透過設定用量限制協助您管理資源，並防止用量出現不可預見的暴增，保護 Google Cloud 使用者社群。如要在不觸及這些限制的情況下有效使用 Agent Platform Feature Store 資源，請查看 [Agent Platform Feature Store 配額與限制](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/quotas#feature_store)。

## 定價

如需瞭解 Agent Platform Feature Store 的資源用量定價，請參閱 [Agent Platform Feature Store 定價](https://cloud.google.com/products/gemini-enterprise-agent-platform/pricing#agent-platform-feature-store)。

## 筆記本教學課程

使用下列範例與教學課程，進一步瞭解 Gemini Enterprise Agent Platform 上的 Feature Store。


### 使用 Vertex AI Feature Store Bigtable 線上供應進行線上特徵供應與 BigQuery 資料擷取

|---|---|
| ![](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/machine-learning/featurestore/images/icon-vertex.png) | 在本教學課程中，您將瞭解如何使用 Vertex AI Feature Store 中的 Bigtable 線上供應，線上供應並擷取 BigQuery 中的特徵值。[在 Colab 中開啟](https://colab.research.google.com/github/GoogleCloudPlatform/vertex-ai-samples/blob/main/notebooks/official/feature_store/online_feature_serving_and_fetching_bigquery_data_with_feature_store_bigtable.ipynb) \| [在 Colab Enterprise 中開啟](https://console.cloud.google.com/agent-platform/colab/import/https%3A%2F%2Fraw.githubusercontent.com%2FGoogleCloudPlatform%2Fvertex-ai-samples%2Fmain%2Fnotebooks%2Fofficial%2Ffeature_store%2Fonline_feature_serving_and_fetching_bigquery_data_with_feature_store_bigtable.ipynb) \| [在 GitHub 上查看](https://github.com/GoogleCloudPlatform/vertex-ai-samples/blob/main/notebooks/official/feature_store/online_feature_serving_and_fetching_bigquery_data_with_feature_store_bigtable.ipynb) |

<br />

### 使用 Vertex AI Feature Store 進行 BigQuery 資料的線上特徵供應與向量擷取

|---|---|
| ![](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/machine-learning/featurestore/images/icon-vertex.png) | 在本教學課程中，您將瞭解如何使用 Vertex AI Feature Store，線上供應並對 BigQuery 中的特徵值進行向量擷取。[在 Colab 中開啟](https://colab.research.google.com/github/GoogleCloudPlatform/vertex-ai-samples/blob/main/notebooks/official/feature_store/online_feature_serving_and_vector_retrieval_bigquery_data_with_feature_store.ipynb) \| [在 Colab Enterprise 中開啟](https://console.cloud.google.com/agent-platform/colab/import/https%3A%2F%2Fraw.githubusercontent.com%2FGoogleCloudPlatform%2Fvertex-ai-samples%2Fmain%2Fnotebooks%2Fofficial%2Ffeature_store%2Fonline_feature_serving_and_vector_retrieval_bigquery_data_with_feature_store.ipynb) \| [在 GitHub 上查看](https://github.com/GoogleCloudPlatform/vertex-ai-samples/blob/main/notebooks/official/feature_store/online_feature_serving_and_vector_retrieval_bigquery_data_with_feature_store.ipynb) |

<br />

### Vertex AI Feature Store 特徵檢視 Service Agents

|---|---|
| ![](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/machine-learning/featurestore/images/icon-vertex.png) | 在本教學課程中，您將瞭解如何啟用特徵檢視 Service Agents，並授予每個特徵檢視存取所用特定來源資料的權限。[在 Colab 中開啟](https://colab.research.google.com/github/GoogleCloudPlatform/vertex-ai-samples/blob/main/notebooks/official/feature_store/vertex_ai_feature_store_feature_view_service_agents.ipynb) \| [在 Colab Enterprise 中開啟](https://console.cloud.google.com/agent-platform/colab/import/https%3A%2F%2Fraw.githubusercontent.com%2FGoogleCloudPlatform%2Fvertex-ai-samples%2Fmain%2Fnotebooks%2Fofficial%2Ffeature_store%2Fvertex_ai_feature_store_feature_view_service_agents.ipynb) \| [在 GitHub 上查看](https://github.com/GoogleCloudPlatform/vertex-ai-samples/blob/main/notebooks/official/feature_store/vertex_ai_feature_store_feature_view_service_agents.ipynb) |

<br />

### Vertex AI Feature Store 架構的 LLM 接地教學課程

|---|---|
| ![](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/machine-learning/featurestore/images/icon-vertex.png) | 在本教學課程中，您將瞭解如何將使用者提供的資料分塊，然後使用具有嵌入產生功能的大型語言模型（LLM）為每個區塊產生嵌入向量。產生的嵌入向量資料集接著可以載入 Vertex AI Feature Store，實現快速的特徵擷取與有效的線上供應。[在 Colab 中開啟](https://colab.research.google.com/github/GoogleCloudPlatform/vertex-ai-samples/blob/main/notebooks/official/feature_store/vertex_ai_feature_store_based_llm_grounding_tutorial.ipynb) \| [在 Colab Enterprise 中開啟](https://console.cloud.google.com/agent-platform/colab/import/https%3A%2F%2Fraw.githubusercontent.com%2FGoogleCloudPlatform%2Fvertex-ai-samples%2Fmain%2Fnotebooks%2Fofficial%2Ffeature_store%2Fvertex_ai_feature_store_based_llm_grounding_tutorial.ipynb) \| [在 GitHub 上查看](https://github.com/GoogleCloudPlatform/vertex-ai-samples/blob/main/notebooks/official/feature_store/vertex_ai_feature_store_based_llm_grounding_tutorial.ipynb) |

<br />

### 使用 Vertex AI Feature Store 與 BigQuery 建構 GenAI RAG 應用程式

|---|---|
| ![](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/machine-learning/featurestore/images/icon-vertex.png) | 在本教學課程中，您將瞭解如何使用 BigQuery 向量搜尋與 Vertex AI Feature Store，為您的 Gen AI 應用程式建構低延遲向量搜尋系統。[在 Colab 中開啟](https://colab.research.google.com/github/GoogleCloudPlatform/generative-ai/blob/main/gemini/use-cases/retrieval-augmented-generation/rag_qna_with_bq_and_featurestore.ipynb) \| [在 Colab Enterprise 中開啟](https://console.cloud.google.com/agent-platform/colab/import/https%3A%2F%2Fraw.githubusercontent.com%2FGoogleCloudPlatform%2Fgenerative-ai%2Fmain%2Fgemini%2Fuse-cases%2Fretrieval-augmented-generation%2Frag_qna_with_bq_and_featurestore.ipynb) \| [在 GitHub 上查看](https://github.com/GoogleCloudPlatform/generative-ai/blob/main/gemini/use-cases/retrieval-augmented-generation/rag_qna_with_bq_and_featurestore.ipynb) |

<br />

### 在 Vertex AI Feature Store 中設定 IAM 政策

|---|---|
| ![](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/machine-learning/featurestore/images/icon-vertex.png) | 在本教學課程中，您將瞭解如何設定 IAM 政策，控管對 Vertex AI Feature Store 中儲存的資源與資料的存取。[在 Colab 中開啟](https://colab.research.google.com/github/GoogleCloudPlatform/vertex-ai-samples/blob/main/notebooks/official/feature_store/vertex_ai_feature_store_iam_policy.ipynb) \| [在 Colab Enterprise 中開啟](https://console.cloud.google.com/agent-platform/colab/import/https%3A%2F%2Fraw.githubusercontent.com%2FGoogleCloudPlatform%2Fvertex-ai-samples%2Fmain%2Fnotebooks%2Fofficial%2Ffeature_store%2Fvertex_ai_feature_store_iam_policy.ipynb) \| [在 GitHub 上查看](https://github.com/GoogleCloudPlatform/vertex-ai-samples/blob/main/notebooks/official/feature_store/vertex_ai_feature_store_iam_policy.ipynb) |

<br />

## 後續步驟

- 瞭解如何[在 BigQuery 中設定資料](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/featurestore/latest/prepare-data-source.md.txt)。

- 瞭解如何建立[特徵群組](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/featurestore/latest/create-featuregroup.md.txt)與[特徵](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/featurestore/latest/create-feature.md.txt)。

- 瞭解如何[建立線上商店執行個體](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/featurestore/latest/create-onlinestore.md.txt)。
