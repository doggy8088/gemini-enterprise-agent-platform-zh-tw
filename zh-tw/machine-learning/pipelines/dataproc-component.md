---
title: "Dataproc 元件"
original_title: "Dataproc component"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/pipelines/dataproc-component"
lastmod: "2026-11-20T00:24:58+00:00"
---

Managed Service for Apache Spark 元件可讓您在 Gemini Enterprise Agent Platform Pipelines 的管道中執行 Apache Spark 批次工作負載。Managed Service for Apache Spark 會在受管運算基礎架構上執行批次工作負載，並視需要自動擴展資源。

進一步瞭解 [Managed Service for Apache Spark](https://docs.cloud.google.com/dataproc-serverless/docs/overview) 與[支援的 Spark 工作負載](https://docs.cloud.google.com/dataproc-serverless/docs/overview#for_spark_workload_capabilities)。

在 Managed Service for Apache Spark 中，`Batch` 資源代表一個批次工作負載。Google Cloud SDK 提供下列運算子，可建立 `Batch` 資源並監控其執行：


- [`DataprocPySparkBatchOp`](https://google-cloud-pipeline-components.readthedocs.io/en/google-cloud-pipeline-components-2.23.0/api/v1/dataproc.html#v1.dataproc.DataprocPySparkBatchOp)
- [`DataprocSparkBatchOp`](https://google-cloud-pipeline-components.readthedocs.io/en/google-cloud-pipeline-components-2.23.0/api/v1/dataproc.html#v1.dataproc.DataprocSparkBatchOp)
- [`DataprocSparkRBatchOp`](https://google-cloud-pipeline-components.readthedocs.io/en/google-cloud-pipeline-components-2.23.0/api/v1/dataproc.html#v1.dataproc.DataprocSparkRBatchOp)
- [`DataprocSparkSqlBatchOp`](https://google-cloud-pipeline-components.readthedocs.io/en/google-cloud-pipeline-components-2.23.0/api/v1/dataproc.html#v1.dataproc.DataprocSparkSqlBatchOp)

<br />

## API 參考

- 如需元件參考，請參閱
  [Managed Service for Apache Spark 元件的 Google Cloud SDK 參考](https://google-cloud-pipeline-components.readthedocs.io/en/google-cloud-pipeline-components-2.23.0/api/v1/dataproc.html) 。

- 如需 Managed Service for Apache Spark 資源參考，請參閱下列 API 參考頁面：

  - [`Batch`](https://docs.cloud.google.com/dataproc-serverless/docs/reference/rest/v1/projects.locations.batches#resource:-batch) 資源

## 教學課程

- [開始使用 Managed Service for Apache Spark 管道元件](https://github.com/GoogleCloudPlatform/vertex-ai-samples/blob/main/notebooks/community/ml_ops/stage3/get_started_with_dataproc_serverless_pipeline_components.ipynb)

## 版本記錄與版本說明

如要進一步瞭解 Google Cloud Pipeline Components SDK 的版本記錄與變更，請參閱 [Google Cloud Pipeline Components SDK 版本說明](https://google-cloud-pipeline-components.readthedocs.io/en/google-cloud-pipeline-components-2.23.0/release.html)。

## 技術支援聯絡資訊

如有任何問題，請聯絡
[kfp-dataproc-components@google.com](mailto: kfp-dataproc-components@google.com).
