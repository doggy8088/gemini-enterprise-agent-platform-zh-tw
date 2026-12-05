---
title: "檢查點"
original_title: "Checkpoints"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/tuning/checkpoints"
lastmod: "2026-12-04T22:20:26+00:00"
---

*檢查點*（checkpoint）是微調過程中特定時間點的模型狀態快照。你可以在 Gemini 模型微調中使用中間檢查點，進行以下事項：

- 儲存微調進度。
- 比較中間檢查點的效能。
- 在過度配適發生之前，選出效能最佳的檢查點作為預設檢查點。

對於訓練週期少於 10 個的微調工作，大約每個訓練週期後會儲存一個檢查點。對於訓練週期超過 10 個的微調工作，會以均勻分布儲存約 10 個檢查點，但最後一個檢查點除外，它會在所有訓練週期訓練完成後立即儲存。

> [!NOTE]
> **注意：** 本頁說明監督式微調以訓練週期為基礎的檢查點。如需強化學習微調以步驟為基礎的檢查點（`checkpointInterval`），請參閱[工作狀態、指標與監控](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/tuning/reinforcement-tuning/reinforcement-tuning-job/job-status-metrics-monitoring.md.txt)。

中間檢查點會隨著微調進行，依序[部署到新的端點](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/deployment.md.txt)。已微調模型端點代表預設檢查點的端點，而已微調模型檢查點則包含所有檢查點及其對應的端點。

