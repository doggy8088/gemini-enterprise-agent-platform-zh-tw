---
title: "供應歷史特徵"
original_title: "Serve Historical Features"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/featurestore/latest/serve-historical-features"
lastmod: "2026-11-20T00:25:09+00:00"
---

> [!WARNING]
>
> **Preview**
>
>
> This feature is
>
> subject to the "Pre-GA Offerings Terms" in the General Service Terms section of the
> [Service Specific
> Terms](https://docs.cloud.google.com/terms/service-terms#1).
>
> Pre-GA features are available "as is" and might have limited support.
>
> For more information, see the
> [launch stage descriptions](https://cloud.google.com/products/#product-launch-stages).

如果您需要擷取或供應目前以及歷史的
特徵資料，請使用離線供應，從
BigQuery 擷取特徵值。舉例來說，您可以使用離線供應，擷取
特定時間戳記的特徵值來訓練模型。

所有特徵資料（包括歷史特徵資料）都保存在
BigQuery 中，BigQuery 即為您特徵值的離線存放區。
如要使用離線供應，您必須先建立特徵群組與特徵值，註冊您的 BigQuery
資料來源。此外，在離線供應的情況下，
每一列若包含相同的實體 ID，就必須有
不同的時間戳記。如需瞭解資料來源
準備準則的詳細資訊，請參閱[準備資料來源](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/featurestore/latest/prepare-data-source.md.txt)。

## 開始之前


to
Gemini Enterprise Agent Platform, unless you've done so already.


如要在本機開發環境中使用本頁的 Python 範例，請安裝並
初始化 gcloud CLI，然後以您的使用者憑證設定應用程式預設憑證。

1.
   [安裝](https://docs.cloud.google.com/sdk/docs/install) Google Cloud CLI。

2. 如果您使用外部身分提供者（IdP），必須先
   [使用聯合身分登入 gcloud CLI](https://docs.cloud.google.com/iam/docs/workforce-log-in-gcloud.md.txt)。

3.

   如果您使用本機殼層，請為您的使用者
   帳戶建立本機驗證憑證：

   ```bash
   gcloud auth application-default login
   ```

   如果您使用 Cloud Shell，則不需要執行這個步驟。


   如果系統傳回驗證錯誤，且您使用的是外部身分提供者
   （IdP），請確認您已
   [使用聯合身分登入 gcloud CLI](https://docs.cloud.google.com/iam/docs/workforce-log-in-gcloud.md.txt)。


詳情請參閱
[為本機開發環境設定驗證](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/authentication.md.txt#local-development)。

## 擷取歷史特徵值

使用下列範例，從一個特徵擷取多個
實體 ID 與時間戳記的歷史值。

### Python


在嘗試這個範例之前，請先按照
[使用用戶端程式庫的 Agent Platform 快速入門](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/start/client-libraries)中的 Python 設定說明操作。


詳情請參閱
[Agent Platform Python API
參考文件](https://docs.cloud.google.com/python/docs/reference/aiplatform/latest)。


如要向 Agent Platform 進行驗證，請設定應用程式預設憑證。
詳情請參閱

[為用戶端程式庫設定驗證](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/authentication.md.txt#client-libs)。

```python
import bigframes
import bigframes.pandas
import pandas as pd
from google.cloud import bigquery
from vertexai.resources.preview.feature_store import (Feature, FeatureGroup, offline_store)
from vertexai.resources.preview.feature_store import utils as fs_utils

fg = FeatureGroup("FEATURE_GROUP_NAME")
f1 = fg.get_feature("FEATURE_NAME_1")
f2 = fg.get_feature("FEATURE_NAME_2")

entity_df = pd.DataFrame(
  data={
    "ENTITY_ID_COLUMN": [
      "ENTITY_ID_1",
      "ENTITY_ID_2",
    ],
    "timestamp": [
      pd.Timestamp("FEATURE_TIMESTAMP_1"),
      pd.Timestamp("FEATURE_TIMESTAMP_2"),
    ],
  },
)

offline_store.fetch_historical_feature_values(
  entity_df=entity_df,
  features=[f1,f2],
)
```

請替換下列內容：

- <var translate="no">FEATURE_GROUP_NAME</var>：包含該特徵的現有特徵群組
  名稱。

- <var translate="no">FEATURE_NAME_1</var> 與 <var translate="no">FEATURE_NAME_2</var>：您要擷取特徵值的
  已註冊特徵名稱。

- <var translate="no">ENTITY_ID_COLUMN</var>：包含實體 ID 的資料欄名稱。
  只有在該資料欄已在特徵群組中註冊時，您才能指定資料欄名稱。

- <var translate="no">ENTITY_ID_1</var> 與 <var translate="no">ENTITY_ID_2</var>：您要
  擷取特徵值的實體 ID。如果您想擷取
  同一實體 ID 在不同時間戳記的特徵值，請為每個時間戳記指定相同的實體 ID。

- <var translate="no">FEATURE_TIMESTAMP_1</var> 與 <var translate="no">FEATURE_TIMESTAMP_2</var>：
  與您要擷取的歷史特徵值對應的
  時間戳記。
  <var translate="no">FEATURE_TIMESTAMP_1</var> 對應 <var translate="no">ENTITY_ID_1</var>，
  <var translate="no">FEATURE_TIMESTAMP_2</var> 對應 <var translate="no">ENTITY_ID_2</var>，依此類推。
  請以 datetime 格式指定時間戳記，例如 `2024-05-01T12:00:00`。


<br />
