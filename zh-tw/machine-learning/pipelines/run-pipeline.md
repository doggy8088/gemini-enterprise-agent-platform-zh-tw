---
title: "執行管線"
original_title: "Run Pipeline"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/pipelines/run-pipeline"
lastmod: "2026-11-20T00:25:24+00:00"
---

Agent Platform Pipelines 可讓您以無伺服器的方式，執行使用 Kubeflow Pipelines SDK 或 TensorFlow Extended 建構的機器學習 (ML) 管線。本文件說明如何執行 ML 管線。

您也可以使用**範本庫**中的預建範本建立管線執行。詳情請參閱[使用範本庫中的預建範本](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/pipelines/use-template-gallery.md.txt)。

您可以透過[將管線執行與實驗或實驗執行建立關聯](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/experiments/add-pipelinerun-experiment.md.txt)，使用 Gemini Enterprise Agent Platform Experiments 追蹤、分析及比較管線執行。比較管線執行的參數、輸出內容和效能指標，有助於找出最適合您用途的管線設定。詳情請參閱[Gemini Enterprise Agent Platform Experiments 簡介](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/experiments/intro-vertex-ai-experiments.md.txt)。

## 開始之前

使用 Agent Platform Pipelines 執行管線之前，請按照下列指示設定 Google Cloud 專案和開發環境：

1. [建構管線。](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/pipelines/build-pipeline.md.txt)

