---
title: "建立註解集"
original_title: "Create Annotation Set"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/datasets/create-annotation-set"
lastmod: "2026-11-20T00:24:58+00:00"
---

*註解集*是您套用到非結構化資料集資料上的一組標籤，用於模型訓練。註解集會與資料類型和模型目標相關聯（例如 `image/classification`）。您可以為圖片資料類型建立註解集。

如要瞭解如何將註解集的標籤套用到資料集的資料，請參閱[使用 Google Cloud 主控台標記](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/datasets/label-using-console.md.txt)。

## 如何建立註解集

在 Gemini Enterprise Agent Platform 中建立資料集時，如果匯入的 CSV 或 [JSON Lines](https://jsonlines.org/) 檔案含有標籤，Gemini Enterprise Agent Platform 會自動建立註解集，並指派您為資料集選取的目標。例如，如果您選取 *image* 作為資料類型、*Classification* 作為目標，就會建立註解集 `DATASET_NAME\_icn`，其中「icn」代表「image classification」。

如果資料集已經建立，而您想新增註解集或額外的註解集，可以依下節詳述，在 Google Cloud 主控台中建立。

## 建立新的註解集

您只能在 Google Cloud 主控台中，為現有資料集建立新的註解集。

1. 在 Google Cloud 主控台中，前往 Gemini Enterprise Agent Platform 的 **Datasets** 頁面。

   [前往 Datasets](https://console.cloud.google.com/agent-platform/datasets)
2. 按一下您要為其建立註解集的資料集。

   資料集隨即顯示。

   ![Agent Platform dashboard](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/machine-learning/datasets/images/dataset-appears-vcn.png)
3. 在資料集名稱旁的選取器方塊中，選取 **Create annotation set**。

4. 在 **Create annotation set** 窗格中，輸入註解集的名稱。

5. 選取模型目標。

6. 按一下 **Create**。

   資料集檢視隨即顯示，並呈現您新建的註解集。您現在可以將新註解集的標籤套用到資料上。

## 後續步驟

- [使用 Google Cloud 主控台](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/datasets/label-using-console.md.txt)編輯資料集，或為資料集新增標籤。
