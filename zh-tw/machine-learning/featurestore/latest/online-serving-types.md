---
title: "線上供應類型"
original_title: "Online Serving Types"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/featurestore/latest/online-serving-types"
lastmod: "2026-11-20T00:25:16+00:00"
---

Vertex AI Feature Store 提供下列線上供應類型，您可以用來為線上預測供應特徵：

- [Bigtable 線上供應](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/featurestore/latest/online-serving-types.md.txt#bigtable_serving)

- [Optimized 線上供應](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/featurestore/latest/online-serving-types.md.txt#optimized_serving)
  （[已淘汰](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/featurestore/latest/online-serving-types.md.txt#optimized_serving)），您可以選擇下列其中一種設定：

  - [使用公開端點的 Optimized 線上供應](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/featurestore/latest/online-serving-types.md.txt#optimized_public)

  - [使用 Private Service Connect 端點的 Optimized 線上供應](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/featurestore/latest/online-serving-types.md.txt#optimized_private)

## Bigtable 線上供應

Bigtable 線上供應適用於資料量龐大（TB 等級的資料）且需要高資料耐久性的情境。
Bigtable 線上供應的特徵檢視同時支援
[排程與持續資料同步](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/featurestore/latest/create-featureview.md.txt#sync_featuredata)。

請注意，Bigtable 線上供應不支援嵌入管理。如果您想管理及供應嵌入，請使用
[Vector Search](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search/overview.md.txt)。

如要使用 Bigtable 線上供應，您需要執行下列步驟：

1. [建立 Bigtable 線上供應的線上商店。](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/featurestore/latest/create-onlinestore.md.txt#create_fos_bigtable)

2. [建立特徵檢視執行個體。](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/featurestore/latest/create-featureview.md.txt)

3. [使用 Bigtable 線上供應擷取特徵值。](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/featurestore/latest/serve-feature-values.md.txt#bigtable_serving)

## Optimized 線上供應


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

使用 Optimized 線上供應時，您可以透過公開端點或 Private Service Connect 端點供應特徵值。

所有為 Optimized 線上供應建立的線上商店執行個體都支援嵌入管理。

Optimized 線上供應支援排程資料同步，但不支援特徵檢視的持續資料同步。如果您想使用持續資料同步，將資料從 BigQuery 資料來源近乎即時地同步到特徵檢視，請使用 Bigtable 線上供應。

### 使用公開端點的 Optimized 線上供應

根據預設，為 Optimized 線上供應建立的線上商店可讓您透過公開端點供應特徵。如要使用具有公開端點的 Optimized 線上供應，您需要執行下列步驟：

1. [建立使用公開端點的 Optimized 線上供應線上商店。](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/featurestore/latest/create-onlinestore.md.txt#create_fos_optimized_public)

2. [建立特徵檢視執行個體。](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/featurestore/latest/create-featureview.md.txt)

3. [使用 Optimized 線上供應從公開端點擷取特徵值。](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/featurestore/latest/serve-feature-values.md.txt#optimized_serving_public)

### 使用 Private Service Connect 端點的 Optimized 線上供應

Private Service Connect 端點是專用的供應端點。如要使用具有 Private Service Connect 端點的 Optimized 線上供應，您需要執行下列步驟：

1. [建立使用 Private Service Connect 端點的 Optimized 線上供應線上商店。](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/featurestore/latest/create-onlinestore.md.txt#create_fos_optimized_private)

2. [建立特徵檢視執行個體。](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/featurestore/latest/create-featureview.md.txt)

3. [使用 Optimized 線上供應從 Private Service Connect 端點擷取特徵值。](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/featurestore/latest/serve-feature-values.md.txt#optimized_serving_private)

## 設定線上供應，只供應 null 特徵值或只供應非 null 特徵值

在線上供應期間，如果您只想供應最新的特徵值（包括 null 值），必須使用下列設定：

1. [建立特徵群組來登錄特徵資料來源](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/featurestore/latest/create-featuregroup.md.txt)，並將 `dense` 參數設為 `true`。

2. 在[建立線上商店執行個體](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/featurestore/latest/create-onlinestore.md.txt)時，選擇 Bigtable 線上供應。

3. 在[建立特徵檢視](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/featurestore/latest/create-featureview.md.txt)時，使用 `cron` 參數設定排程資料同步。

如果您在設定特徵資料來源與線上供應時使用任何其他設定，Vertex AI Feature Store 就只會供應最新的非 null 特徵值。如果某個特徵的最新值為 null，Vertex AI Feature Store 會供應該特徵最近的非 null 歷史值。如果沒有可用的非 null 歷史值，Vertex AI Feature Store 就會以 null 作為特徵值供應。

## 後續步驟

- 瞭解如何[建立線上商店執行個體](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/featurestore/latest/create-onlinestore.md.txt)。

- 瞭解如何[建立特徵檢視](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/featurestore/latest/update-feature.md.txt)。

- 瞭解如何[供應特徵值](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/featurestore/latest/serve-feature-values.md.txt)。
