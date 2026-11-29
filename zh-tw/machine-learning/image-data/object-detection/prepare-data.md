---
title: "準備資料"
original_title: "Prepare data"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/image-data/object-detection/prepare-data"
lastmod: "2026-11-20T00:25:24+00:00"
---

本頁說明如何準備影像訓練資料，以便在 Gemini Enterprise Agent Platform 資料集中使用，訓練影像物件偵測模型。

<br />

以下目標章節包含資料需求、輸入／輸出結構描述檔案，以及由結構描述定義的資料匯入檔案（[JSON Lines](https://jsonlines.org/)
\& CSV）格式相關資訊。

### 權限

如要使用 Cloud Storage 儲存桶中的影像，您必須授予 [Agent Platform Service Agent](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/access-control.md.txt#service-agents) 該儲存桶的 `Storage Object Viewer` 角色。Service Agent 是 Google 代管的服務帳戶，Agent Platform 會用它代表您存取您的資料。如需更詳細的說明，請參閱 [Service agents](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/access-control.md.txt#service-agents)。

<br />

### 物件偵測

<br />


### 資料需求

<br />

|   | **一般影像需求** |
|---|---|
| 支援的檔案類型 | - JPEG - PNG - GIF - BMP - ICO |
| 影像類型 | AutoML 模型針對真實世界中物件的照片進行了最佳化。 |
| 訓練影像檔案大小 (MB) | 最大 30MB。 |
| 預測影像檔案\*大小 (MB) | 最大 1.5MB。 |
| 影像大小（像素） | 建議最大為 1024 像素 x 1024 像素。對於遠大於 1024 像素 x 1024 像素的影像，Gemini Enterprise Agent Platform 進行影像正規化處理時可能會損失部分影像品質。 |

|   | **標籤與邊界框需求** |
|---|---|
| **以下需求適用於用來訓練 AutoML 模型的資料集。** ||
| 訓練用標籤執行個體 | 最少 10 個標註（執行個體）。 |
| 標註需求 | 每個標籤至少要有 10 張影像，每張影像至少有一個標註（邊界框與標籤）。不過，為了模型訓練，建議每個標籤使用約 **1000 個標註**。一般來說，每個標籤的影像越多，模型表現越好。 |
| 標籤比例（最常見標籤與最不常見標籤之比）： | 模型在最常見標籤的影像數量至多為最不常見標籤 100 倍時表現最佳。為了模型效能，建議移除頻率非常低的標籤。 |
| 邊界框邊長 | 至少為影像一邊長度的 **0.01 \***。例如，1000 \* 900 像素的影像，邊界框至少須為 10 \* 9 像素。邊界框最小尺寸：8 像素 x 8 像素。> [!NOTE] > **注意：**最終的邊界框像素大小取決於預處理調整大小的結果。詳情請參閱下方的「內部影像預處理」資訊。 |
| **以下需求適用於用來訓練 AutoML 或自訂訓練模型的資料集。** ||
| 每張相異影像的邊界框數量 | 最多 500 個。 |
| 預測請求回傳的邊界框數量 | 100 個（預設值），最多 500 個。 |

|   | **訓練資料與資料集需求** |
|---|---|
| **以下需求適用於用來訓練 AutoML 模型的資料集。** ||
| 訓練影像特性 | 訓練資料應盡可能接近將用來進行預測的資料。舉例來說，如果您的使用案例涉及模糊與低解析度影像（例如來自保全攝影機的影像），您的訓練資料就應由模糊的低解析度影像組成。一般來說，您也應考慮為訓練影像提供多種角度、解析度與背景。Gemini Enterprise Agent Platform 模型通常無法預測人類無法指派的標籤。因此，如果人類看著影像 1 到 2 秒仍無法學會指派標籤，模型很可能也無法學會。 |
| 內部影像預處理 | 影像匯入後，Gemini Enterprise Agent Platform 會對資料進行預處理。預處理後的影像才是用來訓練模型的實際資料。當影像最短邊*大於* 1024 像素時，就會進行影像預處理（調整大小）。如果影像較短邊大於 1024 像素，該邊會縮小至 1024 像素。較長邊*與*指定的邊界框都會以與較短邊相同的比例縮小。因此，任何縮小後小於 8 像素 x 8 像素的標註（邊界框與標籤）都會被移除。較短邊小於或等於 1024 像素的影像不會經過預處理調整大小。 |
| **以下需求適用於用來訓練 AutoML 或自訂訓練模型的資料集。** ||
| 每個資料集的影像數量 | 最多 150,000 張 |
| 每個資料集中已標註邊界框總數 | 最多 1,000,000 個 |
| 每個資料集的標籤數量 | 最少 1 個，最多 1,000 個 |


### YAML 結構描述檔案

<br />

請使用以下可公開存取的結構描述檔案，匯入影像物件偵測標註（邊界框與標籤）。此結構描述檔案規定了資料輸入檔案的格式。此檔案的結構遵循
[OpenAPI schema](https://github.com/OAI/OpenAPI-Specification/blob/master/versions/3.0.2.md#schema)。

<br />

[`gs://google-cloud-aiplatform/schema/dataset/ioformat/image_bounding_box_io_format_1.0.0.yaml`](https://storage.cloud.google.com/google-cloud-aiplatform/schema/dataset/ioformat/image_bounding_box_io_format_1.0.0.yaml)

<br />

<br />

#### **完整結構描述檔案**

```
title: ImageBoundingBox
description: >
  Import and export format for importing/exporting images together with bounding
  box annotations. Can be used in Dataset.import_schema_uri field.
type: object
required:
- imageGcsUri
properties:
  imageGcsUri:
    type: string
    description: >
      A Cloud Storage URI pointing to an image. Up to 30MB in size.
      Supported file mime types: `image/jpeg`, `image/gif`, `image/png`,
      `image/webp`, `image/bmp`, `image/tiff`, `image/vnd.microsoft.icon`.
  boundingBoxAnnotations:
    type: array
    description: Multiple bounding box Annotations on the image.
    items:
      type: object
      description: >
        Bounding box anntoation. `xMin`, `xMax`, `yMin`, and `yMax` are relative
        to the image size, and the point 0,0 is in the top left of the image.
      properties:
        displayName:
          type: string
          description: >
            It will be imported as/exported from AnnotationSpec's display name,
            i.e. the name of the label/class.
        xMin:
          description: The leftmost coordinate of the bounding box.
          type: number
          format: double
        xMax:
          description: The rightmost coordinate of the bounding box.
          type: number
          format: double
        yMin:
          description: The topmost coordinate of the bounding box.
          type: number
          format: double
        yMax:
          description: The bottommost coordinate of the bounding box.
          type: number
          format: double
        annotationResourceLabels:
          description: Resource labels on the Annotation.
          type: object
          additionalProperties:
            type: string
  dataItemResourceLabels:
    description: Resource labels on the DataItem.
    type: object
    additionalProperties:
      type: string
```

<br />


### 輸入檔案

<br />


### JSON Lines

每行一個 JSON：

```
{
  "imageGcsUri": "gs://bucket/filename.ext",
  "boundingBoxAnnotations": [
    {
      "displayName": "OBJECT1_LABEL",
      "xMin": "X_MIN",
      "yMin": "Y_MIN",
      "xMax": "X_MAX",
      "yMax": "Y_MAX",
      "annotationResourceLabels": {
        "aiplatform.googleapis.com/annotation_set_name": "displayName",
        "env": "prod"
      }
    },
    {
      "displayName": "OBJECT2_LABEL",
      "xMin": "X_MIN",
      "yMin": "Y_MIN",
      "xMax": "X_MAX",
      "yMax": "Y_MAX"
    }
  ],
  "dataItemResourceLabels": {
    "aiplatform.googleapis.com/ml_use": "test/train/validation"
  }
}
```

**欄位說明**：

- `imageGcsUri` - 唯一必填欄位。
- `annotationResourceLabels` - 可包含任意數量的鍵值字串組合。唯一系統保留的鍵值組合如下：
  - "aiplatform.googleapis.com/annotation_set_name" : "<var translate="no">value</var>"

  其中 <var translate="no">value</var> 是資料集中現有標註集的其中一個顯示名稱。
- `dataItemResourceLabels` - 可包含任意數量的鍵值字串組合。唯一系統保留的鍵值組合如下，用於指定資料項目的機器學習用途集：
  - "aiplatform.googleapis.com/ml_use" : "<var translate="no">training/test/validation</var>"

#### JSON Lines 範例 - `object_detection.jsonl`：

```
{"imageGcsUri": "gs://bucket/filename1.jpeg", "boundingBoxAnnotations": [{"displayName": "Tomato", "xMin": "0.3", "yMin": "0.3", "xMax": "0.7", "yMax": "0.6"}], "dataItemResourceLabels": {"aiplatform.googleapis.com/ml_use": "test"}}
{"imageGcsUri": "gs://bucket/filename2.gif", "boundingBoxAnnotations": [{"displayName": "Tomato", "xMin": "0.8", "yMin": "0.2", "xMax": "1.0", "yMax": "0.4"},{"displayName": "Salad", "xMin": "0.0", "yMin": "0.0", "xMax": "1.0", "yMax": "1.0"}], "dataItemResourceLabels": {"aiplatform.googleapis.com/ml_use": "training"}}
{"imageGcsUri": "gs://bucket/filename3.png", "boundingBoxAnnotations": [{"displayName": "Baked goods", "xMin": "0.5", "yMin": "0.7", "xMax": "0.8", "yMax": "0.8"}], "dataItemResourceLabels": {"aiplatform.googleapis.com/ml_use": "training"}}
{"imageGcsUri": "gs://bucket/filename4.tiff", "boundingBoxAnnotations": [{"displayName": "Salad", "xMin": "0.1", "yMin": "0.2", "xMax": "0.8", "yMax": "0.9"}], "dataItemResourceLabels": {"aiplatform.googleapis.com/ml_use": "validation"}}
...
```

### CSV

CSV 格式：

```
[ML_USE],GCS_FILE_PATH,[LABEL],[BOUNDING_BOX]*
```
**欄位清單**

- `ML_USE`（選填）。用於訓練模型時的資料分割。請使用 TRAINING、TEST 或 VALIDATION。關於手動資料分割的詳情，請參閱 [About data splits for AutoML models](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/ml-use.md.txt)。
- `GCS_FILE_PATH`。此欄位包含影像的 Cloud Storage URI。Cloud Storage URI 區分大小寫。
- `LABEL`。標籤必須以字母開頭，且只能包含字母、數字與底線。
- `BOUNDING_BOX`。影像中某個物件的邊界框。指定邊界框需要一個以上的欄位。  
  ![bounding_box](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/machine-learning/images/four-vertices.png)  
  **A.** `X_MIN`,`Y_MIN`  
  **B.** `X_MAX`,`Y_MIN`  
  **C.** `X_MAX`,`Y_MAX`  
  **D.** `X_MIN`,`Y_MAX`  

  每個頂點由 x、y 座標值指定。座標為正規化浮點數值 \[0,1\]；0.0 是 X_MIN 或 Y_MIN，1.0 是 X_MAX 或 Y_MAX。

  舉例來說，整張影像的邊界框表示為 (0.0,0.0,,,1.0,1.0,,) 或 (0.0,0.0,1.0,0.0,1.0,1.0,0.0,1.0)。

  物件的邊界框可以用以下兩種方式之一指定：
  1. 兩個頂點（兩組 x、y 座標），即矩形對角線兩端的點：  
     **A.** `X_MIN`,`Y_MIN`  
     **C.** `X_MAX`,`Y_MAX`  
     如下列範例所示：  
     **A,,C,**  
     `X_MIN,Y_MIN,,,X_MAX,Y_MAX,,`
  2. 指定全部四個頂點，如下所示：  
     `X_MIN,Y_MIN,X_MAX,Y_MIN,
     X_MAX,Y_MAX,X_MIN,Y_MAX,`  
     如果指定的四個頂點無法形成與影像邊緣平行的矩形，Agent Platform 會指定能形成這種矩形的頂點。

#### CSV 範例 - `object_detection.csv`：

```
test,gs://bucket/filename1.jpeg,Tomato,0.3,0.3,,,0.7,0.6,,
training,gs://bucket/filename2.gif,Tomato,0.8,0.2,,,1.0,0.4,,
gs://bucket/filename2.gif
gs://bucket/filename3.png,Baked goods,0.5,0.7,0.8,0.7,0.8,0.8,0.5,0.8
validation,gs://bucket/filename4.tiff,Salad,0.1,0.2,,,0.8,0.9,,
...
    
```
