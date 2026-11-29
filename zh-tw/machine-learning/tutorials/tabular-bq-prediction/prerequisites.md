---
title: "先決條件"
original_title: "Prerequisites"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tutorials/tabular-bq-prediction/prerequisites"
lastmod: "2026-11-20T00:25:16+00:00"
---

開始本教學之前，您需要一個 Google Cloud 帳戶，以及一個已啟用計費功能的 Google Cloud 專案。下列步驟會引導您完成建立這些先決條件的過程。

<br />

## 建立 Google Cloud 帳戶

如果您還沒有 Google Cloud 帳戶，請前往 <https://console.cloud.google.com/> 建立一個。

## 建立 Google Cloud 專案

如果您已有想要用於本教學的 Google Cloud 專案，可以跳過這個步驟，繼續前往[尋找您的專案 ID](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tutorials/tabular-bq-prediction/prerequisites.md.txt#find-project-id)。否則，請依照[設定專案](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning//start/cloud-environment#set_up_a_project)中的步驟操作。如需更多資訊，請參閱[建立及管理專案](https://docs.cloud.google.com/resource-manager/docs/creating-managing-projects)。

## 尋找您的 Google Cloud 專案 ID

Google Cloud 專案 ID 是用來區分您的專案與 Google Cloud 中所有其他專案的唯一字串。在本教學中，您會使用 Google Cloud 專案 ID 來初始化 Agent Platform SDK for Python。如果您知道自己的 Google Cloud 專案 ID，可以跳過這個步驟。

若要找出您的 Google Cloud 專案 ID：

1. 在 Google Cloud 控制台中，按一下頂端選單中的專案清單。

2. 在隨即顯示的對話框中，找到您的專案。如果您沒有看到自己的專案，可能需要選擇其他[機構](https://docs.cloud.google.com/resource-manager/docs/creating-managing-organization.md.txt)。選取「**No organization**」可查看未與機構相關聯，或與您無權查看的機構相關聯的專案。

   若要尋找您最近未曾存取的 Google Cloud 專案，您可能需要按一下「**All**」，而不是「**Recent**」或「**Starred**」。
3. 找到您的專案後，請記下「**ID**」資料欄中的 Google Cloud 專案 ID。

![Fine your project ID](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/machine-learning/tutorials/tabular-bq-prediction/images/find-project-id.png)