2. 如要使用 Agent Platform SDK for Python 執行管線，請安裝 Vertex SDK。

   - 安裝 [Agent Platform SDK](https://github.com/googleapis/python-aiplatform)。

## 建立管線執行

請按照下列指示，使用 Google Cloud 控制台或 Python 執行 ML 管線。

### 控制台

請按照下列指示，使用 Google Cloud 控制台執行 ML 管線。

1. 在 Google Cloud 控制台中，於 **Agent Platform** 區段前往「**管線**」頁面。

   [前往「管線」](https://console.cloud.google.com/agent-platform/pipelines)
2. 在「**區域**」下拉式清單中，選取要建立管線執行的區域。

3. 按一下「**建立執行**」，開啟「**建立管線執行**」窗格。

4. 在「**執行詳細資料**」區段中，執行下列操作：

   1. 按一下「**執行來源**」。可用的選項如下：

      - **從現有管線中選取**：如要根據現有管線範本建立管線執行，請按一下「**從現有管線中選取**」，並輸入下列詳細資料：

        1. 選取包含管線或元件定義檔案的「**存放區**」。

        2. 選取「**管線或元件**」和「**版本**」。

        3. 指定「**執行名稱**」，以便專屬識別管線執行。

      - **選取範本庫管線**：如要根據 **範本庫** 中的 Google 撰寫管線範本建立管線執行，請按一下「**選取範本庫管線**」，並輸入下列詳細資料：

        1. 在「**範本庫管線**」清單中，選取管線範本。

        2. 選填：修改預設的「**執行名稱**」，以便專屬識別管線執行。

        > [!NOTE]
        > **注意：**下列指示說明如何使用「**建立管線執行**」頁面的預設介面建立管線執行，該頁面包含「**執行詳細資料**」和「**執行階段設定**」區段。對於**範本庫**中的部分範本，這個頁面還有其他區段。舉例來說，**AutoML 表格分類／迴歸**範本還包含「**訓練方法**」、「**訓練選項**」和「**運算與定價**」區段。

      - **上傳檔案**：如要上傳已編譯的管線定義，請按一下「**上傳檔案**」，並輸入下列詳細資料：

        1. 按一下「**瀏覽**」，開啟檔案選取器。前往要執行的已編譯管線 YAML 檔案，選取管線，然後按一下「**開啟**」。

        2. 「**管線或元件名稱**」預設會顯示管線定義中指定的名稱。您可以視需要指定不同的管線名稱。

        3. 指定「**執行名稱**」，以便專屬識別管線執行。

      - **從 Cloud Storage 匯入**：如要從 Cloud Storage 匯入管線定義檔案，請按一下「**從 Cloud Storage 匯入**」，並輸入下列詳細資料：

        1. 按一下「**瀏覽**」，前往包含管線定義物件的 Cloud Storage 值區，選取檔案，然後按一下「**選取**」。

           或者，輸入管線定義檔案的 Cloud Storage URI 或 HTTP/HTTPS 網址。
        2. 指定「**管線或元件名稱**」。

        3. 指定「**執行名稱**」，以便專屬識別管線執行。

      <br />

      1. 選填：如要排定定期執行的管線執行，請依下列方式指定「**執行排程**」：

          1. 選取「**定期**」。

          1. 在「**開始時間**」下方，指定排程生效的時間。

              * 如要將首次執行排定在建立排程後立即發生，請選取「**立即**」。

              * 如要將首次執行排定在特定時間和日期發生，請選取「**於**」。

          1. 在「**頻率**」欄位中，使用以 [unix-cron](https://man7.org/linux/man-pages/man5/crontab.5.html) 為基礎的 cron 排程運算式，指定排定及執行管線執行的頻率。

          1. 在「**結束**」下方，指定排程結束的時間。

              * 如要表示排程會無限期地建立管線執行，請選取「**永不**」。

              * 如要表示排程會在特定日期和時間結束，請選取「**於**」，並指定排程的結束日期和時間。

          1. 選填：如要指定管線執行使用自訂服務帳戶、客戶管理的加密金鑰 (CMEK) 或對等互連 VPC 網路，請按一下「**進階選項**」，然後按照下列指示操作：

              *  如要指定服務帳戶，請在「**服務帳戶**」下拉式清單中選取服務帳戶。

                  如果您未指定服務帳戶，Agent Platform Pipelines 會使用預設 Compute Engine 服務帳戶執行管線。

                  進一步瞭解[為 Agent Platform Pipelines 設定服務帳戶](/gemini-enterprise-agent-platform/machine-learning/pipelines/configure-project#service-account)。

              *  如要使用 CMEK，請選取「**使用客戶管理的加密金鑰**」。隨即顯示「**選取客戶管理的金鑰**」下拉式清單。在「**選取客戶管理的金鑰**」下拉式清單中，選取要使用的金鑰。

              *  如要在這個管線執行中使用對等互連 VPC 網路，請在「**對等互連 VPC 網路**」方塊中輸入 VPC 網路名稱。

      1. 按一下「**繼續**」。

1. 在「**執行階段設定**」區段中，依下列方式設定管線執行：

   1. 在「**Cloud Storage 位置**」下方，按一下「**瀏覽**」，選取用來儲存管線輸出成品的 Cloud Storage 值區，然後按一下「**選取**」。

   2. 選填：如要設定管線執行的失敗政策和快取，請按一下「**進階選項**」，然後按照下列指示操作：

      - 在「**失敗政策**」下方，指定整個管線的失敗政策。[進一步瞭解管線失敗政策。](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/pipelines/configure-failure-policy.md.txt)

        - 如要設定管線在一個工作失敗後繼續排定工作，請選取「**將所有步驟執行至完成**」。這個選項是預設選取的選項。

        - 如要設定管線在一個工作失敗後立即失敗，請選取「**在一個步驟失敗時立即使這次執行失敗**」。

      - 在「**快取設定**」下方，指定整個管線的快取設定。

        - 如要為管線中的工作使用工作層級快取設定，請選取「**不要覆寫工作層級快取設定**」。

        - 如要為管線中的所有工作開啟快取，並覆寫任何工作層級快取設定，請選取「**為所有步驟啟用從快取讀取 (最快速)**」。

        - 如要為管線中的所有工作關閉快取，並覆寫任何工作層級快取設定，請選取「**為所有步驟停用從快取讀取 (最快速)**」。

   3. 選填：如果管線有參數，請在「**管線參數**」下方指定管線執行參數。

2. 如要建立管線執行，請按一下「**提交**」。

### Python

請按照下列指示，使用 Agent Platform SDK for Python 執行 ML 管線。執行下列程式碼範例之前，您必須先設定驗證。

### 設定驗證


如要設定驗證，您必須建立服務帳戶金鑰，並設定指向服務帳戶金鑰路徑的環境變數。

1.
   建立服務帳戶：

   1.
      在 Google Cloud 控制台中，前往「**建立服務帳戶**」頁面。


      [前往「建立服務帳戶」](https://console.cloud.google.com/projectselector/iam-admin/serviceaccounts/create?supportedpurview=project)
   2. 在「**服務帳戶名稱**」欄位中，輸入名稱。
   3. 選填：在「**服務帳戶說明**」欄位中，輸入說明。
   4. 按一下「**建立**」。
   5. 按一下「**選取角色**」欄位。在「**所有角色**」下方，選取「**Agent Platform 使用者**」。

   > [!NOTE]
   > **注意**：您選取的角色可讓服務帳戶存取資源。您可以稍後使用 [Google Cloud 控制台](https://console.cloud.google.com/)查看及變更這些角色。詳情請參閱 [Agent Platform 的存取權控管](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/access-control#predefined_roles)。

   6.
      按一下「**完成**」，建立服務帳戶。


      請勿關閉瀏覽器視窗。您會在下一個步驟中使用這個視窗。
2.
   建立用於驗證的服務帳戶金鑰：

   1. 在 Google Cloud 控制台中，按一下您建立的服務帳戶的電子郵件地址。
   2. 按一下「**金鑰**」。
   3. 按一下「**新增金鑰**」，然後按一下「**建立新金鑰**」。
   4. 按一下「**建立**」。系統會將 JSON 金鑰檔案下載到您的電腦。
   5. 按一下「**關閉**」。
3. 授予新服務帳戶存取您用來執行管線的服務帳戶的權限。
   1. 按一下以返回服務帳戶清單。
   2. 按一下您用來執行管線的服務帳戶名稱。隨即顯示「**服務帳戶詳細資料**」頁面。

      如果您已按照「為 Gemini Enterprise Agent Platform Pipelines 設定專案」指南中的指示操作，這就是您在[設定具有精細權限的服務帳戶](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/pipelines/configure-project#service-account)一節中建立的同一個服務帳戶。否則，Gemini Enterprise Agent Platform 會使用 Compute Engine 預設服務帳戶執行管線。Compute Engine 預設服務帳戶的名稱類似如下：
      `PROJECT_NUMBER-compute@developer.gserviceaccount.com`
   3. 按一下「**權限**」分頁。
   4. 按一下「**授予存取權**」。隨即顯示「**新增主體**」面板。
   5. 在「**新增主體**」方塊中，輸入您在先前步驟中建立的服務帳戶的電子郵件地址。
   6. 在「**角色**」下拉式清單中，選取「**服務帳戶**」>「**服務帳戶使用者**」。
   7. 按一下「**儲存**」
4.
   將環境變數 <var translate="no">GOOGLE_APPLICATION_CREDENTIALS</var> 設定為包含服務帳戶金鑰的 JSON 檔案路徑。這個變數只適用於目前的殼層工作階段，因此如果您開啟新的工作階段，請再次設定這個變數。

   **範例：** Linux 或 macOS


   請將 <var translate="no">\[PATH\]</var> 替換為包含服務帳戶金鑰的 JSON 檔案路徑。

   ```bash
   export GOOGLE_APPLICATION_CREDENTIALS="[PATH]"
   ```

   舉例來說：

   ```bash
   export GOOGLE_APPLICATION_CREDENTIALS="/home/user/Downloads/service-account-file.json"
   ```

   **範例：** Windows


   請將 <var translate="no">\[PATH\]</var> 替換為包含服務帳戶金鑰的 JSON 檔案路徑，並將 <var translate="no">\[FILE_NAME\]</var> 替換為檔案名稱。

   使用 PowerShell：

   ```bash
   $env:GOOGLE_APPLICATION_CREDENTIALS="[PATH]"
   ```

   舉例來說：

   ```bash
   $env:GOOGLE_APPLICATION_CREDENTIALS="C:\Users\username\Downloads\[FILE_NAME].json"
   ```

   使用命令提示字元：

   ```bash
   set GOOGLE_APPLICATION_CREDENTIALS=[PATH]
   ```

<br />

### 執行管線

執行 Gemini Enterprise Agent Platform `PipelineJob` 時，您必須建立 [`PipelineJob`](https://docs.cloud.google.com/python/docs/reference/aiplatform/latest/google.cloud.aiplatform.PipelineJob.md.txt) 資源，然後叫用 `submit` 方法。

#### KFP 支援的特殊輸入類型

建立管線執行時，您也可以傳遞 KFP SDK 支援的下列預留位置做為輸入：

- `{{$.pipeline_job_name_placeholder}}`

- `{{$.pipeline_job_resource_name_placeholder}}`

- `{{$.pipeline_job_id_placeholder}}`

- `{{$.pipeline_task_name_placeholder}}`

- `{{$.pipeline_task_id_placeholder}}`

- `{{$.pipeline_job_create_time_utc_placeholder}}`

- `{{$.pipeline_root_placeholder}}`

詳情請參閱 [Kubeflow Pipelines v2 文件](https://www.kubeflow.org/docs/components/pipelines/v2/introduction/)中的[特殊輸入類型](https://www.kubeflow.org/docs/components/pipelines/v2/pipelines/pipeline-basics/#special-input-types)。

<br />

```python
from google.cloud import aiplatform
job = aiplatform.PipelineJob(display_name = DISPLAY_NAME,
                             template_path = COMPILED_PIPELINE_PATH,
                             job_id = JOB_ID,
                             pipeline_root = PIPELINE_ROOT_PATH,
                             parameter_values = PIPELINE_PARAMETERS,
                             enable_caching = ENABLE_CACHING,
                             encryption_spec_key_name = CMEK,
                             labels = LABELS,
                             credentials = CREDENTIALS,
                             project = PROJECT_ID,
                             location = LOCATION,
                             failure_policy = FAILURE_POLICY)
job.submit(service_account=SERVICE_ACCOUNT,
           network=NETWORK,
           reserved_ip_ranges=RESERVED_IP_RANGES)
```

請替換下列項目：

- <var translate="no">DISPLAY_NAME</var>：管線的名稱，這個名稱會顯示在 Google Cloud 控制台中。
- <var translate="no">COMPILED_PIPELINE_PATH</var>：已編譯管線 YAML 檔案的路徑。可以是 Cloud Storage URI、HTTP/HTTPS 網址或本機路徑。

  選填：如要指定已編譯管線的特定版本，請以下列任一格式在路徑中加入版本標記：
  - `COMPILED_PIPELINE_PATH:TAG`，其中 <var translate="no">TAG</var> 是版本標記。

  - `COMPILED_PIPELINE_PATH@SHA256_TAG`，其中 <var translate="no">SHA256_TAG</var> 是管線版本的 `sha256` 雜湊值。

- <var translate="no">JOB_ID</var>：(*optional*) 這次管線執行的專屬識別碼。如果未指定工作 ID，Agent Platform Pipelines 會使用管線名稱和管線執行開始時的時間戳記，為您建立工作 ID。

- <var translate="no">PIPELINE_ROOT_PATH</var>：(*optional*) 如要覆寫管線定義中指定的管線根路徑，請指定管線工作可以存取的路徑，例如 Cloud Storage 值區 URI。

- <var translate="no">PIPELINE_PARAMETERS</var>：(*optional* ) 要傳遞給這次執行的管線參數。舉例來說，請建立 `dict()`，以參數名稱做為字典鍵，以參數值做為字典值。

- <var translate="no">ENABLE_CACHING</var>：(*optional* ) 指定這次管線執行是否使用執行快取。執行快取會略過輸出已知的管線工作 (針對目前的輸入組合)，藉此降低成本。如果未指定啟用快取引數，這次管線執行會使用執行快取。
  [進一步瞭解執行快取](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/pipelines/build-pipeline.md.txt#caching)。

- <var translate="no">CMEK</var>：(*optional*) 您要為這次管線執行使用的客戶管理的加密金鑰名稱。

- <var translate="no">LABELS</var>：(*optional* ) 用來整理這個 `PipelineJob` 的使用者定義標籤。詳情請參閱 [Resource Manager 文件](https://docs.cloud.google.com/resource-manager/docs.md.txt)中的[建立及管理標籤](https://docs.cloud.google.com/resource-manager/docs/creating-managing-labels.md.txt)。

  Agent Platform Pipelines 會自動將下列標籤附加至您的管線執行：

  `vertex-ai-pipelines-run-billing-id: pipeline_run_id`

  其中 `pipeline_run_id` 是管線執行的專屬 ID。

  這個標籤會將管線執行產生的 Google Cloud 資源用量，連結至帳單報表。
- <var translate="no">CREDENTIALS</var>：(*optional* ) 用來建立這個 `PipelineJob` 的自訂憑證。會覆寫 `aiplatform.init` 中設定的憑證。

- <var translate="no">PROJECT_ID</var>：(*optional* ) 您要執行管線的 Google Cloud 專案。如果您未設定這個參數，系統會使用 `aiplatform.init` 中設定的專案。

- <var translate="no">LOCATION</var>：(*optional* ) 您要執行管線的區域。如要進一步瞭解 Agent Platform Pipelines 支援的區域，請參閱 [Gemini Enterprise Agent Platform 位置指南](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/locations.md.txt#feature-availability)。如果您未設定這個參數，系統會使用 `aiplatform.init` 中設定的預設位置。

- <var translate="no">FAILURE_POLICY</var>：(*optional*) 指定整個管線的失敗政策。提供下列設定：

  - 如要設定管線在一個工作失敗後立即失敗，請輸入 `fast`。

  - 如要設定管線在一個工作失敗後繼續排定工作，請輸入 `slow`。

  如果您未設定這個參數，失敗政策設定預設為 `slow`。[進一步瞭解管線失敗政策。](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/pipelines/configure-failure-policy.md.txt)
- <var translate="no">SERVICE_ACCOUNT</var>：(*optional*) 要用於這次管線執行的服務帳戶名稱。如果您未指定服務帳戶，Agent Platform Pipelines 會使用預設 Compute Engine 服務帳戶執行管線。

- <var translate="no">NETWORK</var>：(*optional*) :要用於這次管線執行的 VPC 對等互連網路名稱。

- <var translate="no">RESERVED_IP_RANGES</var>：選填。要用於管線執行工作負載的 VPC 網路中保留 IP 範圍的名稱清單，例如：`['vertex-ai-ip-range']`。

## 後續步驟

- 瞭解如何[建立管線執行並將其加入實驗或實驗執行](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/experiments/add-pipelinerun-experiment.md.txt)。
