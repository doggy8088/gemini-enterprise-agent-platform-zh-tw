---
title: "進行預測"
original_title: "Make Prediction"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tutorials/tabular-bq-prediction/make-prediction"
lastmod: "2026-11-20T00:25:30+00:00"
---

您現在可以開始使用 `df_for_prediction` 中的測試資料來提出推論請求。推論請求會叫用您的模型，根據 `df_for_prediction` 中每一列的企鵝特徵，預測該列代表的是哪一種企鵝。

<br />

## 準備推論測試資料

在使用測試資料建立推論之前，您必須移除 `species` 資料欄。由於企鵝物種正是您要預測的內容，因此不能將其包含在用於建立推論的測試資料中。移除 `species` 資料欄後，您要將資料轉換為 Python 清單，因為這正是 `predict` 方法接受的輸入格式。執行下列程式碼轉換您的資料為 Python 清單：

    # Remove the species column
    df_for_prediction.pop(LABEL_COLUMN)

    # Convert data to a Python list
    test_data_list = df_for_prediction.values.tolist()

## （選用）檢視測試資料

為了幫助您瞭解測試資料，您可以執行下列程式碼來檢視它：

    test_data_list

在每一列中，六個資料欄各自的值分別代表一隻企鵝的下列特徵：

| 資料欄 | 企鵝特徵 |
|---|---|
| 0 | `island` - 企鵝物種所在的島嶼。島嶼值對應為 `Dream` 是 `0`、`Biscoe` 是 `1`、`Torgersen` 是 `2`。 |
| 1 | `culmen_length_mm` - 企鵝喙頂部稜線的長度。 |
| 2 | `culmen_depth_mm` - 企鵝喙的高度。 |
| 3 | `flipper_length_mm` - 企鵝鰭狀翅膀的長度。 |
| 4 | `body_mass_g` - 一支筆身體的體重（以公克計）。 |
| 5 | `sex` - 企鵝的性別。`0` 是 `FEMALE`，`1` 是 `MALE`。 |

## 傳送推論請求

若要建立推論請求，請將您建立的測試資料 Python 清單傳遞給 `endpoint` 的 [`predict`](https://docs.cloud.google.com/python/docs/reference/aiplatform/latest/google.cloud.aiplatform.Endpoint.md.txt#google_cloud_aiplatform_Endpoint_predict) 方法。

`predict` 方法會評估每一列中的特徵，並據此預測這些特徵代表的是哪一種企鵝。執行下列程式碼來建立您的推論。傳回的推論包含一個列的清單，其中每一列有三個資料欄（*Adelie Penguin (Pygoscelis adeliae)*（第 1 欄）、*Chinstrap penguin (Pygoscelis antarctica)*（第 2 欄）或 *Gentoo penguin (Pygoscelis papua)*（第 3 欄））。

    # Get your inferences.
    predictions = endpoint.predict(instances=test_data_list)

    # View the inferences
    predictions.predictions

每一列中的每個資料欄都包含一個值，值越高，表示該資料欄所代表的企鵝物種為正確推論的可信度就越高。例如，在下列推論輸出範例列中，模型會使用範例企鵝資料列的特徵，預測該企鵝最有可能是 *Adelie Penguin (Pygoscelis adeliae)* 物種。這是因為最高的值 `0.732703805` 位於第一欄。

`[0.732703805, 0.233752429, 0.0335437432]`

在下列程式碼中，NumPy `argmax` 方法會傳回每一列中包含最高值的資料欄。最高值對應於最有可能正確的推論。第二行會顯示推論陣列。

    # Get the inference for each set of input data.
    species_predictions = np.argmax(predictions.predictions, axis=1)

    # View the best inference for the penguin characteristics in each row.
    species_predictions

`species_predictions` 陣列中的每個結果，都會預測測試資料對應列中的值屬於哪一種企鵝物種。例如，第一個值是 `0`，對應到 *Adelie Penguin (Pygoscelis adeliae)* 物種。這表示您的模型預測，具備測試資料第一列特徵的企鵝，其物種為 *Adelie Penguin (Pygoscelis adeliae)*。

## 清理資源

完成之後，您可以繼續使用筆記本來探索並進一步瞭解您建立的資源及其運作方式。

### 刪除您的資源

當您準備好時，建議您刪除在本教學期間建立的 Google Cloud 資源，以免產生不必要的費用。刪除資源有兩種方式：

- 刪除您的專案，這也會刪除與您的專案相關聯的所有資源。如需更多資訊，請參閱[關閉（刪除）專案](https://docs.cloud.google.com/resource-manager/docs/creating-managing-projects#shutting_down_projects)。

- 執行程式碼來刪除您的訓練工作（`CustomTrainingJob` 物件）、模型（`Model` 物件）、端點（`Endpoint` 物件）和 Cloud Storage 值區。這個選項會保留您的專案，以及您可能建立的其他任何未以程式碼明確刪除的資源。

  您必須先取消部署模型，才能加以刪除，方法是將 `force=True` 傳遞給 [`endpoint.delete`](https://docs.cloud.google.com/python/docs/reference/aiplatform/latest/google.cloud.aiplatform.Endpoint.md.txt#google_cloud_aiplatform_Endpoint_delete) 方法。

  若要保留專案，只刪除在本教學期間建立的資源，請在筆記本中執行下列程式碼：

    import os

    # Delete the training job
    job.delete()

    # Delete the endpoint and undeploy the model from it
    endpoint.delete(force=True)

    # Delete the model
    model.delete()

    # Delete the storage bucket and its contents
    bucket.delete(force=True)

### 刪除您的 Vertex AI Workbench 執行個體

您可以保留 Vertex AI Workbench 執行個體，供日後工作使用。如果保留，請務必留意其費用。如需更多資訊，請參閱 [Vertex AI Workbench 定價](https://cloud.google.com/products/gemini-enterprise-agent-platform/pricing#notebooks)。

如果您想刪除 Vertex AI Workbench 執行個體，請執行下列操作：

1. 在 Google Cloud 控制台中，前往 Vertex AI Workbench 的「**Instances**」頁面。

   [前往 Instances](https://console.cloud.google.com/agent-platform/workbench/instances?project)
2. 選取您的 Vertex AI Workbench 執行個體。

3. 在上方選單中，按一下「**Delete**」。

4. 在「**Delete instance**」確認對話框中，按一下「**Confirm**」。刪除作業需要幾分鐘才能完成。
