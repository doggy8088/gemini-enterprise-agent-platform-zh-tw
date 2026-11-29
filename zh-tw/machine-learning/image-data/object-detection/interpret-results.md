---
title: "解讀結果"
original_title: "Interpret results"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/image-data/object-detection/interpret-results"
lastmod: "2026-11-20T00:25:38+00:00"
---

請求預測之後，Gemini Enterprise Agent Platform 會依據模型的目標回傳結果。AutoML 影像物件偵測預測回應會回傳影像中找到的所有物件。每個找到的物件都有一個標註（標籤與正規化邊界框）以及對應的信賴度分數。邊界框的寫法如下：

<br />

<br />


`
"bboxes": [
[xMin, xMax, yMin, yMax],
...]
`
其中 `xMin, xMax` 分別是 x 的最小值與最大值，`
yMin, yMax` 則分別是 y 的最小值與最大值。

<br />

<br />

#### 批次預測輸出範例

批次 AutoML 影像物件偵測預測回應會以 JSON Lines 檔案的形式儲存在 Cloud Storage 儲存桶中。JSON Lines 檔案的每一行包含在單一影像檔案中找到的所有物件。每個找到的物件都有一個標註（標籤與正規化邊界框）以及對應的信賴度分數。

> [!NOTE]
> **注意：座標值為零時會省略。**當 API 偵測到座標（「x」或「y」）值為 0 時，***該座標會在 JSON 回應中省略***。因此，涵蓋整張影像的邊界多邊形回應會是   
> **\[{},{"x": 1,"y": 1}\]**。詳情請參閱 [Method: projects.locations.models.predict](https://cloud.google.com/automl/docs/reference/rest/v1/projects.locations.models/predict#boundingpoly)。


> [!NOTE]
> **注意**：以下的 JSON Lines 範例為了方便閱讀而加入了換行。在您的 JSON Lines 檔案中，換行只會出現在每個 JSON 物件之後。

<br />


**重要事項：**邊界框的指定方式如下：


`
"bboxes": [
[xMin, xMax, yMin, yMax],
...]
`
其中 `xMin` 與 `xMax` 分別是 x 的最小值與最大值，`
yMin` 與 `yMax` 則分別是 y 的最小值與最大值。

<br />

```
{
  "instance": {"content": "gs://bucket/image.jpg", "mimeType": "image/jpeg"},
  "prediction": {
    "ids": [1, 2],
    "displayNames": ["cat", "dog"],
    "bboxes":  [
      [0.1, 0.2, 0.3, 0.4],
      [0.2, 0.3, 0.4, 0.5]
    ],
    "confidences": [0.7, 0.5]
  }
}
```
