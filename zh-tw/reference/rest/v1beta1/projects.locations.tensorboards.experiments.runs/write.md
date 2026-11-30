---
title: "方法：projects.locations.tensorboards.experiments.runs.write"
original_title: "Method: projects.locations.tensorboards.experiments.runs.write"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.tensorboards.experiments.runs/write"
lastmod: "2026-10-22T16:02:47+00:00"
---

**完整名稱**：projects.locations.tensorboards.experiments.runs.write

將時間序列資料點寫入 TensorboardRun 下的多個 TensorboardTimeSeries。如果有任何資料無法擷取，系統會傳回錯誤。

### 端點

post `https://{service-endpoint}/v1beta1/{tensorboardRun}:write`   
其中 `{service-endpoint}` 是其中一個[支援的服務端點](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest#rest_endpoints)。

### 路徑參數

`tensorboardRun` `string` 必填。要寫入資料的 TensorboardRun 資源名稱。格式：`projects/{project}/locations/{location}/tensorboards/{tensorboard}/experiments/{experiment}/runs/{run}`

### 請求主體

請求主體包含下列結構的資料：
欄位 `timeSeriesData[]` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/TimeSeriesData`)`` 必填。要寫入的 TensorboardTimeSeries 資料。時間序列中的值會依其步驟值建立索引。重複寫入相同步驟會覆寫該步驟的現有值。每次寫入請求的資料點上限為 5000。

### 回應主體

若成功，回應主體為空。

### IAM 權限

在 `tensorboardRun` 資源上需要具備下列 [IAM](https://cloud.google.com/iam/docs) 權限：

- `aiplatform.tensorboardRuns.write`

詳情請參閱 [IAM 文件](https://cloud.google.com/iam/docs)。