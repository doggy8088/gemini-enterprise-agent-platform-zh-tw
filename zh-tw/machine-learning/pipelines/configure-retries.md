---
title: "設定重試"
original_title: "Configure retries"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/pipelines/configure-retries"
lastmod: "2026-11-20T00:25:38+00:00"
---

您可以為管線工作設定重試，指定工作失敗時是否必須重新執行。您可以設定失敗時重新執行工作的嘗試次數，以及每次重試之間的延遲時間。

請使用下列程式碼範例，透過 Kubeflow Pipelines SDK 的
[`set_retry`](https://kubeflow-pipelines.readthedocs.io/page/source/dsl.html#kfp.dsl.PipelineTask.set_retry)
方法，為名為 `train_op` 的管線工作設定失敗政策：

```python
from kfp import dsl

@dsl.pipeline(name='custom-container-pipeline')
def pipeline():
  generate = generate_op()
  train = (
    train_op(
      training_data=generate.outputs['training_data'],
      test_data=generate.outputs['test_data'],
      config_file=generate.outputs['config_file'])
    .set_retry(
      num_retries=NUMBER_OF_RETRIES,
      backoff_duration='BACKOFF_DURATION',
      backoff_factor=BACKOFF_FACTOR,
      backoff_max_duration='BACKOFF_MAX_DURATION'
    )
```

請替換下列值：

- <var translate="no">NUMBER_OF_RETRIES</var>：工作失敗時重試的次數。

- <var translate="no">BACKOFF_DURATION</var>：選用。工作失敗後等待重試的時間長度。如果您未設定此參數，預設長度為 `0s`。

- <var translate="no">BACKOFF_FACTOR</var>：選用。每次後續重試時，退避時間長度要乘上的倍數。如果您未設定此參數，退避倍數預設為 `2.0`。

- <var translate="no">BACKOFF_MAX_DURATION</var>：選用。後續重試之間的最長退避時間長度。如果您未設定此參數，最長持續時間預設為 `3600s`。

> [!CAUTION]
> **注意：**您無法將其他管線工作的輸出參數或管線輸入參數，作為 `set_retry` 方法的參數值傳遞。這些值必須在編譯管線時即可取得。
