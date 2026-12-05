---
title: "使用 Terraform"
original_title: "Use Terraform"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/use-terraform"
lastmod: "2026-12-04T00:47:26+00:00"
---

您可以使用 Terraform 以宣告式方式佈建及管理 Agent Runtime 執行個體。使用 Terraform 部署代理程式時，您會透過官方 Google Cloud Terraform provider（[GA provider](https://registry.terraform.io/providers/hashicorp/google/latest/docs/resources/vertex_ai_reasoning_engine) 或 [Beta provider](https://registry.terraform.io/providers/hashicorp/google-beta/latest/docs/resources/vertex_ai_reasoning_engine)）管理 [`google_vertex_ai_reasoning_engine` 資源](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.reasoningEngines.md.txt)。

本頁的說明對應 [Deploy a containerized agent with Agent Runtime](https://codelabs.developers.google.com/codelabs/agent-runtime-deploy-containerized-agent) codelab 中所述的容器化代理程式範例實作。

## 事前準備

使用 Terraform 部署代理程式之前，請先確認您已完成下列設定：

1. [安裝 Terraform](https://developer.hashicorp.com/terraform/downloads)（1.5.0 以上版本），並查閱 HashiCorp Terraform Registry 中 `google_vertex_ai_reasoning_engine` 資源的官方文件（[GA provider](https://registry.terraform.io/providers/hashicorp/google/latest/docs/resources/vertex_ai_reasoning_engine) 與 [Beta provider](https://registry.terraform.io/providers/hashicorp/google-beta/latest/docs/resources/vertex_ai_reasoning_engine)）。
2. [設定您的 Google Cloud 環境](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/runtime/setup.md.txt)，並啟用 Agent Platform API（`aiplatform.googleapis.com`）、Artifact Registry API（`artifactregistry.googleapis.com`）與 Cloud Build API（`cloudbuild.googleapis.com`）。
3. 使用 Google Cloud 憑證驗證您的本機環境：

   ```bash
   gcloud auth application-default login
   ```
4. 為了讓應用程式程式碼與基礎架構管理彼此分離，請將代理程式工作區組織成專用的應用程式目錄與 Terraform 目錄：

   ```text
   weather-agent-byoc/
   ├── main.py                # Python ADK agent entrypoint
   ├── requirements.txt       # Python dependencies
   ├── Dockerfile             # Container build definition
   └── terraform/             # Terraform configuration directory
       ├── main.tf            # Agent Runtime resources and specifications
       ├── variables.tf       # Project, region, and container variables
       └── outputs.tf         # Resource name outputs
   ```
   - **應用程式檔案**（`main.py`、`requirements.txt`、`Dockerfile`）：包含您的代理程式邏輯、Web 框架包裝層（例如 FastAPI 或 ADK App）、Python 依附元件與容器建置指示。

   - **Terraform 目錄**（`terraform/`）：包含用於佈建資源的所有 Terraform 設定檔：

     - `variables.tf`：宣告輸入變數，例如 `project_id`、`location`、`repository_name` 與 `image_tag`。
     - `main.tf`：宣告 provider 設定、本機變數、IAM 角色繫結，以及 `google_vertex_ai_reasoning_engine` 資源規格。
     - `outputs.tf`：在部署後匯出已佈建資源的屬性，例如 Agent Runtime ID 與完整資源名稱。
5. 依執行部署者的身分授予適當的 IAM 角色：

   - 執行 `terraform apply` 與本機建置指令的人類開發人員或 CI/CD 服務帳戶。

     #### 點按查看必要權限

     - **Agent Platform User**（`roles/aiplatform.user`）或 **Agent Platform Administrator**（`roles/aiplatform.admin`）：授權部署者執行 Agent Runtime Control Plane 的 RPC 操作（`CreateReasoningEngine`、`UpdateReasoningEngine`、`DeleteReasoningEngine`）。
     - **Service Account User**（`roles/iam.serviceAccountUser`）：授予於附加在代理程式上的自訂 runtime 服務帳戶（`google_service_account.agent_runtime_sa`）。授權部署者將該服務帳戶身分附加至已佈建的 `google_vertex_ai_reasoning_engine` 資源。
     - **Storage Object Admin**（`roles/storage.objectAdmin`）或 **Storage Object Viewer**（`roles/storage.objectViewer`）：使用 Python 套件暫存（`package_spec`）將序列化後的代理程式 pickle（`agent.pkl`）與依附元件資訊清單上傳至 Cloud Storage 或從中讀取時需要。
     - **Artifact Registry Writer**（`roles/artifactregistry.writer`）：預先建置自訂容器映像檔並推送（`docker push`）至 Artifact Registry 存放區時需要。
   - 系統代管的 AI Platform Reasoning Engine Service Agent（`service-PROJECT_NUMBER@gcp-sa-aiplatform-re.iam.gserviceaccount.com`）。

     #### 點按查看必要權限

     - **Artifact Registry Reader**（`roles/artifactregistry.reader`）：授權背景的 Agent Runtime 平台基礎架構向 Artifact Registry 驗證，並在 Pod 部署與容器冷啟動期間拉取您的自訂容器映像檔。

     這個服務代理程式由專案中所有未設定[代理程式身分](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/agent-identity.md.txt)或專用[自訂服務帳戶](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/runtime/setup.md.txt#custom-service-account)的代理程式共用，因此任何獲准在專案中部署或更新代理程式的主體，都能存取授予它的資源。請僅授予它所需的最低平台角色（例如 `roles/artifactregistry.reader`），並為 Secret Manager 密鑰等敏感資源使用專用的自訂服務帳戶或隔離的代理程式身分。

     **重要事項：** 在 Terraform 中，您必須明確管理服務代理程式的 IAM 繫結，並確保 `google_vertex_ai_reasoning_engine` 資源包含指向該 IAM 繫結的 `depends_on` 參照。否則，Pod 佈建可能會因競態條件而失敗，並出現 `IMAGE_PULL_BACKOFF`。

## 準備部署

Terraform 支援下列 Agent Runtime 部署路徑：

- [**從預先建置的容器映像檔部署**](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/use-terraform.md.txt#deploy-byoc-agent)：預先將容器映像檔建置並推送至 Artifact Registry（`{region}-docker.pkg.dev/...`），再使用 `container_spec` 部署。當您需要完整掌控容器建置流程、自訂基礎映像檔，或想降低部署延遲時，適合使用此方法。
- [**從原始碼檔案或 Dockerfile 部署**](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/use-terraform.md.txt#deploy-dockerfile)：直接從本機原始碼檔案或 Dockerfile 部署代理程式。Agent Runtime 會自動建置並佈建容器映像檔，無須手動管理映像檔。
- [**使用 Python 套件規格部署**](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/use-terraform.md.txt#deploy-package-agent) 使用暫存於 Cloud Storage 的（`package_spec`）部署。Agent Runtime 會自動建置並佈建容器映像檔，無須手動管理映像檔。

### 從預先建置的容器映像檔部署

如果您預先將容器映像檔建置並推送至 Artifact Registry（例如為了加入自訂系統程式庫、最佳化冷啟動效能，或落實組織的映像檔建置控管），可以使用 `container_spec` 部署。映像檔需求詳情請參閱 [Deploy from Container Image](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/deploy-an-agent.md.txt#from-container-image)。

容器映像檔必須存放在 Artifact Registry（`{LOCATION}-docker.pkg.dev/{PROJECT_ID}/{REPOSITORY}/{IMAGE}:{TAG}`），監聽通訊埠 `8080`（或在 `container_spec` 中指定的自訂通訊埠），並符合 [runtime contract](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/runtime-contract.md.txt)。

1. 在本機建置容器映像檔，並推送至您的 Artifact Registry 存放區：

   ```bash
   # 1. Authenticate Docker with your Artifact Registry region
   gcloud auth configure-docker us-central1-docker.pkg.dev
   # 2. Build the container image from your application root directory
   cd weather-agent-byoc
   docker build -t us-central1-docker.pkg.dev/PROJECT_ID/agents-repo/weather-agent-image:latest .
   # 3. Push the container image to Artifact Registry
   docker push us-central1-docker.pkg.dev/PROJECT_ID/agents-repo/weather-agent-image:latest
   ```
2. 為 Terraform 部署設定您的預先建置容器映像檔。下列設定示範如何部署託管於 Artifact Registry 的預先建置容器映像檔：在您的 `terraform/` 目錄中建立 `variables.tf`、`main.tf` 與 `outputs.tf` 檔案：

   #### 輸入變數（`terraform/variables.tf`）

   ```terraform
   variable "project_id" {
     type        = string
     description = "The Google Cloud Project ID"
   }

   variable "project_number" {
     type        = string
     description = "The Google Cloud Project Number"
   }

   variable "location" {
     type        = string
     default     = "us-central1"
     description = "The region to deploy Agent Runtime"
   }

   variable "repository_name" {
     type        = string
     default     = "agents-repo"
     description = "The Artifact Registry repository name"
   }

   variable "image_tag" {
     type        = string
     default     = "latest"
     description = "The tag of the container image to deploy"
   }
   ```

   #### 資源規格（`terraform/main.tf`）

   ```terraform
   terraform {
     required_providers {
       google = {
         source  = "hashicorp/google"
         version = ">= 5.28.0"
       }
     }
   }

   provider "google" {
     project = var.project_id
     region  = var.location
   }

   locals {
     class_methods = [
       { "name" = "get_session", "api_mode" = "" },
       { "name" = "list_sessions", "api_mode" = "" },
       { "name" = "create_session", "api_mode" = "" },
       { "name" = "delete_session", "api_mode" = "" },
       { "name" = "async_get_session", "api_mode" = "async" },
       { "name" = "async_list_sessions", "api_mode" = "async" },
       { "name" = "async_create_session", "api_mode" = "async" },
       { "name" = "async_delete_session", "api_mode" = "async" },
       { "name" = "async_add_session_to_memory", "api_mode" = "async" },
       { "name" = "async_search_memory", "api_mode" = "async" },
       { "name" = "stream_query", "api_mode" = "stream" },
       { "name" = "async_stream_query", "api_mode" = "async_stream" },
       { "name" = "streaming_agent_run_with_events", "api_mode" = "async_stream" }
     ]
   }

   # Grant Artifact Registry Reader permission to the Agent Runtime Service Agent
   resource "google_project_iam_member" "re_service_agent_ar_reader" {
     project = var.project_id
     role    = "roles/artifactregistry.reader"
     member  = "serviceAccount:service-${var.project_number}@gcp-sa-aiplatform-re.iam.gserviceaccount.com"
   }

   # Define the Agent Runtime resource with BYOC container configuration
   resource "google_vertex_ai_reasoning_engine" "byoc_weather_agent" {
     display_name = "byoc_weather_agent_tf"
     description  = "BYOC weather agent deployed using Terraform"
     project      = var.project_id
     region       = var.location

     spec {
       agent_framework = "google-adk"

       container_spec {
         image_uri = "${var.location}-docker.pkg.dev/${var.project_id}/${var.repository_name}/weather-agent-image:${var.image_tag}"
       }

       class_methods = jsonencode(local.class_methods)
     }

     # Ensure service agent permission exists before provisioning to prevent IMAGE_PULL_BACKOFF
     depends_on = [google_project_iam_member.re_service_agent_ar_reader]
   }
   ```

   #### 資源輸出（`terraform/outputs.tf`）

   ```terraform
   output "reasoning_engine_id" {
     value       = google_vertex_ai_reasoning_engine.byoc_weather_agent.id
     description = "The ID of the deployed Agent Runtime instance"
   }

   output "reasoning_engine_resource_name" {
     value       = google_vertex_ai_reasoning_engine.byoc_weather_agent.name
     description = "The resource name of the deployed Agent Runtime instance"
   }
   ```

### 從 Dockerfile 或原始碼存放區部署

從 Dockerfile 部署時，請在 `source_code_spec` 中指定您的原始碼封存檔，並設定空的 `image_spec {}` 區塊，指示 Agent Runtime 使用您的 Dockerfile 建置容器映像檔。以您的 Dockerfile 建置出的容器必須遵守 [runtime contract](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/runtime-contract)。

如需部署運作方式的詳細資訊，請參閱 [Deploy from Dockerfile](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/deploy-an-agent#from-dockerfile) 或 [Deploy from source files](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/deploy-an-agent#from-source-files)。

1. 將您的應用程式程式碼（`main.py`）、Python 依附元件資訊清單（`requirements.txt`）與容器建置指示（`Dockerfile`）壓縮成 gzipped tar 封存檔。

2. 從您的應用程式根目錄執行下列指令（此範例使用根目錄 `weather-agent-byoc/` 與 tar 封存檔 `weather_agent_source.tar.gz`）：

   ```bash
   cd weather-agent-byoc
   tar -czvf terraform/weather_agent_source.tar.gz main.py requirements.txt Dockerfile
   ```

   > [!NOTE]
   > **注意：** `main.py`、`requirements.txt` 與 `Dockerfile` 檔案必須直接位於 tar 封存檔的根層級（不可巢狀放在父目錄內，例如 `weather-agent-byoc/main.py`）。當 Agent Runtime 佈建建置容器時，Cloud Build API 會將 `weather_agent_source.tar.gz` 直接解壓縮到建置工作區根目錄，並預期編譯期間 `./Dockerfile` 存在。

3. 在您的 `terraform/` 目錄中建立 `variables.tf`、`main.tf` 與 `outputs.tf` 檔案：

   ##### 輸入變數（`terraform/variables.tf`）

   ```terraform
   variable "project_id" {
     type        = string
     description = "The Google Cloud Project ID"
   }

   variable "location" {
     type        = string
     default     = "us-central1"
     description = "The region to deploy Agent Runtime"
   }
   ```

   #### 資源規格（`terraform/main.tf`）

   ```terraform
   terraform {
     required_providers {
       google = {
         source  = "hashicorp/google"
         version = ">= 5.28.0"
       }
     }
   }

   provider "google" {
     project = var.project_id
     region  = var.location
   }

   resource "google_vertex_ai_reasoning_engine" "dockerfile_agent" {
     display_name = "dockerfile_weather_agent_tf"
     description  = "BYOC weather agent deployed using Dockerfile"
     project      = var.project_id
     region       = var.location

     spec {
       agent_framework = "google-adk"

       source_code_spec {
         inline_source {
           source_archive = filebase64("weather_agent_source.tar.gz")
         }

         # Empty image_spec instructs the runtime to build using the Dockerfile
         image_spec {}
       }

       class_methods = jsonencode([
         { "name" = "get_session", "api_mode" = "" },
         { "name" = "list_sessions", "api_mode" = "" },
         { "name" = "create_session", "api_mode" = "" },
         { "name" = "delete_session", "api_mode" = "" },
         { "name" = "async_get_session", "api_mode" = "async" },
         { "name" = "async_list_sessions", "api_mode" = "async" },
         { "name" = "async_create_session", "api_mode" = "async" },
         { "name" = "async_delete_session", "api_mode" = "async" },
         { "name" = "async_add_session_to_memory", "api_mode" = "async" },
         { "name" = "async_search_memory", "api_mode" = "async" },
         { "name" = "stream_query", "api_mode" = "stream" },
         { "name" = "async_stream_query", "api_mode" = "async_stream" },
         { "name" = "streaming_agent_run_with_events", "api_mode" = "async_stream" }
       ])
     }
   }
   ```

   #### 資源輸出（`terraform/outputs.tf`）

   ```terraform
   output "dockerfile_agent_id" {
     value       = google_vertex_ai_reasoning_engine.dockerfile_agent.id
     description = "Resource ID of the deployed Dockerfile agent"
   }
   ```

### 使用 Python 套件規格部署

如果您的代理程式是以 Python SDK 物件或 pickle 化的應用程式建構（例如 ADK、LangChain 或自訂 Python 代理程式），您可以將序列化後的代理程式（`.pkl`）與依附元件設定（`requirements.txt`）暫存於 Cloud Storage 值區中，並使用 `package_spec` 參照它們。

如需部署運作方式的詳細資訊，請參閱 [Deploy from Python object](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/deploy-an-agent#python-object)。

1. 執行下列 Python 指令碼，將您的代理程式序列化，並把部署成品暫存至 Cloud Storage：

   ```python
   import cloudpickle
   from google.adk.agents import Agent
   from google.cloud import storage
   from vertexai.agent_engines import AdkApp
   PROJECT_ID = "PROJECT_ID"
   BUCKET_NAME = "BUCKET_NAME"
   GCS_DIR = "agents/weather_agent"

   # 1. Define agent logic
   root_agent = Agent(
       model="gemini-3.1-flash-lite",
       name="weather_agent",
       description="Agent deployed using Terraform package_spec.",
   )
   local_app = AdkApp(agent=root_agent)

   # 2. Upload pickle to Cloud Storage
   storage_client = storage.Client(project=PROJECT_ID)
   bucket = storage_client.bucket(BUCKET_NAME)

   pkl_blob = bucket.blob(f"{GCS_DIR}/agent.pkl")
   with pkl_blob.open("wb") as f:
       cloudpickle.dump(local_app, f)

   # 3. Upload requirements.txt
   requirements_content = """google-cloud-aiplatform[agent_engines,adk]>=1.144
   cloudpickle==3.0.0
   """
   req_blob = bucket.blob(f"{GCS_DIR}/requirements.txt")
   req_blob.upload_from_string(requirements_content)

   print(f"Artifacts uploaded to gs://{BUCKET_NAME}/{GCS_DIR}/")
   ```
2. 在您的 `terraform/` 目錄中建立 `variables.tf`、`main.tf` 與 `outputs.tf` 檔案，並參照已暫存的 Cloud Storage URI：

   ##### 輸入變數（`terraform/variables.tf`）

   ```terraform
   variable "project_id" {
     type        = string
     description = "The Google Cloud Project ID"
   }

   variable "location" {
     type        = string
     default     = "us-central1"
     description = "The region to deploy Agent Runtime"
   }

   variable "bucket_name" {
     type        = string
     description = "Cloud Storage bucket name containing agent artifacts"
   }
   ```

   ##### 資源規格（`terraform/main.tf`）

   ```terraform
   terraform {
     required_providers {
       google = {
         source  = "hashicorp/google"
         version = ">= 5.28.0"
       }
     }
   }

   provider "google" {
     project = var.project_id
     region  = var.location
   }

   resource "google_vertex_ai_reasoning_engine" "package_agent" {
     display_name = "weather_agent_package_tf"
     description  = "Agent Runtime instance deployed using package_spec"
     project      = var.project_id
     region       = var.location

     spec {
       agent_framework = "google-adk"
       package_spec {
         python_version        = "3.11"
         pickle_object_gcs_uri = "gs://${var.bucket_name}/agents/weather_agent/agent.pkl"
         requirements_gcs_uri  = "gs://${var.bucket_name}/agents/weather_agent/requirements.txt"
       }
     }
   }
   ```

   ##### 資源輸出（`terraform/outputs.tf`）

   ```terraform
   output "package_agent_id" {
     value       = google_vertex_ai_reasoning_engine.package_agent.id
     description = "Resource ID of the deployed package agent"
   }
   ```

## 設定環境變數與密鑰

部署之前，您可以將自訂 runtime 服務帳戶附加至您的代理程式，並傳入環境變數（`env`）或 Secret Manager 參照（`secret_env`）。

> [!CAUTION]
> **警告：**請將特定密鑰的 `roles/secretmanager.secretAccessor` 授予專用的[自訂服務帳戶](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/runtime/setup.md.txt#custom-service-account)（例如下方的 `agent_runtime_sa`）或隔離的[代理程式身分](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/agent-identity.md.txt)，而非共用的預設 AI Platform Reasoning Engine Service Agent（`service-PROJECT_NUMBER@gcp-sa-aiplatform-re.iam.gserviceaccount.com`）。該服務代理程式由專案中所有未設定代理程式身分或自訂服務帳戶的代理程式共用，因此任何獲准在專案中部署或更新代理程式的主體，都能存取授予它的密鑰（即使未使用 `secret_env`，也可直接從代理程式程式碼呼叫 Secret Manager）。對於包含 `secret_env` 的單步驟 `terraform apply` 部署，請使用專用的自訂服務帳戶（例如下方的 `agent_runtime_sa`）；由於 `AGENT_IDENTITY` 主體會在建立代理程式時佈建，因此將 `AGENT_IDENTITY` 與 `secret_env` 搭配使用需要兩步驟套用（先在不含 `secret_env` 的情況下建立引擎，再以 `principal://` 前置詞將密鑰存取權繫結至其已佈建的 `spec[0].effective_identity`，例如 `\"principal://${google_vertex_ai_reasoning_engine.ENGINE_NAME.spec[0].effective_identity}\"`，然後再套用 `secret_env`），並限制引擎的 `aiplatform.reasoningEngines.update` 權限。

下列範例透過 `terraform/main.tf` 檔案設定環境變數（`LOCATION`、`MODEL`、`MODEL_REGION`），並將 API 金鑰從 Secret Manager 安全地傳遞給 runtime 服務帳戶：

```terraform
# 1. Dedicated Runtime Service Account
resource "google_service_account" "agent_runtime_sa" {
  account_id   = "agent-runtime-sa"
  display_name = "Agent Runtime Identity"
  project      = var.project_id
}

# 2. Secret Manager Secret for Agent Credentials
resource "google_secret_manager_secret" "api_key_secret" {
  secret_id = "agent-api-key"
  project   = var.project_id

  replication {
    auto {}
  }
}

resource "google_secret_manager_secret_version" "api_key_version" {
  secret      = google_secret_manager_secret.api_key_secret.id
  secret_data = var.api_key_value
}

# Grant Secret Accessor role to Runtime Service Account
resource "google_secret_manager_secret_iam_member" "secret_accessor" {
  secret_id = google_secret_manager_secret.api_key_secret.id
  role      = "roles/secretmanager.secretAccessor"
  member    = "serviceAccount:${google_service_account.agent_runtime_sa.email}"
}

# Grant Artifact Registry Reader permission to the Agent Runtime Service Agent
resource "google_project_iam_member" "re_service_agent_ar_reader" {
  project = var.project_id
  role    = "roles/artifactregistry.reader"
  member  = "serviceAccount:service-${var.project_number}@gcp-sa-aiplatform-re.iam.gserviceaccount.com"
}

# 3. Agent Runtime Resource with Environment Variables and Secret References
resource "google_vertex_ai_reasoning_engine" "advanced_weather_agent" {
  display_name = "byoc_weather_agent_advanced_tf"
  description  = "BYOC weather agent with custom service account and secrets"
  project      = var.project_id
  location     = var.location

  spec {
    agent_framework = "google-adk"
    service_account = google_service_account.agent_runtime_sa.email

    container_spec {
      image_uri = "${var.location}-docker.pkg.dev/${var.project_id}/${var.repository_name}/weather-agent-image:${var.image_tag}"
    }

    deployment_spec {
      env {
        name  = "LOCATION"
        value = var.location
      }
      env {
        name  = "MODEL"
        value = "gemini-3.1-flash-lite"
      }
      env {
        name  = "MODEL_REGION"
        value = "global"
      }

      secret_env {
        name = "API_KEY"
        secret_ref {
          secret  = google_secret_manager_secret.api_key_secret.secret_id
          version = "latest"
        }
      }
    }

    class_methods = jsonencode([
      { "name" = "get_session", "api_mode" = "" },
      { "name" = "create_session", "api_mode" = "" },
      { "name" = "stream_query", "api_mode" = "stream" },
      { "name" = "async_stream_query", "api_mode" = "async_stream" }
    ])
  }

  depends_on = [
    google_secret_manager_secret_iam_member.secret_accessor,
    google_project_iam_member.re_service_agent_ar_reader
  ]
}
```

## 設定 Agent Gateway

若要透過 Agent Gateway 在 Agent Runtime 與外部 API 或用戶端之間轉送流量，請使用 `google-beta` provider，在 `deployment_spec` 內設定 `agent_gateway_config` 區塊。

> [!NOTE]
> **注意：** 當您宣告 `agent_gateway_config` 時，必須在 `spec` 中設定 `identity_type = "AGENT_IDENTITY"`。若部署的代理程式設有 `agent_gateway_config` 卻未設定 `identity_type = "AGENT_IDENTITY"`，資源驗證將會失敗。

Agent-to-Anywhere（輸出）與 Client-to-Agent（輸入）兩種轉送方式的完整部署範例與參數詳情，請參閱 [Route Runtime traffic through Agent Gateway](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/agent-gateway-runtime-deploy#route-traffic)。

#### 多專案中央閘道治理

在企業多專案架構中，您可以使用 Terraform 管理一個中央治理專案，託管 Agent Gateway、Agent Registry 與 Model Armor，同時將 Runtime 工作負載部署在組織內不同專案資料夾中：

- **中央 Agent Gateway 與授權政策**：在中央治理專案中佈建 `google_network_services_agent_gateway`、`google_network_services_authz_extension` 與 `google_network_security_authz_policy`。請參閱 [Set up Agent Gateway](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/gateways/set-up-agent-gateway.md.txt#config-agent-to-anywhere)。
- **跨專案服務代理程式存取**：使用 `google_project_iam_member`，將中央閘道專案中的 `ar_agw_cross_project_sa`（`google_project_iam_custom_role`）授予每個工作負載專案的 Runtime 服務代理程式。請參閱 [Route Runtime traffic through Agent Gateway](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/agent-gateway-runtime-deploy#route-traffic)。
- **中央登錄與輸出政策**：使用 `google_agent_registry_service` 將跨專案代理程式與工具註冊至中央專案的登錄中，並以 `google_iap_agent_registry_*` 資源授予 `roles/iap.egressor`。請參閱 [Create IAM agent policies](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/policies/configure-iam-policies)。
- **Model Armor 範本與下限設定**：使用 `google_model_armor_floorsetting` 與 `google_model_armor_template`，在整個組織或資料夾範圍內強制執行安全門檻。請參閱 [Delegate authorization to Model Armor](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/gateways/delegate-authorization#configure-authz-ma)。

若要在隔離的專案之間部署端對端的多租戶代理程式系統並集中治理，請參閱 [Multi-tenant agentic AI system](https://docs.cloud.google.com/architecture/multi-tenant-agentic-ai-system.md.txt#deployment) 參考架構，並從 GitHub 部署 [`terraform-google-multi-tenant-agentic-ai` 模組](https://github.com/GoogleCloudPlatform/architecture-center-samples/tree/main/terraform-google-multi-tenant-agentic-ai)。

## 執行與生命週期

執行標準的 Terraform 生命週期，來規劃、部署、呼叫並銷毀您的代理程式資源。

### 套用 Terraform 設定

套用您的 Terraform 設定來部署代理程式：

1. 切換至您的 Terraform 目錄（例如 `cd weather-agent-byoc/terraform`）：

   ```bash
   cd weather-agent-byoc/terraform
   ```
2. 初始化工作目錄：

   ```bash
   terraform init
   ```
3. 預覽部署計畫：

   ```bash
   terraform plan -var="project_id=PROJECT_ID" -var="project_number=PROJECT_NUMBER"
   ```
4. 套用設定以佈建代理程式：

   ```bash
   terraform apply -var="project_id=PROJECT_ID" -var="project_number=PROJECT_NUMBER"
   ```

### 查詢已部署的代理程式

Terraform 佈建 `google_vertex_ai_reasoning_engine` 資源之後，將 HTTP `POST` 請求傳送至 `:streamQuery?alt=sse` 端點，即可使用 Server-Sent Events (SSE) 即時串流回應事件：

> [!NOTE]
> **注意：** 其他查詢方法請參閱 [Use an ADK agent](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/use-an-adk-agent.md.txt#stream-responses)。

```bash
LOCATION="LOCATION"
PROJECT_ID="PROJECT_ID"
REASONING_ENGINE_ID="REASONING_ENGINE_ID"
curl -X POST \
  -H "Authorization: Bearer $(gcloud auth print-access-token)" \
  -H "Content-Type: application/json; charset=utf-8" \
  -d '{
    "class_method": "async_stream_query",
    "input": {
      "user_id": "terraform_test_user",
      "message": "What is the temperature in Seattle?"
    }
  }' \
  "https://${LOCATION}-aiplatform.googleapis.com/v1/projects/${PROJECT_ID}/locations/${LOCATION}/reasoningEngines/${REASONING_ENGINE_ID}:streamQuery?alt=sse"
```

- **OAuth 存取 token**：`Authorization: Bearer $(gcloud auth print-access-token)` 會使用您本機的 Google Cloud 憑證產生短效的 OAuth 2.0 存取 token。
- **JSON `input` 信封**：請求主體必須是包含 `input` 物件的 JSON 酬載。呼叫明確的 class 方法（例如 `async_stream_query`）時，請在 `"input"` 之外一併加上 `"class_method"` 參數。
- **回應酬載**：回應會以 `data: { ... }` Server-Sent Event (SSE) 資料塊的形式持續傳送。

### 銷毀代理程式資源

若要清理資源並避免意外的帳單費用，請切換至您的 `terraform/` 目錄（例如 `cd weather-agent-byoc/terraform`），並執行 `terraform destroy`：

```bash
cd weather-agent-byoc/terraform
terraform destroy -var="project_id=PROJECT_ID" -var="project_number=PROJECT_NUMBER"
```

## 後續步驟

- [Route Runtime traffic through Agent Gateway](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/agent-gateway-runtime-deploy.md.txt)
- [Multi-tenant agentic AI system architecture blueprint](https://docs.cloud.google.com/architecture/multi-tenant-agentic-ai-system.md.txt)
- [Multi-tenant agentic AI Terraform module (GitHub)](https://github.com/GoogleCloudPlatform/architecture-center-samples/tree/main/terraform-google-multi-tenant-agentic-ai)
- [HashiCorp Terraform Registry --- `google_vertex_ai_reasoning_engine` (GA)](https://registry.terraform.io/providers/hashicorp/google/latest/docs/resources/vertex_ai_reasoning_engine)
- [HashiCorp Terraform Registry --- `google_vertex_ai_reasoning_engine` (Beta)](https://registry.terraform.io/providers/hashicorp/google-beta/latest/docs/resources/vertex_ai_reasoning_engine)
- [Google Cloud Generative AI --- Agent Runtime Terraform Deployment Tutorial (GitHub)](https://github.com/GoogleCloudPlatform/generative-ai/blob/main/agents/agent_engine/tutorial_get_started_with_agent_engine_terraform_deployment.ipynb)
- [Agent Development Kit (ADK) code recipes (GitHub)](https://github.com/google/adk-recipes)
- [Google Developer Forum --- Deploy Your Agent Runtime with Terraform the Enterprise Way](https://discuss.google.dev/t/deploy-your-agent-engine-with-terraform-the-enterprise-way/271921)
