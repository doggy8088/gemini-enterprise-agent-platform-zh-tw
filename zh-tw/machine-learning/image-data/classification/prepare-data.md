---
title: "準備資料"
original_title: "Prepare data"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/image-data/classification/prepare-data"
lastmod: "2026-11-20T00:25:16+00:00"
---

本頁說明如何準備影像訓練資料，以便在 Gemini Enterprise Agent Platform 資料集中使用，進而訓練影像分類模型。

<br />

以下各目標章節包含資料需求、輸入／輸出結構定義檔，以及由結構定義所定義的資料匯入檔案（[JSON Lines](https://jsonlines.org/)
與 CSV）格式相關資訊。

### 權限

如要使用 Cloud Storage 儲存桶中的影像，您必須將 `Storage Object Viewer` 角色授予該儲存桶的 [Agent Platform Service Agent](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/access-control.md.txt#service-agents)。Service Agent 是 Google 代管的服務帳戶，Agent Platform 會用它代表您存取資料。如要進一步瞭解，請參閱[服務代理](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/access-control.md.txt#service-agents)。

### 單一標籤分類

### 資料需求

- **訓練資料**：訓練模型時支援下列影像格式。Agent Platform API 預先處理這些匯入的影像後，就會將其作為訓練模型所用的資料。每張影像的檔案大小上限為 30MB。
  - JPEG
  - GIF
  - PNG
  - BMP
  - ICO
- **預測資料**：向模型請求預測（查詢模型）時支援下列影像格式。檔案大小上限為 1.5MB。
  - JPEG
  - GIF
  - PNG
  - WEBP
  - BMP
  - TIFF
  - ICO

> [!NOTE]
> **注意**：Agent Platform API 目前僅支援將 base64 編碼的影像內容傳送至 predict 方法。

## 訓練 AutoML 模型所用影像資料的最佳做法

- 下列最佳做法適用於使用 AutoML 訓練模型的資料集。
- AutoML 模型針對真實世界中物體的照片進行了最佳化。
- 訓練資料應盡可能接近要進行預測的資料。舉例來說，如果您的使用案例涉及模糊且低解析度的影像（例如來自監視攝影機的影像），您的訓練資料就應由模糊的低解析度影像組成。一般來說，您也應考慮為訓練影像提供多種角度、解析度與背景。
- Gemini Enterprise Agent Platform 模型通常無法預測人類無法指派的標籤。因此，如果人類無法在觀看影像 1 到 2 秒後學會指派標籤，模型很可能也無法學會這項工作。
- 我們建議每個標籤約使用 1000 張訓練影像。每個標籤最少為 10 張。一般來說，訓練每張影像具有多個標籤的模型時，每個標籤需要更多範例，而且得出的分數較難解讀。
- 當最常見標籤的影像數量最多比最不常見標籤多出 100 倍時，模型的效果最佳。我們建議移除頻率非常低的標籤。
- 建議加入 **None_of_the_above** 標籤，以及與您定義的任何標籤都不相符的影像。舉例來說，對於花卉資料集，請加入標示品種以外的花卉影像，並將其標示為 **None_of_the_above**。

### YAML 結構定義檔

請使用下列可公開存取的結構定義檔，匯入單一標籤影像分類註解。這個結構定義檔規定了資料輸入檔案的格式。此檔案的結構遵循
[OpenAPI 結構定義](https://github.com/OAI/OpenAPI-Specification/blob/master/versions/3.0.2.md#schema)。
[`gs://google-cloud-aiplatform/schema/dataset/ioformat/image_classification_single_label_io_format_1.0.0.yaml`](https://storage.cloud.google.com/google-cloud-aiplatform/schema/dataset/ioformat/image_classification_single_label_io_format_1.0.0.yaml)

#### **完整結構定義檔**

```
title: ImageClassificationSingleLabel
description: >
 Import and export format for importing/exporting images together with
 single-label classification annotation. Can be used in
 Dataset.import_schema_uri field.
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
 classificationAnnotation:
   type: object
   description: Single classification Annotation on the image.
   properties:
     displayName:
       type: string
       description: >
         It will be imported as/exported from AnnotationSpec's display name,
         i.e. the name of the label/class.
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

### 輸入檔案

### JSON Lines

每行一個 JSON：

```
{
  "imageGcsUri": "gs://bucket/filename.ext",
  "classificationAnnotation": {
    "displayName": "LABEL",
    "annotationResourceLabels": {
        "aiplatform.googleapis.com/annotation_set_name": "displayName",
        "env": "prod"
      }
   },
  "dataItemResourceLabels": {
    "aiplatform.googleapis.com/ml_use": "training/test/validation"
  }
}
```

**欄位備註**：

- `imageGcsUri`：唯一必填欄位。
- `annotationResourceLabels`：可包含任意數量的鍵值字串組合。唯一由系統保留的鍵值組合如下：
  - "aiplatform.googleapis.com/annotation_set_name" : "<var translate="no">value</var>"

  其中 <var translate="no">value</var> 是資料集中現有註解集的其中一個顯示名稱。
- `dataItemResourceLabels`：可包含任意數量的鍵值字串組合。唯一由系統保留的鍵值組合如下，用來指定資料項目的機器學習用途集：
  - "aiplatform.googleapis.com/ml_use" : "<var translate="no">training/test/validation</var>"

#### JSON Lines 範例 - `image_classification_single_label.jsonl`：

```
{"imageGcsUri": "gs://bucket/filename1.jpeg",  "classificationAnnotation": {"displayName": "daisy"}, "dataItemResourceLabels": {"aiplatform.googleapis.com/ml_use": "test"}}
{"imageGcsUri": "gs://bucket/filename2.gif",  "classificationAnnotation": {"displayName": "dandelion"}, "dataItemResourceLabels": {"aiplatform.googleapis.com/ml_use": "training"}}
{"imageGcsUri": "gs://bucket/filename3.png",  "classificationAnnotation": {"displayName": "roses"}, "dataItemResourceLabels": {"aiplatform.googleapis.com/ml_use": "training"}}
{"imageGcsUri": "gs://bucket/filename4.bmp",  "classificationAnnotation": {"displayName": "sunflowers"}, "dataItemResourceLabels": {"aiplatform.googleapis.com/ml_use": "training"}}
{"imageGcsUri": "gs://bucket/filename5.tiff",  "classificationAnnotation": {"displayName": "tulips"}, "dataItemResourceLabels": {"aiplatform.googleapis.com/ml_use": "validation"}}
...
```

### CSV

CSV 格式：

```
[ML_USE],GCS_FILE_PATH,[LABEL]
```
**欄位清單**

- `ML_USE`（選填）：用於訓練模型時的資料切分。請使用 TRAINING、TEST 或 VALIDATION。如要進一步瞭解手動資料切分，請參閱[關於 AutoML 模型的資料切分](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/ml-use.md.txt)。
- `GCS_FILE_PATH`：這個欄位包含影像的 Cloud Storage URI。Cloud Storage URI 區分大小寫。
- `LABEL`（選填）：標籤必須以字母開頭，且只能包含字母、數字與底線。

#### CSV 範例 - `image_classification_single_label.csv`：

```
test,gs://bucket/filename1.jpeg,daisy
training,gs://bucket/filename2.gif,dandelion
gs://bucket/filename3.png
gs://bucket/filename4.bmp,sunflowers
validation,gs://bucket/filename5.tiff,tulips
...
    
```

### 多標籤分類

### 資料需求

- **訓練資料**：訓練模型時支援下列影像格式。Agent Platform API 預先處理這些匯入的影像後，就會將其作為訓練模型所用的資料。每張影像的檔案大小上限為 30MB。
  - JPEG
  - GIF
  - PNG
  - BMP
  - ICO
- **預測資料**：向模型請求預測（查詢模型）時支援下列影像格式。檔案大小上限為 1.5MB。
  - JPEG
  - GIF
  - PNG
  - WEBP
  - BMP
  - TIFF
  - ICO

> [!NOTE]
> **注意**：Agent Platform API 目前僅支援將 base64 編碼的影像內容傳送至 predict 方法。

## 訓練 AutoML 模型所用影像資料的最佳做法

- 下列最佳做法適用於使用 AutoML 訓練模型的資料集。
- AutoML 模型針對真實世界中物體的照片進行了最佳化。
- 訓練資料應盡可能接近要進行預測的資料。舉例來說，如果您的使用案例涉及模糊且低解析度的影像（例如來自監視攝影機的影像），您的訓練資料就應由模糊的低解析度影像組成。一般來說，您也應考慮為訓練影像提供多種角度、解析度與背景。
- Gemini Enterprise Agent Platform 模型通常無法預測人類無法指派的標籤。因此，如果人類無法在觀看影像 1 到 2 秒後學會指派標籤，模型很可能也無法學會這項工作。
- 我們建議每個標籤約使用 1000 張訓練影像。每個標籤最少為 10 張。一般來說，訓練每張影像具有多個標籤的模型時，每個標籤需要更多範例，而且得出的分數較難解讀。
- 當最常見標籤的影像數量最多比最不常見標籤多出 100 倍時，模型的效果最佳。我們建議移除頻率非常低的標籤。
- 建議加入 **None_of_the_above** 標籤，以及與您定義的任何標籤都不相符的影像。舉例來說，對於花卉資料集，請加入標示品種以外的花卉影像，並將其標示為 **None_of_the_above**。

### YAML 結構定義檔

請使用下列可公開存取的結構定義檔，匯入多標籤影像分類註解。這個結構定義檔規定了資料輸入檔案的格式。此檔案的結構遵循
[OpenAPI 結構定義](https://github.com/OAI/OpenAPI-Specification/blob/master/versions/3.0.2.md#schema)。

[`gs://google-cloud-aiplatform/schema/dataset/ioformat/image_classification_multi_label_io_format_1.0.0.yaml `](https://storage.cloud.google.com/google-cloud-aiplatform/schema/dataset/ioformat/image_classification_multi_label_io_format_1.0.0.yaml)

#### **完整結構定義檔**

```
title: ImageClassificationMultiLabel
description: >
 Import and export format for importing/exporting images together with
 multi-label classification annotations. Can be used in
 Dataset.import_schema_uri field.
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
 classificationAnnotations:
   type: array
   description: Multiple classification Annotations on the image.
   items:
     type: object
     description: Classification annotation.
     properties:
       displayName:
         type: string
         description: >
           It will be imported as/exported from AnnotationSpec's display name,
           i.e. the name of the label/class.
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

### 輸入檔案

### JSON Lines

每行一個 JSON：

```
{
  "imageGcsUri": "gs://bucket/filename.ext",
  "classificationAnnotations": [
    {
      "displayName": "LABEL1",
      "annotationResourceLabels": {
        "aiplatform.googleapis.com/annotation_set_name":"displayName",
        "label_type": "flower_type"
      }
    },
    {
      "displayName": "LABEL2",
      "annotationResourceLabels": {
        "aiplatform.googleapis.com/annotation_set_name":"displayName",
        "label_type": "image_shot_type"
      }
    }
  ],
  "dataItemResourceLabels": {
    "aiplatform.googleapis.com/ml_use": "training/test/validation"
  }
}
```

**欄位備註**：

- `imageGcsUri`：唯一必填欄位。
- `annotationResourceLabels`：可包含任意數量的鍵值字串組合。唯一由系統保留的鍵值組合如下：
  - "aiplatform.googleapis.com/annotation_set_name" : "<var translate="no">value</var>"

  其中 <var translate="no">value</var> 是資料集中現有註解集的其中一個顯示名稱。
- `dataItemResourceLabels`：可包含任意數量的鍵值字串組合。唯一由系統保留的鍵值組合如下，用來指定資料項目的機器學習用途集：
  - "aiplatform.googleapis.com/ml_use" : "<var translate="no">training/test/validation</var>"

#### JSON Lines 範例 - `image_classification_multi_label.jsonl`：

```
{"imageGcsUri": "gs://bucket/filename1.jpeg",  "classificationAnnotations": [{"displayName": "daisy"}, {"displayName": "full_shot"}], "dataItemResourceLabels": {"aiplatform.googleapis.com/ml_use": "test"}}
{"imageGcsUri": "gs://bucket/filename2.gif",  "classificationAnnotations": [{"displayName": "dandelion"}, {"displayName": "medium_shot"}], "dataItemResourceLabels": {"aiplatform.googleapis.com/ml_use": "training"}}
{"imageGcsUri": "gs://bucket/filename3.png",  "classificationAnnotations": [{"displayName": "roses"}, {"displayName": "extreme_closeup"}], "dataItemResourceLabels": {"aiplatform.googleapis.com/ml_use": "training"}}
{"imageGcsUri": "gs://bucket/filename4.bmp",  "classificationAnnotations": [{"displayName": "sunflowers"}, {"displayName": "closeup"}], "dataItemResourceLabels": {"aiplatform.googleapis.com/ml_use": "training"}}
{"imageGcsUri": "gs://bucket/filename5.tiff",  "classificationAnnotations": [{"displayName": "tulips"}, {"displayName": "extreme_closeup"}], "dataItemResourceLabels": {"aiplatform.googleapis.com/ml_use": "validation"}}
...
```

### CSV

CSV 格式：

```
[ML_USE],GCS_FILE_PATH,[LABEL1,LABEL2,...LABELn]
```
**欄位清單**

- `ML_USE`（選填）：用於訓練模型時的資料切分。請使用 TRAINING、TEST 或 VALIDATION。如要進一步瞭解手動資料切分，請參閱[關於 AutoML 模型的資料切分](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/ml-use.md.txt)。
- `GCS_FILE_PATH`：這個欄位包含影像的 Cloud Storage URI。Cloud Storage URI 區分大小寫。
- `LABEL`（選填）：標籤必須以字母開頭，且只能包含字母、數字與底線。

#### CSV 範例 - `image_classification_multi_label.csv`：

```
test,gs://bucket/filename1.jpeg,daisy,full_shot
training,gs://bucket/filename2.gif,dandelion,medium_shot
gs://bucket/filename3.png
gs://bucket/filename4.bmp,sunflowers,closeup
validation,gs://bucket/filename5.tiff,tulips,extreme_closeup
...
    
```
