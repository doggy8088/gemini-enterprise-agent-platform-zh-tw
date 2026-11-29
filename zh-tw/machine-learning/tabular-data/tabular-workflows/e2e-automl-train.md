---
title: "使用端對端 AutoML 表格工作流程訓練模型"
original_title: "E2E AutoML Train"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tabular-data/tabular-workflows/e2e-automl-train"
lastmod: "2026-11-20T00:25:09+00:00"
---

> [!NOTE]
> 如要查看使用端對端 AutoML 訓練模型的範例，請在下列其中一個環境中執行「AutoML Tabular Workflow pipelines」筆記本：
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-logo-32px.png)在 Colab 中開啟](https://colab.research.google.com/github/GoogleCloudPlatform/vertex-ai-samples/blob/main/notebooks/official/automl/automl_tabular_on_vertex_pipelines.ipynb)
>
>
> \|
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-enterprise-logo-32px.png)在 Colab Enterprise 中開啟](https://console.cloud.google.com/agent-platform/colab/import/https%3A%2F%2Fraw.githubusercontent.com%2FGoogleCloudPlatform%2Fvertex-ai-samples%2Fmain%2Fnotebooks%2Fofficial%2Fautoml%2Fautoml_tabular_on_vertex_pipelines.ipynb)
>
>
> \|
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/vertex-ai-workbench-logo-32px.png)在 Agent Platform Workbench 中開啟](https://console.cloud.google.com/agent-platform/workbench/deploy-notebook?download_url=https://raw.githubusercontent.com/GoogleCloudPlatform/vertex-ai-samples/main/notebooks/official/automl/automl_tabular_on_vertex_pipelines.ipynb)
>
>
> \|
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/github-logo-32px.png)在 GitHub 上查看](https://github.com/GoogleCloudPlatform/vertex-ai-samples/blob/main/notebooks/official/automl/automl_tabular_on_vertex_pipelines.ipynb)

本頁說明如何使用端對端 AutoML 表格工作流程，透過表格資料集訓練分類或迴歸模型。

## 開始之前

訓練模型之前，請先完成下列事項：

- [準備訓練資料](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tabular-data/classification-regression/prepare-data.md.txt)
- [建立 Agent Platform 資料集](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tabular-data/classification-regression/create-dataset.md.txt)。
- 啟用下列 API：Agent Platform、Dataflow、Compute Engine、Cloud Storage。

  [啟用 API](https://console.cloud.google.com/apis/enableflow?apiid=ml.googleapis.com,dataflow.googleapis.com,compute_component,storage-component.googleapis.com)
- 請確認專案的服務帳戶已獲指派[必要的角色](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tabular-data/tabular-workflows/service-accounts.md.txt)。如要查看服務帳戶及其相關聯的角色，請前往「**IAM**」頁面，並勾選「Include Google-provided role grants」核取方塊。

  [前往 IAM](https://console.cloud.google.com/iam-admin/iam)

在執行端對端 AutoML 表格工作流程期間，如果收到與配額相關的錯誤，您可能需要要求提高配額。詳情請參閱[管理表格工作流程的配額](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tabular-data/tabular-workflows/quotas.md.txt)。

## 取得先前超參數調校結果的 URI

如果您先前已完成端對端 AutoML 工作流程執行作業，請使用先前執行作業的超參數調校結果，節省訓練時間與資源。您可以透過 Google Cloud 控制台尋找先前的超參數調校結果，或透過 API 以程式設計方式載入。

### Google Cloud 控制台

如要透過 Google Cloud 控制台尋找超參數調校結果 URI，請執行下列步驟：

1. 在 Google Cloud 控制台中，前往 Agent Platform 部分的「**管道**」頁面。

   [前往「管道」頁面](https://console.cloud.google.com/agent-platform/pipelines)
2. 選取「**執行作業**」分頁。

3. 選取要使用的管道執行作業。

4. 選取「**展開成品**」。

5. 按一下元件「**exit-handler-1**」。

6. 按一下元件「**stage_1_tuning_result_artifact_uri_empty**」。

7. 尋找元件「**automl-tabular-cv-trainer-2**」。

8. 按一下相關聯的成品「**tuning_result_output**」。

9. 選取「**節點資訊**」分頁。

10. 複製 URI，以在[訓練模型](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tabular-data/tabular-workflows/e2e-automl-train.md.txt#train-model)步驟中使用。

![架構搜尋結果](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/machine-learning/tabular-data/images/architecture-search-result.png)

### API：Python

下列範例程式碼示範如何使用 API 載入超參數調校結果。變數 `job` 是指先前的模型訓練管道執行作業。

```python

def get_task_detail(
  task_details: List[Dict[str, Any]], task_name: str
) -> List[Dict[str, Any]]:
  for task_detail in task_details:
      if task_detail.task_name == task_name:
          return task_detail

pipeline_task_details = job.gca_resource.job_detail.task_details

stage_1_tuner_task = get_task_detail(
    pipeline_task_details, "automl-tabular-stage-1-tuner"
)
stage_1_tuning_result_artifact_uri = (
    stage_1_tuner_task.outputs["tuning_result_output"].artifacts[0].uri
)
```

## 訓練模型

### Google Cloud 控制台

如要透過 Google Cloud 控制台訓練模型，請執行下列步驟：

1. 在 Google Cloud 控制台中，前往 Agent Platform 部分的「**管道**」頁面。

   [前往「管道」頁面](https://console.cloud.google.com/agent-platform/pipelines)
2. 選取「**範本庫**」分頁。

3. 在「**AutoML for Tabular Classification / Regression**」資訊卡中，按一下「**建立執行作業**」。

4. 在「**執行詳細資料**」頁面中，設定如下：


   1. 輸入管道執行作業名稱。
   2. **選用：** 如果您想設定「**Gemini Enterprise Agent Platform Pipelines 服務帳戶**」或「**Dataflow 工作站服務帳戶**」 ，請開啟「**進階選項**」 。[進一步瞭解](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tabular-data/tabular-workflows/e2e-automl-train.md.txt#service-accounts)服務帳戶的相關資訊。
   3. 按一下「**繼續**」。

   <br />

5. 在「**執行階段設定**」頁面中，設定如下：


   1. 輸入 Cloud Storage 值區或值區內的資料夾，做為根輸出目錄。這個目錄會用來儲存中繼檔案，例如物化資料集與模型。請記得在訓練完成，且模型與其他重要成品已複製到另一個 Cloud Storage 值區後，清理這個目錄。或者，為 Cloud Storage 值區設定[存留時間 (TTL)](https://docs.cloud.google.com/storage/docs/lifecycle.md.txt)。

      專案的值區會列在 Google Cloud 控制台的 Cloud Storage 部分。

      [前往「值區」頁面](https://console.cloud.google.com/storage/browser)
   2. 按一下「**繼續**」。

   <br />

6. 在「**訓練方法**」頁面中，設定如下：


   1. 選取要用於訓練模型的資料集名稱。
   2. 選取目標資料欄。目標資料欄是模型將預測的值。進一步瞭解[目標資料欄需求](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tabular-data/classification-regression/prepare-data.md.txt#data-structure)。
   3. 輸入新模型的顯示名稱。
   4. **選用** ：如要選擇如何將資料拆分至訓練集、測試集與驗證集，請開啟「**進階選項**」 。您可以選擇下列資料拆分選項：
      - **隨機**（預設）：Agent Platform 會隨機選取與每個資料集相關聯的資料列。根據預設，Agent Platform 會選取 80% 的資料列做為訓練集、10% 做為驗證集、10% 做為測試集。請設定要與每個資料集相關聯的資料列百分比。
      - **手動**：Agent Platform 會根據資料拆分資料欄中的值，為每個資料集選取資料列。請提供資料拆分資料欄的名稱。
      - **按時間順序**：Agent Platform 會根據時間資料欄中的時間戳記拆分資料。請提供時間資料欄的名稱。您也可以設定要與訓練集、驗證集和測試集相關聯的資料列百分比。
      - **分層**：Agent Platform 會隨機選取與每個資料集相關聯的資料列，但會保留目標資料欄值的分佈。請提供目標資料欄的名稱。您也可以設定要與訓練集、驗證集和測試集相關聯的資料列百分比。

      進一步瞭解[資料拆分](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tabular-data/classification-regression/prepare-data.md.txt#split)。
   5. **選用：** 您可以在不進行架構搜尋的情況下執行管道。如果您選擇「**略過架構搜尋**」 ，系統會提示您在「**訓練選項**」頁面中提供一組來自先前管道執行作業的超參數。
   6. 按一下「**繼續**」。

   <br />

7. 在「**訓練選項**」頁面中，設定如下：


   1. **選用：** 按一下「**產生統計資料**」 。產生統計資料會填入「**轉換**」下拉式選單。
   2. 查看資料欄清單，並排除不應用於訓練模型的資料欄。
   3. 查看為納入的特徵選取的轉換，以及是否允許無效資料，並進行任何必要的更新。進一步瞭解[轉換](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/datasets/data-types-tabular.md.txt#transformations)與[無效資料](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/datasets/data-types-tabular.md.txt#null-values)。
   4. 如果您在「**訓練方法**」頁面中選擇略過架構搜尋，請提供先前管道執行作業的[超參數調校結果](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tabular-data/tabular-workflows/e2e-automl-train.md.txt#previous-result)路徑。
   5. **選用：** 如果您想指定權重資料欄，請開啟「**進階選項**」並進行選取。進一步瞭解[權重資料欄](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tabular-data/classification-regression/prepare-data.md.txt#weight)。
   6. **選用：** 如果您想將最佳化目標從預設值變更，請開啟「**進階選項**」並進行選取。進一步瞭解[最佳化目標](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tabular-data/tabular-workflows/e2e-automl-train.md.txt#optimization-objectives)。
   7. **選用：** 如果您選擇在「**訓練方法**」頁面中執行架構搜尋，可以指定平行試驗的數量。請開啟「**進階選項**」並輸入值。
   8. **選用：** 您可以為部分超參數提供固定值。Agent Platform 會搜尋其餘未固定超參數的最佳值。如果您對模型類型有強烈偏好，這個選項是不錯的選擇。您可以為模型類型選擇類神經網路或提升樹。請開啟「**進階選項**」，並以 JSON 格式提供研究規格覆寫。

      舉例來說，如果您想將模型類型設為類神經網路 (NN)，請輸入下列內容：

      ```
      [
        {
          "parameter_id": "model_type",
          "categorical_value_spec": {
            "values": ["nn"]
          }
        }
      ]
      ```

      <br />

   9. 按一下「**繼續**」。

   <br />

8. 在「**運算與定價**」頁面中，設定如下：


   1. 輸入希望模型訓練的最大時數。進一步瞭解[定價](https://cloud.google.com/products/gemini-enterprise-agent-platform/pricing#tabular-data)。
   2. **選用：** 在「**運算設定**」部分，您可以為工作流程的每個階段設定機器類型與機器數量。如果您有大型資料集，且想據此最佳化機器硬體，這個選項是不錯的選擇。

   <br />

9. 按一下「**提交**」。

### API：Python

下列範例程式碼示範如何執行模型訓練管道：

```python
job = aiplatform.PipelineJob(
    ...
    template_path=template_path,
    parameter_values=parameter_values,
    ...
)
job.run(service_account=SERVICE_ACCOUNT)
```

`job.run()` 中的選用 `service_account` 參數，可讓您將 Gemini Enterprise Agent Platform Pipelines 服務帳戶設為您選擇的帳戶。

管道與參數值是由下列函式定義。訓練資料可以是 Cloud Storage 中的 CSV 檔案，或是 BigQuery 中的資料表。

```python
template_path, parameter_values = automl_tabular_utils.get_automl_tabular_pipeline_and_parameters(...)
```

以下是 `get_automl_tabular_pipeline_and_parameters` 參數的子集：

| Parameter name | Type | Definition |
|---|---|---|
| `data_source_csv_filenames` | String | Cloud Storage 中儲存的 CSV 的 URI。 |
| `data_source_bigquery_table_path` | String | BigQuery 資料表的 URI。 |
| `dataflow_service_account` | String | （選用）用來執行 Dataflow 工作的自訂服務帳戶。Dataflow 工作可以設定為使用私人 IP 與特定的 VPC 子網路。此參數會覆寫預設的 Dataflow 工作站服務帳戶。 |
| `prediction_type` | String | 選擇 `classification` 可訓練分類模型，或選擇 `regression` 可訓練迴歸模型。 |
| `optimization_objective` | String | 如果您要訓練二元分類模型，預設目標為 AUC ROC。如果您要訓練迴歸模型，預設目標為 RMSE。如果您想為模型使用不同的最佳化目標，請從[分類或迴歸模型的最佳化目標](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tabular-data/tabular-workflows/e2e-automl-train.md.txt#optimization-objectives)中選擇。 |
| `enable_probabilistic_inference` | Boolean | 如果您要訓練迴歸模型，且將此值設為 `true`，Agent Platform 會為推論的機率分佈建立模型。機率推論可透過處理雜訊資料並量化不確定性，提升模型品質。如果指定了 `quantiles`，Agent Platform 也會傳回分佈的分位數。 |
| `quantiles` | List\[float\] | 要用於機率推論的分位數。分位數表示目標小於給定值的可能性。請提供最多五個介於 `0` 與 `1` 之間（不含兩端）的相異數字清單。 |

**工作流程自訂選項**

您可以定義在管道定義期間傳入的引數值，藉此自訂端對端 AutoML 工作流程。您可以透過下列方式自訂工作流程：

- 覆寫搜尋空間
- 設定硬體
- 蒸餾模型
- 略過架構搜尋

**覆寫搜尋空間**

下列 `get_automl_tabular_pipeline_and_parameters` 參數可讓您為部分超參數提供固定值。Agent Platform 會搜尋其餘未固定超參數的最佳值。如果您想在類神經網路與提升樹之間選擇模型類型，請使用這個參數。

| Parameter name | Type | Definition |
|---|---|---|
| `study_spec_parameters_override` | List\[Dict\[String, Any\]\] | （選用）超參數的自訂子集。此參數會設定管道的 `automl-tabular-stage-1-tuner` 元件。 |

下列程式碼示範如何將模型類型設為類神經網路 (NN)：

```python
study_spec_parameters_override = [
  {
    "parameter_id": "model_type",
    "categorical_value_spec": {
      "values": ["nn"] # The default value is ["nn", "boosted_trees"], this reduces the search space
    }
  }
]
```

**設定硬體**

下列 `get_automl_tabular_pipeline_and_parameters` 參數可讓您設定訓練用的機器類型與機器數量。如果您有大型資料集，且想據此最佳化機器硬體，這個選項是不錯的選擇。

| Parameter name | Type | Definition |
|---|---|---|
| `stage_1_tuner_worker_pool_specs_override` | Dict\[String, Any\] | （選用）訓練用的機器類型與機器數量的自訂設定。此參數會設定管道的 `automl-tabular-stage-1-tuner` 元件。 |
| `cv_trainer_worker_pool_specs_override` | Dict\[String, Any\] | （選用）訓練用的機器類型與機器數量的自訂設定。此參數會設定管道的 `automl-tabular-stage-1-tuner` 元件。 |

下列程式碼示範如何為 TensorFlow 主要節點設定 `n1-standard-8` 機器類型，並為 TensorFlow 評估節點設定 `n1-standard-4` 機器類型：

```python
worker_pool_specs_override = [
  {"machine_spec": {"machine_type": "n1-standard-8"}}, # override for TF chief node
  {},  # override for TF worker node, since it's not used, leave it empty
  {},  # override for TF ps node, since it's not used, leave it empty
  {
    "machine_spec": {
        "machine_type": "n1-standard-4" # override for TF evaluator node
    }
  }
]
```

**蒸餾模型**

下列 `get_automl_tabular_pipeline_and_parameters` 參數可讓您建立整合模型的較小版本。較小的模型可降低推論的延遲與成本。

| Parameter name | Type | Definition |
|---|---|---|
| `run_distillation` | Boolean | 如果為 `TRUE`，會建立整合模型的較小版本。 |

**略過架構搜尋**

下列 `get_automl_tabular_pipeline_and_parameters` 參數可讓您在不進行架構搜尋的情況下執行管道，並改為提供一組[來自先前管道執行作業的超參數](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tabular-data/tabular-workflows/e2e-automl-train.md.txt#previous-result)。

| Parameter name | Type | Definition |
|---|---|---|
| `stage_1_tuning_result_artifact_uri` | String | （選用）先前管道執行作業的超參數調校結果 URI。 |

## 分類或迴歸模型的最佳化目標


訓練模型時，Agent Platform 會根據模型類型與目標資料欄使用的資料類型，選取預設的最佳化目標。
分類模型最適合用於：

| Optimization objective | API value | Use this objective if you want to... |
|---|---|---|
| AUC ROC | `maximize-au-roc` | 最大化接收者操作特徵（ROC）曲線下的面積。可區分類別。二元分類的預設值。 |
| Log loss | `minimize-log-loss` | 讓推論機率盡可能準確。僅支援多類別分類的目標。 |
| AUC PR | `maximize-au-prc` | 最大化精確率－召回率曲線下的面積。針對較少見類別的推論，最佳化結果。 |
| Precision at Recall | `maximize-precision-at-recall` | 在特定召回率值下最佳化精確率。 |
| Recall at Precision | `maximize-recall-at-precision` | 在特定精確率值下最佳化召回率。 |

迴歸模型最適合用於：

| Optimization objective | API value | Use this objective if you want to... |
|---|---|---|
| RMSE | `minimize-rmse` | 最小化均方根誤差（RMSE）。可準確捕捉較極端的值。預設值。 |
| MAE | `minimize-mae` | 最小化平均絕對誤差（MAE）。將極端值視為離群值，對模型的影響較小。 |
| RMSLE | `minimize-rmsle` | 最小化均方根對數誤差（RMSLE）。會懲罰相對大小的誤差，而非絕對值。當預測值與實際值都可能很大時很有用。 |

<br />

## 後續步驟

- 瞭解分類與迴歸模型的[線上推論](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tabular-data/classification-regression/get-online-predictions.md.txt)。
- 瞭解分類與迴歸模型的[批次推論](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tabular-data/classification-regression/get-batch-predictions.md.txt)。
- 瞭解[模型訓練的定價](https://cloud.google.com/products/gemini-enterprise-agent-platform/pricing#tabular-data)。
