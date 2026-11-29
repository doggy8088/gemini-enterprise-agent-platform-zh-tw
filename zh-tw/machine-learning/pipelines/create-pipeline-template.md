---
title: "建立管道範本"
original_title: "Create a pipeline template"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/pipelines/create-pipeline-template"
lastmod: "2026-11-20T00:25:09+00:00"
---

管道範本是一種資源，可用來發布工作流程定義，讓單一使用者或[多位使用者](https://docs.cloud.google.com/artifact-registry/docs/access-control.md.txt#grant-repo)重複使用。

Kubeflow Pipelines SDK 登錄用戶端是一種新的用戶端介面，可搭配相容的登錄伺服器使用，例如 Artifact Registry，用於 Kubeflow Pipelines (KFP) 範本的版本控管。詳情請參閱 [Use the template in a Kubeflow Pipelines SDK registry client](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/pipelines/create-pipeline-template.md.txt#use-the-template-in-kfp-client)。

本頁將說明如何：

- 建立 KFP 管道範本
- 使用 Kubeflow Pipelines SDK 登錄用戶端，將範本上傳至管道範本存放區
- 在 Kubeflow Pipelines 用戶端中使用範本

## 開始之前

在建置並執行管道之前，請依照下列指示，在 Google Cloud 控制台中設定您的 Google Cloud 專案與開發環境。

1. 安裝第 2 版或更新版本的 Kubeflow Pipelines SDK。

   ```bash
   pip install --upgrade "kfp>=2,<3"
   ```

> [!NOTE]
> **注意：** 如要升級至最新版本的 Kubeflow Pipelines SDK，請執行下列指令：
> `pip install kfp --upgrade`
> 如果有更新的版本可用，執行此指令會解除安裝 KFP 並安裝最新版本。

1. 安裝第 1.15.0 版或更新版本的 [Agent Platform SDK for Python](https://docs.cloud.google.com/python/docs/reference/aiplatform/latest.md.txt)。

   （選用）在安裝之前，請執行下列指令，查看已安裝的 [Agent Platform SDK for Python](https://docs.cloud.google.com/python/docs/reference/aiplatform/latest.md.txt) 版本：

         pip freeze | grep google-cloud-aiplatform

   > [!NOTE]
   > **注意：** 如要升級至最新版本的 [Agent Platform SDK for Python](https://docs.cloud.google.com/python/docs/reference/aiplatform/latest.md.txt)，請執行下列指令：
   > `pip install google-cloud-aiplatform --upgrade`
   > 如果有更新的版本可用，執行此指令會解除安裝您已安裝的版本並安裝最新版本。

2. （選用）安裝第 390.0.0 版或更新版本的 [Google Cloud CLI](https://docs.cloud.google.com/sdk/docs/install)。

3. [啟用 Artifact Registry API](https://docs.cloud.google.com/artifact-registry/docs/enable-service.md.txt)。

## 設定權限

如果您尚未設定用於 Gemini Enterprise Agent Platform Pipelines 的 gcloud CLI 專案，請依照 [Configure your Google Cloud project for Gemini Enterprise Agent Platform Pipelines](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/pipelines/configure-project.md.txt) 中的指示操作。

此外，請指派下列預先定義的 Identity and Access Management 權限，以使用 Artifact Registry 做為範本登錄：

- `roles/artifactregistry.admin`：指派此角色以建立及管理存放區。
- `roles/artifactregistry.repoAdmin` 或 `roles/artifactregistry.writer`：指派其中任一角色，以管理存放區內的範本。
- `roles/artifactregistry.reader`：指派此角色以下載存放區中的範本。
- `roles/artifactregistry.reader`：將此角色指派給[與 Agent Platform Pipelines 相關聯的服務帳戶](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/pipelines/configure-project.md.txt#service-account)，以從範本建立管道執行。

如需進一步瞭解 Artifact Registry 的預先定義 Identity and Access Management 角色，請參閱 [Predefined Artifact Registry roles](https://docs.cloud.google.com/artifact-registry/docs/access-control.md.txt#roles)。

請使用下列範例指派角色：

```
gcloud projects add-iam-policy-binding PROJECT_ID \
    --member=PRINCIPAL \
    --role=ROLE
```

請替換下列項目：

- <var translate="no">PROJECT_ID</var>：您要建立管道的專案。
- <var translate="no">PRINCIPAL</var>：您要為其新增權限的主體。
- <var translate="no">ROLE</var>：您要授予主體的 Identity and Access Management 角色。

如需進一步瞭解下列項目，請參閱 [Artifact Registry 說明文件](https://docs.cloud.google.com/artifact-registry/docs.md.txt)中的 [Roles and permissions](https://docs.cloud.google.com/artifact-registry/docs/access-control.md.txt#permissions)：

- [Granting project-wide permissions](https://docs.cloud.google.com/artifact-registry/docs/access-control.md.txt#grant-project)
- [Granting repository-specific permissions](https://docs.cloud.google.com/artifact-registry/docs/access-control.md.txt#grant-repo)
- [Granting basic Identity and Access Management roles to individual users](https://docs.cloud.google.com/artifact-registry/docs/access-control.md.txt#basic)

## 在 Artifact Registry 中建立存放區

接下來，您將在 Artifact Registry 中建立一個存放區，用於存放管道範本。

### 控制台

1. 在 Google Cloud 控制台中開啟 **Agent Platform Pipelines**。

   [前往 **Agent Platform Pipelines**](https://console.cloud.google.com/agent-platform/pipelines)
2. 按一下 **Your templates** 分頁。

3. 如要開啟 **Select repository** 窗格，請按一下 **Select repository**。

4. 按一下 **Create repository**。

5. 將存放區名稱指定為 `quickstart-kfp-repo`。

6. 在 **Format** 下方，選取 `Kubeflow Pipelines`。

7. 在 **Location Type** 下方，選取 **Region**。

8. 在 **Region** 下拉式清單中，選取 `us-central1`。

   > [!NOTE]
   > **注意：** 這些指示中的範例指令與設定使用 `us-central1`，但您可以使用任何支援的區域。

9. 按一下 **Create**。

### Google Cloud CLI

請執行下列指令以建立存放區。


在使用下列任何指令資料之前，請先進行下列替換：

- <var class="edit" scope="LOCATION_ID" translate="no">LOCATION</var>：您要建立存放區的位置或區域，例如 `us-central1`


執行

[gcloud artifacts repositories create](https://docs.cloud.google.com/sdk/gcloud/reference/artifacts/repositories/create.md.txt)

指令：

#### Linux、macOS 或 Cloud Shell

> [!NOTE]
> **注意：** 請確認您已執行 [gcloud init](https://docs.cloud.google.com/sdk/gcloud/reference/init)；或 [gcloud auth login](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt) 與 [gcloud config set project](https://docs.cloud.google.com/sdk/gcloud/reference/config/set.md.txt)，以完成 Google Cloud CLI 的驗證初始化並設定專案。

```bash
gcloud artifacts repositories create quickstart-kfp-repo --location=LOCATION_ID --repository-format=KFP
```

#### Windows (PowerShell)

> [!NOTE]
> **注意：** 請確認您已執行 [gcloud init](https://docs.cloud.google.com/sdk/gcloud/reference/init)；或 [gcloud auth login](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt) 與 [gcloud config set project](https://docs.cloud.google.com/sdk/gcloud/reference/config/set.md.txt)，以完成 Google Cloud CLI 的驗證初始化並設定專案。

```bash
gcloud artifacts repositories create quickstart-kfp-repo --location=LOCATION_ID --repository-format=KFP
```

#### Windows (cmd.exe)

> [!NOTE]
> **注意：** 請確認您已執行 [gcloud init](https://docs.cloud.google.com/sdk/gcloud/reference/init)；或 [gcloud auth login](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt) 與 [gcloud config set project](https://docs.cloud.google.com/sdk/gcloud/reference/config/set.md.txt)，以完成 Google Cloud CLI 的驗證初始化並設定專案。

```bash
gcloud artifacts repositories create quickstart-kfp-repo --location=LOCATION_ID --repository-format=KFP
```

<br />

## 建立範本

請使用下列程式碼範例定義只有一個元件的管道。如需瞭解如何使用 KFP 定義管道，請參閱 [Build a Pipeline](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/pipelines/build-pipeline.md.txt)。

```python
from kfp import dsl
from kfp import compiler

@dsl.component()
def hello_world(text: str) -> str:
    print(text)
    return text

@dsl.pipeline(name='hello-world', description='A simple intro pipeline')
def pipeline_hello_world(text: str = 'hi there'):
    """Pipeline that passes small pipeline parameter string to consumer op."""

    consume_task = hello_world(
        text=text)  # Passing pipeline parameter as argument to consumer op

compiler.Compiler().compile(
    pipeline_func=pipeline_hello_world,
    package_path='hello_world_pipeline.yaml')
```

執行此範例時，`compiler.Compiler().compile(...)` 陳述式會將 "hello-world" 管道編譯為名為 `hello_world_pipeline.yaml` 的本機 YAML 檔案。

## 上傳範本

### 控制台

1. 在 Google Cloud 控制台中開啟 **Agent Platform Pipelines**。

   [前往 **Agent Platform Pipelines**](https://console.cloud.google.com/agent-platform/pipelines/)
2. 按一下 **Upload**，開啟 **Upload pipeline or component** 窗格。

3. 在 **Repository** 下拉式清單中，選取 `quickstart-kfp-repo` 存放區。

4. 為管道範本指定 **Name**。

5. 在 **File** 欄位中，按一下 **Choose**，選取並上傳本機檔案系統中已編譯的管道範本 YAML。

6. 上傳管道範本後，該範本會列在 **Your templates** 頁面上。

   [前往 **Your templates**](https://console.cloud.google.com/agent-platform/pipelines/templates)

### Kubeflow Pipelines SDK 用戶端

1. 如要設定 Kubeflow Pipelines SDK 登錄用戶端，請執行下列指令：

   ```python
   from kfp.registry import RegistryClient

   client = RegistryClient(host=f"https://us-central1-kfp.pkg.dev/PROJECT_ID/quickstart-kfp-repo")
   ```
2. 將已編譯的 YAML 檔案上傳至 Artifact Registry 中的存放區。

   ```python
   templateName, versionName = client.upload_pipeline(
     file_name="hello_world_pipeline.yaml",
     tags=["v1", "latest"],
     extra_headers={"description":"This is an example pipeline template."})
   ```
3. 如要確認範本已上傳：

   1. 在 Google Cloud 控制台中開啟 **Agent Platform Pipelines**。

      [前往 **Agent Platform Pipelines**](https://console.cloud.google.com/agent-platform/pipelines/)
   2. 按一下 **Your templates** 分頁。

   3. 按一下 **Select repository**。

   4. 從清單中選取 `quickstart-kfp-repo` 存放區，然後按一下 **Select**。

   5. 您應該會在清單中找到已上傳的範本套件 `hello-world`。

   6. 如要查看管道範本的版本清單，請按一下 `hello-world` 範本。

   7. 如要查看管道拓撲，請按一下該版本。

## 在 Agent Platform 中使用範本

將管道範本上傳至 Artifact Registry 中的存放區後，即可在 Agent Platform Pipelines 中使用。

### 為範本建立暫存值區

使用管道範本之前，您需要建立一個 Cloud Storage 值區，做為管道執行的暫存區。

如要建立值區，請依照 [Configure a Cloud Storage bucket for pipeline artifacts](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/pipelines/configure-project.md.txt#storage) 中的指示操作，然後執行下列指令：

```python
STAGING_BUCKET="gs://BUCKET_NAME"
```

請將 <var translate="no">BUCKET_NAME</var> 替換為您剛建立的值區名稱。

### 從範本建立管道執行

您可以使用 Agent Platform SDK for Python 或 Google Cloud 控制台，從 Artifact Registry 中的範本建立管道執行。

### 控制台

1. 在 Google Cloud 控制台中開啟 **Agent Platform Pipelines**。

   [前往 **Agent Platform Pipelines**](https://console.cloud.google.com/agent-platform/pipelines)
2. 按一下 **Your templates** 分頁。

3. 如要開啟 **Select repository** 窗格，請按一下 **Select repository**。

4. 選取 `quickstart-kfp-repo` 存放區，然後按一下 **Select**。

5. 按一下 `hello-world` 套件。

6. 在 `4f245e8f9605` 版本旁邊，按一下 **Create Run**。

7. 按一下 **Runtime Configuration**。

8. 在 **Cloud Storage location** 下方輸入下列內容：

   ```console
   gs://BUCKET_NAME
   ```

   請將 <var translate="no">BUCKET_NAME</var> 替換為您為管道執行的暫存區建立的值區名稱。
9. 按一下 **Submit**。

### Agent Platform SDK for Python

請使用下列範例，從範本建立管道執行：

```python
from google.cloud import aiplatform

# Initialize the aiplatform package
aiplatform.init(
    project="PROJECT_ID",
    location='us-central1',
    staging_bucket=STAGING_BUCKET)

# Create a pipeline job using a version ID.
job = aiplatform.PipelineJob(
    display_name="hello-world-latest",
    template_path="https://us-central1-kfp.pkg.dev/PROJECT_ID/quickstart-kfp-repo/hello-world@SHA256_TAG" + \
        versionName)

# Alternatively, create a pipeline job using a tag.
job = aiplatform.PipelineJob(
    display_name="hello-world-latest",
    template_path="https://us-central1-kfp.pkg.dev/PROJECT_ID/quickstart-kfp-repo/hello-world/TAG")

job.submit()
```

請替換下列項目：

- <var translate="no">PROJECT_ID</var>：此管道執行的 Google Cloud 專案。

- <var translate="no">SHA256_TAG</var>：範本版本的 sha256 雜湊值。

- <var translate="no">TAG</var>：版本標籤。

### 查看已建立的管道執行

您可以在 Agent Platform SDK for Python 中查看特定管道版本建立的執行。

### 控制台

1. 在 Google Cloud 控制台中開啟 **Agent Platform Pipelines**。

   [前往 **Agent Platform Pipelines**](https://console.cloud.google.com/agent-platform/pipelines)
2. 按一下 **Your templates** 分頁。

3. 按一下 **Select repository**。

4. 從清單中選取 `quickstart-kfp-repo` 存放區，然後按一下 **Select**。

5. 如要查看 `hello-world` 管道範本的版本清單，請按一下 `hello world` 範本。

6. 按一下您要查看管道執行的所需版本。

7. 如要查看所選版本的管道執行，請按一下 **View Runs**，然後按一下 **Runs** 分頁。

### Agent Platform SDK for Python

如要列出管道執行，請執行 [pipelineJobs.list](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.pipelineJobs/list.md.txt) 指令，如下列一個或多個範例所示：

```python
  from google.cloud import aiplatform

  # To filter all runs created from a specific version
  filter = 'template_uri:"https://us-central1-kfp.pkg.dev/PROJECT_ID/quickstart-kfp-repo/hello-world/*" AND ' + \
           'template_metadata.version="%s"' % versionName
  aiplatform.PipelineJob.list(filter=filter)

  # To filter all runs created from a specific version tag
  filter = 'template_uri="https://us-central1-kfp.pkg.dev/PROJECT_ID/quickstart-kfp-repo/hello-world/latest"'
  aiplatform.PipelineJob.list(filter=filter)

  # To filter all runs created from a package
  filter = 'template_uri:"https://us-central1-kfp.pkg.dev/PROJECT_ID/quickstart-kfp-repo/hello-world/*"'
  aiplatform.PipelineJob.list(filter=filter)

  # To filter all runs created from a repo
  filter = 'template_uri:"https://us-central1-kfp.pkg.dev/PROJECT_ID/quickstart-kfp-repo/*"'
  aiplatform.PipelineJob.list(filter=filter)
```

## 在 Kubeflow Pipelines SDK 登錄用戶端中使用範本

您可以搭配 Artifact Registry 使用 Kubeflow Pipelines SDK 登錄用戶端，下載並使用管道範本。

- 如要列出存放區中的資源，請執行下列指令：

  ```python
  templatePackages = client.list_packages()
  templatePackage = client.get_package(package_name = "hello-world")

  versions = client.list_versions(package_name="hello-world")
  version = client.get_version(package_name="hello-world", version=versionName)

  tags = client.list_tags(package_name = "hello-world")
  tag = client.get_tag(package_name = "hello-world", tag="latest")
  ```

  如需完整的方法與文件清單，請參閱 Artifact Registry [GitHub 存放區](https://github.com/googleapis/googleapis/tree/master/google/devtools/artifactregistry/v1)中的 `proto` 檔案。
- 如要將範本下載至本機檔案系統，請執行下列指令：

  ```python
  # Sample 1
  filename = client.download_pipeline(
    package_name = "hello-world",
    version = versionName)
  # Sample 2
  filename = client.download_pipeline(
    package_name = "hello-world",
    tag = "v1")
  # Sample 3
  filename = client.download_pipeline(
    package_name = "hello-world",
    tag = "v1",
    file_name = "hello-world-template.yaml")
  ```

## 使用 Artifact Registry REST API

下列各節摘要說明如何使用 [Artifact Registry REST API](https://docs.cloud.google.com/artifact-registry/docs/reference/rest.md.txt)，管理 Artifact Registry 存放區中的管道範本。

### 使用 Artifact Registry REST API 上傳管道範本

您可以建立 HTTP 請求來上傳管道範本，請使用本節所述的參數值，其中：

- <var translate="no">PROJECT_ID</var> 是此管道執行的 Google Cloud 專案。
- <var translate="no">REPO_ID</var> 是您的 Artifact Registry 存放區 ID。

#### curl 請求範例

```bash
curl -X POST \
    -H "Authorization: Bearer $(gcloud auth print-access-token)" \
    -F tags=v1,latest \
    -F content=@pipeline_spec.yaml \
    https://us-central1-kfp.pkg.dev/PROJECT_ID/REPO_ID
```

#### 建構上傳請求

此請求是 HTTP 或 HTTPS multipart 請求。請求標頭中必須包含驗證 token。詳情請參閱 [gcloud auth print-access-token](https://docs.cloud.google.com/sdk/gcloud/reference/auth/print-access-token.md.txt)。

請求的承載是 `pipeline_spec.yaml` 檔案（或 .zip 套件）的內容。建議的大小上限為 10 MiB。

套件名稱取自 `pipeline_spec.yaml` 檔案中的 `pipeline_spec.pipeline_info.name` 項目。套件名稱可唯一識別套件，且在各版本之間不可變更。名稱長度須介於 4 至 128 個字元之間，且必須符合下列規則運算式：`^[a-z0-9][a-z0-9-]{3,127}$`。

套件 `tags` 是最多八個以逗號分隔的標籤清單。每個標籤必須符合下列規則運算式：`^[a-zA-Z0-9\-._~:@+]{1,128}$`。

如果標籤已存在，且指向已上傳的管道，該標籤會更新為指向您正在上傳的管道。例如，如果 `latest` 標籤指向您已上傳的管道，而您使用 `--tag=latest` 上傳新版本，`latest` 標籤會從先前上傳的管道移除，並指派給您正在上傳的新管道。

如果您要上傳的管道與先前上傳的管道相同，上傳仍會成功。上傳管道的中繼資料（包括其版本標籤）會更新為符合您上傳請求的參數值。

#### 上傳回應

如果上傳請求成功，會傳回 `HTTP OK` 狀態。回應主體如下：

    {packageName}/{versionName=sha256:abcdef123456...}

其中 `versionName` 是 `pipeline_spec.yaml` 的 sha256 摘要，格式為十六進位字串。

### 使用 Artifact Registry REST API 下載管道範本

您可以建立 HTTP 請求來下載管道範本，請使用本節所述的參數值，其中：

- <var translate="no">PROJECT_ID</var> 是此管道執行的 Google Cloud 專案。
- <var translate="no">REPO_ID</var> 是您的 Artifact Registry 存放區 ID。
- <var translate="no">PACKAGE_ID</var> 是您已上傳範本的套件 ID。
- <var translate="no">TAG</var> 是版本標籤。
- <var translate="no">VERSION</var> 是範本版本，格式為 `sha256:abcdef123456...`。

如為標準 Artifact Registry 下載，請依下列方式組成下載連結：

    url = https://us-central1-kfp.pkg.dev/PROJECT_ID/REPO_ID/PACKAGE_ID/VERSION
    url = https://us-central1-kfp.pkg.dev/PROJECT_ID/REPO_ID/PACKAGE_ID/TAG

#### curl 請求範例

```bash
curl -X GET \
    -H "Authorization: Bearer $(gcloud auth print-access-token)" \
    https://us-central1-kfp.pkg.dev/PROJECT_ID/REPO_ID/PACKAGE_ID/VERSION
```

您可以將 <var translate="no">VERSION</var> 替換為 <var translate="no">TAG</var> 並下載相同的範本，如下列範例所示：

```bash
curl -X GET \
    -H "Authorization: Bearer $(gcloud auth print-access-token)" \
    https://us-central1-kfp.pkg.dev/PROJECT_ID/REPO_ID/PACKAGE_ID/TAG
```

#### 下載回應

如果下載請求成功，會傳回 `HTTP OK` 狀態。回應主體是 `pipeline_spec.yaml` 檔案的內容。

## 參考連結

- [Artifact Registry - Repository overview](https://docs.cloud.google.com/artifact-registry/docs/repositories.md.txt)，進一步瞭解如何管理存放區。
- [Repository API](https://docs.cloud.google.com/artifact-registry/docs/reference/rest/v1/projects.locations.repositories.md.txt)
  - [format](https://docs.cloud.google.com/artifact-registry/docs/reference/rest/v1/projects.locations.repositories.md.txt#format) 關鍵字為 "KFP"
- [Package API](https://docs.cloud.google.com/artifact-registry/docs/reference/rest/v1/projects.locations.repositories.packages.md.txt)
- [Version API](https://docs.cloud.google.com/artifact-registry/docs/reference/rest/v1/projects.locations.repositories.packages.versions.md.txt)
- [Tag API](https://docs.cloud.google.com/artifact-registry/docs/reference/rest/v1/projects.locations.repositories.packages.tags.md.txt)
- [Proto definitions on GitHub](https://github.com/googleapis/googleapis/tree/master/google/devtools/artifactregistry/v1)
