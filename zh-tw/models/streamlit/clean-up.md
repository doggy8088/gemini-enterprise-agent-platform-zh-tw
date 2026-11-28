---
title: "清理資源"
original_title: "Clean up"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/streamlit/clean-up"
lastmod: "2026-11-20T00:25:09+00:00"
---

為避免本教學課程所使用的資源向您的 Google Cloud 帳戶收費，您可以[刪除包含這些資源的專案](https://docs.cloud.google.com/resource-manager/docs/creating-managing-projects.md.txt#shutting_down_projects)，或是保留專案、只刪除個別資源。

本節說明如何刪除 Google Cloud 資源與 Git 存放區。

## 刪除 Cloud Run 服務

1. 在 Google Cloud 控制台中，前往 Cloud Run。

   [前往 Cloud Run](https://console.cloud.google.com/run)
2. 勾選 `gemini-streamlit-cloudrun` 旁的核取方塊。

3. 按一下 **Delete**。

4. 如要確認刪除，按一下 **Delete**。這麼做也會一併刪除該服務的所有修訂版本。

## 刪除負載平衡器

1. 在 Google Cloud 控制台中，前往「**Load balancing**」頁面。

   [前往 Load balancing](https://console.cloud.google.com/networking/loadbalancing)
2. 勾選 `gemini-streamlit-app-lb` 旁的核取方塊。

3. 按一下 **Delete**。

4. 勾選所有額外資源旁的核取方塊，包括後端服務與 SSL 憑證。

5. 按一下 **Delete load balancer and the selected resources**。

## 刪除 Cloud Build 觸發條件

1. 在 Google Cloud 控制台中，前往「**Triggers**」頁面。

   [前往 Triggers 頁面](https://console.cloud.google.com/cloud-build/triggers)
2. 按一下觸發條件右端的選單（垂直省略符號），然後按一下 **Delete**。

3. 如要確認刪除，按一下 **Delete**。

## 刪除網路端點群組

1. 在 Google Cloud 控制台中，前往「**Network endpoint group**」頁面。

   [前往 Network endpoint group](https://console.cloud.google.com/compute/networkendpointgroups/list)
2. 勾選 `streamlit-app-neg` 旁的核取方塊。

3. 按一下 **Delete**。

4. 如要確認刪除，按一下 **Delete**。

## 刪除保留的 IP 位址與 DNS 記錄

1. 在 Google Cloud 控制台中，前往「**External IP addresses**」頁面。

   <br />

   [前往 External IP addresses](https://console.cloud.google.com/networking/addresses)

   <br />

2. 選取 `genai-app-ip`。

3. 按一下 **Release static address**。

4. 移除為保留 IP 位址建立的 DNS 記錄。您可能需要聯絡網域管理員，才能完成這個步驟。

## 刪除 Git 存放區

前往您的 Git 存放區，依序按一下 **Settings** \> **Danger Zone** \> **Delete this repository**。
