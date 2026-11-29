---
title: "遷移 Kubeflow Pipelines"
original_title: "Migrate Kfp"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/pipelines/migrate-kfp"
lastmod: "2026-11-20T00:25:30+00:00"
---

對於有建置 Kubeflow 管道經驗的開發人員來說，瞭解 Agent Platform Pipelines 與 Kubeflow Pipelines 的下列差異非常重要。

### 資料傳遞（輸入／輸出）

- 使用輸入與輸出傳遞資料的方式，與 Kubeflow Pipelines SDK v1 不同於 Kubeflow Pipelines SDK v2。Kubeflow Pipelines SDK v2 將參數與成品分開，兩者無法互相傳遞。如需進一步瞭解，請參閱 [Kubeflow Pipelines Pipelines Basics](https://www.kubeflow.org/docs/components/pipelines/v2/pipelines/pipeline-basics/) 與 [Kubeflow Pipelines Data Types](https://www.kubeflow.org/docs/components/pipelines/v2/data-types/)。

### 領域特定語言（DSL）版本使用方式

- Agent Platform Pipelines 可以執行使用 TFX v0.30.0 或更新版本，或 Kubeflow Pipelines SDK v2 領域特定語言（DSL）建置的管道。

  Kubeflow Pipelines SDK v2 DSL 可在 Kubeflow Pipelines SDK v1.6 或更新版本中使用。

  Kubeflow Pipelines 可以執行使用 Kubeflow Pipelines SDK 建置的管道。Kubeflow Pipelines v1.6 或更新版本也可以執行使用 Kubeflow Pipelines SDK v2 DSL 建置的管道。

### 儲存空間

- Kubeflow Pipelines 與 Agent Platform Pipelines 處理儲存空間的方式不同。在 Kubeflow Pipelines 中，您可以使用 Kubernetes 資源，例如持續性磁碟區宣告。在 Agent Platform Pipelines 中，您的資料會儲存在 Cloud Storage 上，並透過 [Cloud Storage FUSE](https://docs.cloud.google.com/storage/docs/gcs-fuse) 掛載到您的元件中。

  在 Agent Platform Pipelines 中，您可以使用 Google Cloud 服務提供資源，例如使用 Cloud Storage FUSE，將 Cloud Storage 值區做為掛載的磁碟區，供管道步驟存取。如果您的 Cloud Storage URI 是 `gs://example-bucket/example-pipeline`，那麼管道元件的容器便可使用 Cloud Storage FUSE，將該 URI 存取為下列路徑：`/gcs/example-bucket/example-pipeline`。

  > [!IMPORTANT]
  > **重要事項：** 最佳做法是避免將外部資源的路徑寫死在管道中。請改為將外部資源的路徑做為參數傳入管道。這樣可以讓您更輕鬆地在不同環境中執行管道，並變更管道執行作業所用資源的位置。

- 使用 Agent Platform Pipelines 執行管道時，必須在 `@pipeline` 註解中，或在建立管道執行作業時指定管道根目錄。

  在 Kubeflow Pipelines 中，指定管道根目錄是選用的。管道執行作業的成品預設使用 [MinIO](https://min.io/) 儲存。

### Agent Platform Pipelines 不支援的功能

- 下列 Kubeflow Pipelines 功能在 Agent Platform Pipelines 中不受支援。

  - **快取到期**：在 Kubeflow Pipelines 中，您可以使用 Kubeflow Pipelines SDK v1 DSL，指定快取的元件執行作業在指定時間後到期。

    您無法使用 Kubeflow Pipelines SDK v2 DSL，指定元件執行作業在指定時間後到期。

    在 Agent Platform Pipelines 中，使用 `create_run_from_job_spec` 執行管道時，您可以使用 `enable_caching` 引數，指定此管道執行作業不使用快取。
  - **遞迴**：在 Kubeflow Pipelines 中，您可以指定以遞迴方式呼叫的管道元件。

    Agent Platform Pipelines 不支援以遞迴方式呼叫的管道元件。
