---
title: "使用受管理資料集"
original_title: "Using managed datasets"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/using-managed-datasets"
lastmod: "2026-11-20T00:25:24+00:00"
---

本頁說明如何使用 Agent Platform 受管理資料集來訓練您的自訂模型。受管理資料集提供下列優點：

- 在集中位置管理您的資料集。
- 建立標籤與多個標註集。
- 使用整合式資料標註功能，建立供人工標註的工作。
- 追蹤資料集到模型的譜系，以利治理與反覆開發。
- 使用相同的資料集訓練 AutoML 與自訂模型，比較模型效能。
- 產生資料統計資料與視覺化圖表。
- 自動將資料分割為訓練、測試與驗證集。

## 開始之前

在訓練應用程式中使用受管理資料集之前，您必須[建立資料集](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/datasets/overview.md.txt)。您必須在相同區域中建立資料集與用於訓練的訓練管道。您必須使用支援 `Dataset` 資源的[區域](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/locations#feature-availability)。

## 從訓練應用程式存取資料集

> [!NOTE]
> 如要查看使用環境變數存取資料集，做為更完整工作流程一部分的範例，請在下列其中一個環境中執行「：追蹤自訂訓練工作的參數與指標」筆記本：
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-logo-32px.png)Open in Colab](https://colab.research.google.com/github/GoogleCloudPlatform/vertex-ai-samples/blob/main/notebooks/official/ml_metadata/sdk-metric-parameter-tracking-for-custom-jobs.ipynb)
>
>
> \|
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-enterprise-logo-32px.png)Open in Colab Enterprise](https://console.cloud.google.com/agent-platform/colab/import/https%3A%2F%2Fraw.githubusercontent.com%2FGoogleCloudPlatform%2Fvertex-ai-samples%2Fmain%2Fnotebooks%2Fofficial%2Fml_metadata%2Fsdk-metric-parameter-tracking-for-custom-jobs.ipynb)
>
>
> \|
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/vertex-ai-workbench-logo-32px.png)Open
> in Agent Platform Workbench](https://console.cloud.google.com/agent-platform/workbench/deploy-notebook?download_url=https://raw.githubusercontent.com/GoogleCloudPlatform/vertex-ai-samples/main/notebooks/official/ml_metadata/sdk-metric-parameter-tracking-for-custom-jobs.ipynb)
>
>
> \|
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/github-logo-32px.png)View on GitHub](https://github.com/GoogleCloudPlatform/vertex-ai-samples/blob/main/notebooks/official/ml_metadata/sdk-metric-parameter-tracking-for-custom-jobs.ipynb)

當您[建立 serverless_training 訓練管道](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/create-training-pipeline.md.txt)時，可以指定您的訓練應用程式使用 Agent Platform 資料集。

執行階段，Agent Platform 會在您的訓練容器中設定下列環境變數，將資料集的相關中繼資料傳遞給您的訓練應用程式。

- `AIP_DATA_FORMAT`：匯出資料集所用的格式。可能的值包括：`jsonl`、`csv` 或 `bigquery`。
- `AIP_TRAINING_DATA_URI`：訓練資料的 BigQuery URI，或訓練資料檔案的 Cloud Storage URI。
- `AIP_VALIDATION_DATA_URI`：驗證資料的 BigQuery URI，或驗證資料檔案的 Cloud Storage URI。
- `AIP_TEST_DATA_URI`：測試資料的 BigQuery URI，或測試資料檔案的 Cloud Storage URI。

如果資料集的 `AIP_DATA_FORMAT` 為 `jsonl` 或 `csv`，資料 URI 值會參照 Cloud Storage URI，例如 `gs://bucket_name/path/training-*`。為讓每個資料檔案保持相對較小，Agent Platform 會將您的資料集分割為多個檔案。由於訓練、驗證或測試資料可能會分割為多個檔案，因此 URI 會以萬用字元格式提供。

[進一步瞭解如何使用 Cloud Storage 程式碼範例下載物件](https://docs.cloud.google.com/storage/docs/downloading-objects#code-samples)。

如果您的 `AIP_DATA_FORMAT` 為 `bigquery`，資料 URI 值會參照 BigQuery URI，例如 `bq://project.dataset.table`。

[進一步瞭解如何逐頁瀏覽 BigQuery 資料](https://docs.cloud.google.com/bigquery/docs/paging-results.md.txt)。

## 資料集格式

請參閱下列各節，進一步瞭解 Agent Platform 將資料集傳遞給訓練應用程式時如何格式化您的資料。

### 圖片資料集

圖片資料集會以 [JSON Lines](https://jsonlines.org/) 格式傳遞給您的訓練應用程式。請選取與您資料集目標對應的分頁，進一步瞭解 Agent Platform 如何格式化您的資料集。

### 單一標籤分類


Agent Platform 在匯出單一標籤圖片分類資料集時，會使用下列公開的結構描述。此結構描述規定了資料匯出檔案的格式。結構描述的結構遵循 [OpenAPI 結構描述](https://github.com/OAI/OpenAPI-Specification/blob/master/versions/3.0.2.md#schema)。

[gs://google-cloud-aiplatform/schema/dataset/ioformat/image_classification_single_label_io_format_1.0.0.yaml](https://storage.cloud.google.com/google-cloud-aiplatform/schema/dataset/ioformat/image_classification_single_label_io_format_1.0.0.yaml)

匯出資料集中的每個資料項目都使用下列格式。為便於閱讀，本範例包含分行。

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

**欄位說明**：

- `imageGcsUri`：這張圖片的 Cloud Storage URI。
- `annotationResourceLabels`：包含任意數量的鍵/值字串組合。Agent Platform 使用這個欄位指定標註集。
- `dataItemResourceLabels` - 包含任意數量的鍵/值字串組合。指定資料項目的機器學習用途，例如訓練、測試或驗證。

#### JSON Lines 範例

```
{"imageGcsUri": "gs://bucket/filename1.jpeg",  "classificationAnnotation": {"displayName": "daisy"}, "dataItemResourceLabels": {"aiplatform.googleapis.com/ml_use": "test"}}
{"imageGcsUri": "gs://bucket/filename2.gif",  "classificationAnnotation": {"displayName": "dandelion"}, "dataItemResourceLabels": {"aiplatform.googleapis.com/ml_use": "training"}}
{"imageGcsUri": "gs://bucket/filename3.png",  "classificationAnnotation": {"displayName": "roses"}, "dataItemResourceLabels": {"aiplatform.googleapis.com/ml_use": "training"}}
{"imageGcsUri": "gs://bucket/filename4.bmp",  "classificationAnnotation": {"displayName": "sunflowers"}, "dataItemResourceLabels": {"aiplatform.googleapis.com/ml_use": "training"}}
{"imageGcsUri": "gs://bucket/filename5.tiff",  "classificationAnnotation": {"displayName": "tulips"}, "dataItemResourceLabels": {"aiplatform.googleapis.com/ml_use": "validation"}}
...
```

### 多重標籤分類


Agent Platform 在匯出多重標籤圖片分類資料集時，會使用下列公開的結構描述。此結構描述規定了資料匯出檔案的格式。結構描述的結構遵循 [OpenAPI 結構描述](https://github.com/OAI/OpenAPI-Specification/blob/master/versions/3.0.2.md#schema)。

[gs://google-cloud-aiplatform/schema/dataset/ioformat/image_classification_multi_label_io_format_1.0.0.yaml](https://storage.cloud.google.com/google-cloud-aiplatform/schema/dataset/ioformat/image_classification_multi_label_io_format_1.0.0.yaml)

匯出資料集中的每個資料項目都使用下列格式。為便於閱讀，本範例包含分行。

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

**欄位說明**：

- `imageGcsUri`：這張圖片的 Cloud Storage URI。
- `annotationResourceLabels`：包含任意數量的鍵/值字串組合。Agent Platform 使用這個欄位指定標註集。
- `dataItemResourceLabels` - 包含任意數量的鍵/值字串組合。指定資料項目的機器學習用途，例如訓練、測試或驗證。

#### JSON Lines 範例

```
{"imageGcsUri": "gs://bucket/filename1.jpeg",  "classificationAnnotations": [{"displayName": "daisy"}, {"displayName": "full_shot"}], "dataItemResourceLabels": {"aiplatform.googleapis.com/ml_use": "test"}}
{"imageGcsUri": "gs://bucket/filename2.gif",  "classificationAnnotations": [{"displayName": "dandelion"}, {"displayName": "medium_shot"}], "dataItemResourceLabels": {"aiplatform.googleapis.com/ml_use": "training"}}
{"imageGcsUri": "gs://bucket/filename3.png",  "classificationAnnotations": [{"displayName": "roses"}, {"displayName": "extreme_closeup"}], "dataItemResourceLabels": {"aiplatform.googleapis.com/ml_use": "training"}}
{"imageGcsUri": "gs://bucket/filename4.bmp",  "classificationAnnotations": [{"displayName": "sunflowers"}, {"displayName": "closeup"}], "dataItemResourceLabels": {"aiplatform.googleapis.com/ml_use": "training"}}
{"imageGcsUri": "gs://bucket/filename5.tiff",  "classificationAnnotations": [{"displayName": "tulips"}, {"displayName": "extreme_closeup"}], "dataItemResourceLabels": {"aiplatform.googleapis.com/ml_use": "validation"}}
...
```

### 物件偵測


Agent Platform 在匯出物件偵測資料集時，會使用下列公開的結構描述。此結構描述規定了資料匯出檔案的格式。結構描述的結構遵循 [OpenAPI 結構描述](https://github.com/OAI/OpenAPI-Specification/blob/master/versions/3.0.2.md#schema)。

[gs://google-cloud-aiplatform/schema/dataset/ioformat/image_bounding_box_io_format_1.0.0.yaml](https://storage.cloud.google.com/google-cloud-aiplatform/schema/dataset/ioformat/image_bounding_box_io_format_1.0.0.yaml)

匯出資料集中的每個資料項目都使用下列格式。為便於閱讀，本範例包含分行。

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

- `imageGcsUri`：這張圖片的 Cloud Storage URI。
- `annotationResourceLabels`：包含任意數量的鍵/值字串組合。Agent Platform 使用這個欄位指定標註集。
- `dataItemResourceLabels` - 包含任意數量的鍵/值字串組合。指定資料項目的機器學習用途，例如訓練、測試或驗證。

#### JSON Lines 範例

```
{"imageGcsUri": "gs://bucket/filename1.jpeg", "boundingBoxAnnotations": [{"displayName": "Tomato", "xMin": "0.3", "yMin": "0.3", "xMax": "0.7", "yMax": "0.6"}], "dataItemResourceLabels": {"aiplatform.googleapis.com/ml_use": "test"}}
{"imageGcsUri": "gs://bucket/filename2.gif", "boundingBoxAnnotations": [{"displayName": "Tomato", "xMin": "0.8", "yMin": "0.2", "xMax": "1.0", "yMax": "0.4"},{"displayName": "Salad", "xMin": "0.0", "yMin": "0.0", "xMax": "1.0", "yMax": "1.0"}], "dataItemResourceLabels": {"aiplatform.googleapis.com/ml_use": "training"}}
{"imageGcsUri": "gs://bucket/filename3.png", "boundingBoxAnnotations": [{"displayName": "Baked goods", "xMin": "0.5", "yMin": "0.7", "xMax": "0.8", "yMax": "0.8"}], "dataItemResourceLabels": {"aiplatform.googleapis.com/ml_use": "training"}}
{"imageGcsUri": "gs://bucket/filename4.tiff", "boundingBoxAnnotations": [{"displayName": "Salad", "xMin": "0.1", "yMin": "0.2", "xMax": "0.8", "yMax": "0.9"}], "dataItemResourceLabels": {"aiplatform.googleapis.com/ml_use": "validation"}}
...
```

### 表格資料集

Agent Platform 會以 CSV 格式，或以 BigQuery 資料表或檢視表的 URI，將表格資料傳遞給您的訓練應用程式。如要進一步瞭解資料來源格式與需求，請參閱[準備匯入來源](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/datasets/overview.md.txt#tabular)。如要進一步瞭解資料集結構描述，請參閱 Google Cloud 控制台中的資料集。

### 文字資料集

文字資料集會以 JSON Lines 格式傳遞給您的訓練應用程式。請選取與您資料集目標對應的分頁，進一步瞭解 Agent Platform 如何格式化您的資料集。

### 單一標籤分類

Agent Platform 在匯出單一標籤文字分類資料集時，會使用下列公開的結構描述。此結構描述規定了資料匯出檔案的格式。結構描述的結構遵循 [OpenAPI 結構描述](https://github.com/OAI/OpenAPI-Specification/blob/master/versions/3.0.2.md#schema)。

[gs://google-cloud-aiplatform/schema/dataset/ioformat/text_classification_single_label_io_format_1.0.0.yaml](https://storage.cloud.google.com/google-cloud-aiplatform/schema/dataset/ioformat/text_classification_single_label_io_format_1.0.0.yaml)

匯出資料集中的每個資料項目都使用下列格式。為便於閱讀，本範例包含分行。

```
{
  "classificationAnnotation": {
    "displayName": "label"
  },
  "textContent": "inline_text",
  "dataItemResourceLabels": {
    "aiplatform.googleapis.com/ml_use": "training|test|validation"
  }
}
{
  "classificationAnnotation": {
    "displayName": "label2"
  },
  "textGcsUri": "gcs_uri_to_file",
  "dataItemResourceLabels": {
    "aiplatform.googleapis.com/ml_use": "training|test|validation"
  }
}
```

### 多重標籤分類

Agent Platform 在匯出多重標籤文字分類資料集時，會使用下列公開的結構描述。此結構描述規定了資料匯出檔案的格式。結構描述的結構遵循 [OpenAPI 結構描述](https://github.com/OAI/OpenAPI-Specification/blob/master/versions/3.0.2.md#schema)。

[gs://google-cloud-aiplatform/schema/dataset/ioformat/text_classification_multi_label_io_format_1.0.0.yaml](https://storage.cloud.google.com/google-cloud-aiplatform/schema/dataset/ioformat/text_classification_multi_label_io_format_1.0.0.yaml)

匯出資料集中的每個資料項目都使用下列格式。為便於閱讀，本範例包含分行。

```
{
  "classificationAnnotations": [{
    "displayName": "label1"
    },{
    "displayName": "label2"
  }],
  "textGcsUri": "gcs_uri_to_file",
  "dataItemResourceLabels": {
    "aiplatform.googleapis.com/ml_use": "training|test|validation"
  }
}
{
  "classificationAnnotations": [{
    "displayName": "label2"
    },{
    "displayName": "label3"
  }],
  "textContent": "inline_text",
  "dataItemResourceLabels": {
    "aiplatform.googleapis.com/ml_use": "training|test|validation"
  }
}
```

### 實體擷取

Agent Platform 在匯出實體擷取資料集時，會使用下列公開的結構描述。此結構描述規定了資料匯出檔案的格式。結構描述的結構遵循 [OpenAPI 結構描述](https://github.com/OAI/OpenAPI-Specification/blob/master/versions/3.0.2.md#schema)。

[gs://google-cloud-aiplatform/schema/dataset/ioformat/text_extraction_io_format_1.0.0.yaml](https://storage.cloud.google.com/google-cloud-aiplatform/schema/dataset/ioformat/text_extraction_io_format_1.0.0.yaml).

匯出資料集中的每個資料項目都使用下列格式。為便於閱讀，本範例包含分行。

```
{
    "textSegmentAnnotations": [
      {
        "startOffset":number,
        "endOffset":number,
        "displayName": "label"
      },
      ...
    ],
    "textContent": "inline_text",
    "dataItemResourceLabels": {
      "aiplatform.googleapis.com/ml_use": "training|test|validation"
    }
}
{
    "textSegmentAnnotations": [
      {
        "startOffset":number,
        "endOffset":number,
        "displayName": "label"
      },
      ...
    ],
    "textGcsUri": "gcs_uri_to_file",
    "dataItemResourceLabels": {
      "aiplatform.googleapis.com/ml_use": "training|test|validation"
    }
}
```

### 情感分析

Agent Platform 在匯出情感分析資料集時，會使用下列公開的結構描述。此結構描述規定了資料匯出檔案的格式。結構描述的結構遵循 [OpenAPI 結構描述](https://github.com/OAI/OpenAPI-Specification/blob/master/versions/3.0.2.md#schema)。

[gs://google-cloud-aiplatform/schema/trainingjob/definition/automl_text_sentiment_1.0.0.yaml](https://storage.cloud.google.com/google-cloud-aiplatform/schema/dataset/ioformat/automl_text_sentiment_1.0.0.yaml)

匯出資料集中的每個資料項目都使用下列格式。為便於閱讀，本範例包含分行。

```
{
  "sentimentAnnotation": {
    "sentiment": number,
    "sentimentMax": number
  },
  "textContent": "inline_text",
  "dataItemResourceLabels": {
    "aiplatform.googleapis.com/ml_use": "training|test|validation"
  }
}
{
  "sentimentAnnotation": {
    "sentiment": number,
    "sentimentMax": number
  },
  "textGcsUri": "gcs_uri_to_file",
  "dataItemResourceLabels": {
    "aiplatform.googleapis.com/ml_use": "training|test|validation"
  }
}
```

### 影片資料集

影片資料集會以 JSON Lines 格式傳遞給您的訓練應用程式。請選取與您資料集目標對應的分頁，進一步瞭解 Agent Platform 如何格式化您的資料集。

### 動作辨識

Agent Platform 在匯出動作辨識資料集時，會使用下列公開的結構描述。此結構描述規定了資料匯出檔案的格式。結構描述的結構遵循 [OpenAPI 結構描述](https://github.com/OAI/OpenAPI-Specification/blob/master/versions/3.0.2.md#schema)。

[gs://google-cloud-aiplatform/schema/dataset/ioformat/video_action_recognition_io_format_1.0.0.yaml](https://storage.cloud.google.com/google-cloud-aiplatform/schema/dataset/ioformat/video_action_recognition_io_format_1.0.0.yaml)

匯出資料集中的每個資料項目都使用下列格式。為便於閱讀，本範例包含分行。

```
{
  "videoGcsUri': "gs://bucket/filename.ext",
  "timeSegments": [{
    "startTime": "start_time_of_fully_annotated_segment",
    "endTime": "end_time_of_segment"}],
  "timeSegmentAnnotations": [{
    "displayName": "LABEL",
    "startTime": "start_time_of_segment",
    "endTime": "end_time_of_segment"
  }],
  "dataItemResourceLabels": {
    "ml_use": "train|test"
  }
}
```

注意：此處的時間區段是用來計算動作的時間戳記。`timeSegmentAnnotations` 的 `startTime` 與 `endTime` 可以相等，對應於動作的關鍵影格。

#### JSON Lines 範例

```
{"videoGcsUri": "gs://demo/video1.mp4", "timeSegmentAnnotations": [{"displayName": "cartwheel", "startTime": "1.0s", "endTime": "12.0s"}], "dataItemResourceLabels": {"ml_use": "training"}}
{"videoGcsUri": "gs://demo/video2.mp4", "timeSegmentAnnotations": [{"displayName": "swing", "startTime": "4.0s", "endTime": "9.0s"}], "dataItemResourceLabels": {"ml_use": "test"}}
...
```

### 分類

Agent Platform 在匯出分類資料集時，會使用下列公開的結構描述。此結構描述規定了資料匯出檔案的格式。結構描述的結構遵循 [OpenAPI 結構描述](https://github.com/OAI/OpenAPI-Specification/blob/master/versions/3.0.2.md#schema)。

[gs://google-cloud-aiplatform/schema/dataset/ioformat/video_classification_io_format_1.0.0.yaml](https://storage.cloud.google.com/google-cloud-aiplatform/schema/dataset/ioformat/video_classification_io_format_1.0.0.yaml)

匯出資料集中的每個資料項目都使用下列格式。為便於閱讀，本範例包含分行。

```
{
	"videoGcsUri": "gs://bucket/filename.ext",
	"timeSegmentAnnotations": [{
		"displayName": "LABEL",
		"startTime": "start_time_of_segment",
		"endTime": "end_time_of_segment"
	}],
	"dataItemResourceLabels": {
		"aiplatform.googleapis.com/ml_use": "train|test"
	}
}
```

#### JSON Lines 範例 - 影片分類：

```
{"videoGcsUri": "gs://demo/video1.mp4", "timeSegmentAnnotations": [{"displayName": "cartwheel", "startTime": "1.0s", "endTime": "12.0s"}], "dataItemResourceLabels": {"aiplatform.googleapis.com/ml_use": "training"}}
{"videoGcsUri": "gs://demo/video2.mp4", "timeSegmentAnnotations": [{"displayName": "swing", "startTime": "4.0s", "endTime": "9.0s"}], "dataItemResourceLabels": {"aiplatform.googleapis.com/ml_use": "test"}}
...
```

### 物件追蹤

Agent Platform 在匯出物件追蹤資料集時，會使用下列公開的結構描述。此結構描述規定了資料匯出檔案的格式。結構描述的結構遵循 [OpenAPI 結構描述](https://github.com/OAI/OpenAPI-Specification/blob/master/versions/3.0.2.md#schema)。

[gs://google-cloud-aiplatform/schema/dataset/ioformat/object_tracking_io_format_1.0.0.yaml](https://storage.cloud.google.com/google-cloud-aiplatform/schema/dataset/ioformat/video_object_tracking_io_format_1.0.0.yaml)

匯出資料集中的每個資料項目都使用下列格式。為便於閱讀，本範例包含分行。

```
{
	"videoGcsUri": "gs://bucket/filename.ext",
	"TemporalBoundingBoxAnnotations": [{
		"displayName": "LABEL",
		"xMin": "leftmost_coordinate_of_the_bounding box",
		"xMax": "rightmost_coordinate_of_the_bounding box",
		"yMin": "topmost_coordinate_of_the_bounding box",
		"yMax": "bottommost_coordinate_of_the_bounding box",
		"timeOffset": "timeframe_object-detected"
                "instanceId": "instance_of_object
                "annotationResourceLabels": "resource_labels"
	}],
	"dataItemResourceLabels": {
		"aiplatform.googleapis.com/ml_use": "train|test"
	}
}
```

#### JSON Lines 範例

```
{'videoGcsUri': 'gs://demo-data/video1.mp4', 'temporal_bounding_box_annotations': [{'displayName': 'horse', 'instance_id': '-1', 'time_offset': '4.000000s', 'xMin': '0.668912', 'yMin': '0.560642', 'xMax': '1.000000', 'yMax': '1.000000'}], "dataItemResourceLabels": {"aiplatform.googleapis.com/ml_use": "training"}}
{'videoGcsUri': 'gs://demo-data/video2.mp4', 'temporal_bounding_box_annotations': [{'displayName': 'horse', 'instance_id': '-1', 'time_offset': '71.000000s', 'xMin': '0.679056', 'yMin': '0.070957', 'xMax': '0.801716', 'yMax': '0.290358'}], "dataItemResourceLabels": {"aiplatform.googleapis.com/ml_use": "test"}}
...
```

## 後續步驟

- 瞭解如何[透過建立訓練管道，在 serverless_training 中使用受管理資料集](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/create-training-pipeline)。
