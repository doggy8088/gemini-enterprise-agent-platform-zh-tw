---
title: "設定快取"
original_title: "Configure Caching"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/pipelines/configure-caching"
lastmod: "2026-11-20T00:25:16+00:00"
---

Gemini Enterprise Agent Platform Pipelines 執行管線時，會檢查 Vertex ML Metadata 中是否存在
具有每個管線步驟介面
(快取鍵) 的*執行*。

步驟的介面定義為下列各項的組合：

1. **管線步驟的輸入**。這些輸入包括輸入
   參數的值 (如有) 與輸入構件 ID (如有)。

2. **管線步驟的輸出定義**。這個輸出定義
   包括輸出參數定義 (名稱，如有) 與輸出構件
   定義 (名稱，如有)。

3. **元件的規格**。這個規格包括
   正在使用的映像檔、指令、引數與環境變數，以及
   指令與引數的順序。

此外，只有管線名稱相同的管線才會共用
快取。

如果 Vertex ML Metadata 中有相符的執行，就會使用
該執行的輸出，並略過該步驟。這有助於略過先前管線執行中已完成的
運算，進而降低成本。

您可以在工作層級關閉執行快取，方法是設定下列項目：

```python
eval_task.set_caching_options(False)
```

您可以為整個管線工作關閉執行快取。使用 `PipelineJob()` 執行
管線時，可以使用 `enable_caching` 引數來
指定這個管線執行不使用快取。管線工作中的所有步驟都不會使用快取。
[進一步瞭解如何建立管線執行](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/pipelines/run-pipeline.md.txt)。

使用下列範例關閉快取：

```python
pl = PipelineJob(
    display_name="My first pipeline",

    # Whether or not to enable caching
    # True = enable the current run to use caching results from previous runs
    # False = disable the current run's use of caching results from previous runs
    # None = defer to cache option for each pipeline component in the pipeline definition
    enable_caching=False,

    # Local or Cloud Storage path to a compiled pipeline definition
    template_path="pipeline.yaml",

    # Dictionary containing input parameters for your pipeline
    parameter_values=parameter_values,

    # Cloud Storage path to act as the pipeline root
    pipeline_root=pipeline_root,
)

```

> [!IMPORTANT]
> **重要：** 管線元件應設計為具備確定性。一組指定的輸入應一律產生相同的輸出。視其介面而定，不具確定性的管線元件可能會因為執行快取而意外遭到略過。

下列限制適用於這項功能：

- 快取結果沒有存留時間 (TTL)，只要該項目未從 Vertex ML Metadata 中刪除，就可以重複使用。如果該項目已從 Vertex ML Metadata 中刪除，工作會重新執行以再次產生結果。
