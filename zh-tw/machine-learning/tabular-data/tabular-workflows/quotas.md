---
title: "表格工作流程的配額"
original_title: "Quotas"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tabular-data/tabular-workflows/quotas"
lastmod: "2026-11-20T00:25:24+00:00"
---

如果在執行端到端 AutoML 表格工作流程時收到與配額相關的錯誤，請申請提高配額。詳情請參閱[查看及管理配額](https://docs.cloud.google.com/docs/quotas/view-manage.md.txt)。

<br />

下表列出我們建議的配額值。建議您將配額值設定為並行訓練工作數量（`num_concurrent_pipeline`）與所請求區域中 CPU 數量的函數。建議值僅在您使用工作流程的預設 Compute Engine 資源設定時才適用。

| 服務 | 配額 | 建議值 |
|---|---|---|
| Compute Engine API | CPU | `num_concurrent_pipeline` x 440 個 CPU |
| Compute Engine API | 標準永久磁碟 (GB) | `num_concurrent_pipeline` x 5TB 永久磁碟 |
| Agent Platform API | 每個區域 N1/E2 機器類型的受限映像檔訓練 CPU | `num_concurrent_pipeline` x 440 個 CPU |
| Agent Platform API | 每個區域受限映像檔訓練的永久磁碟 SSD 儲存空間總量 (GB) | `num_concurrent_pipeline` x 8TB 永久磁碟 |
| Agent Platform API | 每個區域每分鐘資源管理 (CRUD) 請求 | `num_concurrent_pipeline` x 150 |
| Agent Platform API | 每個區域每分鐘工作或 LRO 提交請求 | `num_concurrent_pipeline` x 6 |

## 後續步驟

- [使用端到端 AutoML 訓練模型](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tabular-data/tabular-workflows/e2e-automl-train.md.txt)。
