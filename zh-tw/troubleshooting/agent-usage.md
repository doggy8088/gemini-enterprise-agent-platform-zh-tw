---
title: "使用代理程式"
original_title: "Agent Usage"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/troubleshooting/agent-usage"
lastmod: "2026-12-04T00:47:42+00:00"
---

本文件說明如何解決您在[使用代理程式](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/use-an-agent.md.txt)時可能遇到的錯誤。


注意：若要搜尋並篩選代理程式錯誤記錄，請[使用 Logs Explorer](https://docs.cloud.google.com/logging/docs/view/logs-explorer-interface.md.txt)，將 `RESOURCE TYPE` 選為 "Vertex AI Reasoning Engine"，並選取對應的 `RESOURCE CONTAINER` 值（即專案編號）與 `REASONING ENGINE ID` 值。

## 作業結構定義為空白

如果您的代理程式從 `.operation_schemas()` 傳回空白清單，可能是由下列其中一個問題所致：

### 在建立代理程式期間產生結構定義失敗

**問題**：

部署代理程式時，您收到類似以下的警告：

    WARNING:vertexai.agent_engines:failed to generate schema: issubclass() arg 1 must be a class

**可能原因**：

如果您在 `google-cloud-aiplatform` 版本早於 `1.49.0` 的情況下，使用預建的 `LangchainAgent` 範本部署代理程式，就可能出現此警告。若要查看您正在使用的版本，請在終端機中執行以下指令：

```bash
pip show google-cloud-aiplatform
```

**建議解決方式**：

在終端機中執行以下指令，更新您的 `google-cloud-aiplatform` 套件：

```bash
pip install google-cloud-aiplatform --upgrade
```

更新 `google-cloud-aiplatform` 套件後，執行以下指令，確認其版本為 `1.49.0` 或更新版本：

```bash
pip show google-cloud-aiplatform
```

如果您是在筆記本執行個體中（例如 Jupyter、Colab 或 Workbench），可能需要重新啟動執行階段，才能使用更新後的套件。確認您的 `google-cloud-aiplatform` 版本為 `1.49.0` 或更新版本後，請再次嘗試[部署您的代理程式](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/deploy-an-agent.md.txt)。

## 查詢代理程式時發生 `PermissionDenied` 錯誤

如果您沒有所需權限，查詢可能會失敗。

### Agent Platform 擴充功能權限

**問題**

您可能會收到類似以下的 `PermissionDenied` 錯誤：

    Permission 'aiplatform.extensions.get' denied on resource
    '//aiplatform.googleapis.com/projects/{PROJECT_ID}/locations/{LOCATION}/extensions/
    {EXTENSION}' (or it may not exist). [reason: "IAM_PERMISSION_DENIED"
    domain: "aiplatform.googleapis.com"
    metadata {
      key: "permission"
      value: "aiplatform.extensions.get"
    }
    metadata {
      key: "resource"
      value: "projects/{PROJECT_ID}/locations/{LOCATION}/extensions/{EXTENSION}"
    }
    ]

您的代理程式沒有 Agent Platform 擴充功能權限。若要在 Agent Runtime 中使用 Agent Platform 擴充功能，請將 Agent Platform User（`roles/aiplatform.user`）角色授予您的代理程式身分服務帳戶。詳情請參閱[為您的代理程式設定身分與權限](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/runtime/setup.md.txt#identity-and-permissions)。

### LLM 權限

**問題**：

您可能會收到類似以下的 `PermissionDenied` 錯誤：

    PermissionDenied: 403 Permission 'aiplatform.endpoints.predict' denied on resource
    '//aiplatform.googleapis.com/projects/{PROJECT_ID}/locations/{LOCATION}/publishers/
    google/models/{MODEL}' (or it may not exist). [reason: "IAM_PERMISSION_DENIED"
    domain: "aiplatform.googleapis.com"
    metadata {
      key: "permission"
      value: "aiplatform.endpoints.predict"
    }
    metadata {
      key: "resource"
      value: "projects/{PROJECT_ID}/locations/{LOCATION}/publishers/google/models/{MODEL}"
    }
    ]

**可能原因**：

