---
title: "使用多主機 GPU"
original_title: "Use multihost GPU"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/predictions/use-multihost-gpu"
lastmod: "2026-11-20T00:25:30+00:00"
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

## 總覽

Gemini Enterprise Agent Platform 支援多主機 GPU 部署，可用於服務超出單一 GPU 節點記憶體容量的模型，例如 [DeepSeek-V3](https://huggingface.co/deepseek-ai/DeepSeek-V3)、[DeepSeek-R1](https://huggingface.co/deepseek-ai/DeepSeek-R1) 與 [Meta LLama 3.1 405B](https://huggingface.co/meta-llama/Llama-3.1-405B)（未量化版本）。

本指南說明如何使用 [vLLM](https://github.com/vllm-project/vllm)，在 Gemini Enterprise Agent Platform 上使用多主機圖形處理單元 (GPU) 服務 DeepSeek-V3 模型。其他模型的設定方式類似。詳情請參閱 [適用於文字與多模態語言模型的 vLLM 服務](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/open-models/vllm/use-vllm.md.txt)。

開始之前，請確認您熟悉下列內容：

- [各區域的 GPU 版本供應情形](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/locations.md.txt#accelerators)
- [各區域的 GPU 定價](https://cloud.google.com/products/gemini-enterprise-agent-platform/pricing#accelerators)
- [Cloud Storage 定價](https://cloud.google.com/storage/pricing)
- [Gemini Enterprise Agent Platform 定價](https://cloud.google.com/products/gemini-enterprise-agent-platform/pricing)

使用 [定價計算機](https://cloud.google.com/products/calculator/)，根據您的預計用量產生費用估算。

> [!NOTE]
> **注意：**[DeepSeek V3](https://console.cloud.google.com/agent-platform/publishers/deepseek-ai/model-garden/deepseek-v3) 與 [DeepSeek R1](https://console.cloud.google.com/agent-platform/publishers/deepseek-ai/model-garden/deepseek-r1) 也可在 Model Garden 中使用。如要進一步了解 Model Garden，請參閱 [在 Model Garden 中探索 AI 模型](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/model-garden/explore-models.md.txt)。

## 容器

為支援多主機部署，本指南使用來自 [Model Garden](https://console.cloud.google.com/agent-platform/model-garden)、整合 [Ray](https://docs.ray.io/en/latest/ray-overview/index.html) 的預先建置 vLLM 容器映像檔。Ray 可實現跨多個 GPU 節點執行模型所需的分散式處理。

如有需要，您可以 [建立自己的 vLLM 多節點映像檔](https://docs.cloud.google.com/kubernetes-engine/docs/tutorials/serve-multihost-gpu.md.txt#create_your_own_vllm_multi-node_image)。請注意，此自訂容器映像檔必須 [與 Gemini Enterprise Agent Platform 相容](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/predictions/use-custom-container.md.txt)。

## 開始之前

在開始部署模型之前，請先完成本節列出的必要條件。

### 設定 Google Cloud 專案

1. 在 Google Cloud 控制台中，啟用 Cloud Shell。

   [啟用 Cloud Shell](https://console.cloud.google.com/?cloudshell=true)


   在 Google Cloud 控制台底部，[Cloud Shell](https://docs.cloud.google.com/shell/docs/how-cloud-shell-works.md.txt) 工作階段會啟動並顯示命令列提示。Cloud Shell 是一種殼層環境，已安裝 Google Cloud CLI，且已為您目前的專案設定好值。工作階段初始化可能需要幾秒鐘。

### 申請 GPU 配額

如要部署 DeepSeek-V3，您需要兩台 [`a3-highgpu-8g`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/predictions/configure-compute.md.txt#a3-series) VM，每台配備八個 [H100](https://docs.cloud.google.com/compute/docs/gpus.md.txt#h100-gpus) GPU，總計 16 個 H100 GPU。您可能需要申請提高 H100 GPU 配額，因為預設值低於 16。

1. 如要查看 H100 GPU 配額，請前往 Google Cloud 控制台的 **配額與系統限制** 頁面。

   [前往「配額與系統限制」](https://console.cloud.google.com/iam-admin/quotas?metric=aiplatform.googleapis.com/custom_model_serving_nvidia_h100_gpus)
2. [申請配額調整](https://docs.cloud.google.com/docs/quotas/help/request_increase)。

## 上傳模型

1. 如要將模型上傳為 Gemini Enterprise Agent Platform 的 `Model` 資源，請執行 [`gcloud ai models upload` 指令](https://docs.cloud.google.com/sdk/gcloud/reference/ai/models/upload.md.txt)，如下所示：

   ```bash
   gcloud ai models upload \
       --region=LOCATION \
       --project=PROJECT_ID \
       --display-name=MODEL_DISPLAY_NAME \
       --container-image-uri=us-docker.pkg.dev/vertex-ai/vertex-vision-model-garden-dockers/pytorch-vllm-serve:20250312_0916_RC01 \
       --container-args='^;^/vllm-workspace/ray_launcher.sh;python;-m;vllm.entrypoints.api_server;--host=0.0.0.0;--port=7080;--model=deepseek-ai/DeepSeek-V3;--tensor-parallel-size=8;--pipeline-parallel-size=2;--gpu-memory-utilization=0.82;--max-model-len=163840;--max-num-seqs=64;--enable-chunked-prefill;--kv-cache-dtype=auto;--trust-remote-code;--disable-log-requests' \
       --container-deployment-timeout-seconds=7200 \
       --container-ports=7080 \
       --container-env-vars=MODEL_ID=deepseek-ai/DeepSeek-V3
   ```

   請進行下列替換：
   - <var translate="no">`LOCATION`</var>：您使用 Gemini Enterprise Agent Platform 的區域
   - <var translate="no">`PROJECT_ID`</var>：您的 Google Cloud 專案 ID
   - <var translate="no">`MODEL_DISPLAY_NAME`</var>：您想為模型設定的顯示名稱

## 建立專用線上推論端點

為支援聊天完成功能請求，Model Garden 容器需要 [專用端點](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/deployment.md.txt#create-dedicated-endpoint)。專用端點處於預覽階段，不支援 Google Cloud CLI，因此您必須使用 REST API 建立端點。

1. 如要建立專用端點，請執行下列指令：

   ```bash
   PROJECT_ID=PROJECT_ID
   REGION=LOCATION
   ENDPOINT="${REGION}-aiplatform.googleapis.com"

   curl \
     -X POST \
     -H "Authorization: Bearer $(gcloud auth print-access-token)" \
     -H "Content-Type: application/json" \
     https://${ENDPOINT}/v1/projects/${PROJECT_ID}/locations/${REGION}/endpoints \
     -d '{
       "displayName": "ENDPOINT_DISPLAY_NAME",
       "dedicatedEndpointEnabled": true
       }'
   ```

   請進行下列替換：
   - <var translate="no">`ENDPOINT_DISPLAY_NAME`</var>：端點的顯示名稱

## 部署模型

1. 執行 [`gcloud ai endpoints list`](https://docs.cloud.google.com/sdk/gcloud/reference/ai/endpoints/list.md.txt) 指令，取得線上推論端點的端點 ID：

   ```bash
   ENDPOINT_ID=$(gcloud ai endpoints list \
    --project=PROJECT_ID \
    --region=LOCATION \
    --filter=display_name~'ENDPOINT_DISPLAY_NAME' \
    --format="value(name)")
   ```
2. 執行 [`gcloud ai models list`](https://docs.cloud.google.com/sdk/gcloud/reference/ai/models/list.md.txt) 指令，取得模型的模型 ID：

   ```bash
   MODEL_ID=$(gcloud ai models list \
    --project=PROJECT_ID \
    --region=LOCATION \
    --filter=display_name~'MODEL_DISPLAY_NAME' \
    --format="value(name)")
   ```
3. 執行 [`gcloud ai deploy-model`](https://docs.cloud.google.com/sdk/gcloud/reference/alpha/ai/endpoints/deploy-model.md.txt) 指令，將模型部署至端點：

   ```bash
   gcloud alpha ai endpoints deploy-model $ENDPOINT_ID \
    --project=PROJECT_ID \
    --region=LOCATION \
    --model=$MODEL_ID \
    --display-name="DEPLOYED_MODEL_NAME" \
    --machine-type=a3-highgpu-8g \
    --traffic-split=0=100 \
    --accelerator=type=nvidia-h100-80gb,count=8 \
    --multihost-gpu-node-count=2
   ```

   將 <var translate="no">DEPLOYED_MODEL_NAME</var> 替換為已部署模型的名稱。此名稱可以與模型顯示名稱 (<var translate="no">MODEL_DISPLAY_NAME</var>) 相同。

   部署 DeepSeek-V3 這類大型模型所需的時間，可能比預設部署逾時時間更長。如果 `deploy-model` 指令逾時，部署程序會繼續在背景執行。

   `deploy-model` 指令會傳回可用來檢查作業完成時間的作業 ID。您可以輪詢作業狀態，直到回應包含 `"done": true`。請使用下列指令輪詢狀態：

   ```bash
   gcloud ai operations describe \
   --region=LOCATION \
   OPERATION_ID
   ```

   將 <var translate="no">OPERATION_ID</var> 替換為上一個指令傳回的作業 ID。

## 從已部署的模型取得線上推論

本節說明如何向部署 DeepSeek-V3 模型的 [專用公開端點傳送線上推論請求](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/predictions/get-online-predictions.md.txt#inference-request-dedicated)。

1. 執行 [`gcloud projects describe`](https://docs.cloud.google.com/sdk/gcloud/reference/projects/describe) 指令，取得專案編號：

   ```bash
   PROJECT_NUMBER=$(gcloud projects describe PROJECT_ID --format="value(projectNumber)")
   ```
2. 傳送原始預測請求：

   ```bash
   curl \
   -X POST \
   -H "Authorization: Bearer $(gcloud auth print-access-token)" \
   -H "Content-Type: application/json" \
   https://${ENDPOINT_ID}.${REGION}-${PROJECT_NUMBER}.prediction.vertexai.goog/v1/projects/${PROJECT_NUMBER}/locations/${REGION}/endpoints/${ENDPOINT_ID}:rawPredict \
   -d '{
      "prompt": "Write a short story about a robot.",
      "stream": false,
      "max_tokens": 50,
      "temperature": 0.7
      }'
   ```
3. 傳送聊天完成請求：

   ```bash
   curl \
   -X POST \
   -H "Authorization: Bearer $(gcloud auth print-access-token)" \
   -H "Content-Type: application/json" \
   https://${ENDPOINT_ID}.${REGION}-${PROJECT_NUMBER}.prediction.vertexai.goog/v1/projects/${PROJECT_NUMBER}/locations/${REGION}/endpoints/${ENDPOINT_ID}/chat/completions \
   -d '{"stream":false, "messages":[{"role": "user", "content": "Summer travel plan to Paris"}], "max_tokens": 40,"temperature":0.4,"top_k":10,"top_p":0.95, "n":1}'
   ```

   如要啟用串流，請將 `"stream"` 的值從 `false` 改為 `true`。

## 清理

為避免產生進一步的 [Gemini Enterprise Agent Platform 費用](https://cloud.google.com/products/gemini-enterprise-agent-platform/pricing)，請刪除您在本教學課程中建立的 Google Cloud 資源：

1. 如要從端點取消部署模型並刪除端點，請執行下列指令：

   ```bash
   ENDPOINT_ID=$(gcloud ai endpoints list \
      --region=LOCATION \
      --filter=display_name=ENDPOINT_DISPLAY_NAME \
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

## 後續步驟

- 如需關於在 Gemini Enterprise Agent Platform 上使用 vLLM 進行多主機 GPU 部署的完整參考資訊，請參閱 [適用於文字與多模態語言模型的 vLLM 服務](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/open-models/vllm/use-vllm.md.txt)。
- 了解如何 [建立自己的 vLLM 多節點映像檔](https://docs.cloud.google.com/kubernetes-engine/docs/tutorials/serve-multihost-gpu.md.txt#create_your_own_vllm_multi-node_image)。請注意，您的自訂容器映像檔必須 [與 Gemini Enterprise Agent Platform 相容](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/predictions/use-custom-container.md.txt)。
