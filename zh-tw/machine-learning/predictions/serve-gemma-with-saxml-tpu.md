---
title: "使用 Saxml 在 TPU 上提供 Gemma 模型服務"
original_title: "Serve Gemma with Saxml TPU"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/predictions/serve-gemma-with-saxml-tpu"
lastmod: "2026-11-27T14:56:39+00:00"
---

> [!WARNING]
>
> **Preview**
>
>
> This feature is
>
> subject to the "Pre-GA Offerings Terms" in the General Service Terms section of the
> [Service Specific
> Terms](https://docs.cloud.google.com/terms/service-terms#1).
>
> Pre-GA features are available "as is" and might have limited support.
>
> For more information, see the
> [launch stage descriptions](https://cloud.google.com/products/#product-launch-stages).

本指南說明如何使用 Saxml，在 Gemini Enterprise Agent Platform 上以[張量處理單元 (Tensor Processing Unit, TPU)](https://docs.cloud.google.com/tpu/docs/intro-to-tpu.md.txt)提供 Gemma 開放模型大型語言模型 (LLM) 服務。在本指南中，您會將 2B 與 7B 參數的指令微調 Gemma 模型下載至 Cloud Storage，並部署到執行 Saxml 的 Gemini Enterprise Agent Platform（使用 TPU）。

## 背景

在 Gemini Enterprise Agent Platform 上使用 Saxml 以 TPU 提供 Gemma 服務。您可以利用代管式 AI 解決方案
處理低階基礎架構，並以符合成本效益的方式提供 LLM 服務。
本節說明本教學課程使用的關鍵技術。

### Gemma

Gemma 是一組以開放授權發布的輕量級生成式
人工智慧 (AI) 模型。這些 AI
模型可在您的應用程式、硬體、行動裝置或代管服務中執行。您可以使用
Gemma 模型產生文字，不過您也可以針對專門任務微調這些
模型。

如要瞭解詳情，請參閱 [Gemma 文件](https://gemma.ai/)。

### Saxml

[Saxml](https://github.com/google/saxml) 是一個實驗性系統，可為推論提供
[Paxml](https://github.com/google/paxml)、[JAX](https://github.com/google/jax)
與 [PyTorch](https://github.com/google/jax) 模型服務。
為了本教學課程，
我們將說明如何在 TPU 上提供 Gemma 服務，因為 TPU 對 Saxml 而言更具成本效益。
GPU 的設定方式類似。
Saxml 提供指令碼，可為 [Gemini Enterprise Agent Platform](https://github.com/google/saxml/tree/main/saxml/vertex) 建構容器，本教學課程將使用這些指令碼。

### TPU

TPU 是 Google 自行開發的專用積體電路
(ASIC)，用於加速 TensorFlow、
PyTorch 與 JAX 等資料處理架構。

本教學課程提供 Gemma 2B 與 Gemma 7B 模型的服務。
Gemini Enterprise Agent Platform 在
下列單一主機 TPU v5e 節點集區上代管這些模型：

- **Gemma 2B**：代管在拓撲為 `1x1`（代表一個 TPU 晶片）的 TPU v5e 節點集區中。節點的機器類型為 `ct5lp-hightpu-1t`。
- **Gemma 7B**：代管在拓撲為 `2x2`（代表四個 TPU 晶片）的 TPU v5e 節點集區中。節點的機器類型為 `ct5lp-hightpu-4t`。

## 事前準備

1. 在 Google Cloud console 中啟用 Cloud Shell。

   [啟用 Cloud Shell](https://console.cloud.google.com/?cloudshell=true)


   在 Google Cloud console 底部會啟動一個
   [Cloud Shell](https://docs.cloud.google.com/shell/docs/how-cloud-shell-works.md.txt)
   工作階段並顯示命令列提示。Cloud Shell 是一種殼層環境，
   已安裝 Google Cloud CLI，
   且已設定您目前專案的值。工作階段可能需要幾秒鐘才能初始化。

本教學課程假設您使用
[Cloud Shell](https://docs.cloud.google.com/shell/docs.md.txt) 與 Google Cloud 互動。如果您想
改用其他殼層而非 Cloud Shell，
請執行下列額外設定：

1.
   [安裝](https://docs.cloud.google.com/sdk/docs/install) Google Cloud CLI。

2. 如果您使用外部身分識別提供者 (IdP)，必須先
   [使用您的同盟身分識別登入 gcloud CLI](https://docs.cloud.google.com/iam/docs/workforce-log-in-gcloud.md.txt)。

3.
   如要[初始化](https://docs.cloud.google.com/sdk/docs/initializing) gcloud CLI，請執行下列指令：

   ```bash
   gcloud init
   ```
4. 請確認您有足夠的 TPU v5e 晶片配額，可用於 [Gemini Enterprise Agent Platform](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/predictions/use-tpu.md.txt#ensure-quota)。預設情況下，此配額為 0。對於 `1x1` 拓撲，配額必須為 1。對於 `2x2`，配額必須為 4。如要同時執行兩種拓撲，配額必須為 5。
5. 建立 [Kaggle 帳戶](https://www.kaggle.com/)（如果您還沒有帳戶）。

## 取得模型的存取權

請注意，Cloud Shell 可能沒有足夠的資源來
下載模型權重。如果是這種情況，您可以建立
[Gemini Enterprise Agent Platform Workbench](https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/instances/create.md.txt) 執行個體來執行該工作。

如要取得 Gemma 模型的存取權以部署至
Gemini Enterprise Agent Platform，您必須登入
[Kaggle 平台](https://www.kaggle.com/)、簽署授權同意書，並取得
Kaggle
API token。在本教學課程中，您會使用 Kubernetes Secret 存放 Kaggle
憑證。

### 簽署授權同意書

您必須簽署同意書才能使用 Gemma。請按照下列指示操作：

1. 在 Kaggle.com 上存取[模型同意頁面](https://www.kaggle.com/models/google/gemma)。
2. 如果您尚未登入 Kaggle，請先登入。
3. 按一下**要求存取權**。
4. 在**選擇同意帳戶**區段中，選取**透過 Kaggle 帳戶驗證**以使用您的 Kaggle 帳戶進行同意。
5. 接受模型**條款與條件**。

### 產生存取 token

如要透過 Kaggle 存取模型，您需要 [Kaggle API token](https://github.com/Kaggle/kaggle-api)。

如果您還沒有 token，請按照下列步驟產生新的 token：

1. 在瀏覽器中前往 [Kaggle 設定](https://www.kaggle.com/settings)。
2. 在 **API** 區段中，按一下**建立新的 Token**。

   系統會下載名為 `kaggle.json` 的檔案。

### 將存取 token 上傳至 Cloud Shell

在 Cloud Shell 中，您可以將 Kaggle API token 上傳至您的 Google Cloud
專案：

1. 在 Cloud Shell 中，按一下**更多** > **上傳**。
2. 選取「檔案」並按一下**選擇檔案**。
3. 開啟 `kaggle.json` 檔案。
4. 按一下**上傳**。

### 建立 Cloud Storage 值區

建立 Cloud Storage 值區來存放模型檢查點。

在 Cloud Shell 中執行下列指令：

```bash
gcloud storage buckets create gs://CHECKPOINTS_BUCKET_NAME
```

將 <var translate="no">CHECKPOINTS_BUCKET_NAME</var> 替換為
存放模型檢查點的 Cloud Storage 值區名稱。

### 將模型複製到 Cloud Storage 值區

在 Cloud Shell 中執行下列指令：

```bash
pip install kaggle --break-system-packages

# For Gemma 2B
mkdir -p /data/gemma_2b-it
kaggle models instances versions download google/gemma/pax/2b-it/1 --untar -p /data/gemma_2b-it
gcloud storage cp /data/gemma_2b-it/* gs://CHECKPOINTS_BUCKET_NAME/gemma_2b-it/ --recursive

# For Gemma 7B
mkdir -p /data/gemma_7b-it
kaggle models instances versions download google/gemma/pax/7b-it/1 --untar -p /data/gemma_7b-it
gcloud storage cp /data/gemma_7b-it/* gs://CHECKPOINTS_BUCKET_NAME/gemma_7b-it/ --recursive
```

## 部署模型

### 上傳模型

如要上傳使用 Saxml 容器的 `Model` 資源，請執行下列 [`gcloud ai models upload`
指令](https://docs.cloud.google.com/sdk/gcloud/reference/ai/models/upload)：

### Gemma 2B-it

```bash
gcloud ai models upload \
  --region=LOCATION \
  --display-name=DEPLOYED_MODEL_NAME \
  --container-image-uri=us-docker.pkg.dev/vertex-ai/prediction/sax-tpu:latest \
  --artifact-uri='gs://CHECKPOINTS_BUCKET_NAME/gemma_2b-it/' \
  --container-args='--model_path=saxml.server.pax.lm.params.gemma.Gemma2BFP16' \
  --container-args='--platform_chip=tpuv5e' \
  --container-args='--platform_topology=2x2' \
  --container-args='--ckpt_path_suffix=checkpoint_00000000' \
  --container-ports=8502
```

### Gemma 7B-it

```bash
gcloud ai models upload \
  --region=LOCATION \
  --display-name=DEPLOYED_MODEL_NAME \
  --container-image-uri=us-docker.pkg.dev/vertex-ai/prediction/sax-tpu:latest \
  --artifact-uri='gs://CHECKPOINTS_BUCKET_NAME/gemma_7b-it/' \
  --container-args='--model_path=saxml.server.pax.lm.params.gemma.Gemma7BFP16' \
  --container-args='--platform_chip=tpuv5e' \
  --container-args='--platform_topology=2x2' \
  --container-args='--ckpt_path_suffix=checkpoint_00000000' \
  --container-ports=8502
```

請進行下列替換：

- <var translate="no">PROJECT_ID</var>：您的 [Google Cloud
  專案](https://docs.cloud.google.com/resource-manager/docs/creating-managing-projects#identifying_projects) ID
- <var translate="no">LOCATION_ID</var>：您使用 Agent Platform 的區域。請注意，TPU 僅在 us-west1 提供。
- <var translate="no">DEPLOYED_MODEL_NAME</var>：`DeployedModel` 的名稱。您也可以使用 `Model` 的顯示名稱作為 `DeployedModel` 的名稱。

### 建立端點

在模型可用於提供線上推論服務之前，您必須先將模型部署至端點。如果您要將模型部署至現有端點，
可以略過這個步驟。下列範例使用
[`gcloud ai endpoints create`
指令](https://docs.cloud.google.com/sdk/gcloud/reference/ai/endpoints/create)：

```bash
gcloud ai endpoints create \
  --region=LOCATION \
  --display-name=ENDPOINT_NAME
```

請進行下列替換：

- <var translate="no">LOCATION_ID</var>：您使用 Agent Platform 的區域。
- <var translate="no">ENDPOINT_NAME</var>：端點的顯示名稱。

Google Cloud CLI 工具可能需要幾秒鐘才能建立端點。

### 將模型部署至端點

端點就緒後，請將模型部署至端點。

```bash
ENDPOINT_ID=$(gcloud ai endpoints list \
   --region=LOCATION \
   --filter=display_name=ENDPOINT_NAME \
   --format="value(name)")

MODEL_ID=$(gcloud ai models list \
   --region=LOCATION \
   --filter=display_name=DEPLOYED_MODEL_NAME \
   --format="value(name)")

gcloud ai endpoints deploy-model $ENDPOINT_ID \
  --region=LOCATION \
  --model=$MODEL_ID \
  --display-name=DEPLOYED_MODEL_NAME \
  --machine-type=ct5lp-hightpu-4t \
  --traffic-split=0=100
```

請進行下列替換：

- <var translate="no">LOCATION_ID</var>：您使用 Agent Platform 的區域。
- <var translate="no">ENDPOINT_NAME</var>：端點的顯示名稱。
- <var translate="no">DEPLOYED_MODEL_NAME</var>：`DeployedModel` 的名稱。您也可以使用 `Model` 的顯示名稱作為 `DeployedModel` 的名稱。

`Gemma 2B` 可以部署在較小的 ct5lp-hightpu-1t 機器上，在這種情況下
上傳模型時應指定 `--platform_topology=1x1`。

Google Cloud CLI 工具可能需要幾分鐘才能將模型部署至
端點。模型成功部署後，此指令會列印
下列輸出：

      Deployed a model to the endpoint xxxxx. Id of the deployed model: xxxxx.

## 從已部署的模型取得線上推論

如要透過 Gemini Enterprise Agent Platform 端點叫用模型，請使用[標準推論請求 JSON 物件](https://github.com/kserve/kserve/blob/master/docs/predict-api/v2/required_api.md#inference)來設定推論請求格式。

下列範例使用 [`gcloud ai endpoints predict`
指令](https://docs.cloud.google.com/sdk/gcloud/reference/ai/endpoints/predict)：

```bash
ENDPOINT_ID=$(gcloud ai endpoints list \
   --region=LOCATION \
   --filter=display_name=ENDPOINT_NAME \
   --format="value(name)")

gcloud ai endpoints predict $ENDPOINT_ID \
  --region=LOCATION \
  --http-headers=Content-Type=application/json \
  --json-request instances.json
```

請進行下列替換：

- <var translate="no">LOCATION_ID</var>：您使用 Agent Platform 的區域。
- <var translate="no">ENDPOINT_NAME</var>：端點的顯示名稱。
- <var translate="no">instances.json</var> 的格式如下：`{"instances": [{"text_batch": "<your prompt>"},{...}]}`

## 清理

為避免產生進一步的 [Gemini Enterprise Agent Platform
費用](https://cloud.google.com/products/gemini-enterprise-agent-platform/pricing)與 [Artifact Registry
費用](https://cloud.google.com/artifact-registry/pricing)，請刪除您在本教學課程期間建立的 Google Cloud 資源：

1. 如要從端點取消部署模型並刪除端點，
   請在殼層中執行下列指令：

   ```bash
   ENDPOINT_ID=$(gcloud ai endpoints list \
      --region=LOCATION \
      --filter=display_name=ENDPOINT_NAME \
      --format="value(name)")

   DEPLOYED_MODEL_ID=$(gcloud ai endpoints describe $ENDPOINT_ID \
      --region=LOCATION \
      --format="value(deployedModels.id)")

   gcloud ai endpoints undeploy-model $ENDPOINT_ID \
     --region=LOCATION \
     --deployed-model-id=$DEPLOYED_MODEL_ID

   gcloud ai endpoints delete $ENDPOINT_ID \
      --region=LOCATION \
      --quiet
   ```

   將 <var translate="no">LOCATION</var> 替換為您在
   前一節中建立模型時使用的區域。
2. 如要刪除模型，請在殼層中執行下列指令：

   ```bash
   MODEL_ID=$(gcloud ai models list \
      --region=LOCATION \
      --filter=display_name=DEPLOYED_MODEL_NAME \
      --format="value(name)")

   gcloud ai models delete $MODEL_ID \
      --region=LOCATION \
      --quiet
   ```

   將 <var translate="no">LOCATION</var> 替換為您在
   前一節中建立模型時使用的區域。

## 限制

- 在 Gemini Enterprise Agent Platform 上，Cloud TPU 僅在 `us-west1` 支援。如需更多資訊，請參閱[位置](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/locations.md.txt#region_considerations)。

## 後續步驟

- 瞭解如何部署其他 [Saxml 模型](https://github.com/google/saxml/tree/main/saxml/vertex)，例如 Llama2 與 GPT-J。
