---
title: "追蹤執行與構件"
original_title: "Track Executions Artifacts"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/experiments/track-executions-artifacts"
lastmod: "2026-11-20T00:25:09+00:00"
---

Gemini Enterprise Agent Platform Experiments 支援追蹤執行與
。
執行是 ML 工作流程中的步驟，包括但不限於
資料預處理、訓練與模型評估。執行可以取用
資料集等構件，並產生模型等構件。

### 建立構件

下列範例使用 Artifact 類別的 `create`
方法。

### Python

    from typing import Dict, Optional

    from google.cloud import aiplatform


    def create_artifact_sample(
        schema_title: str,
        project: str,
        location: str,
        uri: Optional[str] = None,
        resource_id: Optional[str] = None,
        display_name: Optional[str] = None,
        schema_version: Optional[str] = None,
        description: Optional[str] = None,
        metadata: Optional[Dict] = None,
    ):
        artifact = aiplatform.Artifact.create(
            schema_title=schema_title,
            uri=uri,
            resource_id=resource_id,
            display_name=display_name,
            schema_version=schema_version,
            description=description,
            metadata=metadata,
            project=project,
            location=location,
        )
        return artifact

- `schema_title`：必填。識別資源所使用的結構描述標題。
- `project`：. 您可以在 Google Cloud console 的 [welcome](https://console.cloud.google.com/welcome) 頁面找到這些 ID。
- `location`：請參閱[可用位置清單](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/locations)。
- `uri`：選用。構件位置的 URI。
- `resource_id`：選用。Artifact 名稱中格式為以下的 `resource_id` 部分。這在 metadataStore 中全域唯一：  
  `projects/123/locations/us-central1/metadataStores/<metadata_store_id>/artifacts/<resource_id>`。
- `display_name`：選用。使用者定義的資源名稱。
- `schema_version`：選用。指定資源所使用的版本。若未設定，預設使用最新版本。
- `description`：選用。說明要建立的資源用途。
- `metadata`：選用。包含要儲存在資源中的中繼資料資訊。

### 開始執行

下列範例使用 `start_execution` 方法。

### Python

    from typing import Any, Dict, List, Optional

    from google.cloud import aiplatform


    def start_execution_sample(
        schema_title: str,
        display_name: str,
        input_artifacts: List[aiplatform.Artifact],
        output_artifacts: List[aiplatform.Artifact],
        project: str,
        location: str,
        resource_id: Optional[str] = None,
        metadata: Optional[Dict[str, Any]] = None,
        schema_version: Optional[str] = None,
        resume: bool = False,
    ):
        aiplatform.init(project=project, location=location)

        with aiplatform.start_execution(
            schema_title=schema_title,
            display_name=display_name,
            resource_id=resource_id,
            metadata=metadata,
            schema_version=schema_version,
            resume=resume,
        ) as execution:
            execution.assign_input_artifacts(input_artifacts)
            execution.assign_output_artifacts(output_artifacts)
            return execution

- `schema_title`：識別資源所使用的結構描述標題。
- `display_name`：使用者定義的資源名稱。
- `input_artifacts`：要指派為輸入的構件。
- ` output_artifacts`：作為此 Execution 輸出的構件。
- `project`：您的專案 ID。您可以在 Google Cloud console 的 [welcome](https://console.cloud.google.com/welcome) 頁面找到這些 ID。
- `location`：請參閱[可用位置清單](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/locations)。
- `resource_id`：選用。Artifact 名稱中格式為以下的 `resource_id` 部分。這在 metadataStore 中全域唯一：projects/123/locations/us-central1/metadataStores/\<metadata_store_id\>/artifacts/\<resource_id\>。
- `schema_version`：選用。指定資源所使用的版本。若未設定，預設使用最新版本。
- `metadata`：選用。包含要儲存在資源中的中繼資料資訊。
- `resume`：bool。

  注意：當選用的 `resume` 參數
  指定為 `TRUE` 時，先前開始的執行會繼續進行。
  若未指定，`resume` 預設為 `FALSE`，並會建立新的
  執行。

### 筆記本範例

- [比較在本機訓練與評估的模型](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/experiments/user-journey/uj-compare-models.md.txt)