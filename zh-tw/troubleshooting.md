---
title: "疑難排解"
original_title: "Troubleshooting"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/troubleshooting"
lastmod: "2026-12-04T21:36:48+00:00"
---

本頁是 Gemini Enterprise Agent Platform 疑難排解的起點。您可以在此[診斷錯誤](https://docs.cloud.google.com/gemini-enterprise-agent-platform/troubleshooting.md.txt#diagnose)、[查詢特定錯誤](https://docs.cloud.google.com/gemini-enterprise-agent-platform/troubleshooting.md.txt#error-catalog)、[找到適合您工作的指南](https://docs.cloud.google.com/gemini-enterprise-agent-platform/troubleshooting.md.txt#guides)，或[取得支援](https://docs.cloud.google.com/gemini-enterprise-agent-platform/troubleshooting#get-support)。

## 診斷錯誤

在尋找具體修正方式之前，請先收集以下資訊：

### 閱讀錯誤訊息

記下狀態碼（例如 `400` 或 `429`）以及確切的訊息文字。您可以在[錯誤目錄](https://docs.cloud.google.com/gemini-enterprise-agent-platform/troubleshooting.md.txt#error-catalog)中查詢這兩項資訊。

如果錯誤訊息中包含機器可讀的原因、文件連結或預先篩選的記錄檢視，您也可以藉此辨識具體的失敗原因。

### 尋找記錄

若要搜尋並篩選代理程式錯誤記錄，請[使用 Logs Explorer](https://docs.cloud.google.com/logging/docs/view/logs-explorer-interface.md.txt)，將**資源類型**設為 **Vertex AI Reasoning Engine**，並選取對應的**資源容器**值（您的專案編號）與 **Reasoning Engine ID** 值。

### 檢查配額與服務健康狀態

間歇出現的錯誤，或在您未做任何變更的情況下開始發生的錯誤，往往是配額或進行中的事件所致：

- 將您的用量與[配額與系統限制](https://docs.cloud.google.com/gemini-enterprise-agent-platform/resources/agent-quotas)進行比較。
- 在 [Google Cloud Service Health](https://status.cloud.google.com/) 查看您所在區域是否有進行中的事件。

## 錯誤目錄

在下表中找到您收到的錯誤。具有狀態碼的錯誤會先依數字順序列出，其餘錯誤則依字母順序排列。如果您的錯誤未列於表中，請使用您當時要完成之工作的[疑難排解指南](https://docs.cloud.google.com/gemini-enterprise-agent-platform/troubleshooting.md.txt#guides)。

| 狀態碼或訊息 | 解決方式 |
|---|---|
| `400`, `FAILED_PRECONDITION`, `REASONING_ENGINE_A2A_NOT_CONFIGURED` | [未定義 A2A 方法](https://docs.cloud.google.com/gemini-enterprise-agent-platform/troubleshooting/agent-usage.md.txt#a2a-not-configured) |
| `400`, `FAILED_PRECONDITION`, `REASONING_ENGINE_AGENT_TIMEOUT` | [代理程式未及時完成回應](https://docs.cloud.google.com/gemini-enterprise-agent-platform/troubleshooting/agent-usage.md.txt#agent-timeout) |
| `400`, `FAILED_PRECONDITION`, `REASONING_ENGINE_AGENT_UNAVAILABLE` | [代理程式無法回應](https://docs.cloud.google.com/gemini-enterprise-agent-platform/troubleshooting/agent-usage.md.txt#agent-unavailable) |
| `400`, `FAILED_PRECONDITION`, `REASONING_ENGINE_NO_RUNNING_INSTANCES` | [代理程式沒有執行中的執行個體](https://docs.cloud.google.com/gemini-enterprise-agent-platform/troubleshooting/agent-usage.md.txt#no-running-instances) |
| `400`, `FAILED_PRECONDITION`, `REASONING_ENGINE_PSC_INTERFACE_AGENT_GATEWAY_CONFLICT` | [Private Service Connect 介面與 Agent Gateway 衝突](https://docs.cloud.google.com/gemini-enterprise-agent-platform/troubleshooting/agent-deployment.md.txt#psc-interface-agent-gateway-conflict) |
| `400`, `FAILED_PRECONDITION`, `REASONING_ENGINE_PSC_INTERFACE_SERVICE_AGENT_NOT_FOUND` | [網路連接專案缺少 Agent Platform Service Agent](https://docs.cloud.google.com/gemini-enterprise-agent-platform/troubleshooting/agent-deployment.md.txt#psc-interface-service-agent-not-found) |
| `400`, `FAILED_PRECONDITION`, `REASONING_ENGINE_REQUEST_TOO_LARGE` | [請求酬載過大](https://docs.cloud.google.com/gemini-enterprise-agent-platform/troubleshooting/agent-usage.md.txt#request-too-large) |
| `400`, `INVALID_ARGUMENT`, `REASONING_ENGINE_BUILD_FAILED` | [容器映像建置失敗](https://docs.cloud.google.com/gemini-enterprise-agent-platform/troubleshooting/agent-deployment.md.txt#build-failed) |
| `400`, `INVALID_ARGUMENT`, `REASONING_ENGINE_CONTAINER_FAILED_TO_START` | [容器無法啟動](https://docs.cloud.google.com/gemini-enterprise-agent-platform/troubleshooting/agent-deployment.md.txt#container-failed-to-start) |
| `400`, `INVALID_ARGUMENT`, `REASONING_ENGINE_SECRET_ACCESS_DENIED`, `referenced by spec.deployment_spec.secret_env` | [Secret Manager 存取錯誤](https://docs.cloud.google.com/gemini-enterprise-agent-platform/troubleshooting/agent-deployment.md.txt#secret-access-errors) |
| `InvalidArgument: 400 Provided filter is not valid` | [篩選代理程式清單時發生錯誤](https://docs.cloud.google.com/gemini-enterprise-agent-platform/troubleshooting/managing-deployed-agents.md.txt#filter-agents-errors) |
| `401` `Context-Aware Access requirements are not met`, `401` `Request had invalid authentication credentials` | [401 授權錯誤](https://docs.cloud.google.com/gemini-enterprise-agent-platform/troubleshooting/runtime-setup.md.txt#401-errors) |
| 對外請求出現 `403 Forbidden` | [403 Forbidden 錯誤](https://docs.cloud.google.com/gemini-enterprise-agent-platform/troubleshooting/troubleshoot-agent-gateway.md.txt#confirm-egress-error) |
| `403`, `PERMISSION_DENIED`, `REASONING_ENGINE_NOT_ACTIVE` | [代理程式未啟用](https://docs.cloud.google.com/gemini-enterprise-agent-platform/troubleshooting/agent-usage.md.txt#agent-not-active) |
| `404`, `NOT_FOUND`, `REASONING_ENGINE_NOT_FOUND` | [找不到代理程式](https://docs.cloud.google.com/gemini-enterprise-agent-platform/troubleshooting/agent-usage.md.txt#agent-not-found) |
| `NotFound: 404 Can not copy from "gs://..."` | [Cloud Storage 值區子目錄尚未建立](https://docs.cloud.google.com/gemini-enterprise-agent-platform/troubleshooting/agent-deployment.md.txt#storage-bucket-subdirectory-errors) |
| `409`, `ABORTED`, `REASONING_ENGINE_AGENT_GATEWAY_CONCURRENT_PROVISION_ABORTED` | [Agent Gateway 繫結已中止](https://docs.cloud.google.com/gemini-enterprise-agent-platform/troubleshooting/agent-deployment.md.txt#agent-gateway-concurrent-provision-aborted) |
| `413`, `Request Entity Too Large`, `Request payload exceeds the 32 MiB maximum` | [請求酬載過大](https://docs.cloud.google.com/gemini-enterprise-agent-platform/troubleshooting/agent-usage.md.txt#request-too-large) |
| `429`, `RESOURCE_EXHAUSTED` | [超過 API 速率限制或配額](https://docs.cloud.google.com/gemini-enterprise-agent-platform/troubleshooting/agent-deployment.md.txt#error-429) |
| `429`, `RESOURCE_EXHAUSTED`, `at capacity` | [區域暫時容量已滿](https://docs.cloud.google.com/gemini-enterprise-agent-platform/troubleshooting/agent-deployment.md.txt#region-capacity) |
| `429`, `RESOURCE_EXHAUSTED`, `max_instances` | [執行個體數量上限超過區域限制](https://docs.cloud.google.com/gemini-enterprise-agent-platform/troubleshooting/agent-deployment.md.txt#max-instances-limit) |
| `429`, `RESOURCE_EXHAUSTED`, `REASONING_ENGINE_AGENT_GATEWAY_LOOKUP_THROTTLED` | [Agent Gateway 查詢遭到節流](https://docs.cloud.google.com/gemini-enterprise-agent-platform/troubleshooting/agent-deployment.md.txt#agent-gateway-lookup-throttled) |
| 預建範本傳回 `500` 內部伺服器錯誤 | [預建範本錯誤](https://docs.cloud.google.com/gemini-enterprise-agent-platform/troubleshooting/agent-deployment.md.txt#prebuilt-template-errors) |
| `500`, `INTERNAL`, `REASONING_ENGINE_INTERNAL_TIMEOUT` | [呼叫代理程式時發生內部逾時](https://docs.cloud.google.com/gemini-enterprise-agent-platform/troubleshooting/agent-usage.md.txt#internal-timeout) |
| `500`, `INTERNAL`, `REASONING_ENGINE_PROVISIONING_FAILED` | [環境佈建失敗](https://docs.cloud.google.com/gemini-enterprise-agent-platform/troubleshooting/agent-deployment.md.txt#provisioning-failed) |
| `503`, `UNAVAILABLE`, `REASONING_ENGINE_AGENT_GATEWAY_PROVISION_UNAVAILABLE` | [Agent Gateway 繫結暫時無法使用](https://docs.cloud.google.com/gemini-enterprise-agent-platform/troubleshooting/agent-deployment.md.txt#agent-gateway-provision-unavailable) |
| `504`, `DEADLINE_EXCEEDED`, `REASONING_ENGINE_AGENT_GATEWAY_PROVISION_TIMEOUT` | [Agent Gateway 繫結逾時](https://docs.cloud.google.com/gemini-enterprise-agent-platform/troubleshooting/agent-deployment.md.txt#agent-gateway-provision-timeout) |
| `504`, `DEADLINE_EXCEEDED`, `REASONING_ENGINE_BUILD_TIMEOUT` | [容器映像建置逾時](https://docs.cloud.google.com/gemini-enterprise-agent-platform/troubleshooting/agent-deployment.md.txt#build-timeout) |
| `504`, `DEADLINE_EXCEEDED`, `REASONING_ENGINE_CONTAINER_START_TIMEOUT` | [容器未及時啟動](https://docs.cloud.google.com/gemini-enterprise-agent-platform/troubleshooting/agent-deployment.md.txt#container-start-timeout) |
| 連線至自簽或私用 CA 目的地時憑證驗證失敗 | [自簽或私用 CA 目的地無法連線](https://docs.cloud.google.com/gemini-enterprise-agent-platform/troubleshooting/troubleshoot-agent-gateway.md.txt#self-signed-ca-fail) |
| 序列化您的代理程式時發生 `cloudpickle` 或 `pydantic` 版本衝突 | [序列化錯誤](https://docs.cloud.google.com/gemini-enterprise-agent-platform/troubleshooting/agent-deployment.md.txt#serialization-errors) |
| 程式碼執行逾時、沙箱中檔案 I/O 失敗 | [程式碼執行問題](https://docs.cloud.google.com/gemini-enterprise-agent-platform/troubleshooting/code-execution.md.txt#code-execution-issues) |
| `.operation_schemas()` 傳回空白清單 | [作業結構定義為空白](https://docs.cloud.google.com/gemini-enterprise-agent-platform/troubleshooting/agent-usage.md.txt#operation-schemas-empty) |
| `failed to start and cannot serve traffic` 或 `Request is prohibited by organization's policy`，且位於 VPC Service Controls 邊界內 | [VPC-SC 違規錯誤](https://docs.cloud.google.com/gemini-enterprise-agent-platform/troubleshooting/agent-deployment.md.txt#vpc-sc-violation-errors) |
| `failed to start and cannot serve traffic`，且是您在某區域首次自訂容器（BYOC）部署 | [BYOC 首次建立錯誤](https://docs.cloud.google.com/gemini-enterprise-agent-platform/troubleshooting/agent-creation.md.txt#byoc-first-creation-error) |
| 啟動期間出現 `google.api_core.exceptions.Unknown: None`, `Failed to convert project number to project ID` | [Agent Runtime 啟動期間的錯誤](https://docs.cloud.google.com/gemini-enterprise-agent-platform/troubleshooting/troubleshoot-agent-gateway.md.txt#bootstrap-errors) |
| `iam.serviceAccounts.actAs` 遭到拒絕、中繼資料伺服器無法使用 | [自訂服務帳戶錯誤](https://docs.cloud.google.com/gemini-enterprise-agent-platform/troubleshooting/agent-deployment.md.txt#custom-service-account-errors) |
| `ImportError: cannot import name 'reasoning_engines'`, `ImportError: cannot import name 'agent_engines'` | [Agent Platform SDK for Python 版本過舊](https://docs.cloud.google.com/gemini-enterprise-agent-platform/troubleshooting/runtime-setup.md.txt#outdated-vertex-sdk-errors) |
| 查詢代理程式時出現 `PermissionDenied` | [查詢代理程式時發生 `PermissionDenied` 錯誤](https://docs.cloud.google.com/gemini-enterprise-agent-platform/troubleshooting/agent-usage.md.txt#permission-denied) |
| `Reasoning Engine Execution failed` | [Reasoning Engine Execution failed](https://docs.cloud.google.com/gemini-enterprise-agent-platform/troubleshooting/agent-usage.md.txt#execution-failed) |
| `RuntimeError: Failed to generate memory`，或工作階段後未傳回任何記憶 | [未產生任何記憶](https://docs.cloud.google.com/gemini-enterprise-agent-platform/troubleshooting/memory-bank.md.txt#no-memories-generated) |
| 沙箱建立失敗 | [沙箱建立問題](https://docs.cloud.google.com/gemini-enterprise-agent-platform/troubleshooting/code-execution.md.txt#sandbox-creation-issues) |
| 自訂容器（BYOC）代理程式的 TLS 交握失敗 | [以自訂容器（BYOC）部署的代理程式無法連線](https://docs.cloud.google.com/gemini-enterprise-agent-platform/troubleshooting/troubleshoot-agent-gateway.md.txt#byoc-ca-fail) |
| `ValueError: Cannot get the Candidate text` | [內容生成錯誤](https://docs.cloud.google.com/gemini-enterprise-agent-platform/troubleshooting/agent-creation.md.txt#content-generation-errors) |

> [!NOTE]
> **注意：** 如果您的錯誤未列於表中，請使用[疑難排解指南](https://docs.cloud.google.com/gemini-enterprise-agent-platform/troubleshooting#guides)，並透過[取得支援](https://docs.cloud.google.com/gemini-enterprise-agent-platform/troubleshooting.md.txt#get-support)回報該錯誤。

## 疑難排解指南

如果您沒有特定的錯誤訊息，或您的錯誤不在[錯誤目錄](https://docs.cloud.google.com/gemini-enterprise-agent-platform/troubleshooting#error-catalog)中，請在下表中找到與您工作對應的指南：

| 工作 | 指南 |
|---|---|
| 安裝 Agent Platform SDK 並設定您的環境 | [Agent Runtime 環境設定](https://docs.cloud.google.com/gemini-enterprise-agent-platform/troubleshooting/runtime-setup.md.txt) |
| 建立代理程式 | [建立代理程式](https://docs.cloud.google.com/gemini-enterprise-agent-platform/troubleshooting/agent-creation.md.txt) |
| 將代理程式部署至 Agent Runtime | [代理程式部署](https://docs.cloud.google.com/gemini-enterprise-agent-platform/troubleshooting/agent-deployment.md.txt) |
| 使用已部署的代理程式 | [使用代理程式](https://docs.cloud.google.com/gemini-enterprise-agent-platform/troubleshooting/agent-usage.md.txt) |
| 從代理程式呼叫外部服務 | [Agent Gateway 連線能力](https://docs.cloud.google.com/gemini-enterprise-agent-platform/troubleshooting/troubleshoot-agent-gateway.md.txt) |
| 列出、更新或刪除已部署的代理程式 | [管理已部署的代理程式](https://docs.cloud.google.com/gemini-enterprise-agent-platform/troubleshooting/managing-deployed-agents.md.txt) |
| 在沙箱中執行程式碼 | [程式碼執行](https://docs.cloud.google.com/gemini-enterprise-agent-platform/troubleshooting/code-execution.md.txt) |
| 產生或擷取記憶 | [Agent Platform Memory Bank](https://docs.cloud.google.com/gemini-enterprise-agent-platform/troubleshooting/memory-bank.md.txt) |
| 提供模型或遇到模型配額問題 | [機器學習服務疑難排解](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/troubleshooting.md.txt) |

## 取得支援

如果本頁的指南無法解決您的問題，請參閱[取得代理程式協助](https://docs.cloud.google.com/gemini-enterprise-agent-platform/resources/agent-support)，瞭解支援套件、社群論壇與錯誤回報方式。如有帳單問題，請參閱[帳單問題](https://docs.cloud.google.com/gemini-enterprise-agent-platform/resources/billing-questions)。

如果您[提出錯誤回報](https://docs.cloud.google.com/gemini-enterprise-agent-platform/resources/agent-support#file_bugs_or_feature_requests)，請提供以下資訊：

- 狀態碼
- 錯誤訊息
- （選填）如果錯誤訊息有誤、容易誤導或無法據以採取行動，請提供意見回饋。
