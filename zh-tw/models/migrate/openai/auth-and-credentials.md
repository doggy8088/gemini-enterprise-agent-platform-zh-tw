---
title: "驗證與憑證"
original_title: "Auth and Credentials"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/migrate/openai/auth-and-credentials"
lastmod: "2026-11-20T00:25:30+00:00"
---

若要使用 OpenAI Python 程式庫，請安裝 OpenAI SDK：

```bash
pip install openai
```

若要向 Chat Completions API 進行驗證，您可以修改用戶端設定，或變更環境設定，改用 Google 驗證與 Agent Platform 端點。請選擇較方便的方式，並依照您要呼叫的是 Gemini 模型還是自行部署的 Model Garden 模型，遵循對應的設定步驟。

Model Garden 中的某些模型，以及[受支援的 Hugging Face 模型](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/open-models/use-hugging-face-models.md.txt)，必須先[部署到 Gemini Enterprise Agent Platform 端點](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/deployment.md.txt)，才能處理請求。透過 Chat Completions API 呼叫這些自行部署的模型時，您需要指定端點 ID。若要列出您現有的 Agent Platform 端點，請使用 [`gcloud ai endpoints list` 指令](https://docs.cloud.google.com/sdk/gcloud/reference/ai/endpoints/list.md.txt)。

### 用戶端設定

若要在 Python 中以程式化方式取得 Google 憑證，您可以使用 `google-auth` Python SDK：

```bash
pip install google-auth requests
```

### Python


在試用此範例之前，請先按照[使用用戶端程式庫的 Agent Platform 快速入門](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/start/client-libraries)中的 Python 設定說明操作。


若要向 Agent Platform 進行驗證，請設定應用程式預設憑證。如需更多資訊，請參閱

[為本機開發環境設定驗證](https://docs.cloud.google.com/docs/authentication/set-up-adc-local-dev-environment.md.txt)。

```python
import openai

from google.auth import default
import google.auth.transport.requests

# TODO(developer): Update and un-comment below lines
# project_id = "PROJECT_ID"
# location = "global"

# Programmatically get an access token
credentials, _ = default(scopes=["https://www.googleapis.com/auth/cloud-platform"])
credentials.refresh(google.auth.transport.requests.Request())
# Note: the credential lives for 1 hour by default (https://cloud.google.com/docs/authentication/token-types#at-lifetime); after expiration, it must be refreshed.

##############################
# Choose one of the following:
##############################

# If you are calling a Gemini model, set the ENDPOINT_ID variable to use openapi.
ENDPOINT_ID = "openapi"

# If you are calling a self-deployed model from Model Garden, set the
# ENDPOINT_ID variable and set the client's base URL to use your endpoint.
# ENDPOINT_ID = "YOUR_ENDPOINT_ID"

# OpenAI Client
client = openai.OpenAI(
    base_url=f"https://aiplatform.googleapis.com/v1/projects/{project_id}/locations/{location}/endpoints/{ENDPOINT_ID}",
    api_key=credentials.token,
)
```

依預設，服務帳戶存取 token 的有效期限為 1 小時。您可以[延長服務帳戶存取 token 的有效期限](https://docs.cloud.google.com/docs/authentication/token-types.md.txt#extend-sa-access-token-lifetime)，或定期重新整理 token 並更新 `openai.api_key` 變數。

### 環境變數

[安裝](https://docs.cloud.google.com/sdk/docs/install-sdk.md.txt) Google Cloud CLI。OpenAI 程式庫可以讀取 `OPENAI_API_KEY` 與 `OPENAI_BASE_URL` 環境變數，以變更預設用戶端的驗證方式與端點。請設定下列變數：

```bash
$ export PROJECT_ID=PROJECT_ID
$ export LOCATION=LOCATION
$ export OPENAI_API_KEY="$(gcloud auth application-default print-access-token)"
```

若要呼叫 Gemini 模型，請設定 `MODEL_ID` 變數並使用 `openapi` 端點：

```bash
$ export MODEL_ID=MODEL_ID
$ export OPENAI_BASE_URL="https://${LOCATION}-aiplatform.googleapis.com/v1beta1/projects/${PROJECT_ID}/locations/${LOCATION}/endpoints/openapi"
```

若要呼叫 Model Garden 中自行部署的模型，請設定 `ENDPOINT` 變數，並在 URL 中改用該變數：

```bash
$ export ENDPOINT=ENDPOINT_ID
$ export OPENAI_BASE_URL="https://${LOCATION}-aiplatform.googleapis.com/v1beta1/projects/${PROJECT_ID}/locations/${LOCATION}/endpoints/${ENDPOINT}"
```

接著，初始化用戶端：

```python
client = openai.OpenAI()
```

Gemini Chat Completions API 使用 OAuth 搭配[短期存取 token](https://docs.cloud.google.com/iam/docs/create-short-lived-credentials-direct.md.txt#sa-credentials-oauth)進行驗證。依預設，服務帳戶存取 token 的有效期限為 1 小時。您可以[延長服務帳戶存取 token 的有效期限](https://docs.cloud.google.com/docs/authentication/token-types.md.txt#extend-sa-access-token-lifetime)，或定期重新整理 token 並更新 `openai.api_key` 變數。

## 重新整理憑證

下列範例說明如何依需求自動重新整理憑證：

### Python

```python
from typing import Any

import google.auth
import google.auth.transport.requests
import openai


class OpenAICredentialsRefresher:
    def __init__(self, **kwargs: Any) -> None:
        # Set a placeholder key here
        self.client = openai.OpenAI(**kwargs, api_key="PLACEHOLDER")
        self.creds, self.project = google.auth.default(
            scopes=["https://www.googleapis.com/auth/cloud-platform"]
        )

    def __getattr__(self, name: str) -> Any:
        if not self.creds.valid:
            self.creds.refresh(google.auth.transport.requests.Request())

            if not self.creds.valid:
                raise RuntimeError("Unable to refresh auth")

            self.client.api_key = self.creds.token
        return getattr(self.client, name)



    # TODO(developer): Update and un-comment below lines
    # project_id = "PROJECT_ID"
    # location = "global"

    client = OpenAICredentialsRefresher(
        base_url=f"https://aiplatform.googleapis.com/v1/projects/{project_id}/locations/{location}/endpoints/openapi",
    )

    response = client.chat.completions.create(
        model="google/gemini-3.8-flash",
        messages=[{"role": "user", "content": "Why is the sky blue?"}],
    )

    print(response)
```

## 後續步驟

- 查看使用 OpenAI 相容語法呼叫 [Chat Completions API](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/migrate/openai/examples.md.txt) 的範例。
- 查看使用 OpenAI 相容語法呼叫 [Inference API](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.endpoints/generateContent.md.txt) 的範例。
- 查看使用 OpenAI 相容語法呼叫 [Function Calling API](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/models/function-calling.md.txt#examples) 的範例。
- 進一步瞭解 [Gemini API](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models.md.txt)。
- 進一步瞭解[遷移至最新 Gemini 模型](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/migrate.md.txt)。
