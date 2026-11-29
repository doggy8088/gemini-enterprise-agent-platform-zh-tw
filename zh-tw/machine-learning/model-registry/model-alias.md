---
title: "模型別名"
original_title: "Model Alias"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/model-registry/model-alias"
lastmod: "2026-11-20T00:24:58+00:00"
---

模型別名是模型資源內某個模型版本的可變動、具名參照。別名之所以「可變動」，是因為別名可以從一個模型版本移至另一個模型版本；之所以「具名」，是因為別名是由使用者定義的任意字串。模型別名有助於透過參照來擷取或部署特定的模型版本，而無須知道該特定版本的 ID。如此一來，別名的運作方式類似於 Docker 標籤或 Git 中的分支參照。

在 Model Registry 中建立新模型時，第一個版本會自動獲得 *default* 別名。預設別名所參照的模型版本，是使用者在模型上執行指令但未指定特定版本時所使用的版本。模型必須隨時有一個版本帶有預設別名，否則預設別名會像其他任何使用者定義的別名一樣運作。

在 Google Cloud 控制台中，別名標記可以協助利害關係人一眼看出哪個模型是可供部署的穩定版本。除了預設別名之外，您也可以建立自己的自訂別名，並指派給 Model Registry 中的模型。

在 Model Registry 中，您可以一眼看出哪個模型版本帶有預設別名，只要查看別名欄位即可。

![別名欄位與 Default 別名標籤。](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/machine-learning/model-registry/images/default_alias.png)

如果您決定要將別名重新指派給不同的模型版本，可以將別名移至其他版本。

> [!NOTE]
> **注意：** 版本別名的必要格式為 `[a-z][a-z0-9-]{0,126}[a-z0-9]`，以便與 `version_id` 區分。模型的第一個版本會建立預設版本別名，而且一個模型必須恰好有一個預設版本別名。

使用別名時的一些注意事項：

- 您的版本別名應保持唯一；而且在同一時間，一個別名在每個模型中只能指派給一個版本。
- 版本別名不得為純數字。
- 如果您未為正式環境指定模型版本，系統會使用預設模型。
- 別名與標籤不同。[請參閱此處，進一步瞭解模型標籤](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/model-registry/model-labels.md.txt)。
- 如果您套用已用於其他模型版本的現有別名，該別名會從該版本移除。

## 將模型版本設為預設版本

1. 在 Google Cloud 控制台中，前往 Agent Platform **Model Registry** 頁面。

   [前往 Model Registry 頁面](https://console.cloud.google.com/agent-platform/models)
2. 在 Model Registry 中，選取您要編輯的模型名稱。模型詳細資料視窗隨即開啟。系統會列出所有的模型版本。其中一個模型版本帶有 **default** 別名。

3. 選取您要指派為預設版本的模型版本旁的 **Actions** 按鈕。

4. 按一下 **Set as default**。

## 為模型版本新增別名

1. 在 Google Cloud 控制台中，前往 Agent Platform **Model Registry** 頁面。

   [前往 Model Registry 頁面](https://console.cloud.google.com/agent-platform/models)
2. 在 Model Registry 中，選取您要編輯的模型名稱。模型詳細資料視窗隨即開啟。

3. 在詳細資料頁面中，選取您要的模型版本，然後按一下 **More**。

4. 按一下 **Edit alias**。
   選取 **Add New.**

5. **Edit alias：** 按一下 **Add alias**，然後輸入您要新增至模型版本的別名。

6. 按一下 **Save.**

## 上傳新的已命名別名模型版本

### API

### Python


    from typing import List

    from google.cloud import aiplatform


    def upload_new_aliased_model_version_sample(
        parent_name: str,
        artifact_uri: str,
        serving_container_image: str,
        is_default_version: bool,
        version_aliases: List[str],
        version_description: str,
        project: str,
        location: str,
    ):
        """
        Uploads a new aliased version of a model with ID 'model_id'.
        Args:
            parent_name: The parent resource name of an existing model.
            artifact_uri: The URI of the model artifact to upload.
            serving_container_image: The name of the serving container image to use.
            is_default_version: Whether this version is the default version of the model.
            version_aliases: The aliases of the model version.
            version_description: The description of the model version.
            project: The project ID.
            location: The region name.
        Returns:
            The new version of the model.
        """
        # Initialize the client.
        aiplatform.init(project=project, location=location)

        # Upload a new aliased version of the Model resource with the ID 'model_id'. The parent_name of Model resource can be also
        # 'projects/<your-project-id>/locations/<your-region>/models/<your-model-id>'
        model = aiplatform.Model.upload(
            artifact_uri=artifact_uri,
            serving_container_image=serving_container_image,
            parent_name=parent_name,
            is_default_version=is_default_version,
            version_aliases=version_aliases,
            version_description=version_description,
        )

        return model

> [!NOTE]
> **注意：** 如果您看不到 Alias 欄位，可能需要按一下 **Column display options** 按鈕，確認已選取 Alias 欄位項目以供顯示。

## 刪除模型別名

當您刪除被指派預設別名的模型版本時，別名會自動指派給下一個最新版本。

### Console

1. 在 Google Cloud 控制台中，前往 Agent Platform **Model Registry** 頁面。

   [前往 Model Registry 頁面](https://console.cloud.google.com/agent-platform/models)
2. 在 Model Registry 中，選取您要編輯的模型名稱。模型詳細資料視窗隨即開啟。

3. 在詳細資料頁面中，按一下該模型版本上的 **Actions** 按鈕。

4. 按一下 **Edit alias**。

5. 系統會顯示附加至該模型版本的別名清單。將游標移至別名字段右側，標籤旁便會顯示刪除圖示。

6. 按一下您要刪除的別名旁的刪除圖示。

7. 按一下 **Save**。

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
