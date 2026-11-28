---
title: "搜尋資源"
original_title: "Search Resources"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/featurestore/latest/search-resources"
lastmod: "2026-11-20T00:25:38+00:00"
---

您可以使用 Vertex AI Feature Store 的進階搜尋功能，搜尋線上商店執行個體、特徵檢視與特徵。

搜尋結果會包含下列資源：

- 您具有讀取權限的 Vertex AI Feature Store 資源。

- 與特徵群組及特徵建立關聯、且未直接與 BigQuery 資料來源建立關聯的特徵檢視。這類特徵檢視的中繼資料不受 Knowledge Catalog 管理，也不會出現在搜尋結果中。

## 開始之前

在使用 Vertex AI Feature Store 的進階搜尋之前，您必須完成下列步驟：

1.


   啟用 Dataplex API（如果尚未啟用）。


   **啟用 API 所需的角色**


   如要啟用 API，您需要 `serviceusage.services.enable` 權限。如果專案是您建立的，您可能已經透過擁有者角色（`roles/owner`）擁有這項權限。否則，您可以透過 Service Usage Admin 角色（`roles/serviceusage.serviceUsageAdmin`）取得這項權限。
   [瞭解如何授予角色](https://docs.cloud.google.com/iam/docs/granting-changing-revoking-access.md.txt)。

   [啟用 API](https://console.cloud.google.com/apis/enableflow?apiid=dataplex.googleapis.com)
2. 確認您在專案中具有下列 IAM 權限：  
   `dataplex.projects.search`  
   請注意，您不需要在所有想納入搜尋範圍的專案中都具有這項權限。

## 搜尋資源

如要搜尋 Vertex AI Feature Store 資源，請按照下列步驟操作：

### Console

1. 前往「進階搜尋」頁面。

   [前往進階搜尋](https://console.cloud.google.com/vertex-ai/feature-store/advanced-search)
2. 輸入下列搜尋參數：

   - **關鍵字**：選用。輸入搜尋關鍵字，依資源名稱或中繼資料進行搜尋。

   - **資源類型**：點選要搜尋的資源類型。可用的選項如下：

     - **全部** --- 在搜尋結果中包含線上商店、特徵檢視與特徵群組。

     - **線上商店** --- 只在搜尋結果中包含線上商店執行個體。您可以視需要選取「儲存類型」，依線上供應類型篩選搜尋結果。

     - **特徵檢視** --- 只在搜尋結果中包含特徵檢視。您可以視需要提供「特徵名稱」，篩選搜尋結果，只包含與該特徵名稱建立關聯的特徵檢視。

     - **特徵群組** --- 只在搜尋結果中包含特徵群組。您可以視需要提供「特徵名稱」，依特徵群組內特徵的名稱篩選搜尋結果。

   - **搜尋所有專案**：如要搜尋所有 Google Cloud 專案中的資源，請勾選這個核取方塊。如只要搜尋您所選取專案中的資源，請取消勾選這個核取方塊。

3. 點選「搜尋」。

   如要在 Knowledge Catalog 中查看資源的中繼資料，請點選搜尋結果中的資源名稱，然後點選「在 Dataplex 中查看」。

<br />
