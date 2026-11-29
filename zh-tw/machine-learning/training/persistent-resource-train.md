---
title: "在持續性資源上執行訓練工作"
original_title: "Run training jobs on a persistent resource"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/persistent-resource-train"
lastmod: "2026-11-20T00:25:38+00:00"
---
本頁說明如何使用 Google Cloud CLI、Agent Platform SDK for Python 和 REST API，在持續性資源上執行
無伺服器訓練工作。

一般來說，當您
[建立無伺服器訓練工作](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/create-custom-job.md.txt)時，需要
指定工作要建立並在其上執行的運算資源。建立
持續性資源後，您可以改為將
無伺服器訓練工作設定為在
該持續性資源的一或多個資源集區上執行。在持續性資源上執行自訂
訓練工作可大幅縮短運算資源建立時
所需的作業啟動時間。

## 必要角色


如要取得在持續性資源上執行無伺服器訓練工作所需的權限，

請要求管理員將
[Agent Platform User](https://docs.cloud.google.com/iam/docs/roles-permissions/aiplatform.md.txt#aiplatform.user)（`roles/aiplatform.user`）IAM 角色授予您在專案中的身分。


如要進一步瞭解如何授予角色，請參閱[管理專案、資料夾與機構的存取權](https://docs.cloud.google.com/iam/docs/granting-changing-revoking-access.md.txt)。


這個預先定義的角色包含
`aiplatform.customJobs.create`
權限，
這是在持續性資源上執行無伺服器訓練工作所需的權限。


您或許也可以透過[自訂角色](https://docs.cloud.google.com/iam/docs/creating-custom-roles.md.txt)或
其他[預先定義的角色](https://docs.cloud.google.com/iam/docs/roles-overview.md.txt#predefined)取得
這項權限。

## 建立在持續性資源上執行的訓練工作

如要建立在持續性資源上執行的無伺服器訓練工作，請對
[建立無伺服器訓練工作](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/create-custom-job.md.txt)的標準操作說明
進行下列修改：

### gcloud

- 指定 `--persistent-resource-id` 旗標，並將值設為要使用的持續性資源 ID（<var translate="no">PERSISTENT_RESOURCE_ID</var>）。
- 指定 `--worker-pool-spec` 旗標，讓 `machine-type` 與 `disk-type` 的值與持續性資源中對應資源集區的值完全相符。單一節點訓練請指定一個 `--worker-pool-spec`，分散式訓練則指定多個。
- 指定小於或等於對應資源集區 `replica-count` 或 `max-replica-count` 的 `replica-count`。

### Python

如要瞭解如何安裝或更新 Vertex AI SDK for Python，請參閱[安裝 Vertex AI SDK for Python](https://docs.cloud.google.com/vertex-ai/docs/start/use-vertex-ai-python-sdk)。

詳情請參閱
[Python API 參考文件](https://docs.cloud.google.com/python/docs/reference/aiplatform/latest.md.txt)。

    def create_custom_job_on_persistent_resource_sample(
        project: str,
        location: str,
        staging_bucket: str,
        display_name: str,
        container_uri: str,
        persistent_resource_id: str,
        service_account: Optional[str] = None,
    ) -> None:
        aiplatform.init(
            project=project, location=location, staging_bucket=staging_bucket
        )

        worker_pool_specs = [{
            "machine_spec": {
                "machine_type": "n1-standard-4",
                "accelerator_type": "NVIDIA_TESLA_K80",
                "accelerator_count": 1,
            },
            "replica_count": 1,
            "container_spec": {
                "image_uri": container_uri,
                "command": [],
                "args": [],
            },
        }]

        custom_job = aiplatform.CustomJob(
            display_name=display_name,
            worker_pool_specs=worker_pool_specs,
            persistent_resource_id=persistent_resource_id,
        )

        custom_job.run(service_account=service_account)

### REST

- 指定 `persistent_resource_id` 參數，並將值設為要使用的持續性資源 ID（<var translate="no">PERSISTENT_RESOURCE_ID</var>）。
- 指定 `worker_pool_specs` 參數，讓每個資源集區的 `machine_spec` 與 `disk_spec` 值與持續性資源中對應資源集區的值完全相符。單一節點訓練請指定一個 `machine_spec`，分散式訓練則指定多個。
- 指定小於或等於對應資源集區 `replica_count` 或 `max_replica_count` 的 `replica_count`，不含在該資源集區上執行的任何其他工作的副本數。

## 後續步驟

- [瞭解持續性資源](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/persistent-resource-overview.md.txt)。
- [建立及使用持續性資源](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/persistent-resource-create.md.txt)。
- [取得持續性資源的資訊](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/persistent-resource-get.md.txt)。
- [重新啟動持續性資源](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/persistent-resource-reboot.md.txt)。
- [刪除持續性資源](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/persistent-resource-delete.md.txt).
