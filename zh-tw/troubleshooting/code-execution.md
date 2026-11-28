---
title: "程式碼執行"
original_title: "Code Execution"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/troubleshooting/code-execution"
lastmod: "2026-11-20T00:25:16+00:00"
---

> [!WARNING]
>
> **Preview**
>
>
> This feature is
>
> subject to the "Pre-GA Offerings Terms" in the General Service Terms section of the
> [Service Specific
> Terms](https://docs.cloud.google.com/terms/service-terms#1).
>
> Pre-GA features are available "as is" and might have limited support.
>
> For more information, see the
> [launch stage descriptions](https://cloud.google.com/products/#product-launch-stages).

本文件說明在隔離的沙箱環境中執行程式碼時，常見問題的描述與解決方法，包括沙箱建立失敗、執行逾時，以及檔案 I/O 問題的協助資訊。

## 沙箱建立問題

- **權限錯誤：** 如果您在建立沙箱時遇到錯誤，請確認您的 Google Cloud 專案已具備 Agent Platform User（`roles/aiplatform.user`）Identity and Access Management (IAM) 角色。

- **專案 ID 或位置無效：** 請確認程式碼中使用的 `PROJECT_ID` 與 `LOCATION` 變數正確且受支援。如需支援區域清單，請參閱[支援區域](https://docs.cloud.google.com/gemini-enterprise-agent-platform/resources/agent-locations.md.txt)。

- **Agent Engine 尚未建立：** 建立沙箱之前，請先確認 Agent Platform 執行個體已成功建立。`agent_engine.create()` 方法必須無錯誤地完成。

## 程式碼執行問題

- **程式碼錯誤：** 請檢視 `execute_code` 回應中的 `stderr` 輸出，找出程式碼中的語法錯誤、執行階段例外狀況或邏輯缺陷。

- **檔案 I/O 問題：**

  - **找不到檔案：** 請確認 `input_data` 的 `files` 陣列中指定的任何輸入檔案，都已在程式碼中正確參照。您的程式碼會在與這些檔案相同的資料夾中執行，無法存取其他資料夾。

  - **未產生輸出檔案：** 請檢查程式碼是否寫入預期的輸出檔名，以及是否有錯誤導致檔案無法建立或寫入。

  - **大小限制：** 檔案有 100MB 的大小限制。

- **狀態持續保存：** 如果您的程式碼仰賴先前的狀態，請確認後續呼叫使用相同的 `sandbox_name`。同時，請確認沙箱尚未到期。

- **逾時：** 程式碼執行會在 300 秒後逾時。建議您最佳化程式碼的效能，或將複雜工作拆分為較小、較易管理的步驟。

## 沙箱管理與清理

- **刪除時找不到沙箱：** 如果您無法刪除沙箱，請確認所使用的 `sandbox_name` 正確，且該沙箱仍然存在。

- **刪除時找不到 Agent Engine：** 與沙箱類似，嘗試刪除 Agent Platform 執行個體時，請確認 `agent_engine_name`。

- **資源配額：** 如果您建立了大量沙箱或頻繁執行程式碼，可能會遇到資源配額限制。請檢查專案中 Agent Platform 服務的配額，必要時申請提高。如需 Agent Engine 配額清單，請參閱[配額](https://docs.cloud.google.com/gemini-enterprise-agent-platform/resources/agent-quotas.md.txt)。
