---
title: "繼續批次工作"
original_title: "Resume Job"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/batch-inference/resume-job"
lastmod: "2026-11-20T00:25:30+00:00"
---

如果 Agent Platform 批次推論工作失敗、遭到取消或
過期，您可以建立新的批次工作來繼續它。新工作
只會處理前一個工作中未完成或失敗的請求，
並將新結果與先前已完成的請求結果合併。
舉例來說，如果未完成的批次工作已完成 90%，新工作會處理
其餘 10% 的請求。

如要繼續批次工作，請建立新的批次工作，並將
[Cloud Storage 檔案](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/batch-inference/new-job-from-cloud-storage.md.txt)
或 [BigQuery 資料表輸出](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/batch-inference/new-job-from-bigquery.md.txt)
做為新工作的輸入。

> [!NOTE]
> **注意：**在極少數情況下，如果使用者在繼續工作之前修改了工作的輸出檔案，系統會從修改後的輸出檔案繼續。系統不會驗證輸出檔案是否曾被修改。

## 後續步驟

- 瞭解詳情：[從 Cloud Storage 進行批次推論](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/batch-inference/new-job-from-cloud-storage.md.txt)。
- 瞭解詳情：[BigQuery 批次推論](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/batch-inference/new-job-from-bigquery.md.txt)。
