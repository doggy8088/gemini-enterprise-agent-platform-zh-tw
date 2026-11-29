---
title: "管理模型監控器"
original_title: "Manage model monitors"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/model-monitoring/manage-model-monitors"
lastmod: "2026-11-20T00:25:38+00:00"
---

> [!WARNING]
>
> **Preview**
>
>
> This product or feature is
>
> subject to the "Pre-GA Offerings Terms" in the General Service Terms section
> of the [Service Specific
> Terms](https://docs.cloud.google.com/terms/service-terms#1).
>
> Pre-GA products and features are available "as is" and might have limited support.
>
> For more information, see the
> [launch stage descriptions](https://cloud.google.com/products/#product-launch-stages).

本頁說明如何更新與刪除模型監控器。

## 更新模型監控器

更新模型監控器可修改監控工作的預設設定。您無法變更模型監控器所關聯的模型版本；請改為建立新的模型監控器。

### Console

1. 在 Google Cloud console 中，前往「Monitoring」頁面。

   [前往 Monitoring](https://console.cloud.google.com/agent-platform/model-monitoring/model-monitors)
2. 點按模型監控器，前往「Monitor details」頁面。

3. 點按「Edit configuration」以更新模型監控器。

4. 修改您的結構描述、通知、訓練資料來源與目標。

5. 點按「Save」。

### Python SDK

您可以更新下列規格：

- 顯示名稱
- 訓練資料集
- 模型結構描述
- 預設監控目標
- 預設監控輸出規格
- 預設監控通知規格
- 預設特徵歸因說明規格

以下範例會更新模型結構描述：

```python
monitor_2.update(model_monitoring_schema=MODEL_MONITORING_SCHEMA)
```

## 刪除模型監控器

刪除模型監控器可避免授權使用者不小心在未使用的模型監控器上執行監控工作。刪除模型監控器時，相關監控資料會一併刪除，但 Monitoring 匯出的指標與統計資料除外，這些資料仍會保留在 Cloud Monitoring 與您的 Cloud Storage 中。

### Console

1. 在 Google Cloud console 中，前往「Monitoring」頁面。

   [前往 Monitoring](https://console.cloud.google.com/agent-platform/model-monitoring/model-monitors)
2. 點按模型監控器，前往「Monitor details」頁面。

3. 點按「Edit configuration」以更新模型監控器。

### Python SDK

```python
from google.cloud.aiplatform.private_preview.centralized_model_monitoring
import model_monitor

my_model_monitor.delete(force=true)
```
