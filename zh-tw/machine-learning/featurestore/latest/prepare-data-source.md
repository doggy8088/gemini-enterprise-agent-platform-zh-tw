---
title: "準備資料來源"
original_title: "Prepare Data Source"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/featurestore/latest/prepare-data-source"
lastmod: "2026-11-20T00:25:09+00:00"
---

在您開始使用 Vertex AI Feature Store 線上供應特徵之前，需要先在 BigQuery 中設定特徵資料來源，步驟如下：

1. 使用您的特徵資料建立 BigQuery 資料表或檢視表。如要將特徵資料載入 BigQuery 資料表或檢視表，您可以使用資料建立 BigQuery 資料集、建立 BigQuery 資料表，然後將特徵資料從資料集載入資料表。

2. 將特徵資料載入 BigQuery 資料表或檢視表之後，您需要讓 Vertex AI Feature Store 能取用這個資料來源來進行線上供應。您可以透過下列兩種方式，將資料來源連結到線上商店、特徵檢視執行個體等線上供應資源：

   - **建立特徵群組與特徵來登錄資料來源：**
     您可以將特徵群組與特徵和線上商店中的特徵檢視執行個體建立關聯。您可以透過下列任一方式格式化資料：

     - 加入特徵時間戳記資料欄，將資料格式化為時間序列。Vertex AI Feature Store 會根據這個資料欄中的特徵時間戳記，只供應每個不重複實體 ID 的最新特徵值。

     - 不加入特徵時間戳記資料欄來格式化資料。
       Vertex AI Feature Store 會管理時間戳記，只供應每個不重複實體 ID 的最新特徵值。

     如需瞭解如何建立特徵群組，請參閱
     [建立特徵群組](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/featurestore/latest/create-featuregroup.md.txt)。如需瞭解如何在特徵群組中建立特徵，請參閱
     [建立特徵](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/featurestore/latest/create-feature.md.txt)。
   - **不建立特徵群組與特徵，直接從資料來源供應特徵：**
     您可以在特徵檢視中指定資料來源的 URI。
     請注意，在這種情境下，您無法將資料格式化為時間序列，也無法在 BigQuery 來源中加入歷史資料。每一列都必須包含對應不重複 ID 的最新特徵值。不支援在不同列中多次出現同一個實體 ID。

由於 Vertex AI Feature Store 可讓您在 BigQuery 中維護特徵資料，並從 BigQuery 資料來源供應特徵，因此不需要將特徵匯入或複製到離線商店。

## 資料來源準備指南

請遵循下列指南，瞭解在 BigQuery 中準備資料來源時的結構定義與限制：

1. 在資料來源中加入下列資料欄：

   - **實體 ID 資料欄**：資料來源必須至少有一個實體 ID 資料欄，其值為 `string` 或 `int`。這個資料欄的預設名稱為
     `entity_id`。您可以視需要為這個資料欄使用其他名稱。這個資料欄中每個值的大小必須小於 4 KB。

     請注意，您也可以使用多個資料欄中的特徵來組合實體 ID，藉此指定特徵記錄。在這種情境下，您可以在資料來源中加入多個實體 ID 資料欄。每個實體 ID 資料欄的名稱都必須不重複。如果您透過建立特徵群組來登錄資料來源，請為每個特徵群組設定實體 ID 資料欄。
     否則，如果您直接將資料來源與特徵檢視建立關聯，請設定特徵檢視來指定實體 ID 資料欄。

     請注意，您可以在資料來源中加入多個 ID 資料欄。在這種情境下，每個實體 ID 資料欄的名稱都必須不重複。您可以設定特徵群組或特徵檢視，使用每個資料欄的值為特徵記錄組合出實體 ID。
   - **特徵時間戳記資料欄**：選用。如果您使用特徵群組與特徵登錄資料來源，且需要將資料格式化為時間序列，請加入特徵時間戳記資料欄。時間戳記資料欄包含 `timestamp` 類型的值。時間戳記資料欄的預設名稱為
     `feature_timestamp`。如果您想使用其他資料欄名稱，請使用
     `time_series` 參數為特徵群組設定時間戳記資料欄。

     如果您未指定時間戳記資料欄將資料格式化為時間序列，
     Vertex AI Feature Store 會管理特徵的時間戳記，並供應最新的特徵值。

     如果您直接將 BigQuery 資料來源與特徵檢視建立關聯，則不需要 `feature_timestamp` 資料欄。在這種情境下，您必須在資料來源中只加入最新的特徵值，且
     Vertex AI Feature Store 不會查閱時間戳記。
   - **嵌入與篩選資料欄**：選用。如果您想在為 Optimized 線上供應（[已淘汰](https://docs.cloud.google.com/vertex-ai/docs/deprecations.md.txt)）建立的線上商店中使用嵌入管理，資料來源必須包含下列資料欄：

     - 一個 `embedding` 資料欄，包含 `float` 類型的陣列。

     - 選用：一或多個 `string` 或 `string` 陣列類型的篩選資料欄。

     - 選用：一個 `int` 類型的 crowding 資料欄。

2. 資料來源中的每一列都是與某個實體 ID 建立關聯的完整特徵值記錄。如果某個資料欄缺少特徵值，該值就會被視為 null 值。

3. BigQuery 資料表或檢視表中的每個資料欄都代表一個特徵。
   請在各自獨立的資料欄中提供每個特徵的值。如果您要將資料來源與特徵群組及特徵建立關聯，請將每個資料欄與各自獨立的特徵建立關聯。

4. 特徵值支援的資料類型包括 `bool`、`int`、`float`、
   `string`、`timestamp`、這些資料類型的陣列，以及位元組。請注意，在
   [資料同步](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/featurestore/latest/sync-data.md.txt)期間，`timestamp` 類型的特徵值會轉換為
   `int64`。

5. 資料來源必須與線上商店執行個體位於相同區域，或位於包含或與線上商店所在區域重疊的多區域位置。舉例來說，如果線上商店位於 `us-central`，BigQuery 來源可能位於 `us-central` 或 `US`。

6. 在線上供應之前，先[同步特徵檢視中的資料](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/featurestore/latest/create-featureview.md.txt#sync_featuredata)，確保只供應最新的特徵值。
   如果您使用排程資料同步，您可能需要[手動同步特徵檢視中的資料](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/featurestore/latest/sync-data)。
   不過，如果您搭配 Optimized 線上供應使用持續資料同步，就不需要手動同步資料。

## 後續步驟

- 瞭解如何建立[特徵群組](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/featurestore/latest/create-featuregroup.md.txt)與[特徵](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/featurestore/latest/create-feature.md.txt)。

- 瞭解如何[建立特徵檢視](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/featurestore/latest/create-featureview.md.txt)。

- Vertex AI Feature Store 的[線上供應類型](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/featurestore/latest/online-serving-types.md.txt)。
