---
title: "使用 Slurm 管理叢集"
original_title: "Manage Clusters Slurm"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/training-clusters/manage-clusters-slurm"
lastmod: "2026-11-20T00:25:24+00:00"
---

Slurm Job API 可讓您透過 Agent Platform API、指令碼、筆記本或 CI/CD 管線來管理 Gemini Enterprise Agent Platform 訓練叢集。Slurm Job API 可讓您管理 Slurm 叢集工作，而無須透過 SSH 連線至叢集。

## 前置條件

使用 Slurm Job API 管理叢集之前，請確認您符合下列要求：

- 您有權存取訓練叢集，通常是透過叢集專案上的 **Agent Platform User** 角色 `roles/aiplatform.user`，或任何包含 `aiplatform.googleapis.com/modelDevelopmentClusters.run` 權限的角色。

- 已安裝 Google Cloud CLI，且已設定 Application Default Credentials（`gcloud auth application-default login`）。對於無法執行互動式登入的自動化工具，請以具有 `aiplatform.googleapis.com/modelDevelopmentClusters.run` 權限的服務帳戶進行驗證。

- 您知道叢集的專案 ID、區域和叢集 ID。

此外，建議您設定一個方便使用的別名：

```bash
alias gcurl='curl -H "Authorization: Bearer $(gcloud auth application-default print-access-token)" -H "Content-Type: application/json"'
```

## 總覽

每次呼叫都是向叢集的 `callSlurmRestApi` 端點發出的 POST 請求。在請求主體中，請提供下列欄位：

- **`method`**：Slurm REST HTTP 方法，例如：`HTTP_METHOD_GET`、`HTTP_METHOD_POST` 或 `HTTP_METHOD_DELETE`。

- **`path`**：Slurm REST 路徑。例如 `/slurm/v0.0.42/job/submit`。請使用叢集正在執行的 Slurm 版本。本指南中的範例使用 v0.0.42。

> [!NOTE]
> **注意：**[公開 Slurm 指南](https://slurm.schedmd.com/rest_api.html)預設為 v0.0.45。如要查看 v0.0.42 的 API 參考資料，請在透過 SSH 連線至叢集時執行 `slurmrestd
> --generate-openapi-spec -d v0.0.42`。

- **`body`**：包含請求酬載的 JSON 物件。`HTTP_METHOD_POST` 請求必須提供主體。`HTTP_METHOD_GET` 和 `HTTP_METHOD_DELETE` 請求請省略主體。

回應包含下列欄位：

- **`status`**：Slurm Job API 傳回的 HTTP 狀態。例如 `200`。

- **`structuredBody`**：Slurm Job API 的回應，以 JSON 物件表示。請直接從 `structuredBody` 讀取您需要的欄位，例如工作 ID 或工作清單。

您的工作會自動以您在訓練叢集上的 Linux 帳戶執行。不需要額外設定，也無法以其他使用者的身分執行工作。由於一切都是透過 Agent Platform API 完成，因此不需要 SSH。

每次呼叫都會直接傳回 Slurm 的回應，不需要輪詢某個操作。您可以持續追蹤工作的狀態。詳情請參閱[查看工作狀態](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/training-clusters/manage-clusters-slurm#check-job-status)。

## 呼叫 API

以下各節說明如何使用 Slurm Job API。

### 提交工作

```bash
gcurl -X POST \
  "https://REGION-aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/REGION/modelDevelopmentClusters/CLUSTER_ID:callSlurmRestApi" \
  -d '{
    "method": "HTTP_METHOD_POST",
    "path": "/slurm/v0.0.42/job/submit",
    "body": {
      "job": {
        "name": "my-run",
        "partition": "PARTITION",
        "current_working_directory": "/home/USERNAME",
        "minimum_nodes": 1,
        "tasks_per_node": 1,
        "environment": ["PATH=/bin:/usr/bin"],
        "time_limit": {"set": true, "number": 120}
      },
      "script": "#!/bin/bash\necho hello\nsleep 5\necho done\n"
    }
  }'

