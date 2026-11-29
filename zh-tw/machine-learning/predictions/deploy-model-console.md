---
title: "使用 Google Cloud 控制台部署模型"
original_title: "Deploy a model by using the Google Cloud console"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/predictions/deploy-model-console"
lastmod: "2026-11-20T00:25:16+00:00"
---

在 Google Cloud 控制台中，您可以建立 [公開端點](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/predictions/choose-endpoint-type.md.txt) 並將模型部署至該端點。

您可以從 Online prediction 頁面或 Model Registry 頁面部署模型。

## 從 Online prediction 頁面部署模型

在 Online prediction 頁面中，您可以建立端點並將一或多個模型部署至該端點，步驟如下：

1. 在 Google Cloud 控制台的 Agent Platform 區段中，前往 **Online prediction** 頁面。

   [前往 Online prediction 頁面](https://console.cloud.google.com/agent-platform/online-prediction/endpoints)
2. 按一下 **Create**。

3. 在 **New endpoint** 窗格中：

   1. 輸入 **Endpoint name**。

   2. 將存取類型選為 **Standard**。

   3. 若要建立專用的（非共用）公開端點，請勾選 **Enable dedicated DNS** 核取方塊。

   4. 按一下 **Continue**。

4. 在 **Model settings** 窗格中：

   1. 從下拉式清單中選取您的模型。

   2. 從下拉式清單中選擇模型版本。

   3. 輸入模型的 **Traffic split** 百分比。

   4. 按一下 **Done**。

   5. 對要部署的任何其他模型重複上述步驟。

## 從 Model Registry 頁面部署模型

在 Model Registry 頁面中，您可以將模型部署至一或多個新的或現有的端點，步驟如下：

1. 在 Google Cloud 控制台的 Agent Platform 區段中，前往 **Models** 頁面。

   [前往 Models 頁面](https://console.cloud.google.com/agent-platform/models)
2. 按一下要部署的模型的名稱與版本 ID，開啟其詳細資料頁面。

3. 選取 **Deploy \& Test** 分頁。

   如果您的模型已部署至任何端點，這些端點會列在 **Deploy your model** 區段中。
4. 按一下 **Deploy to endpoint**。

5. 若要將模型部署至新的端點：

   1. 選取 **Create new endpoint**
   2. 為新的端點提供名稱。
   3. 若要建立專用的（非共用）公開端點，請勾選 **Enable dedicated DNS** 核取方塊。
   4. 按一下 **Continue**。

   若要將模型部署至現有的端點：
   1. 選取 **Add to existing endpoint**。
   2. 從下拉式清單中選取端點。
   3. 按一下 **Continue**。

   您可以將多個模型部署至一個端點，也可以將同一個模型部署至多個端點。
6. 如果您將模型部署至已有一個以上模型部署在上的現有端點，必須更新要部署的模型與已部署模型的 **Traffic split** 百分比，讓所有百分比加總為 100%。

7.
   如果您將模型部署至新的端點，請接受 **Traffic split** 的 100。否則，請調整端點上所有模型的流量分配值，讓它們加總為 100。

8. 輸入您要為模型提供的 **Minimum number of compute nodes**。

   這是模型隨時必須可用的節點數量。

   無論是處理推論負載或待命（最低）節點，使用的節點都會收費，即使沒有推論流量也一樣。請參閱 [定價頁面](https://cloud.google.com/products/gemini-enterprise-agent-platform/pricing)。

   運算節點的數量可以視需要增加以處理推論流量，但絕不會超過節點數量上限。
9. 若要使用自動擴縮，請輸入您希望 Agent Platform 擴充至的 **Maximum number of compute nodes**。

10. 選取您的 **Machine type**。

    較大的機器資源可提升推論效能，但也會增加費用。[比較可用的機器類型](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/predictions/configure-compute#machine-types)。
11. 選取 **Accelerator type** 與 **Accelerator count**。

    如果您在 [匯入](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/model-registry/import-model.md.txt) 或建立模型時已啟用加速器，系統會顯示這個選項。

    如需加速器數量，請參閱 [GPU 表格](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/predictions/configure-compute#gpus)，查看每個 CPU 機器類型可使用的有效 GPU 數量。加速器數量是指每個節點的加速器數量，而非部署中加速器的總數。
12. 如果您想為部署使用 [自訂服務帳戶](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/custom-service-account)，請在 **Service account** 下拉式方塊中選取服務帳戶。

13. 瞭解如何 [變更推論記錄的預設設定](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/predictions/online-prediction-logging#enabling-and-disabling)。

14.
    按一下 **Done** 完成模型設定，當所有 **Traffic split** 百分比都正確後，按一下 **Continue**。

    系統會顯示模型部署的區域，此區域必須是您建立模型的區域。

    <br />

15.
    按一下 **Deploy**，將模型部署至端點。

## 後續步驟

- 瞭解如何 [取得線上推論](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/predictions/get-online-predictions)。
- 瞭解如何 [變更推論記錄的預設設定](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/predictions/online-prediction-logging#enabling-and-disabling)。