> [!NOTE]
> **注意：** 已微調模型中列出的端點只包含微調工作建立的端點，且每個檢查點與對應端點的部署狀態只反映微調期間的狀態。若你在微調後手動[重新部署或取消部署](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/deployment.md.txt#deploy_a_model_to_an_endpoint)已微調的檢查點，請參閱 Model Registry 與 **Online prediction** 主控台頁面取得最新資訊。

## 支援的模型

以下 Gemini 模型支援檢查點：

#### 點按展開支援的模型

- [Gemini 3.8 Flash](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-8-flash.md.txt)
- [Gemini 3.5 Flash-Lite](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-5-flash-lite.md.txt)
- [Gemini 3.5 Flash](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-5-flash.md.txt)
- [Gemini 3.1 Flash-Lite](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-1-flash-lite.md.txt)
- [Gemini 2.5 Pro](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/2-5-pro.md.txt)
- [Gemini 2.5 Flash-Lite](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/2-5-flash-lite.md.txt)
- [Gemini 2.5 Flash](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/2-5-flash.md.txt)

如需 Gemini 模型版本的詳細資訊，請參閱
[Google 模型](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/google-models.md.txt)與
[模型版本與生命週期](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/model-versions.md.txt)。

> [!NOTE]
> **注意：** Google Gen AI SDK 支援檢查點，Agent Platform SDK for Python 不支援。

## 建立會匯出檢查點的微調工作

你可以使用 Google Gen AI SDK 或 Google Cloud 主控台，建立會匯出檢查點的微調工作。

### 主控台

如要建立會匯出檢查點的微調工作，請前往 **Agent Studio** 頁面並選取 **Tuning** 分頁。如需詳細資訊，請參閱
[微調模型](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/tuning.md.txt)。

### Google Gen AI SDK

(Preview) 你可以設定 [Gen AI 評估服務](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/evaluation-overview.md.txt)，在每個檢查點後自動執行評估。此評估設定可在 `us-central1` 區域使用。

安裝 Google Gen AI SDK：

```bash
pip install --upgrade google-genai
```

如需詳細資訊，請參閱 [SDK 參考文件](https://googleapis.github.io/python-genai/)。

設定環境變數，以便搭配 Gemini Enterprise Agent Platform 使用 Google Gen AI SDK：

```python
# Replace the `GOOGLE_CLOUD_PROJECT` and `GOOGLE_CLOUD_LOCATION` values
# with appropriate values for your project.
export GOOGLE_CLOUD_PROJECT=GOOGLE_CLOUD_PROJECT
export GOOGLE_CLOUD_LOCATION=us-central1
export GOOGLE_GENAI_USE_ENTERPRISE=True
```

建立微調工作：

    import time

    from google import genai
    from google.genai.types import (
        CreateTuningJobConfig,
        EvaluationConfig,
        GcsDestination,
        HttpOptions,
        Metric,
        OutputConfig,
        TuningDataset,
        TuningValidationDataset,
    )

    # TODO(developer): Update and un-comment below line
    # output_gcs_uri = "gs://your-bucket/your-prefix"

    client = genai.Client(http_options=HttpOptions(api_version="v1beta1"))

    training_dataset = TuningDataset(
        gcs_uri="gs://cloud-samples-data/ai-platform/generative_ai/gemini/text/sft_train_data.jsonl",
    )
    validation_dataset = TuningValidationDataset(
        gcs_uri="gs://cloud-samples-data/ai-platform/generative_ai/gemini/text/sft_validation_data.jsonl",
    )

    evaluation_config = EvaluationConfig(
        metrics=[
            Metric(name="FLUENCY", prompt_template="""Evaluate this {prediction}""")
        ],
        output_config=OutputConfig(
            gcs_destination=GcsDestination(
                output_uri_prefix=output_gcs_uri,
            )
        ),
    )

    tuning_job = client.tunings.tune(
        base_model="gemini-3.5-flash",
        training_dataset=training_dataset,
        config=CreateTuningJobConfig(
            tuned_model_display_name="Example tuning job",
            # Set to True to disable tuning intermediate checkpoints. Default is False.
            export_last_checkpoint_only=False,
            validation_dataset=validation_dataset,
            evaluation_config=evaluation_config,
        ),
    )

    running_states = set(
        [
            "JOB_STATE_PENDING",
            "JOB_STATE_RUNNING",
        ]
    )

    while tuning_job.state in running_states:
        print(tuning_job.state)
        tuning_job = client.tunings.get(name=tuning_job.name)
        time.sleep(60)

    print(tuning_job.tuned_model.model)
    print(tuning_job.tuned_model.endpoint)
    print(tuning_job.experiment)
    # Example response:
    # projects/123456789012/locations/us-central1/models/1234567890@1
    # projects/123456789012/locations/us-central1/endpoints/123456789012345
    # projects/123456789012/locations/us-central1/metadataStores/default/contexts/tuning-experiment-2025010112345678

    if tuning_job.tuned_model.checkpoints:
        for i, checkpoint in enumerate(tuning_job.tuned_model.checkpoints):
            print(f"Checkpoint {i + 1}: ", checkpoint)
        # Example response:
        # Checkpoint 1:  checkpoint_id='1' epoch=1 step=10 endpoint='projects/123456789012/locations/us-central1/endpoints/123456789000000'
        # Checkpoint 2:  checkpoint_id='2' epoch=2 step=20 endpoint='projects/123456789012/locations/us-central1/endpoints/123456789012345'

## 列出微調工作的檢查點

你可以在 Google Cloud 主控台中查看已完成微調工作的檢查點，或使用 Google Gen AI SDK 列出檢查點。

若中間檢查點已停用，則只會顯示或回傳最後一個檢查點。

### 主控台

1. 如要在 Google Cloud 主控台中找到已微調的模型，請前往
   **Tuning** 頁面。

   [前往 **Tuning**](https://console.cloud.google.com/agent-platform/generative/language/tuning)
2. 在 **Tuning** 分頁中，找到你的模型並點按 **Monitor**。

   畫面會顯示模型的微調指標與檢查點。在每個指標圖表中，檢查點編號會以下列方式以註解顯示：
   - 每個訓練週期都會顯示一個步驟編號與一個訓練週期編號。
   - 步驟編號是儲存檢查點時的確切步驟。
   - 訓練週期編號是檢查點所屬訓練週期的估計編號，但已完成微調工作的最後一個檢查點除外，它具有確切的訓練週期編號。

### Google Gen AI SDK

    from google import genai
    from google.genai.types import HttpOptions

    client = genai.Client(http_options=HttpOptions(api_version="v1"))

    # Get the tuning job and the tuned model.
    # Eg. tuning_job_name = "projects/123456789012/locations/us-central1/tuningJobs/123456789012345"
    tuning_job = client.tunings.get(name=tuning_job_name)

    if tuning_job.tuned_model.checkpoints:
        for i, checkpoint in enumerate(tuning_job.tuned_model.checkpoints):
            print(f"Checkpoint {i + 1}: ", checkpoint)
    # Example response:
    # Checkpoint 1:  checkpoint_id='1' epoch=1 step=10 endpoint='projects/123456789012/locations/us-central1/endpoints/123456789000000'
    # Checkpoint 2:  checkpoint_id='2' epoch=2 step=20 endpoint='projects/123456789012/locations/us-central1/endpoints/123456789012345'

## 查看模型詳細資訊與檢查點

你可以在 Google Cloud 主控台中查看已微調的模型，或使用 Google Gen AI SDK 取得模型詳細資訊，包括端點與檢查點。

模型的 `Endpoint` 欄位更新方式如下：

- 依預設檢查點更新，代表微調工作在微調期間為更新後的預設檢查點建立的端點。
- 若模型不存在，或微調工作無法取得模型，`Endpoint` 值為空。
- 若預設檢查點尚未部署（因為微調仍在進行中，或因為部署失敗），`Endpoint` 值為空。

### 主控台

你可以在 Gemini Enterprise Agent Platform Model Registry 的 Online prediction **Endpoints** 頁面中查看已微調的模型。

1. 從 Google Cloud 主控台的 Agent Platform 區段前往 **Model Registry** 頁面。

   [前往 Model Registry 頁面](https://console.cloud.google.com/agent-platform/models)
2. 點按你的模型名稱。

   畫面會顯示模型的預設版本。
3. 點按 **Version details** 分頁，查看模型版本的相關資訊。

   請注意，**Objective** 為 `Large model`、**Model type** 為
   `Foundation`，且 **Source** 為 `Agent Studio tuning`。
4. 點按 **Deploy \& test** 分頁，查看模型部署所在的端點。

5. 點按端點名稱，前往 **Endpoint** 頁面，查看部署到該端點的檢查點清單。每個檢查點都會顯示模型版本 ID 與檢查點 ID。預設檢查點會在檢查點 ID 旁以 `default` 字樣標示。

或者，你也可以在 **Tuning Job Details** 頁面中查看檢查點。如要查看此頁面，請前往 **Tuning** 頁面並點按其中一個微調工作。

[前往 Tuning 頁面](https://console.cloud.google.com/agent-platform/studio/tuning)

### Google Gen AI SDK

    from google import genai
    from google.genai.types import HttpOptions

    client = genai.Client(http_options=HttpOptions(api_version="v1"))

    # Get the tuning job and the tuned model.
    # Eg. tuning_job_name = "projects/123456789012/locations/us-central1/tuningJobs/123456789012345"
    tuning_job = client.tunings.get(name=tuning_job_name)
    tuned_model = client.models.get(model=tuning_job.tuned_model.model)
    print(tuned_model)
    # Example response:
    # Model(name='projects/123456789012/locations/us-central1/models/1234567890@1', ...)

    print(f"Default checkpoint: {tuned_model.default_checkpoint_id}")
    # Example response:
    # Default checkpoint: 2

    if tuned_model.checkpoints:
        for _, checkpoint in enumerate(tuned_model.checkpoints):
            print(f"Checkpoint {checkpoint.checkpoint_id}: ", checkpoint)
    # Example response:
    # Checkpoint 1:  checkpoint_id='1' epoch=1 step=10
    # Checkpoint 2:  checkpoint_id='2' epoch=2 step=20

若你已設定 Gen AI 評估服務在每個檢查點後執行評估，請查看你為評估結果設定的 Cloud Storage 值區。

## 測試檢查點

你可以在 Gemini Enterprise Agent Platform Model Registry 中查看檢查點清單並逐一測試，也可以使用 Google Gen AI SDK 列出並測試你的檢查點。

### 主控台

1. 如要在 Google Cloud 主控台中找到已微調的模型，請前往
   **Tuning** 頁面。

   [前往 **Tuning**](https://console.cloud.google.com/agent-platform/generative/language/tuning)
2. 在 **Tuning** 分頁中，找到你的模型並點按 **Monitor**。

3. 在 **Monitor** 窗格的檢查點表格中，點按所選檢查點旁的 **Test** 連結。

### Google Gen AI SDK

    from google import genai
    from google.genai.types import HttpOptions

    client = genai.Client(http_options=HttpOptions(api_version="v1"))

    # Get the tuning job and the tuned model.
    # Eg. tuning_job_name = "projects/123456789012/locations/us-central1/tuningJobs/123456789012345"
    tuning_job = client.tunings.get(name=tuning_job_name)

    contents = "Why is the sky blue?"

    # Predicts with the default checkpoint.
    response = client.models.generate_content(
        model=tuning_job.tuned_model.endpoint,
        contents=contents,
    )
    print(response.text)
    # Example response:
    # The sky is blue because ...

    # Predicts with Checkpoint 1.
    checkpoint1_response = client.models.generate_content(
        model=tuning_job.tuned_model.checkpoints[0].endpoint,
        contents=contents,
    )
    print(checkpoint1_response.text)
    # Example response:
    # The sky is blue because ...

    # Predicts with Checkpoint 2.
    checkpoint2_response = client.models.generate_content(
        model=tuning_job.tuned_model.checkpoints[1].endpoint,
        contents=contents,
    )
    print(checkpoint2_response.text)
    # Example response:
    # The sky is blue because ...

## 選取新的預設檢查點

你可以使用預設檢查點來代表效能最佳的檢查點。依預設，預設檢查點是微調工作的最後一個檢查點。

部署帶有檢查點的模型時，部署的是預設檢查點。

複製帶有檢查點的模型時，目的地模型會具有與來源模型相同的預設檢查點 ID。所有檢查點都會被複製，因此你可以為目的地模型選取新的預設檢查點。

若你更新預設檢查點，微調工作端點也會隨之更新，你可以使用新端點進行推論。

### 主控台

1. 如要在 Google Cloud 主控台中找到已微調的模型，請前往
   **Tuning** 頁面。

   [前往 **Tuning**](https://console.cloud.google.com/agent-platform/generative/language/tuning)
2. 在 **Tuning** 分頁中，找到你的模型並點按 **Monitor**。

3. 在 **Monitor** 窗格的檢查點表格中，點按目標檢查點旁的 **Actions**，然後選取 **Set as default**。

4. 點按 **Confirm**。

   指標圖表與檢查點表格會更新，顯示新的預設檢查點。TuningJob 詳細資訊頁面中的端點會更新，顯示新預設檢查點的端點。

### Google Gen AI SDK

    from google import genai
    from google.genai.types import HttpOptions, UpdateModelConfig

    client = genai.Client(http_options=HttpOptions(api_version="v1"))

    # Get the tuning job and the tuned model.
    # Eg. tuning_job_name = "projects/123456789012/locations/us-central1/tuningJobs/123456789012345"
    tuning_job = client.tunings.get(name=tuning_job_name)
    tuned_model = client.models.get(model=tuning_job.tuned_model.model)

    print(f"Default checkpoint: {tuned_model.default_checkpoint_id}")
    print(f"Tuned model endpoint: {tuning_job.tuned_model.endpoint}")
    # Example response:
    # Default checkpoint: 2
    # projects/123456789012/locations/us-central1/endpoints/123456789012345

    # Set a new default checkpoint.
    # Eg. checkpoint_id = "1"
    tuned_model = client.models.update(
        model=tuned_model.name,
        config=UpdateModelConfig(default_checkpoint_id=checkpoint_id),
    )

    print(f"Default checkpoint: {tuned_model.default_checkpoint_id}")
    print(f"Tuned model endpoint: {tuning_job.tuned_model.endpoint}")
    # Example response:
    # Default checkpoint: 1
    # projects/123456789012/locations/us-central1/endpoints/123456789000000

## 後續步驟

- 進一步了解 [Gemini 模型的監督式微調](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/tuning/supervised-tuning.md.txt)。
- 進一步了解 [Gemini 模型的偏好微調](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/tuning/preference-tuning.md.txt)。
- 進一步了解 [Gemini 模型的強化學習微調](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/tuning/reinforcement-tuning.md.txt)。
