---
title: "設定失敗政策"
original_title: "Configure failure policy"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/pipelines/configure-failure-policy"
lastmod: "2026-11-20T00:24:58+00:00"
---

您可以使用 [`aiplatform.PipelineJob`](https://docs.cloud.google.com/python/docs/reference/aiplatform/latest/google.cloud.aiplatform.PipelineJob.md.txt) 類別的 `failure_policy` 參數，設定當其中一個工作失敗時，管線是否要立即失敗。

Gemini Enterprise Agent Platform Pipelines 支援下列失敗政策設定：

- **快速失敗** (`failure_policy = 'fast'`)：如果您希望工作失敗後管線停止排程新工作，請選擇這項設定。已排程的工作會繼續執行，直到完成為止。

- **緩慢失敗** (`failure_policy = 'slow'`)：如果您希望工作失敗後管線仍繼續執行，請選擇這項設定。管線會繼續執行，直到所有工作都已執行完畢。

  > [!NOTE]
  > **注意：**如果您未為管線指定 `failure_policy` 參數，失敗政策設定預設為 `slow`。

請使用下列程式碼範例，透過 Agent Platform SDK for Python 為管線設定失敗政策：

```python

job = aiplatform.PipelineJob(display_name = 'DISPLAY_NAME',
                             template_path = 'COMPILED_PIPELINE_PATH',
                             pipeline_root = 'PIPELINE_ROOT',
                             project = 'PROJECT_ID',
                             location = 'LOCATION',
                             failure_policy = 'FAILURE_POLICY')
```

請替換下列值：

- <var translate="no">DISPLAY_NAME</var>：管線的名稱，會顯示在 Google Cloud 控制台中。

- <var translate="no">COMPILED_PIPELINE_PATH</var>：已編譯管線 YAML 檔案的路徑。可以是本機路徑或 Google Cloud Storage URI。

- <var translate="no">PIPELINE_ROOT</var>：指定管線服務帳戶可存取的 Cloud Storage URI。管線執行的構件會儲存在管線根目錄內。

- <var translate="no">PROJECT_ID</var>：此管線執行所在的 Google Cloud 專案。

- <var translate="no">LOCATION</var>：管線執行所在的區域。如要進一步瞭解 Agent Platform Pipelines 支援的區域，請參閱[Gemini Enterprise Agent Platform 地區指南](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/locations.md.txt#feature-availability)。如果您未設定此參數，系統會使用 `aiplatform.init` 中設定的預設位置。

- <var translate="no">FAILURE_POLICY</var>：指定整個管線的失敗政策。可用設定如下：

  - 如要將管線設定為在一個工作失敗後即失敗，請輸入 `fast`。

  - 如要將管線設定為在一個工作失敗後仍繼續排程工作，請輸入 `slow`。

  如果您未設定此參數，失敗政策設定預設為 `slow`。

## 後續步驟

- 瞭解如何[為失敗的管線工作設定重試](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/pipelines/configure-retries.md.txt)。
