---
title: "將管線記錄路由至 Pub/Sub"
original_title: "Route Pub/Sub"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/pipelines/route-pubsub"
lastmod: "2026-11-20T00:25:38+00:00"
---

您可以將管線記錄路由至 Cloud Pub/Sub 接收端，建構事件驅動架構。您也可以將管線記錄同步至可觀測性工具。如要進一步瞭解如何將記錄路由至 Cloud Pub/Sub 接收端，請參閱[查看路由至 Pub/Sub 的記錄](https://docs.cloud.google.com/logging/docs/export/pubsub.md.txt)。

本節說明如何建立 Pub/Sub 主題、將管線工作記錄路由（或接收）至 Pub/Sub 主題，以及驗證已發布至 Pub/Sub 主題的記錄。接著，您可以讓下游應用程式訂閱 Pub/Sub 主題，以支援事件驅動架構，或以近乎即時的方式將管線記錄與可觀測性工具同步。

請按照下列指示，設定 Pub/Sub 接收端，並在 Google Cloud 控制台中查看路由至該接收端的記錄：

1. 建立 Pub/Sub 主題。詳情請參閱 Cloud Pub/Sub 文件中的[建立主題](https://docs.cloud.google.com/pubsub/docs/create-topic.md.txt#create_a_topic)。

2. 在 Google Cloud 控制台的「**訂閱**」頁面中，為 Pub/Sub 主題建立提取訂閱。詳情請參閱[建立提取訂閱](https://docs.cloud.google.com/pubsub/docs/create-subscription.md.txt#create_a_pull_subscription)。

3. 在導覽選單中選取「**記錄**」，然後按一下「**前往記錄路由器**」：

   [前往記錄路由器](https://console.cloud.google.com/logs/router)
4. 在包含要路由記錄的專案中，按一下「**建立接收端**」。

5. 輸入接收端的名稱和說明，然後按一下「**下一步**」。

6. 在「**服務**」清單中，選取「**Cloud Pub/Sub 主題**」。

7. 在「**目的地**」清單中，選取您建立的 Pub/Sub 主題，然後按一下「**下一步**」。

8. 在「**選擇要納入接收端的記錄**」下方，指定下列納入篩選器：

       resource.type="aiplatform.googleapis.com/PipelineJob"

9. 按一下「**建立接收端**」。

10. 在「**訂閱**」頁面中，按一下訂閱 ID。

    [前往訂閱頁面](https://console.cloud.google.com/cloudpubsub/subscription/list)
11. 按一下您建立的訂閱 ID。

12. 在訂閱詳細資料頁面上，按一下「**訊息**」分頁。

13. 如要提取並查看管線工作記錄，請按一下「**提取**」。