您的代理程式身分[服務帳戶](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/runtime/setup.md.txt#identity-and-permissions)可能沒有查詢您的大型語言模型（LLM）所需的適當權限。

**建議解決方式**：

請確認您的服務帳戶具有錯誤訊息中所列的適當 Identity and Access Management (IAM) 權限。您可能缺少的 IAM 權限範例為 `aiplatform.endpoints.predict`。詳情請參閱[為您的代理程式設定身分與權限](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/runtime/setup.md.txt#identity-and-permissions)。

### 外部 Google Cloud 服務與工具權限

**問題**：

您的代理程式在容器啟動期間，或在呼叫另一個 Google Cloud 服務或工具（例如 Application Integration、Integration Connectors、BigQuery 或 Cloud Storage）回答查詢時，失敗並出現 `403`、`PERMISSION_DENIED` 錯誤。

**可能原因**：

根據預設，您的代理程式執行階段身分——無論是使用 [Agent Identity](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/agent-identity.md.txt) 還是預設的 AI Platform Reasoning Engine Service Agent——僅具備預設的 Agent Runtime 權限。它不會自動包含外部 Google Cloud 服務或工具組的 IAM 角色（例如 ADK 的 `ApplicationIntegrationToolset`）。在初始化期間擷取連線中繼資料或結構定義的工具，可能會在代理程式開始提供流量之前，於容器啟動時失敗並出現 `403` 錯誤。

**建議解決方式**：

- 請在 Logs Explorer 中查看代理程式的記錄，找出缺少的權限或遭到拒絕的服務呼叫。
- 請將該服務所需的 IAM 角色授予代理程式的 [Agent Identity](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/agent-identity.md.txt) 或專用的[自訂服務帳戶](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/runtime/setup#custom-service-account)，而非將廣泛的角色授予共用的預設服務代理程式。如需瞭解所需的確切角色，請參閱[為您的代理程式設定身分與權限](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/runtime/setup.md.txt#identity-and-permissions)，以及外部服務或工具的文件。

## 請求在送達代理程式之前就遭到拒絕

如果您的請求在 Agent Runtime 將其傳送給您的代理程式之前就失敗，可能是由下列其中一個問題所致：

### 找不到代理程式

**問題**：

請求失敗，狀態為 `404`、`NOT_FOUND`（`REASONING_ENGINE_NOT_FOUND`），並顯示類似以下的訊息：

    The Reasoning Engine `projects/PROJECT_ID/locations/LOCATION/reasoningEngines/RESOURCE_ID` was not found.

**可能原因**：

- 請求中的專案、位置或資源 ID 不正確。
- 代理程式已被刪除。

**建議解決方式**：

- 將錯誤訊息中的資源名稱與您已部署的代理程式進行比較。請參閱[列出已部署的代理程式](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/manage-deployed-agents#list)。
- 請確認您的用戶端是將請求傳送至您部署代理程式的專案與區域。

### 代理程式未啟用

**問題**：

請求失敗，狀態為 `403`、`PERMISSION_DENIED`（`REASONING_ENGINE_NOT_ACTIVE`），並顯示類似以下的訊息：

    The Reasoning Engine `projects/PROJECT_ID/locations/LOCATION/reasoningEngines/RESOURCE_ID` is not active, so it can't serve requests.

**可能原因**：

- 代理程式仍在建立中。
- 代理程式建立失敗。
- 代理程式正在刪除中。

**建議解決方式**：

- 如果您剛建立代理程式，請等待建立完成，然後重試請求。
- 如果代理程式建立失敗，請查看錯誤中繼資料 `logs_url` 欄位所連結的記錄，找出原因。修正錯誤後，再次部署代理程式。請參閱[代理程式部署疑難排解](https://docs.cloud.google.com/gemini-enterprise-agent-platform/troubleshooting/agent-deployment)。

### 代理程式沒有執行中的執行個體

**問題**：

請求失敗，狀態為 `400`、`FAILED_PRECONDITION`（`REASONING_ENGINE_NO_RUNNING_INSTANCES`），並顯示類似以下的訊息：

    The Reasoning Engine `projects/PROJECT_ID/locations/LOCATION/reasoningEngines/RESOURCE_ID` has no running instances because no agent is deployed to it.

**可能原因**：

資源存在，但在建立或更新時未指定要部署的代理程式（物件、來源檔案或容器映像）。

**建議解決方式**：

使用要部署的代理程式更新該資源。請參閱[更新已部署的代理程式](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/manage-deployed-agents#update)。

### 未定義 A2A 方法

**問題**：

A2A 請求失敗，狀態為 `400`、`FAILED_PRECONDITION`（`REASONING_ENGINE_A2A_NOT_CONFIGURED`），並顯示類似以下的訊息：

    The Reasoning Engine `projects/PROJECT_ID/locations/LOCATION/reasoningEngines/RESOURCE_ID` does not define A2A methods, so it can't serve A2A requests.

**可能原因**：

您將 A2A 請求（例如 Agent Card 或訊息的請求）傳送給一個並非以 A2A 代理程式方式建構的代理程式。

**建議解決方式**：

- 若要服務 A2A 請求，請部署 A2A 代理程式。請參閱[建立 A2A 代理程式](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/runtime/create-an-a2a-agent)。
- 若要查詢非 A2A 代理程式，請參閱[使用代理程式](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/use-an-agent)。

### 請求酬載過大

**問題**：

請求失敗，狀態為 `400`、`FAILED_PRECONDITION`（`REASONING_ENGINE_REQUEST_TOO_LARGE`），或出現 HTTP `413 Request Entity Too Large` 錯誤，並顯示類似以下的訊息：

    The request to the Reasoning Engine `projects/PROJECT_ID/locations/LOCATION/reasoningEngines/RESOURCE_ID` exceeds the 32 MiB maximum HTTP payload size (about 24 MiB for Base64-encoded files).

**可能原因**：

- Agent Runtime 強制執行固定的 32 MiB HTTP 請求主體大小上限。
- 以 JSON 內嵌 Base64 編碼的檔案附件會膨脹約 33%，因此大於約 24 MiB 的檔案會超出 32 MiB 酬載上限。
- 在多輪對話中，累積的對話記錄與先前附件會隨請求酬載一起傳送，使請求主體總大小超過 32 MiB。

> [!NOTE]
> **注意：** 調整執行個體數量、CPU 或記憶體擴縮設定並不會提高 32 MiB HTTP 請求酬載上限，且遭到拒絕的請求不會送達您的代理程式容器，也不會產生容器記錄。

**建議解決方式**：

- 請將大型檔案上傳至 Cloud Storage，並在請求中傳遞 `gs://` URI，而非內嵌 Base64 編碼的位元組。
- 請在傳送前壓縮、分割或縮小大型附件，使序列化後的 HTTP 請求主體總大小維持在 32 MiB 以下（原始檔案約 24 MiB）。
- 當多輪情境接近上限時，請開始新的對話，或從對話記錄中移除較早的附件。

## 在呼叫代理程式期間請求失敗

如果您的請求在 Agent Runtime 呼叫代理程式期間失敗，可能是由下列其中一個問題所致：

### 代理程式未及時完成回應

**問題**：

請求失敗，狀態為 `400`、`FAILED_PRECONDITION`（`REASONING_ENGINE_AGENT_TIMEOUT`），並顯示類似以下的訊息：

    The agent deployed to the Reasoning Engine `projects/PROJECT_ID/locations/LOCATION/reasoningEngines/RESOURCE_ID` did not finish responding before the request timed out.

Agent Runtime 已呼叫您的代理程式，但代理程式未在請求的時限內完成回應。

**可能原因**：

代理程式處理此請求的工作耗時過長。常見原因可能包括下列項目：

- 模型或工具呼叫緩慢。
- 等待外部服務。
- 代理程式中長時間執行的程式碼。

**建議解決方式**：

- 請查看錯誤中繼資料 `logs_url` 欄位所連結的記錄，瞭解請求在何處耗費時間。
- 請減少代理程式每次請求的工作量，或加快緩慢的相依性。如需瞭解串流查詢的逾時上限，請參閱[串流回應](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/runtime/create-a-custom-agent#streaming-responses)。
- 請重試請求。

### 代理程式未回應

**問題**：

請求失敗，狀態為 `400`、`FAILED_PRECONDITION`（`REASONING_ENGINE_AGENT_UNAVAILABLE`），並顯示類似以下的訊息：

    The agent deployed to the Reasoning Engine `projects/PROJECT_ID/locations/LOCATION/reasoningEngines/RESOURCE_ID`, or the environment that runs it, failed to respond: the connection failed or closed early, or it returned a server error (HTTP 5xx).

與代理程式的連線在完整回應送達前失敗或提早關閉，或是您的代理程式或其 Google 代管環境傳回了 HTTP `5xx` 狀態。

> [!NOTE]
> **注意：** 如果您的代理程式傳回 HTTP `5xx` 狀態，且回應主體為 JSON 物件，您會在 `Reasoning Engine Execution failed` 錯誤中收到該主體。請參閱[Reasoning Engine Execution failed](https://docs.cloud.google.com/gemini-enterprise-agent-platform/troubleshooting/agent-usage.md.txt#execution-failed)。

**可能原因**：

- 代理程式程式碼中未攔截的例外狀況。
- 代理程式容器在處理請求期間當機或重新啟動。例如，容器記憶體不足。
- 代理程式容器未接受連線。
- 沒有可用的代理程式執行個體可提供請求服務。

**建議解決方式**：

- 請查看錯誤中繼資料 `logs_url` 欄位所連結的記錄，找出請求前後未攔截的例外狀況、當機或重新啟動。
- 請修正錯誤並重新部署代理程式。請參閱[更新已部署的代理程式](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/manage-deployed-agents#update)。
- 如果容器記憶體不足，請減少代理程式的記憶體用量或提高其記憶體上限。請參閱[定義自訂資源控制項](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/deploy-an-agent#customized-resource-controls)。
- 請重試請求。

### 呼叫代理程式時發生內部逾時

**問題**：

請求失敗，狀態為 `500`、`INTERNAL`（`REASONING_ENGINE_INTERNAL_TIMEOUT`），並顯示類似以下的訊息：

    An internal timeout occurred while calling the agent deployed to the Reasoning Engine `projects/PROJECT_ID/locations/LOCATION/reasoningEngines/RESOURCE_ID`. The agent did not cause this error.

**可能原因**：

Agent Runtime 內部發生逾時。您的代理程式並未造成此錯誤。

**建議解決方式**：

- 請重試請求。
- 如果錯誤持續發生，請參閱[取得代理程式協助](https://docs.cloud.google.com/gemini-enterprise-agent-platform/resources/agent-support)。

## Reasoning Engine Execution failed

如果您在查詢代理程式時收到錯誤訊息 "Reasoning Engine Execution failed"，可能是由本節所述的其中一個問題所致。

### `.query()` 的輸入無效

**問題**：

您可能會收到類似以下的 `FailedPrecondition` 錯誤：

    FailedPrecondition: 400 Reasoning Engine Execution failed. Error Details:
    {"detail":"Invalid request: `{'query': ...}`"}

**可能原因**：

當您以位置引數而非關鍵字引數指定查詢輸入時，就會發生此錯誤。例如，您呼叫的是 `agent.query(query_str)`，而不是 `agent.query(input=query_str)`。

**建議解決方式**：

查詢已部署的推理引擎執行個體時，請將所有輸入都指定為關鍵字引數。

### Gemini 模型配額不足

**問題**：

您可能會收到類似以下的其中一個錯誤，這表示錯誤是由呼叫 Gemini 時所引發：

    FailedPrecondition: 400 Reasoning Engine Execution failed. Error Details:
    {"detail":"...langchain_google_vertexai/chat_models.py...google.api_core.exceptions.ResourceExhausted: 429 Unable to submit request because the service is temporarily out of capacity. Try again later."}

或者，另一則不同的錯誤訊息：

    FailedPrecondition: 400 Reasoning Engine Execution failed. Error Details:
    {"detail":"...langchain_google_vertexai/chat_models.py...google.api_core.exceptions.InternalServerError: 500 Internal error occurred."}

**可能原因**：

如果您最近傳送了太多請求，並已用完 Gemini 模型配額，就可能發生這種情況。

**建議解決方式**：

請依照 [Gemini 模型配額管理流程](https://docs.cloud.google.com/gemini-enterprise-agent-platform/resources/agent-quotas.md.txt)增加配額。或者，對您的測試進行速率限制，並稍後再試一次。

### Reasoning Engine ID 不正確

**問題**：

您可能會收到 Reasoning Engine Execution failed 錯誤，詳細資訊為 `Not Found`。

**可能原因**：

如果您在查詢代理程式時使用了不正確的 Reasoning Engine ID，就可能發生此錯誤。

**建議解決方式**：

請確認您使用的是代理程式正確的 Reasoning Engine ID。

## 支援資源

如果您的問題仍未解決，請參閱我們的[支援指南](https://docs.cloud.google.com/gemini-enterprise-agent-platform/resources/agent-support.md.txt)以取得協助。
