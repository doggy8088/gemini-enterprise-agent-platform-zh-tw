---
title: "使用私人 IP"
original_title: "Using private IP"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/using-private-ip"
lastmod: "2026-11-20T00:25:38+00:00"
---

> [!NOTE]
> **注意：**Vertex AI Training 不支援 H100-mega、H200 與 B200 加速器的 VPC 對接。使用[具備 PSC-I 的網路連接](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/psc-i-egress.md.txt)可做為 VPC 對接的替代方案。

使用私人 IP 連線至您的訓練工作，比使用公開 IP 提供更高的網路安全性與更低的網路延遲。如要使用私人 IP，您可以使用 [Virtual Private Cloud (VPC)](https://docs.cloud.google.com/vpc/docs/vpc-peering.md.txt) 將您的網路與任何類型的[無伺服器訓練工作](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/custom-training-methods.md.txt)對接。這可讓您的訓練程式碼存取 Google Cloud 內部或內部部署網路中的私人 IP 位址。

本指南說明如何在您已[設定 VPC Network Peering](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/vpc-peering.md.txt)，將您的網路與 Agent Platform `CustomJob`、`HyperparameterTuningJob` 或自訂 `TrainingPipeline` 資源對接之後，在您的網路中執行無伺服器訓練工作。

## 總覽

提交使用私人 IP 的無伺服器訓練工作之前，您必須[設定私人服務存取，以在您的網路與 Agent Platform 之間建立對接連線](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/vpc-peering)。如果您已完成此設定，可以使用現有的對接連線。

本指南涵蓋下列工作：

- 瞭解要為無伺服器訓練預留哪些 IP 範圍。
- 驗證現有對接連線的狀態。
- 在您的網路上執行無伺服器訓練。
- 在另一個網路上訓練之前，檢查是否有正在某個網路上進行的訓練。
- 測試您的訓練程式碼是否能存取您網路中的私人 IP。

### 為無伺服器訓練預留 IP 範圍

為服務生產者預留 IP 範圍時，Agent Platform 及其他服務都可以使用該範圍。下表顯示假設該範圍幾乎完全由 Agent Platform 使用時，使用 /16 至 /18 的預留範圍可同時執行的平行訓練工作數量上限。如果您使用相同範圍與其他服務生產者連線，請分配較大的範圍以容納它們，以免 IP 耗盡。

| **訓練工作的機器設定** | **預留範圍** | **平行工作數量上限** |
|---|---|---|---|---|
| 最多 8 個節點。例如：第一個工作站集區中有 1 個主要複本、第二個工作站集區中有 6 個複本，以及第三個工作站集區中有 1 個工作站（做為參數伺服器） | /16 | 63 |
| 最多 8 個節點。例如：第一個工作站集區中有 1 個主要複本、第二個工作站集區中有 6 個複本，以及第三個工作站集區中有 1 個工作站（做為參數伺服器） | /17 | 31 |
| 最多 8 個節點。例如：第一個工作站集區中有 1 個主要複本、第二個工作站集區中有 6 個複本，以及第三個工作站集區中有 1 個工作站（做為參數伺服器） | /18 | 15 |
| 最多 8 個節點。例如：第一個工作站集區中有 1 個主要複本、第二個工作站集區中有 6 個複本，以及第三個工作站集區中有 1 個工作站（做為參數伺服器） |   ||||
| 最多 16 個節點。例如：第一個工作站集區中有 1 個主要複本、第二個工作站集區中有 14 個複本，以及第三個工作站集區中有 1 個工作站（做為參數伺服器） | /16 | 31 |
| 最多 16 個節點。例如：第一個工作站集區中有 1 個主要複本、第二個工作站集區中有 14 個複本，以及第三個工作站集區中有 1 個工作站（做為參數伺服器） | /17 | 15 |
| 最多 16 個節點。例如：第一個工作站集區中有 1 個主要複本、第二個工作站集區中有 14 個複本，以及第三個工作站集區中有 1 個工作站（做為參數伺服器） | /18 | 7 |
| 最多 16 個節點。例如：第一個工作站集區中有 1 個主要複本、第二個工作站集區中有 14 個複本，以及第三個工作站集區中有 1 個工作站（做為參數伺服器） |   ||||
| 最多 32 個節點。例如：第一個工作站集區中有 1 個主要複本、第二個工作站集區中有 30 個複本，以及第三個工作站集區中有 1 個工作站（做為參數伺服器） | /16 | 15 |
| 最多 32 個節點。例如：第一個工作站集區中有 1 個主要複本、第二個工作站集區中有 30 個複本，以及第三個工作站集區中有 1 個工作站（做為參數伺服器） | /17 | 7 |
| 最多 32 個節點。例如：第一個工作站集區中有 1 個主要複本、第二個工作站集區中有 30 個複本，以及第三個工作站集區中有 1 個工作站（做為參數伺服器） | /18 | 3 |
| 最多 32 個節點。例如：第一個工作站集區中有 1 個主要複本、第二個工作站集區中有 30 個複本，以及第三個工作站集區中有 1 個工作站（做為參數伺服器） |

進一步瞭解[設定用於分散式訓練的工作站集區](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/distributed-training)。

## 檢查現有對接連線的狀態

如果您有與 Agent Platform 搭配使用的現有對接連線，可以列出這些連線以檢查狀態：

```bash
gcloud compute networks peerings list --network NETWORK_NAME
```

您應該會看到對接連線的狀態為 `ACTIVE`。進一步瞭解[使用中的對接連線](https://docs.cloud.google.com/vpc/docs/peer-two-networks.md.txt#peering-becomes-active)。

## 執行無伺服器訓練

執行無伺服器訓練時，您必須指定要讓 Agent Platform 存取的網路名稱。

視您執行無伺服器訓練的方式而定，請在下列其中一個 API 欄位中指定網路：

- **如果您要建立 [`CustomJob`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.customJobs.md.txt)，**請指定 `CustomJob.jobSpec.network` 欄位。

  如果您使用 Google Cloud CLI，可以在 [`gcloud ai custom-jobs create` 指令](https://docs.cloud.google.com/sdk/gcloud/reference/ai/custom-jobs/create)上使用 `--config` 旗標來指定 `network` 欄位。

  進一步瞭解[建立 `CustomJob`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/create-custom-job.md.txt)。
- **如果您要建立 [`HyperparameterTuningJob`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.hyperparameterTuningJobs.md.txt)，**請指定 `HyperparameterTuningJob.trialJobSpec.network` 欄位。

  如果您使用 gcloud CLI，可以在 [`gcloud ai hpt-tuning-jobs create` 指令](https://docs.cloud.google.com/sdk/gcloud/reference/ai/hp-tuning-jobs/create)上使用 `--config` 旗標來指定 `network` 欄位。

  進一步瞭解[建立 `HyperparameterTuningJob`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/using-hyperparameter-tuning)。
- **如果您要建立不含超參數調校的 [`TrainingPipeline`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.trainingPipelines.md.txt)，**請指定 `TrainingPipeline.trainingTaskInputs.network` 欄位。

  進一步瞭解[建立自訂 `TrainingPipeline`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/create-training-pipeline)。
- **如果您要建立含超參數調校的 `TrainingPipeline`**，請指定 `TrainingPipeline.trainingTaskInputs.trialJobSpec.network` 欄位。

如果您未指定網路名稱，Agent Platform 會在沒有對接連線的情況下執行您的無伺服器訓練，且無法存取您專案中的私人 IP。

### 範例：使用 gcloud CLI 建立 `CustomJob`

下列範例說明如何在使用 gcloud CLI 執行使用預先建置容器的 `CustomJob` 時指定網路。如果您是執行無伺服器訓練的方式不同，請[如針對您使用的無伺服器訓練工作類型所述](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/using-private-ip.md.txt#perform-serverless-training)新增 `network` 欄位。

1. 建立 `config.yaml` 檔案以指定網路。如果您使用共用 VPC，請使用您的 VPC 宿主專案編號。

   請確認網路名稱的格式正確：

   ```bash
   PROJECT_NUMBER=$(gcloud projects describe $PROJECT_ID --format="value(projectNumber)")

   cat <<EOF > config.yaml
   network: projects/PROJECT_NUMBER/global/networks/NETWORK_NAME
   EOF
   ```
2. [建立訓練應用程式](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/create-python-pre-built-container.md.txt)，以便在 Agent Platform 上執行。

3. 建立 `CustomJob`，傳入您的 `config.yaml` 檔案：

   ```bash
   gcloud ai custom-jobs create \
     --region=LOCATION \
     --display-name=JOB_NAME \
     --python-package-uris=PYTHON_PACKAGE_URIS \
     --worker-pool-spec=machine-type=MACHINE_TYPE,replica-count=REPLICA_COUNT,executor-image-uri=PYTHON_PACKAGE_EXECUTOR_IMAGE_URI,python-module=PYTHON_MODULE \
     --config=config.yaml
   ```

如要瞭解如何替換這個指令中的預留位置，請參閱[建立自訂訓練工作](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/create-custom-job)。

### 在不同網路上執行工作

在仍於另一個網路上執行無伺服器訓練時，您無法在新的網路上執行無伺服器訓練。切換至不同網路之前，您必須等待所有已提交的 `CustomJob`、`HyperparameterTuningJob` 及自訂 `TrainingPipeline` 資源完成，或取消這些資源。

## 測試訓練工作存取權

本節說明如何測試無伺服器訓練資源是否能存取您網路中的私人 IP。

1. 在您的 VPC 網路中建立 Compute Engine 執行個體。
2. [檢查您的防火牆規則](https://docs.cloud.google.com/vpc/docs/using-firewalls#listing-rules-vm)，確認這些規則不會限制來自 Agent Platform 網路的輸入流量。如果有限制，請新增規則，確保 Agent Platform 網路能存取您為 Agent Platform（及其他服務生產者）預留的 IP 範圍。
3. 在 VM 執行個體上設定本機伺服器，以便為 Agent Platform `CustomJob` 建立可存取的端點。
4. 建立 Python 訓練應用程式以便在 Agent Platform 上執行。請建立存取您在上一步設定的端點的程式碼，而非模型訓練程式碼。
5. 依照前面的範例建立 `CustomJob`。

## 常見問題

本節列出為 Agent Platform 設定 VPC Network Peering 時的一些常見問題。

- 為 Agent Platform 設定要使用您的網路時，請指定完整的網路名稱：

  "projects/<var translate="no">YOUR_PROJECT_NUMBER</var>/global/networks/<var translate="no">YOUR_NETWORK_NAME</var>"
- 請確認您不是在某個網路上執行無伺服器訓練之後，才在另一個網路上執行無伺服器訓練。

- 請確認您已為網路連線的所有服務生產者（包括 Agent Platform）分配足夠的 IP 範圍。

如需更多疑難排解資訊，請參閱 [VPC Network Peering 疑難排解指南](https://docs.cloud.google.com/vpc/docs/using-vpc-peering.md.txt#troubleshooting)。

## 後續步驟

- 進一步瞭解 [VPC Network Peering](https://docs.cloud.google.com/vpc/docs/vpc-peering.md.txt)。
- 請參閱 VPC 設計的[參考架構與最佳做法](https://docs.cloud.google.com/solutions/best-practices-vpc-design#shared-service)。
