---
title: "使用 Saxml 在 TPU 上提供 Llama 3 模型服務"
original_title: "Serve Llama 3 with Saxml TPU"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/predictions/serve-llama3-with-saxml-tpu"
lastmod: "2026-11-20T00:25:38+00:00"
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

[Llama 3](https://github.com/meta-llama/llama3) 是來自 Meta 的開放原始碼大型
語言模型 (LLM)。
本指南說明如何使用多主機
[張量處理單元 (Tensor Processing Unit, TPU)](https://docs.cloud.google.com/tpu/docs/intro-to-tpu.md.txt)，在
Gemini Enterprise Agent Platform 上以 [Saxml](https://github.com/google/saxml) 提供 Llama 3 LLM 服務。

在本指南中，您會下載 Llama 3 70B 模型權重與 tokenizer，並
將其部署至執行 Saxml 的 Gemini Enterprise Agent Platform（使用 TPU）。

> [!NOTE]
> **注意：** Llama 3 的純 GPU 版本已在 [Model Garden](https://console.cloud.google.com/agent-platform/publishers/meta/model-garden/llama3) [推出](https://cloud.google.com/blog/products/ai-machine-learning/meta-llama-3-available-today-on-google-cloud-vertex-ai)。如需更多關於 Model Garden 的資訊，請參閱[在 Model Garden 中探索 AI 模型](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/model-garden/explore-models.md.txt)。

## 事前準備

建議您使用
[M2 記憶體最佳化 VM](https://docs.cloud.google.com/compute/docs/memory-optimized-machines.md.txt#m2_series)
下載模型並將其轉換為 Saxml 格式。這是因為模型
轉換程序需要大量記憶體，如果您選擇的機器類型記憶體不足，轉換可能會失敗。

1. 在 Google Cloud console 中啟用 Cloud Shell。

   [啟用 Cloud Shell](https://console.cloud.google.com/?cloudshell=true)


   在 Google Cloud console 底部會啟動一個
   [Cloud Shell](https://docs.cloud.google.com/shell/docs/how-cloud-shell-works.md.txt)
   工作階段並顯示命令列提示。Cloud Shell 是一種殼層環境，
   已安裝 Google Cloud CLI，
   且已設定您目前專案的值。工作階段可能需要幾秒鐘才能初始化。
2. 請依照 Artifact Registry 文件的說明[安裝
   Docker。](https://docs.cloud.google.com/artifact-registry/docs/docker/quickstart#before-you-begin)
3. 請確認您有足夠的 16 個 TPU v5e 晶片配額，可用於 [Gemini Enterprise Agent Platform](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/predictions/use-tpu.md.txt#ensure-quota)。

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

如果您改用 Cloud Shell 以外的殼層來進行模型
部署，請確認 [Google Cloud CLI](https://docs.cloud.google.com/sdk/docs/install) 版本
高於 `475.0.0`。您可以執行
[gcloud components update](https://docs.cloud.google.com/sdk/gcloud/reference/components/update)
指令來更新 Google Cloud CLI。

如果您使用 Vertex AI SDK 部署模型，請確認
您使用的是 `1.50.0` 以上版本。

## 取得模型的存取權並下載模型權重

下列步驟適用於具有
[M2 記憶體最佳化 VM](https://docs.cloud.google.com/compute/docs/memory-optimized-machines.md.txt#m2_series) 的 Agent Platform Workbench 執行個體。
如需瞭解如何變更 Agent Platform Workbench
執行個體的機器類型，請參閱
[變更 Agent Platform Workbench 執行個體的機器類型](https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/instances/change-machine-type.md.txt)。

1. 前往
   [Llama 模型同意頁面](https://llama.com/llama-downloads/)。

2. 選取 Llama 3，填寫同意書並接受條款與
   條件。

3. 查看收件匣，確認是否收到一封內含已簽署網址的電子郵件。

4. 執行下列指令，從 GitHub 下載
   [`download.sh` 指令碼](https://github.com/meta-llama/llama3/blob/main/download.sh)：

   ```bash
   wget https://raw.githubusercontent.com/meta-llama/llama3/main/download.sh
   chmod +x download.sh
   ```
5. 如要下載模型權重，請執行您
   從 GitHub 下載的 `download.sh` 指令碼。

6. 系統提示時，請輸入您在
   前一節收到的電子郵件中的已簽署網址。

7. 系統提示要下載的模型時，請輸入 `70B`。

## 將模型權重轉換為 Saxml 格式

1. 執行下列指令以下載 Saxml：

   ```bash
   git clone https://github.com/google/saxml.git
   ```
2. 執行下列指令來設定 Python 虛擬環境：

   ```bash
   python -m venv .
   source bin/activate
   ```
3. 執行下列指令來安裝依附元件：

   ```bash
   pip install --upgrade pip

   pip install paxml

   pip install praxis

   pip install torch
   ```
4. 如要將模型權重轉換為 Saxml 格式，請執行下列指令：

   ```bash
   python3 saxml/saxml/tools/convert_llama_ckpt.py \
       --base PATH_TO_META_LLAMA3 \
       --pax PATH_TO_PAX_LLAMA3 \
       --model-size llama3_70b
   ```

   請進行下列替換：
   - <var translate="no">`PATH_TO_META_LLAMA3`</var>：包含已下載模型權重的目錄路徑
   - <var translate="no">`PATH_TO_PAX_LLAMA3`</var>：用來存放已轉換模型權重的目錄路徑

   > [!NOTE]
   > **注意：** 您可以將此指令用於任何 Llama 2 或 Llama 3 模型。

   已轉換的模型會放入
   `$PATH_TO_PAX_LLAMA3/checkpoint_00000000` 資料夾。
5. 如下所示，將 tokenizer 檔案從原始目錄複製到名為 `vocabs` 的子資料夾：

   ```bash
   cp $PATH_TO_META_LLAMA3/tokenizer.model $PATH_TO_PAX_LLAMA3/vocabs/tokenizer.model
   ```
6. 如下所示，在 `$PATH_TO_PAX_LLAMA3` 資料夾中加入空白的 `commit_success.txt` 檔案，
   並在該資料夾中加入 `metadata` 與 `state` 子資料夾：

   ```bash
   touch $PATH_TO_PAX_LLAMA3/checkpoint_00000000/commit_success.txt
   touch $PATH_TO_PAX_LLAMA3/checkpoint_00000000/metadata/commit_success.txt
   touch $PATH_TO_PAX_LLAMA3/checkpoint_00000000/state/commit_success.txt
   ```

   `$PATH_TO_PAX_LLAMA3` 資料夾現在包含下列資料夾與
   檔案：

   ```console
   $PATH_TO_PAX_LLAMA3/checkpoint_00000000/commit_success.txt
   $PATH_TO_PAX_LLAMA3/checkpoint_00000000/metadata/
   $PATH_TO_PAX_LLAMA3/checkpoint_00000000/metadata/commit_success.txt
   $PATH_TO_PAX_LLAMA3/checkpoint_00000000/state/
   $PATH_TO_PAX_LLAMA3/checkpoint_00000000/state/commit_success.txt
   $PATH_TO_PAX_LLAMA3/vocabs/tokenizer.model
   ```

## 建立 Cloud Storage 值區

建立 Cloud Storage 值區來存放已轉換的模型權重。

1. 在 Cloud Shell 中執行下列
   指令，將 <var translate="no">PROJECT_ID</var> 替換為您的專案 ID：

   ```bash
   projectid=PROJECT_ID
   gcloud config set project ${projectid}
   ```
2. 如要建立值區，請執行下列指令：

   ```bash
   gcloud storage buckets create gs://WEIGHTS_BUCKET_NAME
   ```

   將 <var translate="no">WEIGHTS_BUCKET_NAME</var> 替換為您想
   為值區使用的名稱。

## 將模型權重複製到 Cloud Storage 值區

如要將模型權重複製到值區，請執行下列指令：

```bash
gcloud storage cp PATH_TO_PAX_LLAMA3/* gs://WEIGHTS_BUCKET_NAME/llama3/pax_70b/ --recursive
```

## 上傳模型

預先建構的 Saxml 容器位於
`us-docker.pkg.dev/vertex-ai/prediction/sax-tpu:latest`。

如要使用預先建構的
Saxml 容器將 `Model` 資源上傳至 Gemini Enterprise Agent Platform，請執行
[`gcloud ai models upload` 指令](https://docs.cloud.google.com/sdk/gcloud/reference/ai/models/upload.md.txt)，
如下所示：

```bash
gcloud ai models upload \
    --region=LOCATION \
    --display-name=MODEL_DISPLAY_NAME \
    --container-image-uri=us-docker.pkg.dev/vertex-ai/prediction/sax-tpu:latest \
    --artifact-uri='gs://WEIGHTS_BUCKET_NAME/llama3/pax_70b' \
    --container-args='--model_path=saxml.server.pax.lm.params.lm_cloud.LLaMA3_70BFP16x16' \
    --container-args='--platform_chip=tpuv5e' \
    --container-args='--platform_topology=4x4' \
    --container-args='--ckpt_path_suffix=checkpoint_00000000' \
    --container-deployment-timeout-seconds=2700 \
    --container-ports=8502 \
    --project=PROJECT_ID
```

請進行下列替換：

- <var translate="no">`LOCATION`</var>：您使用 Gemini Enterprise Agent Platform 的區域。請注意，TPU 僅在 `us-west1` 提供。
- <var translate="no">`MODEL_DISPLAY_NAME`</var>：您想為模型使用的顯示名稱
- <var translate="no">`PROJECT_ID`</var>：您的 Google Cloud 專案 ID

> [!NOTE]
> **注意：** 您可以將此指令用於下列 GitHub 連結中列出的任何 Llama 模型：<https://github.com/google/saxml/blob/main/saxml/server/pax/lm/params/lm_cloud.py>

## 建立線上推論端點

如要建立端點，請執行下列指令：

```bash
gcloud ai endpoints create \
    --region=LOCATION \
    --display-name=ENDPOINT_DISPLAY_NAME \
    --project=PROJECT_ID
```

將 <var translate="no">`ENDPOINT_DISPLAY_NAME`</var> 替換為您想為
端點使用的顯示名稱。

## 將模型部署至端點

端點就緒後，請將模型部署至端點。

在本教學課程中，您要部署使用 4x4 拓撲、分散至 16 個
Cloud TPU v5e 晶片的 Llama 3 70B 模型。不過，您可以指定下列任何
支援的多主機 Cloud TPU 拓撲：

| 機器類型 | 拓撲 | TPU 晶片數量 | 主機數量 |
|---|---|---|---|
| `ct5lp-hightpu-4t` | 4x4 | 16 | 2 |
| `ct5lp-hightpu-4t` | 4x8 | 32 | 4 |
| `ct5lp-hightpu-4t` | 8x8 | 64 | 8 |
| `ct5lp-hightpu-4t` | 8x16 | 128 | 16 |
| `ct5lp-hightpu-4t` | 16x16 | 256 | 32 |

如果您要部署的另一個 Llama 模型已定義在
[Saxml GitHub 存放區](https://github.com/google/saxml/blob/main/saxml/server/pax/lm/params/lm_cloud.py)中，
請確認該模型已分割為符合您目標裝置數量的分區，且 Cloud TPU 有足夠的記憶體來載入模型。

如需瞭解如何在單一主機 Cloud TPU 上部署模型，請參閱
[部署模型](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/predictions/use-tpu.md.txt#deploy_a_model)。

如需支援的 Cloud TPU 類型與區域的完整清單，請參閱 [Gemini Enterprise Agent Platform 位置](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/locations.md.txt#accelerators)。

1. 取得線上推論端點的端點 ID：

   ```bash
   ENDPOINT_ID=$(gcloud ai endpoints list \
       --region=LOCATION \
       --filter=display_name=ENDPOINT_NAME \
       --format="value(name)")
   ```
2. 取得您的模型的模型 ID：

   ```bash
   MODEL_ID=$(gcloud ai models list \
       --region=LOCATION \
       --filter=display_name=DEPLOYED_MODEL_NAME \
       --format="value(name)")
   ```
3. 將模型部署至端點：

   ```bash
   gcloud ai endpoints deploy-model $ENDPOINT_ID \
       --region=LOCATION \
       --model=$MODEL_ID \
       --display-name=DEPLOYED_MODEL_NAME \
       --machine-type=ct5lp-hightpu-4t \
       --tpu-topology=4x4 \
       --traffic-split=0=100
   ```

   將 <var translate="no">DEPLOYED_MODEL_NAME</var> 替換為已部署模型的名稱。
   此名稱可以與模型顯示名稱
   (<var translate="no">MODEL_DISPLAY_NAME</var>) 相同。

   部署作業可能會逾時。

   `deploy-model` 指令會傳回作業 ID，可用來檢查
   作業何時完成。您可以輪詢作業狀態，
   直到回應包含 `"done": true` 為止。請使用下列指令
   輪詢狀態：

   ```bash
   gcloud ai operations describe \
   --region=LOCATION \
   OPERATION_ID
   ```

   將 <var translate="no">OPERATION_ID</var> 替換為
   前一個指令傳回的作業 ID。

## 從已部署的模型取得線上推論

如要從 Gemini Enterprise Agent Platform 端點取得線上推論，
請執行 [`gcloud ai endpoints predict`
指令](https://docs.cloud.google.com/sdk/gcloud/reference/ai/endpoints/predict)。

1. 執行下列指令，建立包含
   推論請求範例的 `request.json` 檔案：

   ```bash
   cat << EOF > request.json
   {"instances": [{"text_batch": "the distance between Earth and Moon is "}]}
   EOF
   ```
2. 如要將線上推論請求傳送至端點，請執行下列
   指令：

   ```bash
   gcloud ai endpoints predict $ENDPOINT_ID \
       --project=PROJECT_ID \
       --region=LOCATION \
       --json-request=request.json
   ```

## 清理

為避免產生進一步的 [Gemini Enterprise Agent Platform
費用](https://cloud.google.com/products/gemini-enterprise-agent-platform/pricing)，請刪除您在本教學課程期間建立的 Google Cloud 資源：

1. 如要從端點取消部署模型並刪除端點，
   請執行下列指令：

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
2. 如要刪除模型，請執行下列指令：

   ```bash
   MODEL_ID=$(gcloud ai models list \
      --region=LOCATION \
      --filter=display_name=DEPLOYED_MODEL_NAME \
      --format="value(name)")

   gcloud ai models delete $MODEL_ID \
      --region=LOCATION \
      --quiet
   ```
