---
title: "NAS 用戶端"
original_title: "NAS Client"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/neural-architecture-search/nas-client"
lastmod: "2026-11-20T00:24:58+00:00"
---
本文件說明 Agent Platform Neural Architecture Search Neural Architecture Search 用戶端程式庫。

Agent Platform Neural Architecture Search 用戶端（位於 [`vertex_nas_cli.py`](https://github.com/google/vertex-ai-nas/blob/main/vertex_nas_cli.py)）會包裝工作管理 API，並協助進行 Agent Platform Neural Architecture Search 開發。它提供下列子指令：

- `vertex_nas_cli.py build`：建置 Agent Platform Neural Architecture Search 容器，並推送至 [Artifact Registry](https://docs.cloud.google.com/artifact-registry/docs/overview.md.txt)。
- `vertex_nas_cli.py run_latency_calculator_local`：在本機執行延遲計算器，以進行 Agent Platform Neural Architecture Search 第一階段搜尋工作。
- `vertex_nas_cli.py search_in_local`：使用隨機取樣的架構，在您的機器上於本機執行 Agent Platform Neural Architecture Search 工作。
- `vertex_nas_cli.py search`：在 Google Cloud 上執行 Agent Platform Neural Architecture Search 工作，包含第一階段搜尋與第二階段訓練。
- `vertex_nas_cli.py search_resume`：在 Google Cloud 上繼續執行先前的 Agent Platform Neural Architecture Search 工作。
- `vertex_nas_cli.py list_trials`：列出特定工作的 Agent Platform Neural Architecture Search 試驗。
- `vertex_nas_cli.py train`：在 Google Cloud 上訓練搜尋到的模型架構（試驗）。

## 建置

執行下列指令，即可查看 `vertex_nas_cli.py build` 支援的引數清單：

    python3 vertex_nas_cli.py build -h

> [!NOTE]
> **注意：** 除了使用 Dockerfile 建置之外，您也可以使用 `bazel` 等其他工具來建置訓練器，並搭配 Agent Platform Neural Architecture Search 服務使用。

如果指定了 `--trainer_docker_id`，系統會根據 `--trainer_docker_file` 旗標指定的 Docker 檔案建置訓練器 Docker。該 Docker 會以完整 URI `gcr.io/project_id/trainer_docker_id` 建置，並推送至 [Artifact Registry](https://docs.cloud.google.com/artifact-registry/docs/overview.md.txt)。

如果指定了 `--latency_calculator_docker_id`，系統會根據 `--latency_calculator_docker_file` 旗標指定的 Docker 檔案建置延遲計算器 Docker。該 Docker 會以完整 URI `gcr.io/project_id/latency_calculator_docker_id` 建置，並推送至 [Artifact Registry](https://docs.cloud.google.com/artifact-registry/docs/overview.md.txt)。

除了使用 Dockerfile 建置之外，您也可以使用 `bazel` 等其他工具來建置訓練器，並搭配 Agent Platform Neural Architecture Search 服務使用。

## 在本機執行延遲計算器

執行下列指令，即可查看 `vertex_nas_cli.py run_latency_calculator_local` 支援的引數清單：

    python3 vertex_nas_cli.py run_latency_calculator_local -h

## 在本機搜尋

執行下列指令，即可查看 `vertex_nas_cli.py search_in_local` 支援的引數清單：

    python3 vertex_nas_cli.py search_in_local -h

您必須指定 `--search_space_module` 或 `--prebuilt_search_space`，讓 [`vertex_nas_cli.py`](https://github.com/google/vertex-ai-nas/blob/main/vertex_nas_cli.py) 在內部產生隨機模型架構以供使用。

這個指令會在您的本機上執行 Docker `gcr.io/project_id/trainer_docker_id:latest`，並使用隨機取樣的架構。

您可以在 `--search_docker_flags` 之後傳遞要給容器使用的旗標。例如，您可以將 `--training_data_path` 和 `validation_data_path` 傳遞給容器：

    python3 vertex_nas_cli.py search_in_local \
    --project_id=${PROJECT_ID} \
    --trainer_docker_id=${TRAINER_DOCKER_ID} \
    --prebuilt_search_space=spinenet \
    --use_prebuilt_trainer=True \
    --local_output_dir=${JOB_DIR} \
    --search_docker_flags \
    training_data_path=/test_data/test-coco.tfrecord \
    validation_data_path=/test_data/test-coco.tfrecord \
    model=retinanet

## 搜尋

執行下列指令，即可查看 `vertex_nas_cli.py search` 支援的引數清單：

    python3 vertex_nas_cli.py search -h

您必須指定 `--search_space_module` 或 `--prebuilt_search_space`，讓 [`vertex_nas_cli.py`](https://github.com/google/vertex-ai-nas/blob/main/vertex_nas_cli.py) 在內部建立 `search_space_spec`。

您可以透過 `--accelerator_type` 指定執行 Agent Platform Neural Architecture Search 工作的機器。如需更多資訊，或想依自身需求自訂（例如使用更多 GPU），請參閱 `add_machine_configurations`。

請使用 `train_` 前置字元的旗標來設定第二階段訓練相關參數。

## 繼續搜尋

執行下列指令，即可查看 `vertex_nas_cli.py search_resume` 支援的引數清單：

    python3 vertex_nas_cli.py search_resume -h

您可以傳遞 `previous_nas_job_id`，並視需要傳遞 `previous_latency_job_id`，以繼續執行先前執行過的搜尋工作。只有在先前的搜尋工作涉及 Google Cloud 延遲工作時，才需要 `previous_latency_job_id` 旗標。如果您使用的是內部部署延遲計算器，而非 Google Cloud 延遲工作，則必須另外再次執行該內部部署延遲計算器工作。先前的搜尋工作本身不得為繼續執行的工作。繼續搜尋工作的區域應與先前搜尋工作的區域相同。`search_resume` 指令的範例如下：

```bash
python3 vertex_nas_cli.py search_resume \
  --project_id=${PROJECT} \
  --region=${REGION} \
  --job_name="${JOB_NAME}" \
  --previous_nas_job_id=${previous_nas_job_id} \
  --previous_latency_job_id=${previous_latency_job_id} \
  --root_output_dir=${GCS_ROOT_DIR} \
  --max_nas_trial=2 \
  --max_parallel_nas_trial=2 \
  --max_failed_nas_trial=2
```

## 列出試驗

執行下列指令，即可查看 `vertex_nas_cli.py list_trials` 支援的引數清單：

    python3 vertex_nas_cli.py list_trials -h

> [!NOTE]
> **注意：** `job_id` 旗標與 `job_name` 旗標不同。`job_id` 是指派給 Agent Platform Neural Architecture Search 工作的唯一數字編號。

## 訓練

執行下列指令，即可查看 `vertex_nas_cli.py train` 支援的引數清單：

    python3 vertex_nas_cli.py train -h

## 代理任務變異數測量

執行下列指令，即可查看 `vertex_nas_cli.py measure_proxy_task_variance` 支援的引數清單：

    python3 vertex_nas_cli.py measure_proxy_task_variance -h

## 代理任務模型選取

執行下列指令，即可查看 `vertex_nas_cli.py select_proxy_task_models` 支援的引數清單：

    python3 vertex_nas_cli.py select_proxy_task_models -h

## 代理任務搜尋

執行下列指令，即可查看 `vertex_nas_cli.py search_proxy_task` 支援的引數清單：

    python3 vertex_nas_cli.py search_proxy_task -h
