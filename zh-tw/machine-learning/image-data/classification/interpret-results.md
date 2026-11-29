---
title: "解讀結果"
original_title: "Interpret results"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/image-data/classification/interpret-results"
lastmod: "2026-11-20T00:25:09+00:00"
---

請求預測之後，Gemini Enterprise Agent Platform 會依據模型的目標回傳結果。AutoML 單一標籤影像分類預測會回傳單一標籤類別及其對應的信賴度分數。多標籤分類預測則會回傳多個標籤類別及其對應的信賴度分數。

<br />


信賴度分數表示模型將每個類別或標籤與測試項目建立關聯的強度。數字越高，模型認為該標籤應套用至該項目的信心就越高。您可以自行決定，要接受模型結果所需的信賴度分數門檻。

<br />

#### 分數門檻滑桿


在 Google Cloud 主控台中，Gemini Enterprise Agent Platform 提供一個滑桿，可用來調整所有類別或標籤，或是個別類別或標籤的信賴度門檻。這個滑桿位於模型詳細資訊頁面的 **評估** 分頁中。信賴度門檻是指模型將類別或標籤指派給測試項目時，必須達到的信賴度水準。調整門檻時，您可以看到模型的精確率與召回率如何變化。門檻越高，通常精確率越高、召回率越低。

<br />

#### 批次預測輸出範例

批次 AutoML 影像分類預測輸出會以 [JSON Lines](https://jsonlines.org/) 檔案的形式儲存在 Cloud Storage 儲存桶中。JSON Lines 檔案的每一行包含單一影像檔案的所有註解（標籤）類別及其對應的信賴度分數。


> [!NOTE]
> **注意**：以下的 JSON Lines 範例為了方便閱讀而加入了換行。在您的 JSON Lines 檔案中，換行只會出現在每個 JSON 物件之後。

<br />


```
{
  "instance": {"content": "gs://bucket/image.jpg", "mimeType": "image/jpeg"},
  "prediction": {
    "ids": [1, 2],
    "displayNames": ["cat", "dog"],
    "confidences": [0.7, 0.5]
  }
}
```
