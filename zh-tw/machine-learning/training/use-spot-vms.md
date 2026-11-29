---
title: "使用 Spot VM"
original_title: "Use Spot VMs"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/use-spot-vms"
lastmod: "2026-11-20T00:25:09+00:00"
---

## 總覽


您可以透過使用 Spot VM 降低執行無伺服器訓練工作的成本。Spot VM 是使用 Compute Engine 剩餘容量的虛擬機器 (VM) 執行個體。Spot VM 有大幅折扣，但 Compute Engine 可能會隨時搶先停止或刪除（搶占）Spot VM 以收回容量。

詳情請參閱 [Spot VM](https://docs.cloud.google.com/compute/docs/instances/spot.md.txt)。

## 限制與需求


使用 Spot VM 搭配 Agent Platform 時，請考量下列限制與需求：

- 使用 Spot VM 搭配 Agent Platform 時，所有 [Spot VM 限制](https://docs.cloud.google.com/compute/docs/instances/spot#limitations)皆適用。
- 將 Spot VM 搭配 Agent Platform 使用時，僅支援無伺服器訓練與推論。
- 不支援將 Spot VM 搭配 TPU Pod 使用。
- 不支援透過 Google Cloud 控制台提交工作。

## 計費


如果您的工作負載具備容錯能力，能夠承受 VM 可能遭到搶占，Spot VM 可以大幅降低您的運算成本。如果處理期間有部分 VM 停止，工作會變慢，但不會完全停止。Spot VM 能完成您的批次處理工作，不會對現有 VM 造成額外負載，也不需要您為額外的標準 VM 支付全額費用。請參閱[搶占處理方式](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/use-spot-vms.md.txt#preemption-handling)。


使用 Spot VM 時，系統會依工作持續時間與機器類型向您收費。工作處於佇列中或遭到搶占的時間不收費。

## 搶占處理方式


Compute Engine 可能隨時收回 Spot VM。因此，您的無伺服器訓練工作必須具備容錯能力，才能充分運用 Spot VM。Spot VM 遭到搶占時，無伺服器訓練工作會失敗並出現 `STOCKOUT` 錯誤，Compute Engine 會嘗試重新啟動工作，最多六次。

如要瞭解如何充分運用 Spot VM，請參閱
[Spot VM 最佳做法](https://docs.cloud.google.com/compute/docs/instances/create-use-spot#best-practices)。


下列是一些可讓無伺服器訓練工作具備容錯能力的方法：

- 建立檢查點以儲存進度。定期儲存模型進度，可以確保遭到終止的無伺服器訓練工作能從上次儲存的檢查點繼續執行，而不必從頭開始。
- 使用 Elastic Horovod。彈性訓練可讓 Horovod 擴充運算資源，不需要重新啟動或從檢查點繼續執行。詳情請參閱 [Elastic Horovod](https://horovod.readthedocs.io/en/latest/elastic_include.html)。
- 使用關機指令碼。Compute Engine 搶占 Spot VM 時，您可以使用[關機指令碼](https://docs.cloud.google.com/compute/docs/shutdownscript.md.txt)，在 VM 遭到搶占之前嘗試執行清理動作。詳情請參閱[使用關機指令碼處理搶占](https://docs.cloud.google.com/compute/docs/instances/create-use-spot#handle-preemption)。

## 開始之前

準備您的無伺服器訓練應用程式：

- 如要使用預先建置容器，請參閱[為預先建置容器建立 Python 訓練應用程式](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/create-python-pre-built-container)。
- 如要使用自訂容器，請參閱[為訓練建立自訂容器映像檔](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/create-custom-container)。

## 設定訓練工作以使用 Spot VM

您可以設定無伺服器訓練工作使用 Spot VM，方法是在排程設定中指定 `SPOT` 策略。

### REST


使用任何請求資料之前，請先進行下列替換：

- <var translate="no">LOCATION</var>：容器或 Python 套件將執行的區域。
- <var translate="no">PROJECT_ID</var>：您的[專案 ID](https://docs.cloud.google.com/resource-manager/docs/creating-managing-projects.md.txt#identifiers)。 。
- <var translate="no">JOB_NAME</var>：必要。`CustomJob` 的顯示名稱。
- 定義自訂訓練工作：
  - <var translate="no">MACHINE_TYPE</var>：機器類型。請參閱[可用的訓練機器類型](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/configure-compute)。
  - <var translate="no">REPLICA_COUNT</var>：要使用的工作站複本數量。在大多數情況下，請為您的[第一個工作站集區](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/create-custom-job#configure_distributed_training)將此值設為 `1`。
  - 如果您的訓練應用程式在自訂容器中執行，請指定下列項目：
    - <var translate="no">CUSTOM_CONTAINER_IMAGE_URI</var>：含有訓練程式碼的 Docker 容器映像檔的 URI。瞭解如何[建立自訂容器映像檔](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/create-custom-container)。
    - <var translate="no">CUSTOM_CONTAINER_COMMAND</var>：選用。容器啟動時要叫用的指令。這個指令會覆寫容器的預設進入點。
    - <var translate="no">CUSTOM_CONTAINER_ARGS</var>：選用。啟動容器時要傳遞的引數。
  - 如果您的訓練應用程式是 Python 套件，在預先建置容器中執行，請指定下列項目：
    - <var translate="no">EXECUTOR_IMAGE_URI</var>：執行所提供程式碼的容器映像檔的 URI。請參閱[可用的訓練用預先建置容器](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/pre-built-containers)。
    - <var translate="no">PYTHON_PACKAGE_URIS</var>：以逗號分隔的 Cloud Storage URI 清單，指定做為訓練程式及其相依套件的 Python 套件檔案。套件 URI 數量上限為 100。
    - <var translate="no">PYTHON_MODULE</var>：安裝套件後要執行的 Python 模組名稱。
    - <var translate="no">PYTHON_PACKAGE_ARGS</var>：選用。要傳遞給 Python 模組的指令列引數。


HTTP 方法與網址：

```
POST https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/customJobs
```


請求 JSON 主體：

```
{
  "displayName": "JOB_NAME",
  "jobSpec": {
    "workerPoolSpecs": [
      {
        "machineSpec": {
          "machineType": "MACHINE_TYPE"
          }
        },
        "replicaCount": REPLICA_COUNT,

        // Union field task can be only one of the following:
        "containerSpec": {
          "imageUri": CUSTOM_CONTAINER_IMAGE_URI,
          "command": [
            CUSTOM_CONTAINER_COMMAND
          ],
          "args": [
            CUSTOM_CONTAINER_ARGS
          ]
        },
        "pythonPackageSpec": {
          "executorImageUri": EXECUTOR_IMAGE_URI,
          "packageUris": [
            PYTHON_PACKAGE_URIS
          ],
          "pythonModule": PYTHON_MODULE,
          "args": [
            PYTHON_PACKAGE_ARGS
          ]
        }
        // End of list of possible types for union field task.
      }
      // Specify one workerPoolSpec for single replica training, or multiple workerPoolSpecs
      // for distributed training.
    ],
    "scheduling": {
      "strategy": "SPOT"
    }
  }
}
```

如要傳送請求，請選擇下列其中一個選項：

#### curl

> [!NOTE]
> **注意：**下列指令假設您已使用使用者帳戶執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt) 登入 `gcloud` CLI，或使用 [Cloud Shell](https://docs.cloud.google.com/shell/docs.md.txt)，系統會自動將您登入 `gcloud` CLI。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt) 檢查目前使用中的帳戶。


將請求主體儲存在名為 `request.json` 的檔案中，
並執行下列指令：

```
curl -X POST \
     -H "Authorization: Bearer $(gcloud auth print-access-token)" \
     -H "Content-Type: application/json; charset=utf-8" \
     -d @request.json \
     "https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/customJobs"
```

#### PowerShell

> [!NOTE]
> **注意：**下列指令假設您已使用使用者帳戶執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt) 登入 `gcloud` CLI。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt) 檢查目前使用中的帳戶。


將請求主體儲存在名為 `request.json` 的檔案中，
並執行下列指令：

```
$cred = gcloud auth print-access-token
$headers = @{ "Authorization" = "Bearer $cred" }

Invoke-WebRequest `
    -Method POST `
    -Headers $headers `
    -ContentType: "application/json; charset=utf-8" `
    -InFile request.json `
    -Uri "https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/customJobs" | Select-Object -Expand Content
```

回應包含規格相關資訊，以及
<var translate="no">JOB_ID</var>。

#### 回應

```
{
  "name": "projects/PROJECT_ID/locations/LOCATION/customJobs/JOB_ID",
  "displayName": "JOB_NAME",
  "trainingTaskInputs": {
    "workerPoolSpecs": [
      {
        "machineSpec": {
          "machineType": "MACHINE_TYPE"
        },
        "replicaCount": "1",
        "pythonPackageSpec": {
          "executorImageUri": "us-docker.pkg.dev/vertex-ai/training/training-tf-cpu.2-1:latest",
          "packageUris": [
            "gs://BUCKET_NAME/training/hello-custom-training-1.0.tar.gz"
          ],
          "pythonModule": "trainer.task",
          "args": [
            "--model-dir=gs://BUCKET_NAME/output/"
          ]
        }
      }
    ]
  },
  "state": "JOB_STATE_PENDING",
  "createTime": "2020-09-15T19:09:54.342080Z",
  "startTime": "2020-09-15T19:13:42.991045Z",
}
```

### Python


如要瞭解如何安裝或更新 Agent Platform SDK for Python，請參閱
[安裝 Agent Platform SDK for Python](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/start/install-sdk.md.txt)。
詳情請參閱
[Agent Platform SDK for Python API 參考說明文件](https://docs.cloud.google.com/python/docs/reference/aiplatform/latest)。

```python
customJob = aiplatform.CustomJob(
    display_name=TEST_CASE_NAME,
    worker_pool_specs=worker_pool_spec,
    staging_bucket=OUTPUT_DIRECTORY
)
customJob.run(
    scheduling_strategy=aiplatform.compat.types.custom_job.Scheduling.Strategy.SPOT
)
```

## 後續步驟

- 進一步瞭解 [Spot VM](https://docs.cloud.google.com/compute/docs/instances/spot.md.txt)。
- 如要進一步瞭解一般的 Compute Engine VM，請參閱[虛擬機器執行個體](https://docs.cloud.google.com/compute/docs/instances.md.txt)說明文件。
- 如要瞭解如何建立 Spot VM，請參閱[建立及使用 Spot VM](https://docs.cloud.google.com/compute/docs/instances/create-use-spot)。
- [搭配 Agent Platform 推論使用 Spot VM](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/predictions/use-spot-vms.md.txt)。
