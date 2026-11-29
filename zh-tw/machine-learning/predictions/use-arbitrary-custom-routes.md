---
title: "使用任意自訂路徑"
original_title: "Use arbitrary custom routes"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/predictions/use-arbitrary-custom-routes"
lastmod: "2026-11-20T00:25:24+00:00"
---

> [!NOTE]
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

在現代 LLM 服務中，模型伺服器會為不同用途實作並支援多種推論路徑。對於這些使用情境，Vertex Inference 建議使用 `invoke` 方法，透過單一部署存取多個路徑。

`invoke` 方法可以在上傳 [`Model`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.models.md.txt) 時啟用，方法是將 `invokeRoutePrefix` 設為 `"/*"`。模型部署到端點後，模型伺服器上的任何非根路徑都可以透過 invoke HTTP 呼叫存取。例如，"/invoke/foo/bar" 會轉送為 "/foo/bar" 給模型伺服器。

此功能處於公開預覽階段，並有以下限制：

- 已啟用 invoke 的模型只能部署到專用端點。
- 已啟用 invoke 的模型僅支援 HTTP 呼叫，不支援 RPC。
- 上傳模型時，`predictRoute` 或 `invokeRoutePrefix` 只能設定其中一個。預設值為 `predictRoute`。如果在 `Model` 上設定了 `invokeRoutePrefix` 欄位，部署後除了 `invoke` 之外的所有其他 Vertex 路徑（例如 `:predict`、`:rawPredict`……）都會停用。
- `"/*"` 是 `invokeRoutePrefix` 唯一允許的值，它會公開所有非根路徑。建議謹慎處理您不希望公開的路徑。

## 上傳已啟用 invoke 的 Model

```python
from google.cloud import aiplatform

invoke_enabled_model = aiplatform.Model.upload(
    display_name="invoke-enabled-model",
    serving_container_image_uri=IMAGE_URI,
    serving_container_invoke_route_prefix="/*",
    serving_container_health_route=HEALTH_ROUTE,
    serving_container_environment_variables={"KEY": "VALUE"},
    serving_container_args=[],
    sync=True,
)
```

## 部署已啟用 invoke 的 Model

```python
dedicated_endpoint = aiplatform.Endpoint.create(
    display_name="dedicated-endpoint-for-invoke-enabled-model",
    dedicated_endpoint_enabled=True,
    sync=True,
)

dedicated_endpoint.deploy(
    model=invoke_enabled_model,
    traffic_percentage=100,
    machine_type=MACHINE_TYPE,
    accelerator_type=ACCELERATOR_TYPE,
    accelerator_count=1,
    max_replica_count=1,
)
```

## 在任意自訂路徑上發出推論請求

Invoke 路徑可存取部署中的所有非根請求路徑。例如，`/invoke/foo/bar` 會轉送為 `/foo/bar` 給模型伺服器。存取路徑有兩種方式。

#### 對專用端點的自訂路徑請求

對專用端點的 invoke 請求會根據流量分配設定，路由到其中一個已部署的模型。

```python
def invoke_tabular_sample(
    project: str,
    location: str,
    endpoint_id: str,
    request_path: str,
    http_request_body: Dict[str, Any],
    stream: bool = False,
):
    aiplatform.init(project=project, location=location)

    dedicated_endpoint = aiplatform.Endpoint(endpoint_id)
    if stream:
        for chunk in dedicated_endpoint.invoke(
            request_path=request_path,
            body=json.dumps(http_request_body).encode("utf-8"),
            headers={"Content-Type": "application/json"},
            stream=True,
        ):
            print(chunk)
    else:
        response = dedicated_endpoint.invoke(
            request_path=request_path,
            body=json.dumps(http_request_body).encode("utf-8"),
            headers={"Content-Type": "application/json"},
        )
        print(response)
```

#### 對已部署模型的自訂路徑請求

您可以對特定的已部署模型發出 invoke 請求。這對測試與偵錯很有用。

```python
def invoke_direct_deployed_model_inference_tabular_sample(
    project: str,
    location: str,
    endpoint_id: str,
    request_path: str,
    http_request_body: Dict[str, Any],
    deployed_model_id: str,
    stream: bool = False,
):
    aiplatform.init(project=project, location=location)

    dedicated_endpoint = aiplatform.Endpoint(endpoint_id)
    if stream:
        for chunk in dedicated_endpoint.invoke(
            request_path=request_path,
            body=json.dumps(http_request_body).encode("utf-8"),
            headers={"Content-Type": "application/json"},
            deployed_model_id=deployed_model_id,
            stream=True,
        ):
            print(chunk)
    else:
        response = dedicated_endpoint.invoke(
            request_path=request_path,
            body=json.dumps(http_request_body).encode("utf-8"),
            headers={"Content-Type": "application/json"},
            deployed_model_id=deployed_model_id,
        )
        print(response)
```
