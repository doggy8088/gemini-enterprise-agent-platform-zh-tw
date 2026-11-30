---
title: "切換模式"
original_title: "Switching Modes"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/rag-engine/switching-modes"
lastmod: "2026-11-20T00:25:24+00:00"
---

> [!WARNING]
> **Preview**
>
> Some of the RAG features are Preview offerings, subject to the "Pre-GA Offerings Terms"
> of the [Google Cloud Service Specific
> Terms](https://cloud.google.com/terms/service-terms). Pre-GA products and features are available "as-is" and may have limited support, and
> changes to Pre-GA products and features may not be compatible with other Pre-GA versions. For
> more information, see the [launch stage descriptions](https://cloud.google.com/products#product-launch-stages).
>
> By using the Gemini API on Gemini Enterprise Agent Platform, you agree to the Generative AI Preview
> [terms and conditions](https://cloud.google.com/trustedtester/aitos)(Preview
> Terms).
>
> <br />
>
Gemini Enterprise Agent Platform 上的 RAG Engine 支援 [VPC-SC 安全控制](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/security-controls.md.txt) 與
CMEK，但不支援資料駐留與 AXT 安全控制。

部署模式是專案層級的設定。在兩種模式之間切換，不會移動或刪除另一種模式中的資料。您可以使用 `UpdateRagEngineConfig` API 在 Serverless 與 Spanner 部署模式之間切換。您也可以使用此 API 設定 Spanner 部署模式的層級，或取消佈建 Spanner 模式以停止計費。您可以使用 `GetRagEngineConfig` API 讀取目前的部署模式資訊。

## 切換至 Serverless 模式

下列程式碼範例示範如何將您的 `RagEngineConfig` 切換至 Serverless 模式：

### Console

1. 在 Google Cloud 主控台中，前往 **RAG Engine** 頁面。

   [前往 RAG Engine](https://console.cloud.google.com/agent-platform/rag/corpus)
2. 選取 RAG Engine 執行所在的區域。
3. 點按 **Switch to Serverless** 選項。如果您已處於 Serverless 模式，此選項可能不會顯示。您可以從頁面右上方區塊的模式標籤確認目前的模式。

### REST

```bash
PROJECT_ID: Your project ID.
LOCATION: The region to process the request.
```

```bash
curl -X PATCH \
-H "Content-Type: application/json" \
-H "Authorization: Bearer $(gcloud auth print-access-token)" \
https://LOCATION-aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/LOCATION/ragEngineConfig -d "{'ragManagedDbConfig': {'serverless': {}}}"
```

### Python

```python
from vertexai.preview import rag
import vertexai

PROJECT_ID = YOUR_PROJECT_ID
LOCATION = YOUR_RAG_ENGINE_LOCATION

# Initialize Agent Platform API once per session
vertexai.init(project=PROJECT_ID, location=LOCATION)

rag_engine_config_name=f"projects/{PROJECT_ID}/locations/{LOCATION}/ragEngineConfig"

new_rag_engine_config = rag.RagEngineConfig(
    name=rag_engine_config_name,
    rag_managed_db_config=rag.RagManagedDbConfig(mode=rag.Serverless()),
)

updated_rag_engine_config = rag.rag_data.update_rag_engine_config(
    rag_engine_config=new_rag_engine_config
)

print(updated_rag_engine_config)
```

## 切換至 Spanner 模式

下列程式碼範例示範如何將您的 `RagEngineConfig` 切換至 Spanner 模式。如果您先前已使用 Spanner 模式並已選定層級，切換時不需要明確提供層級。若尚未選定，請參閱下方程式碼範例，瞭解如何在提供層級的同時切換至 Spanner 模式。

### Console

1. 在 Google Cloud 主控台中，前往 **RAG Engine** 頁面。

   [前往 RAG Engine](https://console.cloud.google.com/agent-platform/rag/corpus)
2. 選取 RAG Engine 執行所在的區域。
3. 點按 **Switch to Spanner** 選項。如果您已處於 Spanner 模式，此選項可能不會顯示。您可以從模式標籤確認目前的模式。

### REST

```bash
PROJECT_ID: Your project ID.
LOCATION: The region to process the request.
```

```bash
curl -X PATCH \
-H "Content-Type: application/json" \
-H "Authorization: Bearer $(gcloud auth print-access-token)" \
https://LOCATION-aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/LOCATION/ragEngineConfig -d "{'ragManagedDbConfig': {'spanner': {}}}"
```

### Python

```python
from vertexai.preview import rag
import vertexai

PROJECT_ID = YOUR_PROJECT_ID
LOCATION = YOUR_RAG_ENGINE_LOCATION

# Initialize Agent Platform API once per session
vertexai.init(project=PROJECT_ID, location=LOCATION)

rag_engine_config_name=f"projects/{PROJECT_ID}/locations/{LOCATION}/ragEngineConfig"

new_rag_engine_config = rag.RagEngineConfig(
    name=rag_engine_config_name,
    rag_managed_db_config=rag.RagManagedDbConfig(mode=rag.Spanner()),
)

updated_rag_engine_config = rag.rag_data.update_rag_engine_config(
    rag_engine_config=new_rag_engine_config
)

print(updated_rag_engine_config)
```

## 讀取您目前的 RagEngineConfig

下列程式碼範例示範如何讀取您的 `RagEngineConfig`，以查看所選的模式與層級：

### REST

```bash
PROJECT_ID: Your project ID.
LOCATION: The region to process the request.
```

```bash
curl -X GET \
-H "Content-Type: application/json" \
-H "Authorization: Bearer $(gcloud auth print-access-token)" \
https://LOCATION-aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/LOCATION/ragEngineConfig
```

### Python

```python
from vertexai.preview import rag
import vertexai

PROJECT_ID = YOUR_PROJECT_ID
LOCATION = YOUR_RAG_ENGINE_LOCATION

# Initialize Agent Platform API once per session
vertexai.init(project=PROJECT_ID, location=LOCATION)

rag_engine_config = rag.rag_data.get_rag_engine_config(
    name=f"projects/{PROJECT_ID}/locations/{LOCATION}/ragEngineConfig"
)

print(rag_engine_config)
```

## 更新 Spanner 模式的層級

下列程式碼範例示範如何更新 Spanner 模式的層級：

### 將您的 RagEngineConfig 更新為 Spanner 模式 Scaled 層級

下列程式碼範例示範如何將 `RagEngineConfig` 設定為採用 Scaled 層級的 Spanner 模式：

### Console

1. 在 Google Cloud 主控台中，前往 **RAG Engine** 頁面。

   [前往 RAG Engine](https://console.cloud.google.com/agent-platform/rag/corpus)
2. 選取 RAG Engine 執行所在的區域。
3. 如果尚未處於 Spanner 模式，請點按 **Switch to Spanner** 選項。
4. 點按 **Configure RAG Engine**。隨即顯示 **Configure RAG Engine** 窗格。
5. 選取您要執行 RAG Engine 的層級。
6. 點按 **Save**。

### REST

```bash
PROJECT_ID: Your project ID.
LOCATION: The region to process the request.
```

```bash
curl -X PATCH \
-H "Content-Type: application/json" \
-H "Authorization: Bearer $(gcloud auth print-access-token)" \
https://LOCATION-aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/LOCATION/ragEngineConfig -d "{'ragManagedDbConfig': {'spanner': {'scaled': {}}}}"
```

### Python

```python
from vertexai.preview import rag
import vertexai

PROJECT_ID = YOUR_PROJECT_ID
LOCATION = YOUR_RAG_ENGINE_LOCATION

# Initialize Agent Platform API once per session
vertexai.init(project=PROJECT_ID, location=LOCATION)

rag_engine_config_name=f"projects/{PROJECT_ID}/locations/{LOCATION}/ragEngineConfig"

new_rag_engine_config = rag.RagEngineConfig(
    name=rag_engine_config_name,
    rag_managed_db_config=rag.RagManagedDbConfig(mode=rag.Spanner(tier=rag.Scaled())),
)

updated_rag_engine_config = rag.rag_data.update_rag_engine_config(
    rag_engine_config=new_rag_engine_config
)

print(updated_rag_engine_config)
```

### 將您的 RagEngineConfig 更新為採用 Basic 層級的 Spanner 模式

下列程式碼範例示範如何將 `RagEngineConfig` 設定為採用 Basic 層級的 Spanner 模式：

### Console

1. 在 Google Cloud 主控台中，前往 **RAG Engine** 頁面。

   [前往 RAG Engine](https://console.cloud.google.com/agent-platform/rag/corpus)
2. 選取 RAG Engine 執行所在的區域。
3. 如果尚未處於 Spanner 模式，請點按 **Switch to Spanner** 選項。
4. 點按 **Configure RAG Engine**。隨即顯示 **Configure RAG Engine** 窗格。
5. 選取您要執行 RAG Engine 的層級。
6. 點按 **Save**。

### REST

```bash
PROJECT_ID: Your project ID.
LOCATION: The region to process the request.
```

```bash
curl -X PATCH \
-H "Content-Type: application/json" \
-H "Authorization: Bearer $(gcloud auth print-access-token)" \
https://LOCATION-aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/LOCATION/ragEngineConfig -d "{'ragManagedDbConfig': {'spanner': {'basic': {}}}}"
```

### Python

```python
from vertexai.preview import rag
import vertexai

PROJECT_ID = YOUR_PROJECT_ID
LOCATION = YOUR_RAG_ENGINE_LOCATION

# Initialize Agent Platform API once per session
vertexai.init(project=PROJECT_ID, location=LOCATION)

rag_engine_config_name=f"projects/{PROJECT_ID}/locations/{LOCATION}/ragEngineConfig"

new_rag_engine_config = rag.RagEngineConfig(
    name=rag_engine_config_name,
    rag_managed_db_config=rag.RagManagedDbConfig(mode=rag.Spanner(tier=rag.Basic())),
)

updated_rag_engine_config = rag.rag_data.update_rag_engine_config(
    rag_engine_config=new_rag_engine_config
)

print(updated_rag_engine_config)
```

### 將您的 RagEngineConfig 更新為 Unprovisioned 層級

下列程式碼範例示範如何將 `RagEngineConfig` 設定為採用 Unprovisioned 層級的 Spanner 模式。這將永久刪除 Spanner 部署模式中的所有資料，並停止由此產生的計費費用。

### Console

1. 在 Google Cloud 主控台中，前往 **RAG Engine** 頁面。

   [前往 RAG Engine](https://console.cloud.google.com/agent-platform/rag/corpus)
2. 選取 RAG Engine 執行所在的區域。
3. 如果尚未處於 Spanner 模式，請點按 **Switch to Spanner** 選項。
4. 點按 **Delete RAG Engine**。隨即顯示確認對話框。
5. 輸入 **delete**，確認您即將刪除 RAG Engine 中的資料。
6. 點按 **Confirm**。
7. 點按 **Save**。

### REST

```bash
PROJECT_ID: Your project ID.
LOCATION: The region to process the request.
```

```bash
curl -X PATCH \
-H "Content-Type: application/json" \
-H "Authorization: Bearer $(gcloud auth print-access-token)" \
https://LOCATION-aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/LOCATION/ragEngineConfig -d "{'ragManagedDbConfig': {'spanner': {'unprovisioned': {}}}}"
```

### Python

```python
from vertexai.preview import rag
import vertexai

PROJECT_ID = YOUR_PROJECT_ID
LOCATION = YOUR_RAG_ENGINE_LOCATION

# Initialize Agent Platform API once per session
vertexai.init(project=PROJECT_ID, location=LOCATION)

rag_engine_config_name=f"projects/{PROJECT_ID}/locations/{LOCATION}/ragEngineConfig"

new_rag_engine_config = rag.RagEngineConfig(
    name=rag_engine_config_name,
    rag_managed_db_config=rag.RagManagedDbConfig(mode=rag.Spanner(tier=rag.Unprovisioned())),
)

updated_rag_engine_config = rag.rag_data.update_rag_engine_config(
    rag_engine_config=new_rag_engine_config
)

print(updated_rag_engine_config)
```
