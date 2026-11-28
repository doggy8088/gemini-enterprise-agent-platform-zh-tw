---
title: "Responses API"
original_title: "Responses"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/partner-models/openai/responses"
lastmod: "2026-11-20T00:25:24+00:00"
---

> [!NOTE]
>
> **Private Preview**
>
>
> This product or feature is
>
> subject to the "Pre-GA Offerings Terms" in the General Service Terms section
> of the [Service Specific
> Terms](https://docs.cloud.google.com/terms/service-terms#1), and the
> [Additional Terms for Generative AI
> Preview Products](https://cloud.google.com/trustedtester/aitos).
>
> Pre-GA products and features are available "as is" and might have limited support.
>
> For more information, see the
> [launch stage descriptions](https://cloud.google.com/products/#product-launch-stages).

Gemini Enterprise Agent Platform 上的 OpenAI 合作夥伴模型支援
OpenAI Responses API（`publishers/openai/v1/responses`），可從文字與圖片輸入產生文字、
呼叫工具、控制推理強度，
以及壓縮對話。

## 事前準備

如要在 Gemini Enterprise Agent Platform 上使用 OpenAI 合作夥伴模型，必須完成
下列步驟。您的 Google Cloud 專案必須已啟用 Gemini Enterprise Agent Platform API
（`aiplatform.googleapis.com`）。

1. 完成 [OpenAI GPT 模型](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/partner-models/openai.md.txt#preview-access) 中的入門步驟，
   包括透過 Google Cloud Marketplace 購買產品，以及在 Model Garden 中啟用
   模型。

2. 如果貴組織的政策限制模型存取權，
   請[在該政策中允許該模型](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/control-model-access.md.txt)。

### 必要角色


如要取得呼叫 OpenAI 合作夥伴模型所需的
權限，

請管理員在專案中授予您
[Agent Platform User](https://docs.cloud.google.com/iam/docs/roles-permissions/aiplatform.md.txt#aiplatform.user)（`roles/aiplatform.user`）IAM 角色。


如要進一步瞭解如何授予角色，請參閱[管理專案、資料夾和機構的存取權](https://docs.cloud.google.com/iam/docs/granting-changing-revoking-access.md.txt)。


您也可能可以透過[自訂
角色](https://docs.cloud.google.com/iam/docs/creating-custom-roles)或其他[預先定義的
角色](https://docs.cloud.google.com/iam/docs/roles-overview#predefined)取得必要權限。

## 端點

OpenAI 合作夥伴模型由下列
Agent Platform 基礎 URL 提供服務：

- **全域端點（`global`）：** `https://aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/global/publishers/openai/v1`
- **美國多區域端點（`us`）：** `https://aiplatform.us.rep.googleapis.com/v1/projects/PROJECT_ID/locations/us/publishers/openai/v1`

請將 `<var>PROJECT_ID</var>` 換成您的 Google Cloud 專案 ID。

## 使用 OpenAI Python SDK 呼叫 Responses API

您可以將 `base_url` 設為您的 Agent Platform 端點，並傳入重新整理過的 Google Cloud OAuth 2.0
存取 token 作為 `api_key`，來使用官方 `openai` Python 程式庫。對於無狀態請求與 ZDR
工作負載，請設定 `store=False`。

```python
import google.auth
from google.auth.transport.requests import Request
from openai import OpenAI

credentials, _ = google.auth.default(
    scopes=["https://www.googleapis.com/auth/cloud-platform"]
)
credentials.refresh(Request())

project_id = "PROJECT_ID"
base_url = (
    f"https://aiplatform.googleapis.com/v1/projects/{project_id}"
    "/locations/global/publishers/openai/v1"
)

client = OpenAI(
    base_url=base_url,
    api_key=credentials.token,
)

response = client.responses.create(
    model="gpt-6.1-sol",
    input="Explain how Zero Data Retention works on Agent Platform.",
    reasoning={"effort": "medium"},
    store=False,
)
print(response.output_text)
```

### 串流回應

如要透過伺服器傳送事件（SSE）串流增量文字差異，請設定
`stream=True`：

```python
import google.auth
from google.auth.transport.requests import Request
from openai import OpenAI

credentials, _ = google.auth.default(
    scopes=["https://www.googleapis.com/auth/cloud-platform"]
)
credentials.refresh(Request())

project_id = "PROJECT_ID"
base_url = (
    f"https://aiplatform.googleapis.com/v1/projects/{project_id}"
    "/locations/global/publishers/openai/v1"
)

client = OpenAI(
    base_url=base_url,
    api_key=credentials.token,
)

stream = client.responses.create(
    model="gpt-6-luna",
    input="Write a short Python function to validate a JSON schema.",
    stream=True,
    store=False,
)

for event in stream:
    if event.type == "response.output_text.delta":
        print(event.delta, end="")
```

### 壓縮對話記錄

對於長時程的代理工作階段，請呼叫獨立的壓縮端點
（`POST .../responses/compact`），將先前的訊息壓縮成加密的
壓縮項目，再傳入後續的無狀態 `/responses` 呼叫：

```python
import google.auth
from google.auth.transport.requests import Request
from openai import OpenAI

credentials, _ = google.auth.default(
    scopes=["https://www.googleapis.com/auth/cloud-platform"]
)
credentials.refresh(Request())

project_id = "PROJECT_ID"
base_url = (
    f"https://aiplatform.googleapis.com/v1/projects/{project_id}"
    "/locations/global/publishers/openai/v1"
)

client = OpenAI(
    base_url=base_url,
    api_key=credentials.token,
)

compacted = client.responses.compact(
    model="gpt-6-astra",
    input=[
        {"role": "user", "content": "Audit our multi-region VPC firewall rules."},
        {"role": "assistant", "content": "I checked the ingress rules for us-east1 and us-central1."},
    ],
)
print(compacted.output)
```

## 使用 OpenAI Node.js SDK 呼叫 Responses API

您可以搭配 Google Cloud OAuth
憑證使用官方 `openai` Node.js 程式庫：

```javascript
import OpenAI from "openai";

const projectId = "PROJECT_ID";
const client = new OpenAI({
  apiKey: process.env.GOOGLE_CLOUD_ACCESS_TOKEN,
  baseURL: `https://aiplatform.googleapis.com/v1/projects/${projectId}/locations/global/publishers/openai/v1`,
});

const response = await client.responses.create({
  model: "gpt-6-luna",
  input: "Write a short summary of how authentication works on Agent Platform.",
  store: false,
});
console.log(response.output_text);
```

## 使用 OpenAI Go SDK 呼叫 Responses API

您可以搭配 Google Cloud OAuth
憑證使用官方 `openai-go` 程式庫：

```go
package main

import (
    "context"
    "fmt"
    "os"

    "github.com/openai/openai-go/v3"
    "github.com/openai/openai-go/v3/option"
    "github.com/openai/openai-go/v3/responses"
)

func main() {
    ctx := context.Background()
    projectID := "PROJECT_ID"
    client := openai.NewClient(
        option.WithAPIKey(os.Getenv("GOOGLE_CLOUD_ACCESS_TOKEN")),
        option.WithBaseURL("https://aiplatform.googleapis.com/v1/projects/"+projectID+"/locations/global/publishers/openai/v1"),
    )

    response, err := client.Responses.New(ctx, responses.ResponseNewParams{
        Model: "gpt-6-luna",
        Input: responses.ResponseNewParamsInputUnion{
            OfString: openai.String("Write a one-sentence bedtime story about a unicorn."),
        },
        Store: openai.Bool(false),
    })
    if err != nil {
        panic(err)
    }
    fmt.Println(response.OutputText())
}
```

## 使用 curl 呼叫 Responses API

您可以使用 curl 直接向 Responses API 傳送 REST 請求。


使用任何請求資料之前，
請先進行下列替換：

- `PROJECT_ID`：您的 Google Cloud 專案 ID。


HTTP 方法與 URL：

```
POST https://aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/global/publishers/openai/v1/responses
```


請求 JSON 主體：

```
{
  "model": "gpt-6.1-sol",
  "input": "Summarize the key differences between Google Cloud and OpenAI terms.",
  "reasoning": {"effort": "medium"},
  "store": false
}
```

如要傳送請求，請展開下列其中一個選項：

#### curl（Linux、macOS 或 Cloud Shell）

> [!NOTE]
> **注意：** 下列指令使用應用程式預設憑證。如果您尚未設定，請執行 [`gcloud auth application-default login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/application-default/login.md.txt)。如要進一步瞭解，請參閱[為本機開發環境設定 ADC](https://docs.cloud.google.com/docs/authentication/set-up-adc-local-dev-environment.md.txt)。


將請求主體儲存在名為 `request.json` 的檔案中，
然後執行下列指令：

```
curl -X POST \
     -H "Authorization: Bearer $(gcloud auth application-default print-access-token)" \
     -H "Content-Type: application/json; charset=utf-8" \
     -d @request.json \
     "https://aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/global/publishers/openai/v1/responses"
```

#### PowerShell（Windows）

> [!NOTE]
> **注意：** 下列指令使用應用程式預設憑證。如果您尚未設定，請執行 [`gcloud auth application-default login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/application-default/login.md.txt)。如要進一步瞭解，請參閱[為本機開發環境設定 ADC](https://docs.cloud.google.com/docs/authentication/set-up-adc-local-dev-environment.md.txt)。


將請求主體儲存在名為 `request.json` 的檔案中，
然後執行下列指令：

```
$cred = gcloud auth application-default print-access-token
$headers = @{ "Authorization" = "Bearer $cred" }

Invoke-WebRequest `
    -Method POST `
    -Headers $headers `
    -ContentType: "application/json; charset=utf-8" `
    -InFile request.json `
    -Uri "https://aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/global/publishers/openai/v1/responses" | Select-Object -Expand Content
```

您應該會收到成功的狀態碼（2xx）與空白回應。

> [!NOTE]
> **注意：** 設定 `store: false` 會將請求設為無狀態，但不會啟用零資料保留（ZDR）。ZDR 需要 OpenAI 的專案層級核准。

## 錯誤處理

請在正式環境工作負載中，針對 429 與 5xx 回應建置帶有抖動的指數退避機制。

| 狀態碼 | 可能原因 | 建議動作 |
|---|---|---|
| `401` | 存取 token 已過期或無效。 | 重新整理您的 Google Cloud 存取 token，然後重試請求。 |
| `403` | 呼叫者身分缺少必要權限，或 API、專案或模型未啟用。 | 確認 IAM 角色、API 啟用狀態、專案允許清單與 Model Garden 啟用狀態。 |
| `404` | 端點路徑、位置或模型識別碼不正確。 | 確認基礎 URL、位置區段與模型名稱。 |
| `429` | 已達速率、配額或可用容量上限。 | 以指數方式退避後重試。如果持續發生，請聯絡您的客戶團隊。 |
| `5xx` | 暫時性的伺服器狀況。 | 以指數退避方式重試。 |

## 將 Codex 連線至 Google Cloud

您可以設定 OpenAI Codex（CLI 或桌面應用程式），使用 Google Cloud 驗證，
將模型請求透過您的 Google Cloud 專案路由。如需完整的設定說明、互動式登入步驟與手動
`config.toml` 選項，請參閱[將 OpenAI Codex 連線至
Google Cloud](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/partner-models/openai/codex)。

## 後續步驟

- 在[將 OpenAI Codex 連線至
  Google Cloud](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/partner-models/openai/codex) 中設定開發人員工具。
- 在 [OpenAI GPT 模型](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/partner-models/openai.md.txt) 中查看模型規格、ZDR 程序與適用條款。
- 瞭解[濫用監控](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/abuse-monitoring.md.txt)與[零資料
  保留](https://docs.cloud.google.com/gemini-enterprise-agent-platform/resources/zero-data-retention)。
