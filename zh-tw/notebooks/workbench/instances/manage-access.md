---
title: "管理存取權"
original_title: "Manage access"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/instances/manage-access"
lastmod: "2026-11-20T00:25:30+00:00"
---

本指南說明如何授權存取特定的 Gemini Enterprise Agent Platform Workbench 執行個體。
如要管理 Gemini Enterprise Agent Platform 資源的存取權，請參閱
[存取權控管的 Agent Platform 頁面](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/access-control.md.txt)。

您可以透過在執行個體上設定
[身分與存取權管理 (IAM) 政策](https://docs.cloud.google.com/iam/docs/policies)，授權存取 Agent Platform Workbench 執行個體。
該政策會將一或多個主體（例如使用者或服務帳戶）繫結至一或多個
[角色](https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/instances/iam.md.txt#iam-roles)。
每個角色都包含一組權限，讓主體可以與執行個體互動。

您可以授權存取執行個體，而不是授權存取專案、資料夾或機構等父層資源，以落實
[最小權限](https://docs.cloud.google.com/iam/docs/using-iam-securely.md.txt#least_privilege)原則。

如果您授權存取
[父層資源](https://docs.cloud.google.com/iam/docs/resource-hierarchy-access-control.md.txt)
（例如專案），就等於隱含授權存取其所有子資源（例如專案中的所有執行個體）。如要限制資源存取權，請盡可能在較低層級的資源上設定 IAM 政策，而不是在專案層級或更高層級設定。

如需瞭解如何授權、變更與撤銷與 Agent Platform Workbench 無關的資源存取權（例如授權存取 Google Cloud 專案），請參閱 IAM 文件
[管理專案、資料夾與機構的存取權](https://docs.cloud.google.com/iam/docs/granting-changing-revoking-access)。

### 存取權限制

執行個體的存取權可能包含廣泛的能力，視您指派給主體的角色而定。例如，
您可以授權主體啟動、停止、升級執行個體，以及監控執行個體的健康狀態。如需完整的 IAM 權限清單，請參閱[預先定義的
Agent Platform Workbench IAM
角色](https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/instances/iam#iam_roles)。

不過，即使授權主體完整存取
Agent Platform Workbench 執行個體，也不會授權使用該執行個體的 JupyterLab 介面。
如要授權存取 JupyterLab 介面，請參閱
[管理執行個體
JupyterLab 介面的存取權](https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/instances/manage-access-jupyterlab)。

## 授權存取 Agent Platform Workbench 執行個體

如要授權使用者存取
特定的 Agent Platform Workbench 執行個體，
請在執行個體上設定 [IAM 政策](https://docs.cloud.google.com/iam/docs/policies)。

### gcloud

如要將角色授權給 Agent Platform Workbench 執行個體上的主體，請使用
[`get-iam-policy`](https://docs.cloud.google.com/sdk/gcloud/reference/workbench/instances/get-iam-policy)
指令擷取目前的政策、
編輯目前政策的存取權，然後使用
[`set-iam-policy`](https://docs.cloud.google.com/sdk/gcloud/reference/workbench/instances/set-iam-policy)
指令更新執行個體上的政策。

### 擷取目前的政策


在使用下列任何指令資料之前，
請先進行下列替換：

- `INSTANCE_NAME`：您的執行個體名稱
- `PROJECT_ID`：您的 Google Cloud 專案 ID
- `LOCATION`：您的執行個體所在的區域


執行

下列

指令：

#### Linux、macOS 或 Cloud Shell

> [!NOTE]
> **注意：**請確認您已執行 [gcloud init](https://docs.cloud.google.com/sdk/gcloud/reference/init)；或 [gcloud auth login](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt) 與 [gcloud config set project](https://docs.cloud.google.com/sdk/gcloud/reference/config/set.md.txt)，使用 Google Cloud CLI 完成驗證並設定專案。

```bash
gcloud workbench instances get-iam-policy INSTANCE_NAME \
    --project=PROJECT_ID \
    --location=LOCATION
```

#### Windows (PowerShell)

> [!NOTE]
> **注意：**請確認您已執行 [gcloud init](https://docs.cloud.google.com/sdk/gcloud/reference/init)；或 [gcloud auth login](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt) 與 [gcloud config set project](https://docs.cloud.google.com/sdk/gcloud/reference/config/set.md.txt)，使用 Google Cloud CLI 完成驗證並設定專案。

```bash
gcloud workbench instances get-iam-policy INSTANCE_NAME `
    --project=PROJECT_ID `
    --location=LOCATION
```

#### Windows (cmd.exe)

> [!NOTE]
> **注意：**請確認您已執行 [gcloud init](https://docs.cloud.google.com/sdk/gcloud/reference/init)；或 [gcloud auth login](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt) 與 [gcloud config set project](https://docs.cloud.google.com/sdk/gcloud/reference/config/set.md.txt)，使用 Google Cloud CLI 完成驗證並設定專案。

```bash
gcloud workbench instances get-iam-policy INSTANCE_NAME ^
    --project=PROJECT_ID ^
    --location=LOCATION
```
回應內容是您執行個體的 IAM 政策文字。範例如下。

```
{
  "bindings": [
    {
      "role": "roles/notebooks.viewer",
      "members": [
        "user:email@example.com"
      ]
    }
  ],
  "etag": "BwWWja0YfJA=",
  "version": 3
}
```

<br />

### 編輯政策

1. 使用文字編輯器編輯政策，新增或移除主體及其關聯角色。例如，如要將 `notebooks.admin` 角色授權給
   `eve@example.com`，請在政策的 `"bindings"` 區段中新增下列繫結：

       {
         "role": "roles/notebooks.admin",
         "members": [
           "user:eve@example.com"
         ]
       }

   新增繫結後，政策可能如下所示：

       {
         "bindings": [
           {
             "role": "roles/notebooks.viewer",
             "members": [
               "user:email@example.com"
             ]
           },
           {
             "role": "roles/notebooks.admin",
             "members": [
               "user:eve@example.com"
             ]
           }
         ],
         "etag": "BwWWja0YfJA=",
         "version": 3
       }

2. 將更新後的政策儲存在名為 `request.json` 的檔案中。

### 更新執行個體上的政策

在請求主體中提供上一個步驟更新後的 IAM
政策，並將其巢狀放在 `"policy"` 區段內。


在使用下列任何指令資料之前，
請先進行下列替換：

- `INSTANCE_NAME`：您的執行個體名稱
- `PROJECT_ID`：您的 Google Cloud 專案 ID
- `LOCATION`：您的執行個體所在的區域


將下列內容儲存在名為 `request.json` 的檔案中：

```json
{
  "policy": {
    "bindings": [
      {
        "role": "roles/notebooks.viewer",
        "members": [
          "user:email@example.com"
        ]
      },
      {
        "role": "roles/notebooks.admin",
        "members": [
          "user:eve@example.com"
        ]
      }
    ],
    "etag": "BwWWja0YfJA=",
    "version": 3
  }
}
```


執行

下列

指令：

#### Linux、macOS 或 Cloud Shell

> [!NOTE]
> **注意：**請確認您已執行 [gcloud init](https://docs.cloud.google.com/sdk/gcloud/reference/init)；或 [gcloud auth login](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt) 與 [gcloud config set project](https://docs.cloud.google.com/sdk/gcloud/reference/config/set.md.txt)，使用 Google Cloud CLI 完成驗證並設定專案。

```bash
gcloud workbench instances set-iam-policy INSTANCE_NAME \
    --project=PROJECT_ID \
    --location=LOCATION \
    request.json --format=json
```

#### Windows (PowerShell)

> [!NOTE]
> **注意：**請確認您已執行 [gcloud init](https://docs.cloud.google.com/sdk/gcloud/reference/init)；或 [gcloud auth login](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt) 與 [gcloud config set project](https://docs.cloud.google.com/sdk/gcloud/reference/config/set.md.txt)，使用 Google Cloud CLI 完成驗證並設定專案。

```bash
gcloud workbench instances set-iam-policy INSTANCE_NAME `
    --project=PROJECT_ID `
    --location=LOCATION `
    request.json --format=json
```

#### Windows (cmd.exe)

> [!NOTE]
> **注意：**請確認您已執行 [gcloud init](https://docs.cloud.google.com/sdk/gcloud/reference/init)；或 [gcloud auth login](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt) 與 [gcloud config set project](https://docs.cloud.google.com/sdk/gcloud/reference/config/set.md.txt)，使用 Google Cloud CLI 完成驗證並設定專案。

```bash
gcloud workbench instances set-iam-policy INSTANCE_NAME ^
    --project=PROJECT_ID ^
    --location=LOCATION ^
    request.json --format=json
```

<br />

### 授權存取 JupyterLab 介面

授權主體存取
Agent Platform Workbench 執行個體，並不會授權使用該執行個體的 JupyterLab 介面。
如要授權存取 JupyterLab 介面，請參閱[管理
Agent Platform Workbench 執行個體的
JupyterLab 介面](https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/instances/manage-access-jupyterlab)。

### API

如要將角色授權給 Agent Platform Workbench 執行個體上的主體，請使用
[`getIamPolicy`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/v2/projects.locations.instances/getIamPolicy.md.txt)
方法擷取目前的政策、
編輯目前政策的存取權，然後使用
[`setIamPolicy`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/v2/projects.locations.instances/setIamPolicy.md.txt)
方法更新執行個體上的政策。

### 擷取目前的政策


在使用任何請求資料之前，
請先進行下列替換：

- `PROJECT_ID`：您的 Google Cloud 專案 ID
- `LOCATION`：您的執行個體所在的區域
- `INSTANCE_NAME`：您的執行個體名稱


HTTP 方法與網址：

```
GET https://notebooks.googleapis.com/v2/projects/PROJECT_ID/locations/LOCATION/instances/INSTANCE_NAME:getIamPolicy
```

如要傳送請求，請選擇下列其中一種方式：

#### curl

> [!NOTE]
> **注意：**下列指令假設您已使用使用者帳戶登入 `gcloud` CLI，方式是執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt)，或是使用 [Cloud Shell](https://docs.cloud.google.com/shell/docs.md.txt)（會自動為您登入 `gcloud` CLI）。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt) 查看目前使用中的帳戶。


執行下列指令：

```
curl -X GET \
     -H "Authorization: Bearer $(gcloud auth print-access-token)" \
     "https://notebooks.googleapis.com/v2/projects/PROJECT_ID/locations/LOCATION/instances/INSTANCE_NAME:getIamPolicy"
```

#### PowerShell

> [!NOTE]
> **注意：**下列指令假設您已使用使用者帳戶登入 `gcloud` CLI，方式是執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt)。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt) 查看目前使用中的帳戶。


執行下列指令：

```
$cred = gcloud auth print-access-token
$headers = @{ "Authorization" = "Bearer $cred" }

Invoke-WebRequest `
    -Method GET `
    -Headers $headers `
    -Uri "https://notebooks.googleapis.com/v2/projects/PROJECT_ID/locations/LOCATION/instances/INSTANCE_NAME:getIamPolicy" | Select-Object -Expand Content
```
回應內容是您執行個體的 IAM 政策文字。範例如下。

```
{
  "bindings": [
    {
      "role": "roles/notebooks.viewer",
      "members": [
        "user:email@example.com"
      ]
    }
  ],
  "etag": "BwWWja0YfJA=",
  "version": 3
}
```

<br />

### 編輯政策

使用文字編輯器編輯政策，新增或移除主體及其關聯角色。例如，如要將 `notebooks.admin` 角色授權給
eve@example.com，請在政策的 `"bindings"` 區段中新增下列繫結：

    {
      "role": "roles/notebooks.admin",
      "members": [
        "user:eve@example.com"
      ]
    }

新增繫結後，政策可能如下所示：

    {
      "bindings": [
        {
          "role": "roles/notebooks.viewer",
          "members": [
            "user:email@example.com"
          ]
        },
        {
          "role": "roles/notebooks.admin",
          "members": [
            "user:eve@example.com"
          ]
        }
      ],
      "etag": "BwWWja0YfJA=",
      "version": 3
    }

### 更新執行個體上的政策

在請求主體中提供上一個步驟更新後的 IAM
政策，並將其巢狀放在 `"policy"` 區段內。


在使用任何請求資料之前，
請先進行下列替換：

- `PROJECT_ID`：您的 Google Cloud 專案 ID
- `LOCATION`：您的執行個體所在的區域
- `INSTANCE_NAME`：您的執行個體名稱


HTTP 方法與網址：

```
POST https://notebooks.googleapis.com/v2/projects/PROJECT_ID/locations/LOCATION/instances/INSTANCE_NAME:setIamPolicy
```


請求 JSON 主體：

```
{
  "policy": {
    "bindings": [
      {
        "role": "roles/notebooks.viewer",
        "members": [
          "user:email@example.com"
        ]
      },
      {
        "role": "roles/notebooks.admin",
        "members": [
          "user:eve@example.com"
        ]
      }
    ],
    "etag": "BwWWja0YfJA=",
    "version": 3
  }
}
```

如要傳送請求，請選擇下列其中一種方式：

#### curl

> [!NOTE]
> **注意：**下列指令假設您已使用使用者帳戶登入 `gcloud` CLI，方式是執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt)，或是使用 [Cloud Shell](https://docs.cloud.google.com/shell/docs.md.txt)（會自動為您登入 `gcloud` CLI）。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt) 查看目前使用中的帳戶。


將請求主體儲存在名為 `request.json` 的檔案中，
然後執行下列指令：

```
curl -X POST \
     -H "Authorization: Bearer $(gcloud auth print-access-token)" \
     -H "Content-Type: application/json; charset=utf-8" \
     -d @request.json \
     "https://notebooks.googleapis.com/v2/projects/PROJECT_ID/locations/LOCATION/instances/INSTANCE_NAME:setIamPolicy"
```

#### PowerShell

> [!NOTE]
> **注意：**下列指令假設您已使用使用者帳戶登入 `gcloud` CLI，方式是執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt)。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt) 查看目前使用中的帳戶。


將請求主體儲存在名為 `request.json` 的檔案中，
然後執行下列指令：

```
$cred = gcloud auth print-access-token
$headers = @{ "Authorization" = "Bearer $cred" }

Invoke-WebRequest `
    -Method POST `
    -Headers $headers `
    -ContentType: "application/json; charset=utf-8" `
    -InFile request.json `
    -Uri "https://notebooks.googleapis.com/v2/projects/PROJECT_ID/locations/LOCATION/instances/INSTANCE_NAME:setIamPolicy" | Select-Object -Expand Content
```

您應該會收到成功狀態碼 (2xx) 與空白回應。

<br />

### 授權存取 JupyterLab 介面

授權主體存取
Agent Platform Workbench 執行個體，並不會授權使用該執行個體的 JupyterLab 介面。
如要授權存取 JupyterLab 介面，請參閱
[管理執行個體的
JupyterLab 介面](https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/instances/manage-access-jupyterlab)。

## 後續步驟

- [授權主體存取
  JupyterLab。](https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/instances/manage-access-jupyterlab)

- 如要瞭解身分與存取權管理 (IAM)，以及 IAM 角色如何協助授權與限制存取權，
  請參閱 [IAM 文件](https://docs.cloud.google.com/iam/docs.md.txt)。

- 瞭解 [Agent Platform Workbench 適用的
  IAM 角色](https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/instances/iam)。

- 瞭解如何建立與管理
  [自訂角色](https://docs.cloud.google.com/iam/docs/creating-custom-roles.md.txt)。

- 如要瞭解如何授權存取其他 Google 資源，請參閱
  [管理其他資源的存取權
  ](https://docs.cloud.google.com/iam/docs/granting-changing-revoking-access)。
