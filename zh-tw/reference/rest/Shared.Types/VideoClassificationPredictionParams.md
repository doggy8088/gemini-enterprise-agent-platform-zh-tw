---
title: "VideoClassificationPredictionParams"
original_title: "VideoClassificationPredictionParams"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/VideoClassificationPredictionParams"
lastmod: "2026-06-09T17:56:40+00:00"
---

# VideoClassificationPredictionParams

影片分類的預測模型參數。
欄位 `confidenceThreshold` `number` 模型僅會傳回信心分數至少達到此值的預測。預設值為 0.0
`maxPredictions` `integer` 模型每個執行個體最多只會依信心分數傳回這麼多筆排名靠前的預測。若此數字非常大，模型可能會傳回較少的預測。預設值為 10,000。
`segmentClassification` `boolean` 設為 true 可請求區段層級分類。Agent Platform 會針對使用者在輸入執行個體中指定的影片整個時間區段，傳回標籤及其信心分數。預設值為 true
`shotClassification` `boolean` 設為 true 可請求鏡頭層級分類。Agent Platform 會判斷使用者在輸入執行個體中指定的影片整個時間區段內，每個鏡頭的邊界。接著，Agent Platform 會針對每個偵測到的鏡頭，傳回標籤及其信心分數，以及鏡頭的開始與結束時間。警告：此分類類型未進行模型評估，其品質取決於訓練資料，且未提供任何指標來說明該品質。預設值為 false
`oneSecIntervalClassification` `boolean` 設為 true 可請求以一秒為間隔對影片進行分類。Agent Platform 會針對使用者在輸入執行個體中指定的影片整個時間區段的每一秒，傳回標籤及其信心分數警告：此分類類型未進行模型評估，其品質取決於訓練資料，且未提供任何指標來說明該品質。預設值為 false

| JSON 表示法 |
|---|
| ``` { "confidenceThreshold": number, "maxPredictions": integer, "segmentClassification": boolean, "shotClassification": boolean, "oneSecIntervalClassification": boolean } ``` |