```

請替換下列項目：

- `REGION`：叢集所在的區域。

- `PROJECT_ID`：您的專案 ID。

- `CLUSTER_ID`：您的叢集 ID。

- `PARTITION`：您要連線的 Slurm 分區。

- `USERNAME`：您在 Slurm 分區上的使用者名稱。

`time_limit` 的值是以分鐘為單位的時間。`script` 欄位存放的是指令碼內容，而不是檔案路徑。

Slurm Job API 會在 `structuredBody` 中傳回新工作的 ID。您可以使用 `jq` 指令來擷取工作 ID：

```bash
gcurl -sS -X POST "https://REGION-aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/REGION/modelDevelopmentClusters/CLUSTER_ID:callSlurmRestApi" \
  -d '{ ... }' | jq -r '.structuredBody.job_id'
```

### 查看工作狀態

請使用下列指令來監控執行中的工作。持續輪詢，直到狀態達到停止狀態，例如 `COMPLETED`、`FAILED` 或 `CANCELLED`：

```bash
gcurl -X POST \
  "https://REGION-aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/REGION/modelDevelopmentClusters/CLUSTER_ID:callSlurmRestApi" \
  -d '{
    "method": "HTTP_METHOD_GET",
    "path": "/slurm/v0.0.42/job/JOB_ID"
  }'

```

請替換下列項目：

- `REGION`：叢集所在的區域。

- `PROJECT_ID`：您的專案 ID。

- `CLUSTER_ID`：您的叢集 ID。

- `JOB_ID`：Slurm 工作的 ID。

### 列出工作

請使用下列指令來列出執行中的工作：

```bash
gcurl -X POST \
  "https://REGION-aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/REGION/modelDevelopmentClusters/CLUSTER_ID:callSlurmRestApi" \
  -d '{
    "method": "HTTP_METHOD_GET",
    "path": "/slurm/v0.0.42/jobs/"
  }'

```

請替換下列項目：

- `REGION`：叢集所在的區域。

- `PROJECT_ID`：您的專案 ID。

- `CLUSTER_ID`：您的叢集 ID。

### 取消工作

取消會立即被接受，但工作需要一點時間才會停止。請[查看工作狀態](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/training-clusters/manage-clusters-slurm#check-job-status)，確認其狀態為 `CANCELLED`。您只能取消自己的工作。取消已完成的工作是安全的，且會傳回成功。

請使用下列指令來取消執行中的工作：

```bash
gcurl -X POST \
  "https://REGION-aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/REGION/modelDevelopmentClusters/CLUSTER_ID:callSlurmRestApi" \
  -d '{
    "method": "HTTP_METHOD_DELETE",
    "path": "/slurm/v0.0.42/job/JOB_ID"
  }'

```

請替換下列項目：

- `REGION`：叢集所在的區域。

- `PROJECT_ID`：您的專案 ID。

- `CLUSTER_ID`：您的叢集 ID。

- `JOB_ID`：Slurm 工作的 ID。

### 顯示已完成的工作

使用 `/slurm` 路徑查看工作，僅在工作仍位於即時佇列中時才有效。對於已完成的工作，請改用 `slurmdb` 路徑：

```bash
gcurl -X POST \
  "https://REGION-aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/REGION/modelDevelopmentClusters/CLUSTER_ID:callSlurmRestApi" \
  -d '{
    "method": "HTTP_METHOD_GET",
    "path": "/slurmdb/v0.0.42/job/JOB_ID"
  }'

