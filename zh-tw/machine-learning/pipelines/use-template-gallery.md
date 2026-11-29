---
title: "使用範本庫"
original_title: "Use template gallery"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/pipelines/use-template-gallery"
lastmod: "2026-11-20T00:25:30+00:00"
---

Gemini Enterprise Agent Platform Pipelines 的**範本庫 (Template Gallery)** 包含 Google 撰寫的元件，您可以用來建立管線執行，或將其嵌入自己的管線。

> [!NOTE]
> **注意：****範本庫**包含一般正式發布 (GA) 的管線範本與元件，以及處於預覽階段的範本。如要瞭解各個範本的服務條款，請參閱其相關文件。如需進一步瞭解，請參閱[發佈階段說明](https://cloud.google.com/products#product-launch-stages)。

![Shows the Template Gallery page containing Google-authored pipeline templates for Tabular Workflows](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/machine-learning/pipelines/images/vertex-ai-pipelines-template-gallery.png)

## 從範本庫建立管線執行

請依照下列指示，使用 **範本庫**中的 Google 撰寫範本建立管線執行。或者，您也可以建立自己的自訂管線範本，再根據該範本建立管線執行。如需進一步瞭解如何建立及使用自訂管線範本，請參閱[建立、上傳及使用管線範本](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/pipelines/create-pipeline-template.md.txt)。

### 控制台

> [!NOTE]
> **注意：**這些指示說明如何使用 **Create pipeline run** 頁面的預設介面建立管線執行，該頁面包含 **Run details** 與 **Runtime configuration** 區段。對於 **範本庫**中的某些範本，此頁面會有額外的區段。例如，**AutoML for Tabular Classification / Regression** 範本還包含 **Training Method**、**Training options** 與 **Compute and pricing** 區段。

請依照下列指示，從 **範本庫**建立管線執行：

1. 在 Google Cloud 控制台中，前往 Agent Platform 區段中 **Pipelines** 頁面上的 **Template Gallery** 分頁。

   [Go to Template Gallery](https://console.cloud.google.com/agent-platform/pipelines/vertex-ai-templates)
2. 選用：如要篩選管線範本清單，請在左側窗格中選取篩選條件。例如，如要只顯示管線範本，請在 **Type** 下方選取 **Templates**。

3. 在對應於您要使用之範本的資訊卡上，按一下 **Create run**，開啟 **Create pipeline run** 頁面。

4. 在 **Run details** 區段中，執行下列操作：

   1. 選用：修改預設的 **Run name**，以便唯一識別管線執行。

      1. 選用：如要排程定期執行的管線，請指定 **Run schedule**，做法如下：

          1. 選取 **Recurring**。

          1. 在 **Start time** 下方，指定排程開始生效的時間。

              * 如要排程首次執行在建立排程後立即發生，請選取 **Immediately**。

              * 如要排程首次執行在特定時間與日期發生，請選取 **On**。

          1. 在 **Frequency** 欄位中，使用以 [unix-cron](https://man7.org/linux/man-pages/man5/crontab.5.html) 為基礎的 cron 排程運算式，指定排程與執行管線的頻率。

          1. 在 **Ends** 下方，指定排程結束的時間。

              * 如要表示排程無限期地建立管線執行，請選取 **Never**。

              * 如要表示排程在特定日期與時間結束，請選取 **On**，並指定排程的結束日期與時間。

          1. 選用：如要指定管線執行使用自訂服務帳戶、客戶管理的加密金鑰 (CMEK) 或對等互連的 VPC 網路，請按一下 **Advanced options**，然後依照下列指示操作：

              *  如要指定服務帳戶，請從 **Service account** 下拉式清單中選取服務帳戶。

                  如果您未指定服務帳戶，Agent Platform Pipelines 會使用預設的 Compute Engine 服務帳戶來執行管線。

                  進一步瞭解[設定服務帳戶以搭配 Agent Platform Pipelines 使用](/gemini-enterprise-agent-platform/machine-learning/pipelines/configure-project#service-account)。

              *  如要使用 CMEK，請選取 **Use a customer-managed encryption key**。接著會顯示 **Select a customer-managed key** 下拉式清單。在 **Select a customer-managed key** 下拉式清單中，選取您要使用的金鑰。

              *  如要在本次管線執行中使用對等互連的 VPC 網路，請在 **Peered VPC network** 方塊中輸入 VPC 網路名稱。

      1. 按一下 **Continue**。

1. 在 **Runtime configuration** 區段中，設定管線執行，做法如下：

   1. 在 **Cloud storage location** 下方，按一下 **Browse**，選取用於儲存管線輸出成品的 Cloud Storage 值區，然後按一下 **Select**。

   2. 選用：如要設定管線執行的失敗政策與快取，請按一下 **Advanced options**，然後依照下列指示操作：

      - 在 **Failure policy** 下方，指定整個管線的失敗政策。[進一步瞭解管線失敗政策。](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/pipelines/configure-failure-policy.md.txt)

        - 如要設定管線在一個工作失敗後繼續排程工作，請選取 **Run all steps to completion**。此選項為預設選取項目。

        - 如要設定管線在一個工作失敗後立即失敗，請選取 **Fail this run as soon as one step fails**。

      - 在 **Caching configuration** 下方，指定整個管線的快取設定。

        - 如要對管線中的工作使用工作層級快取設定，請選取 **Do not override task-level cache configuration**。

        - 如要為管線中的所有工作開啟快取，並覆寫任何工作層級快取設定，請選取 **Enable read from cache for all steps (fastest)**。

        - 如要為管線中的所有工作關閉快取，並覆寫任何工作層級快取設定，請選取 **Disable read from cache for all steps (fastest)**。

   3. 選用：如果管線有參數，請在 **Pipeline parameters** 下方指定管線執行參數。

2. 如要建立管線執行，請按一下 **Submit**。
