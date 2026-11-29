---
title: "刪除模型"
original_title: "Delete model"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/model-registry/delete-model"
lastmod: "2026-11-20T00:25:38+00:00"
---

瞭解如何從 Gemini Enterprise Agent Platform Model Registry 刪除不再需要的模型。

如果您想從 Gemini Enterprise Agent Platform Model Registry 刪除 BigQuery ML 模型，必須先從 BigQuery ML 將其刪除。如需更多資訊，請參閱 [BigQuery ML 與 Gemini Enterprise Agent Platform Model Registry](https://docs.cloud.google.com/bigquery/docs/managing-models-vertex.md.txt)。

如果您想刪除已部署到端點的模型，必須先取消部署。否則，您將無法刪除該模型。

## 刪除模型

### Console

1. 從 Google Cloud console 的 Agent Platform 區段前往 **Model Registry** 頁面。

   [前往 Model Registry 頁面](https://console.cloud.google.com/agent-platform/models)
2. 從要刪除的模型選取**更多動作**。

3. 選取**刪除模型**。
   刪除模型時，所有相關的模型版本與評估都會從您的 Google Cloud 專案中刪除。

4. 在確認畫面上按一下**刪除**。

### gcloud


在使用下列任何指令資料之前，請先進行以下替換：

- <var translate="no">MODEL_ID</var>：您的模型 ID。
- <var translate="no">PROJECT_ID</var>：您的 Google Cloud [專案 ID](https://docs.cloud.google.com/resource-manager/docs/creating-managing-projects.md.txt#identifying_projects)。
- <var translate="no">LOCATION</var>：您專案的區域。例如，`us-central1`。如果 API 端點 URL 中的區域與資源路徑中的位置衝突，路徑中的位置會被忽略。


執行下列

指令：

#### Linux、macOS 或 Cloud Shell

> [!NOTE]
> **注意：**請確認您已透過執行 [gcloud init](https://docs.cloud.google.com/sdk/gcloud/reference/init)；或 [gcloud auth login](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt) 與 [gcloud config set project](https://docs.cloud.google.com/sdk/gcloud/reference/config/set.md.txt)，以驗證與專案初始化 Google Cloud CLI。

```bash
gcloud ai models delete MODEL_ID \
    --project=PROJECT_ID \
    --region=LOCATION
```

#### Windows（PowerShell）

> [!NOTE]
> **注意：**請確認您已透過執行 [gcloud init](https://docs.cloud.google.com/sdk/gcloud/reference/init)；或 [gcloud auth login](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt) 與 [gcloud config set project](https://docs.cloud.google.com/sdk/gcloud/reference/config/set.md.txt)，以驗證與專案初始化 Google Cloud CLI。

```bash
gcloud ai models delete MODEL_ID `
    --project=PROJECT_ID `
    --region=LOCATION
```

#### Windows（cmd.exe）

> [!NOTE]
> **注意：**請確認您已透過執行 [gcloud init](https://docs.cloud.google.com/sdk/gcloud/reference/init)；或 [gcloud auth login](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt) 與 [gcloud config set project](https://docs.cloud.google.com/sdk/gcloud/reference/config/set.md.txt)，以驗證與專案初始化 Google Cloud CLI。

```bash
gcloud ai models delete MODEL_ID ^
    --project=PROJECT_ID ^
    --region=LOCATION
```

<br />

### API


使用 Agent Platform Python SDK 刪除模型。

### Python


    from google.cloud import aiplatform


    def delete_model_sample(model_id: str, project: str, location: str):
        """
        Delete a Model resource.
        Args:
            model_id: The ID of the model to delete. Parent resource name of the model is also accepted.
            project: The project.
            location: The region name.
        Returns
            None.
        """
        # Initialize the client.
        aiplatform.init(project=project, location=location)

        # Get the model with the ID 'model_id'. The parent_name of Model resource can be also
        # 'projects/<your-project-id>/locations/<your-region>/models/<your-model-id>'
        model = aiplatform.Model(model_name=model_id)

        # Delete the model.
        model.delete()

## 刪除模型版本

### Console

1. 從 Google Cloud console 的 Agent Platform 區段前往 **Model Registry** 頁面。

   [前往 Model Registry 頁面](https://console.cloud.google.com/agent-platform/models)
2. 展開模型以查看其模型版本。選取要刪除的版本。

3. 從模型版本選取**更多動作**。
   選單。

4. 選取**刪除版本**。刪除版本時，所有相關的模型評估都會一併刪除。

### gcloud


在使用下列任何指令資料之前，請先進行以下替換：

- <var translate="no">MODEL_VERSION_ID</var>：要刪除的模型版本 ID。
- <var translate="no">PROJECT_ID</var>：您的 Google Cloud [專案 ID](https://docs.cloud.google.com/resource-manager/docs/creating-managing-projects.md.txt#identifying_projects)。
- <var translate="no">LOCATION</var>：您專案的區域。例如，`us-central1`。如果 API 端點 URL 中的區域與資源路徑中的位置衝突，路徑中的位置會被忽略。


執行下列

指令：

#### Linux、macOS 或 Cloud Shell

> [!NOTE]
> **注意：**請確認您已透過執行 [gcloud init](https://docs.cloud.google.com/sdk/gcloud/reference/init)；或 [gcloud auth login](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt) 與 [gcloud config set project](https://docs.cloud.google.com/sdk/gcloud/reference/config/set.md.txt)，以驗證與專案初始化 Google Cloud CLI。

```bash
gcloud ai models delete-version MODEL_VERSION_ID \
    --project=PROJECT_ID \
    --region=LOCATION
```

#### Windows（PowerShell）

> [!NOTE]
> **注意：**請確認您已透過執行 [gcloud init](https://docs.cloud.google.com/sdk/gcloud/reference/init)；或 [gcloud auth login](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt) 與 [gcloud config set project](https://docs.cloud.google.com/sdk/gcloud/reference/config/set.md.txt)，以驗證與專案初始化 Google Cloud CLI。

```bash
gcloud ai models delete-version MODEL_VERSION_ID `
    --project=PROJECT_ID `
    --region=LOCATION
```

#### Windows（cmd.exe）

> [!NOTE]
> **注意：**請確認您已透過執行 [gcloud init](https://docs.cloud.google.com/sdk/gcloud/reference/init)；或 [gcloud auth login](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt) 與 [gcloud config set project](https://docs.cloud.google.com/sdk/gcloud/reference/config/set.md.txt)，以驗證與專案初始化 Google Cloud CLI。

```bash
gcloud ai models delete-version MODEL_VERSION_ID ^
    --project=PROJECT_ID ^
    --region=LOCATION
```

<br />

### API

### Python


    from google.cloud import aiplatform


    def delete_model_version_sample(
        model_id: str, version_id: str, project: str, location: str
    ):
        """
        Delete a Model version.
        Args:
            model_id: The ID of the model to delete. Parent resource name of the model is also accepted.
            version_id: The version ID or version alias of the model to delete.
            project: The project ID.
            location: The region name.
        Returns
            None.
        """
        # Initialize the client.
        aiplatform.init(project=project, location=location)

        # Initialize the Model Registry resource with the ID 'model_id'.The parent_name of Model resource can be also
        # 'projects/<your-project-id>/locations/<your-region>/models/<your-model-id>'
        model_registry = aiplatform.models.ModelRegistry(model=model_id)

        # Delete the model version with the version 'version'.
        model_registry.delete_version(version=version_id)

## 刪除具有預設別名的模型版本

### Console

1. 在 Model Registry 中，選取模型名稱以查看其模型版本。
2. 選取您要的版本，然後從**動作**按鈕按一下**刪除**。由於您嘗試刪除具有預設別名的版本，系統會開啟警告。請先將另一個版本設為預設版本。
3. 從下拉式選單中選取您想設為模型預設版本的版本。
4. 在確認畫面上，按一下**設定並刪除**。

### API

### Python


    from typing import List

    from google.cloud import aiplatform


    def delete_aliases_model_version_sample(
        model_id: str,
        version_aliases: List[str],
        version_id: str,
        project: str,
        location: str,
    ):
        """
        Delete aliases to a model version.
        Args:
            model_id: The ID of the model.
            version_aliases: The version aliases to assign.
            version_id: The version ID of the model to assign the aliases to.
            project: The project ID.
            location: The region name.
        Returns
            None.
        """
        # Initialize the client.
        aiplatform.init(project=project, location=location)

        # Initialize the Model Registry resource with the ID 'model_id'.The parent_name of Model resource can be also
        # 'projects/<your-project-id>/locations/<your-region>/models/<your-model-id>'
        model_registry = aiplatform.models.ModelRegistry(model=model_id)

        # Remove the version aliases to the model version with the version 'version'.
        model_registry.remove_version_aliases(
            target_aliases=version_aliases, version=version_id
        )
