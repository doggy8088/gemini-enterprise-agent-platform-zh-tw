---
title: "恢復批次預測"
original_title: "Batch Prediction Resume"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/batch-prediction-resume"
lastmod: "2026-05-28T16:42:57+00:00"
---

如果 Agent Platform 批次推論作業失敗、被取消或到期，您可以建立新的批次作業來恢復它。新作業只會處理前一個作業中未完成或失敗的請求，並將新結果與先前已完成請求的結果合併。例如，如果未完成的批次作業已完成 90%，新作業只會處理剩餘 10% 的請求。

如要恢復批次作業，請建立新的批次作業，並將 [Cloud Storage 檔案](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/batch-prediction-from-cloud-storage)或 [BigQuery 資料表輸出](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/batch-prediction-from-bigquery)作為新作業的輸入。

> [!NOTE]
> **注意：** 在少數情況下，使用者在恢復作業前修改了作業的輸出檔案，系統會從修改後的輸出檔案繼續執行。系統不會驗證輸出檔案是否曾被修改。

## 後續步驟

- 進一步瞭解[從 Cloud Storage 進行批次推論](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/batch-prediction-from-cloud-storage)。
- 進一步瞭解[BigQuery 的批次推論](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/batch-prediction-from-bigquery)。