```

請替換下列項目：

- `REGION`：叢集所在的區域。

- `PROJECT_ID`：您的專案 ID。

- `CLUSTER_ID`：您的叢集 ID。

- `JOB_ID`：Slurm 工作的 ID。

### 在 Python 中使用 Slurm Job API

如果您偏好使用 Python 而不是 curl，可以使用下列輔助指令碼來提交工作、查看工作狀態及取消工作。這個輔助指令碼會使用 google-auth 程式庫來處理 Application Default Credentials。

請依下列步驟在 Python 中使用 Slurm Job API：

1. 安裝 Application Default Credentials：

   ```bash
   pip install google-auth requests
   ```
2. 使用下列 Python 指令碼來呼叫 API：

   ```python
   import google.auth
   import google.auth.transport.requests

   # Fill in your cluster's values.
   PROJECT_ID = "PROJECT_ID"
   REGION = "REGION"
   CLUSTER_ID = "CLUSTER_ID"
   PARTITION = "PARTITION"
   USERNAME = "USERNAME"

   # Application Default Credentials: gcloud auth application-default login, or a
   # service account for automated callers.
   credentials, _ = google.auth.default(
       scopes=["https://www.googleapis.com/auth/cloud-platform"])
   session = google.auth.transport.requests.AuthorizedSession(credentials)

   url = (
       f"https://{REGION}-aiplatform.googleapis.com/v1beta1/projects/{PROJECT_ID}"
       f"/locations/{REGION}/modelDevelopmentClusters/{CLUSTER_ID}:callSlurmRestApi"
   )

   def call_slurm(method, path, body=None):
       request = {"method": method, "path": path}
       if body is not None:
           request["body"] = body
       response = session.post(url, json=request)
       response.raise_for_status()
       envelope = response.json()
       return envelope["status"], envelope.get("structuredBody", {})

   # Submit a job.
   status, result = call_slurm(
       "HTTP_METHOD_POST",
       "/slurm/v0.0.42/job/submit",
       {
           "job": {
               "name": "my-run",
               "partition": f"{PARTITION}",
               "current_working_directory": f"/home/{USERNAME}",
               "minimum_nodes": 1,
               "tasks_per_node": 1,
               "environment": ["PATH=/bin:/usr/bin"],
               "time_limit": {"set": True, "number": 120},
           },
           "script": "#!/bin/bash\necho hello\nsleep 5\necho done\n",
       },
   )
   job_id = result["job_id"]
   print("submitted job", job_id)

   # Check its status.
   _, pending_result = call_slurm("HTTP_METHOD_GET", f"/slurm/v0.0.42/job/{job_id}")
   print("state:", pending_result["jobs"][0]["job_state"])

   # Cancel it.
   call_slurm("HTTP_METHOD_DELETE", f"/slurm/v0.0.42/job/{job_id}")
   print("cancelled job", job_id)

   # Confirm the job is cancelled.
   _, cancelled_result  = call_slurm("HTTP_METHOD_GET", f"/slurm/v0.0.42/job/{job_id}")
   print("state", cancelled_result["jobs"][0]["job_state"])

   ```

這個輔助指令碼會傳回 Slurm 的狀態和 `structuredBody`，讓您可以直接讀取 `job_id` 或 `job_state` 等欄位。如要在自動化環境中使用這個指令碼，請改用[服務帳戶](https://docs.cloud.google.com/iam/docs/service-account-overview)進行驗證，而不是使用互動式登入。

## API 回應

以下是一個典型的 Slurm Job API 回應：

    {
      "status": 200,
      "structuredBody": {
        "job_id": 1234,
        "errors": [],
        "warnings": []
      }
    }

`status` 欄位是 Slurm 傳回的 HTTP 狀態，`structuredBody` 則以 JSON 物件的形式包含 Slurm 的回應，因此您可以直接讀取其中的欄位，例如：`jq -r '.structuredBody.job_id'`。

無論 `status` 的值為何，請務必檢查 `structuredBody`，因為 `structuredBody` 包含 Slurm 回報的任何錯誤或警告。

如果 `CallSlurmRestApi` 請求的格式錯誤，您可能會收到如下列範例所示的 `error` 結果：

    {
      "error": {
        "code": 400,
        "message": "{ ... some error ... }",
        "status": "INVALID_ARGUMENT"
      }
    }

### 常見回應

| 您看到的內容 | 代表的意義 |
|---|---|
| Status 200 並附工作 ID | 工作已成功提交。 |
| Status 200，沒有錯誤 | 請求成功。 |
| Status 200 並附警告 | 請求成功，但 Slurm 忽略或調整了某些內容。請閱讀警告。 |
| 工作的 Status 404 | 工作不在即時佇列中；可能已經完成。請嘗試歷史記錄路徑。 |
| Status 400 或 500 | Slurm 拒絕了請求。拒絕的原因可能包括主體格式錯誤或欄位類型錯誤。請閱讀 `structuredBody` 中的錯誤。 |
| PERMISSION_DENIED 錯誤 | 您沒有這個叢集的存取權。 |
| NOT_FOUND 錯誤 | 叢集名稱錯誤，或叢集不存在。 |
| INVALID_ARGUMENT 錯誤 | 路徑不是有效的 Slurm 路徑，或請求過大。 |
| UNAVAILABLE 錯誤 | 叢集暫時無法連線。請稍候再重試。 |

## 限制

整個請求的大小必須維持在 1 MB 以下。如要使用大型指令碼，請先將指令碼放在叢集的共用儲存空間中，再從簡短的包裝指令碼呼叫它。
