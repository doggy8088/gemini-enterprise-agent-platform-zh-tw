---
title: "代理程式部署"
original_title: "Agent Deployment"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/troubleshooting/agent-deployment"
lastmod: "2026-12-04T21:36:31+00:00"
---

本文件說明如何解決您在將[代理程式部署](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/deploy-an-agent.md.txt)至 Agent Runtime 時可能遇到的錯誤。內容涵蓋多種常見問題，包括序列化失敗、權限錯誤與 VPC-SC 邊界違規。


注意：若要搜尋並篩選代理程式錯誤記錄，請[使用 Logs Explorer](https://docs.cloud.google.com/logging/docs/view/logs-explorer-interface.md.txt)，將 `RESOURCE TYPE` 選為 "Vertex AI Reasoning Engine"，並選取對應的 `RESOURCE CONTAINER` 值（即專案編號）與 `REASONING ENGINE ID` 值。

## 容器建置與啟動錯誤

如果您的部署在 Agent Runtime 建置或啟動代理程式容器時失敗，可能是由下列其中一個問題所致：

### 容器映像建置失敗

**問題**：

部署失敗，狀態為 `400`、`INVALID_ARGUMENT`（`REASONING_ENGINE_BUILD_FAILED`），並顯示類似以下的訊息：

    The Reasoning Engine could not be deployed because its container image failed to build.

**可能原因**：

當您從代理程式物件、來源檔案或 Dockerfile 部署代理程式時，Agent Runtime 會為該代理程式建置容器映像。如果下列任何一個步驟失敗，建置就會失敗：

- **安裝套件需求**：`requirements` 或您來源檔案的需求檔案中的某個套件不存在、固定的版本不存在、與另一個套件衝突，或不支援代理程式的 Python 版本。
- **安裝本機 wheel**：列於 `requirements` 中的 wheel 檔案並未同時包含在 `extra_packages` 中，因此無法安裝。
- **執行安裝指令碼**：`installation_scripts` 目錄中的某個指令碼以錯誤結束。
- **建置您的 Dockerfile**：當您從 Dockerfile（`image_spec`）部署時，Dockerfile 中的某個指令失敗。

**建議解決方式**：

- 查看錯誤中繼資料 `logs_url` 欄位所連結的建置記錄，找出失敗的步驟。建置記錄項目包含記錄 ID `reasoning_engine_build`。若要查詢記錄，請參閱[建構查詢](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/logging#build-log-queries)。
- 若要在本機重現此失敗，請在使用已部署代理程式之 Python 版本的新虛擬環境中安裝相同需求，並修正 `pip` 回報的任何錯誤：

  ```bash
  python -m venv agent-env
  agent-env/bin/pip install -r requirements.txt
  ```
- 若要讓建置安裝您在本機測試過的版本，請固定您的套件版本。請參閱[定義套件需求](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/deploy-an-agent#package-requirements)。

- 如果您安裝本機 wheel，請將它同時包含在 `requirements` 與 `extra_packages` 中。請參閱[定義額外套件](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/deploy-an-agent#extra-packages)。

- 如果您使用安裝指令碼，請確認每個指令碼在乾淨環境中以 root 權限執行時都能成功結束。請參閱[定義建置選項](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/deploy-an-agent#build-options)。

- 如果您從 Dockerfile 部署，請從相同的來源檔案在本機建置容器映像（例如使用 `docker build`），並修正任何失敗的指令。

**不適用的解決方式**：

- 在不變更需求、安裝指令碼或 Dockerfile 的情況下重試部署，仍會以相同方式失敗，因為建置執行的是相同的步驟。

### 容器映像建置逾時

**問題**：

部署失敗，狀態為 `504`、`DEADLINE_EXCEEDED`（`REASONING_ENGINE_BUILD_TIMEOUT`），並顯示訊息表示代理程式的容器映像未及時完成建置。

**可能原因**：

當您從[來源檔案](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/deploy-an-agent#source-files)部署時，Agent Runtime 會建置一個容器映像，安裝您的程式碼及其相依性。如果建置在允許的時間用完時仍在執行，部署就會失敗。建置通常會耗費太久，是因為它們安裝的相依性所致，例如：

- `requirements` 中有一長串套件，包括代理程式並未使用的套件。
- 沒有為建置環境提供預建 wheel 的套件，會在建置期間從原始碼編譯。
- 未固定或固定得過於寬鬆的版本，會減慢相依性解析速度。

**建議解決方式**：

- 查看錯誤中繼資料 `logs_url` 欄位所連結的建置記錄，瞭解建置停止時正在執行哪個步驟。
- 移除不必要的相依性，並固定所有必要套件的版本。
- 優先使用有發布預建 wheel 的套件與版本，讓建置期間不需要編譯任何東西。
- 重試部署。建置偶爾會因為與您的程式碼無關的原因而執行得比平常久。

### 容器無法啟動

**問題**：

部署失敗，狀態為 `400`、`INVALID_ARGUMENT`（`REASONING_ENGINE_CONTAINER_FAILED_TO_START`），並顯示訊息表示代理程式的容器未在啟動逾時時間內開始提供服務。

**可能原因**：

Agent Runtime 會在容器中啟動您的代理程式，並等待它接受請求。如果容器在啟動逾時之前結束或未回應，部署就會失敗。常見原因可能包括下列各項：

- **缺少相依性**：您的代理程式匯入了未列於 `requirements` 或 `extra_packages` 中的套件，因此載入代理程式時會出現類似 `ModuleNotFoundError` 的錯誤而失敗。
- **套件版本不相符**：已部署環境中安裝的套件與您的開發環境不同，因此載入代理程式時會出現類似 `AttributeError: Can't get attribute` 的錯誤而失敗。請參閱[序列化錯誤](https://docs.cloud.google.com/gemini-enterprise-agent-platform/troubleshooting/agent-deployment.md.txt#serialization-errors)。
- **初始化期間發生錯誤**：您的代理程式的 `set_up()` 方法，或在載入代理程式時執行的其他程式碼，擲出例外狀況，或等待它無法連線的資源。
- **初始化期間缺少 IAM 權限**：在匯入或 `set_up()` 期間呼叫外部 Google Cloud 服務的程式碼或工具，如果代理程式的執行階段身分尚未獲授所需的 IAM 角色，就會以 `403` 錯誤失敗。
- **初始化緩慢**：載入代理程式所花的時間超過啟動逾時時間。
- **自訂容器未接聽**：自訂容器必須在連接埠 `8080` 的 `0.0.0.0` 上接聽 HTTP 請求。請參閱[執行階段合約](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/runtime-contract#requirements)。
- **Agent Gateway 阻擋啟動**：當您[透過 Agent Gateway 路由流量](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/agent-gateway-runtime-deploy)時，如果 Identity-Aware Proxy (IAP) 阻擋初始化呼叫、代理程式身分缺少所需角色，或自訂容器不信任閘道的根憑證，啟動就會失敗。請參閱 [Agent Runtime 啟動期間的錯誤](https://docs.cloud.google.com/gemini-enterprise-agent-platform/troubleshooting/troubleshoot-agent-gateway#bootstrap-errors)與[以自訂容器（BYOC）部署的代理程式無法連線至 Agent Gateway](https://docs.cloud.google.com/gemini-enterprise-agent-platform/troubleshooting/troubleshoot-agent-gateway#byoc-ca-fail)。

**建議解決方式**：

- 查看錯誤中繼資料 `logs_url` 欄位所連結的代理程式記錄，找出導致容器停止的錯誤。請參閱[查看代理程式的記錄](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/logging#view-logs)。
- 將任何缺少的套件新增至 `requirements` 或 `extra_packages`，並固定您在開發時使用的版本。
- 若要在本機重現此失敗，請在具有相同 Python 版本的乾淨環境中只安裝 `requirements` 中列出的套件，然後匯入並具現化您的代理程式。
- 將緩慢或容易失敗的工作（例如連線至外部服務）移出代理程式初始化程序。
- 如果初始化因呼叫其他 Google Cloud 服務或工具時發生 `403` 權限錯誤而失敗，請將所需的 IAM 角色授予您代理程式的執行階段身分。請參閱[外部 Google Cloud 服務與工具權限](https://docs.cloud.google.com/gemini-enterprise-agent-platform/troubleshooting/agent-usage#external-service-permissions)。
- 對於自訂容器，請確認伺服器在 `0.0.0.0` 以及 `PORT` 環境變數中的連接埠（預設為 `8080`）上接聽。

**不適用的解決方式**：

- 在不變更代理程式或其相依性的情況下重試部署，通常仍會以相同方式失敗，因為原因出在代理程式程式碼或其環境中。

### 容器未及時啟動

**問題**：

部署失敗，狀態為 `504`、`DEADLINE_EXCEEDED`（`REASONING_ENGINE_CONTAINER_START_TIMEOUT`），並顯示訊息表示代理程式的容器未及時開始提供服務。

**可能原因**：

映像建置完成後，Agent Runtime 會啟動代理程式的容器，並等待它準備好提供請求。如果容器在允許的時間用完時仍在啟動，部署就會失敗。常見原因可能包括下列各項：

- 匯入時期的工作緩慢，例如在匯入代理程式模組時載入大型模型或檔案。
- 代理程式 `set_up()` 方法中的工作緩慢或遭到阻擋，例如等待無法連線之服務的網路呼叫。

**建議解決方式**：

- 查看錯誤中繼資料 `logs_url` 欄位所連結的容器記錄，瞭解啟動在哪裡停滯。
- 將昂貴的初始化工作移出模組匯入時期，並盡量減少 `set_up()` 中的步驟數。將處理第一個請求時不需要的工作延後執行。
- 請確認代理程式在啟動期間呼叫的任何服務都能從代理程式連線，並為這些呼叫設定逾時，讓它們不會無限期地阻擋啟動。
- 如果容器記錄顯示代理程式已正常啟動，請重試部署。啟動偶爾會因為與您的程式碼無關的原因而花費比平常更久的時間。

## 預建範本錯誤

如果您在部署期間遇到 [LangchainAgent 範本](https://docs.cloud.google.com/python/docs/reference/vertexai/latest/vertexai.preview.reasoning_engines.LangchainAgent.md.txt)的問題，可能是由本節的其中一個問題所致。

### 內部伺服器錯誤

**問題**：

您收到類似以下的錯誤訊息：

    InternalServerError: 500 Revision YYY is not ready and cannot serve traffic.

很遺憾，這是容器在執行階段出現任何問題時的通用錯誤，可能原因為可能正在發生的眾多錯誤之一。

**可能原因**：

- **`LangchainAgent` 上的髒狀態**。如果在[部署代理程式](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/deploy-an-agent.md.txt)之前，曾對 `LangchainAgent` 呼叫 [`.set_up()`](https://docs.cloud.google.com/python/docs/reference/vertexai/latest/vertexai.preview.reasoning_engines.LangchainAgent.md.txt#vertexai_preview_reasoning_engines_LangchainAgent_set_up)，就可能發生這種情況。
- **套件版本不一致**。如果開發環境中安裝的套件與 Agent Runtime 遠端環境中安裝的套件不同，就可能發生這種情況。

**建議解決方式**：

- **`LangchainAgent` 上的髒狀態**。在[部署代理程式](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/deploy-an-agent.md.txt)之前，具現化一個全新的 `LangchainAgent` 執行個體，或從程式碼中移除 `agent.set_up()`。
- **套件規格不一致**。請參閱疑難排解[序列化錯誤](https://docs.cloud.google.com/gemini-enterprise-agent-platform/troubleshooting/agent-deployment.md.txt#serialization-internal-server-errors)的章節。

## 序列化錯誤

一般而言，在部署代理程式時，確保「本機」與「遠端」環境保持同步非常重要。您可以透過在[部署代理程式](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/deploy-an-agent.md.txt)時指定 [`requirements=`](https://docs.cloud.google.com/python/docs/reference/vertexai/latest/vertexai.preview.reasoning_engines.ReasoningEngine.md.txt#vertexai_preview_reasoning_engines_ReasoningEngine_create) 來確保這一點。

如果您遇到序列化問題（與 "pickle" 或 "pickling" 相關的錯誤即為「序列化」錯誤的同義詞），可能是由本節所述的其中一個問題所致。

### Pydantic 版本

**問題**：

您收到類似以下的錯誤訊息：

    PicklingError: Can't pickle <cyfunction str_validator at 0x7ca030133d30>: it's
    not the same object as pydantic.validators.str_validator

**可能原因**：

如果您的 `pydantic` 套件早於版本 `2.6.4`，就可能發生這種情況。若要查看您正在使用的版本，請在終端機中執行以下指令：

```bash
pip show pydantic
```

**建議解決方式**：

在終端機中執行以下指令，更新您的套件：

```bash
pip install pydantic --upgrade
```

在終端機中執行以下指令，確認您使用的是版本 `2.6.4` 或更新版本：

```bash
pip show pydantic
```

如果您是在筆記本執行個體中（例如 Jupyter、Colab 或 Workbench），可能需要重新啟動執行階段，才能使用更新後的套件。

### Cloudpickle 版本

**問題**：

您收到類似以下的錯誤訊息：

    AttributeError: Can't get attribute '_class_setstate' on <module 'cloudpickle.cloudpickle'
    from '/usr/local/lib/python3.10/site-packages/cloudpickle/cloudpickle.py'>

**可能原因**：

如果您的 `cloudpickle` 套件版本在開發環境與部署環境中不同，就可能發生這種情況。若要查看您在開發中使用的版本，請在終端機中執行以下指令：

```bash
pip show cloudpickle
```

**建議解決方式**：

在兩個環境中部署相同版本的 cloudpickle，例如您的本機開發環境與遠端部署的代理程式，方法是[部署代理程式](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/deploy-an-agent.md.txt)時指定 `requirements=`。

### 內部伺服器錯誤

**問題**：

您收到類似以下的錯誤訊息：

    InternalServerError: 500 Revision YYY is not ready and cannot serve traffic.

**可能原因**：

如果在[部署代理程式](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/deploy-an-agent.md.txt)時，[`sys_version=`](https://docs.cloud.google.com/python/docs/reference/vertexai/latest/vertexai.preview.reasoning_engines.ReasoningEngine.md.txt#vertexai_preview_reasoning_engines_ReasoningEngine_create) 與開發環境不同，就可能發生這種情況。

**建議解決方式**：

[部署代理程式](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/deploy-an-agent.md.txt)之後，請考慮從輸入引數中移除 `sys_version=`。如果您仍遇到問題，請[提交錯誤回報](https://github.com/googleapis/python-aiplatform/issues/new?template=bug_report.md)。

## Cloud Storage 值區錯誤

如果您遇到部署時用來收集並上傳代理程式的 Cloud Storage 預備值區的問題，可能是由下列其中一個問題所致：

### 權限錯誤

**建議解決方式**：

如果您想使用既有的值區：請確認已通過 Agent Platform 驗證的主體（您本人或服務帳戶）對該值區具有 `Storage Admin` 存取權，並將權限授予[服務帳戶](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/runtime/setup.md.txt#identity-and-permissions)。

或者，您可以在[部署代理程式](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/deploy-an-agent.md.txt)時指定新的值區，SDK 就會建立具有必要權限的值區。

如果您仍遇到問題，請[提交錯誤回報](https://github.com/googleapis/python-aiplatform/issues/new?template=bug_report.md)。

### Cloud Storage 值區子目錄尚未建立

**問題**：

您收到類似以下的錯誤訊息：

    NotFound: 404 Can not copy from \"gs://[LOCATION]-*/agent_engine/agent_engine.pkl\" to \"gs://*/code.pkl\", check if the source object and target bucket exist.

（當系統嘗試複製到不存在的資料夾時，就會發生 404。）

**可能原因**：

這很可能是早於版本 `1.49.0` 的 `google-cloud-aiplatform` 中字串插值問題所致。此問題已在後續版本中[修正](https://github.com/googleapis/python-aiplatform/commit/3d22a18abdacc7cb53d4b5fef941fa1a34caec08)。若要查看您正在使用的 `google-cloud-aiplatform` 版本，請在終端機中執行以下指令：

```bash
pip show google-cloud-aiplatform
```

**建議解決方式**：

在終端機中執行以下指令，更新您的套件：

```bash
pip install google-cloud-aiplatform --upgrade
```

在終端機中執行以下指令，確認您使用的是 `google-cloud-aiplatform` 版本 `1.49.0` 或更新版本：

```bash
pip show google-cloud-aiplatform
```

如果您使用的是筆記本執行個體（例如 Jupyter、Colab 或 Workbench），可能需要重新啟動執行階段，才能使用更新後的套件。

## VPC-SC 違規錯誤

如果您遇到 VPC-SC 的問題，可能是由下列其中一個問題所致：

### 權限錯誤

**問題**：

您收到類似以下的錯誤訊息：

    Reasoning Engine instance REASONING_ENGINE_ID failed to start and cannot serve traffic.

或者：

    Request is prohibited by organization's policy.

**可能原因**：

這很可能是 VPC-SC 邊界中缺少必要的輸入規則所致。

**建議解決方式**：

如果您在 VPC-SC 環境中使用 Agent Platform，您必須在邊界中建立輸入規則，允許來自 Reasoning Engine Service Agent（`service-PROJECT_NUMBER@gcp-sa-aiplatform-re.iam.gserviceaccount.com`）對 `storage.googleapis.com` 服務與 `artifactregistry.googleapis.com` 服務的輸入。

## 自訂服務帳戶錯誤

如果您遇到服務帳戶的問題，可能是由下列其中一個問題所致：

### 擔任服務帳戶

**問題**：

您收到類似以下的錯誤訊息：

    You do not have permission to act as service_account.

**可能原因**：

您可能沒有部署所用自訂服務帳戶的 `iam.serviceAccounts.actAs` 權限。請注意，在具有多個自訂服務帳戶的多代理程式系統中，一位代理程式作者或部署者可以擔任其中某些服務帳戶。如果您使用的是錯誤的服務帳戶，出現此錯誤是預期行為

此外，如果自訂服務帳戶位於與您部署代理程式不同的專案中，且服務帳戶專案**強制執行** `iam.disableCrossProjectServiceAccountUsage` 組織政策，您也可能遇到此錯誤。

如需此情境所需設定的完整清單，請參閱[跨專案自訂服務帳戶](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/runtime/setup#cross-project-custom-service-account)。

**建議解決方式**：

請確認您使用的是預期的服務帳戶。查看您是否在此服務帳戶上擁有 *Service Account User*（`roles/iam.serviceAccountUser`）角色。如果沒有，請要求您的管理員在此服務帳戶上授予您該角色。

如果您處於跨專案情境，請查看您的服務帳戶專案是否強制執行 `iam.disableCrossProjectServiceAccountUsage` 組織政策。如果是，請要求您的管理員停用該政策。

### 中繼資料伺服器無法使用

**問題**：

您收到類似以下的錯誤訊息：

    ServiceUnavailable: 503 Getting metadata from plugin failed with error

或者

    Compute Engine Metadata server unavailable due to : Could not fetch URI /computeMetadata/v1/instance/service-accounts/default/token

**可能原因**：

如果自訂服務帳戶與您的代理程式位於不同的專案中，且 Agent Platform Service Agent（`service-PROJECT_NUMBER@gcp-sa-aiplatform.iam.gserviceaccount.com`）在自訂服務帳戶上沒有 `iam.serviceAccounts.getAccessToken` 權限，就可能發生這種情況。

如需此情境所需設定的完整清單，請參閱[跨專案自訂服務帳戶](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/runtime/setup#cross-project-custom-service-account)。

**建議解決方式**：

請要求您的管理員將代理程式專案的 Agent Platform Service Agent（`service-PROJECT_NUMBER@gcp-sa-aiplatform.iam.gserviceaccount.com`）在自訂服務帳戶上的 *Service Account Token Creator*（`roles/iam.serviceAccountTokenCreator`）角色授予它。

Agent Platform Service Agent 應位於您部署代理程式的同一個專案中。角色授予的 IAM 繫結應位於自訂服務帳戶所在的專案中。

## 環境佈建失敗

**問題**：

建立代理程式失敗，狀態為 `500`、`INTERNAL`（`REASONING_ENGINE_PROVISIONING_FAILED`），並顯示訊息表示代理程式的 Google 代管環境無法佈建。

**可能原因**：

在 Agent Runtime 於某個專案與區域中部署您的第一個代理程式之前，它會為您的代理程式設定 Google 代管資源，例如服務代理程式與代管環境。如果此設定失敗，該專案與區域中每個待處理的代理程式建立都會以此錯誤失敗。

**建議解決方式**：

[聯絡支援團隊](https://docs.cloud.google.com/gemini-enterprise-agent-platform/resources/agent-support.md.txt)，並附上失敗作業的名稱，格式為 `projects/PROJECT_ID/locations/LOCATION/operations/OPERATION_ID`。

**不適用的解決方式**：

- 重試建立代理程式無法解決此錯誤，因為 Google 必須先修正失敗的設定。
- 變更代理程式的程式碼、需求或 `resource_limits` 沒有幫助，因為失敗發生在 Agent Runtime 部署您的代理程式之前。
- 為您的專案請求提高配額沒有任何效果，因為這些資源是由 Google 管理。

## 資源耗盡錯誤

如果您的部署以 `429`、`RESOURCE_EXHAUSTED` 狀態失敗，可能是由下列其中一個問題所致：

### 超過 API 速率限制或配額

**問題**：

部署失敗，狀態為 `Error 429` 或 `RESOURCE_EXHAUSTED`。

**可能原因**：

專案已超過其 API 速率限制或並行請求配額。

**建議解決方式**：

- 在部署指令碼中實作指數退避與重試策略。
- 在 "Agent Platform API" 的 Google Cloud Quotas 頁面中，確認目前用量與限制。
- 降低並行部署的頻率。

> [!NOTE]
> **注意：** 這些解決方式適用於您專案自身的 API 速率限制。區域暫時容量已滿、`max_instances` 超過其 `resource_limits` 區域限制的部署，或遭到節流的 Agent Gateway 查詢，都會傳回相同的 `429`、`RESOURCE_EXHAUSTED` 狀態，但原因與解決方式不同。請參閱[區域暫時容量已滿](https://docs.cloud.google.com/gemini-enterprise-agent-platform/troubleshooting/agent-deployment#region-capacity)、[執行個體數量上限超過區域限制](https://docs.cloud.google.com/gemini-enterprise-agent-platform/troubleshooting/agent-deployment#max-instances-limit)與 [Agent Gateway 查詢遭到節流](https://docs.cloud.google.com/gemini-enterprise-agent-platform/troubleshooting/agent-deployment#agent-gateway-lookup-throttled)。

### 區域暫時容量已滿

**問題**：

部署失敗，狀態為 `429`、`RESOURCE_EXHAUSTED`，並顯示訊息表示該區域的記憶體或 CPU 總允許量暫時容量已滿。

**可能原因**：

某個區域中的代理程式部署，會取用 Agent Runtime 代表您管理、且由該區域所有客戶共用的服務容量集區。當集區耗盡時，該區域的新部署就會失敗，直到容量釋出為止。

此限制不是您專案的配額之一。它不會出現在 Google Cloud Quotas 頁面上，也無法透過請求提高配額來調高。

**建議解決方式**：

- 部署至另一個支援的區域。這是解除部署阻擋最快的方法。
- 稍後重試。區域容量已滿是暫時性問題，通常會自行解決。
- 為您的代理程式請求較少的記憶體或 CPU。較小的部署可能可以容納在剩餘容量內。
- 如果某個區域的部署持續以此方式失敗，請[聯絡支援團隊](https://docs.cloud.google.com/gemini-enterprise-agent-platform/resources/agent-support.md.txt)。雖然我們無法調高此限制，但您的回報有助於我們將容量引導至需要的地方。

**不適用的解決方式**：

- 刪除您現有的代理程式並不會為此限制釋出容量，因為容量並非由您的專案單獨耗用。
- 請求提高配額沒有任何效果，因為此限制不是專案配額。

### 執行個體數量上限超過區域限制

**問題**：

部署失敗，狀態為 `429`、`RESOURCE_EXHAUSTED`，並顯示訊息表示 `spec.deployment_spec.max_instances` 超過該區域 `resource_limits` 中所請求 CPU 或記憶體支援的執行個體數量上限。

**可能原因**：

當您部署代理程式時，Agent Runtime 會將 `spec.deployment_spec.max_instances` 乘以 `spec.deployment_spec.resource_limits` 中每個執行個體的 `cpu` 與 `memory`，並檢查這個單一代理程式的尖峰分配是否符合基礎服務專案的區域限制。如果您未指定 `max_instances`，Agent Runtime 會套用預設值（例如 `200`），在限制較低的區域中，乘以所設定的每個執行個體 `cpu` 或 `memory` 後，可能會超過支援的執行個體數量上限。

**建議解決方式**：

- 將 `spec.deployment_spec.max_instances` 設為錯誤訊息中顯示的上限值（或更少）。
- 降低 `spec.deployment_spec.resource_limits` 中每個執行個體的 `cpu` 或 `memory` 值。
- 將代理程式部署至限制較高的另一個支援區域。

**不適用的解決方式**：

- 在您專案的 Google Cloud Quotas 頁面上請求提高配額沒有任何效果，因為此限制是在 Google 代管的服務專案上強制執行，而非您的專案。
- 刪除專案中的其他代理程式，或在不變更 `max_instances` 或 `resource_limits` 的情況下重試，都無法解決此錯誤，因為這項檢查是將單一部署的尖峰分配與靜態限制進行比對。

### Agent Gateway 查詢遭到節流

**問題**：

部署或更新使用 Agent Gateway 的代理程式失敗，狀態為 `429`、`RESOURCE_EXHAUSTED`（`REASONING_ENGINE_AGENT_GATEWAY_LOOKUP_THROTTLED`），並顯示類似以下的訊息：

    The Reasoning Engine could not be created or updated because the request to look up Agent Gateway `projects/PROJECT_NUMBER/locations/LOCATION/agentGateways/AGENT_GATEWAY_ID` was throttled. Wait about a minute, then try again.

**可能原因**：

在部署或更新開始之前，Agent Runtime 會查詢代理程式 `spec.deployment_spec.agent_gateway_config` 中的每個 [Agent Gateway](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/agent-gateway-runtime-deploy.md.txt) 以驗證請求。此錯誤表示該查詢暫時受到速率限制。請求在部署或更新開始之前就遭到拒絕，因此您的代理程式不會被建立或變更。

**建議解決方式**：

- 等待約一分鐘，然後重試部署或更新。
- 在自動化工作流程中，以指數退避方式重試請求。
- 如果錯誤持續發生，請[聯絡支援團隊](https://docs.cloud.google.com/gemini-enterprise-agent-platform/resources/agent-support.md.txt)。

**不適用的解決方式**：

- 變更代理程式的程式碼、`requirements` 或 `resource_limits` 無法解決此錯誤，查看容器或 Agent Gateway 流量記錄也不會顯示錯誤，因為請求在 Agent Runtime 建置或啟動您的代理程式容器之前就遭到拒絕。

## Secret Manager 存取錯誤

**問題**：

部署失敗，狀態為 `400`、`INVALID_ARGUMENT`（`REASONING_ENGINE_SECRET_ACCESS_DENIED`），並顯示類似以下的訊息：

    The Reasoning Engine could not access `projects/PROJECT_NUMBER/secrets/SECRET_ID/versions/VERSION_ID` referenced by `spec.deployment_spec.secret_env` (reason: FAILURE_REASON).

**可能原因**：

- **`NOT_FOUND`**：`secret_env` 中指定的秘密 ID 或版本 ID 在與已部署代理程式相同的專案的 Secret Manager 中不存在，或含有錯字。
- **`DESTROYED`** 或 **`DISABLED`**：Secret Manager 中參照的秘密版本處於已毀損或已停用狀態。
- **`PERMISSION_DENIED`**：在以服務帳戶為基礎的部署（自訂 `service_account` 或預設的 AI Platform Reasoning Engine Service Agent）中，所設定的服務帳戶在部署驗證期間，於參照的秘密上沒有 Secret Manager Secret Accessor 角色（`roles/secretmanager.secretAccessor`）。

**建議解決方式**：

- **針對 `NOT_FOUND`、`DESTROYED` 或 `DISABLED`**：
  1. 在您部署代理程式之專案的 [Secret Manager 頁面](https://console.cloud.google.com/security/secret-manager)中，確認 `secret_env` 中參照的每個 `SECRET_ID` 與 `VERSION_ID` 都存在，且處於**已啟用**狀態。
  2. 如果參照的版本已停用或已毀損，請啟用有效的版本，或更新 `secret_env` 以參照已啟用的版本。
- **針對 `PERMISSION_DENIED`**：
  請依照[管理秘密的存取權](https://docs.cloud.google.com/secret-manager/docs/manage-access-to-secrets.md.txt)，將 **Secret Manager Secret Accessor** 角色（`roles/secretmanager.secretAccessor`）授予代理程式上設定的專用[自訂服務帳戶](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/runtime/setup#custom-service-account)在該特定秘密上的權限（或改用隔離的[代理程式身分](https://docs.cloud.google.com/gemini-enterprise-agent-platform/troubleshooting/agent-deployment#secret-access-agent-identity)）。

  > [!CAUTION]
  > **注意：** 請避免將 `roles/secretmanager.secretAccessor` 授予共用的預設 AI Platform Reasoning Engine Service Agent（`service-PROJECT_NUMBER@gcp-sa-aiplatform-re.iam.gserviceaccount.com`）。該服務代理程式由專案中所有未設定代理程式身分或自訂服務帳戶的代理程式共用，因此任何有權在專案中部署或更新代理程式的主體，都可以存取授予它的秘密（甚至不使用 `secret_env`，直接從代理程式程式碼呼叫 Secret Manager）。

### 使用 `secret_env` 與 `AGENT_IDENTITY` 時容器啟動失敗

**問題**：

設定了 `identity_type = AGENT_IDENTITY` 與 `secret_env` 的代理程式，在容器啟動期間失敗或逾時（而不是在部署驗證期間傳回 `REASONING_ENGINE_SECRET_ACCESS_DENIED`）。

**可能原因**：

對於 `AGENT_IDENTITY` 部署，Agent Runtime 會略過部署時的秘密存取驗證，並在容器啟動時擷取參照的秘密。如果您在初次建立時傳入 `secret_env`（在已佈建的代理程式身分存在且已獲授存取權之前）、已佈建的代理程式身分在參照的秘密上缺少 `roles/secretmanager.secretAccessor`，或參照的秘密版本遺失（`NOT_FOUND`）、已停用（`DISABLED`）或已毀損（`DESTROYED`），容器啟動就會反覆無法擷取該秘密。

**建議解決方式**：

1. 先以 `AGENT_IDENTITY` 建立代理程式，不要加上 `secret_env`。
2. 請依照[管理秘密的存取權](https://docs.cloud.google.com/secret-manager/docs/manage-access-to-secrets.md.txt)，將 `roles/secretmanager.secretAccessor` 授予代理程式已佈建的[代理程式身分](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/agent-identity#grant-access-agent)在該特定秘密上的權限（指定 IAM 成員時，在 `spec.effective_identity` 前加上 `principal://`——例如 `--member="principal://EFFECTIVE_IDENTITY"`）。
3. 確認每個參照的秘密版本都存在且已啟用，並更新代理程式以附加 `secret_env`。限制代理程式上的 `aiplatform.reasoningEngines.update` 權限，讓只有經授權的主體才能修改以其身分執行的程式碼。

## Agent Gateway 繫結錯誤

如果您[透過 Agent Gateway 路由流量](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/agent-gateway-runtime-deploy)，且部署或更新代理程式在代理程式啟動之前就失敗，可能是由下列其中一個問題所致：

### Agent Gateway 繫結逾時

**問題**：

部署或更新代理程式失敗，狀態為 `504`、`DEADLINE_EXCEEDED`（`REASONING_ENGINE_AGENT_GATEWAY_PROVISION_TIMEOUT`），並顯示類似以下的訊息：

    The Reasoning Engine timed out waiting for an in-progress operation on shared Agent Gateway `projects/PROJECT_NUMBER/locations/LOCATION/agentGateways/AGENT_GATEWAY_ID` to finish. Wait for the other operation to complete, then try again.

**可能原因**：

同一個專案與區域中的 Agent Runtime 代理程式，共用與每個已設定 [Agent Gateway](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/agent-gateway-runtime-deploy.md.txt) 的單一繫結。設定或拆除共用繫結，可能比將代理程式附加至使用中的繫結多花幾分鐘。如果同一個專案與區域中的另一個繫結或解除繫結作業未在允許的時間內完成，您的部署或更新就會逾時。常見原因可能包括下列各項：

- **並行的初次繫結**：您在初次共用設定完成之前，將同一個專案與區域中的多個代理程式繫結至某個 Agent Gateway。
- **進行中的解除繫結**：您解除繫結或刪除專案與區域中最後一個繫結閘道的代理程式，然後在共用拆除完成之前，將另一個代理程式繫結至相同或不同的閘道。
- **在繫結失敗後重試**：繫結閘道的部署或更新失敗，而您在 Agent Runtime 完成清理失敗的設定之前就重試。

**建議解決方式**：

- 等待幾分鐘，讓錯誤中提及之閘道上的其他作業完成，然後重試部署或更新。
- 若要繫結某個專案與區域中沒有使用中 Agent Gateway 繫結的多個代理程式，請先繫結一個代理程式，並等待該作業成功。然後再並行部署或更新其餘代理程式。
- 在自動化工作流程中，請避免在繫結其他代理程式之前，緊接著解除繫結或刪除專案與區域中最後一個繫結閘道的代理程式。移除最後一個繫結閘道的代理程式會拆除共用繫結，因此下一次部署會重複完整的設定程序。

**不適用的解決方式**：

- 查看容器記錄或 Agent Gateway 流量記錄，不會顯示此失敗的錯誤，因為逾時發生在 Agent Runtime 啟動您的代理程式容器之前。
- 變更代理程式的程式碼、`requirements` 或 `resource_limits`，並不會減少共用繫結的設定時間。

如果閘道繫結成功，但容器隨後無法啟動，請參閱 [Agent Runtime 啟動期間的錯誤](https://docs.cloud.google.com/gemini-enterprise-agent-platform/troubleshooting/troubleshoot-agent-gateway#bootstrap-errors)。

### Agent Gateway 繫結已中止

**問題**：

部署或更新代理程式失敗，狀態為 `409`、`ABORTED`（`REASONING_ENGINE_AGENT_GATEWAY_CONCURRENT_PROVISION_ABORTED`），並顯示類似以下的訊息：

    The Reasoning Engine could not be bound to Agent Gateway `projects/PROJECT_NUMBER/locations/LOCATION/agentGateways/AGENT_GATEWAY_ID` because a concurrent shared gateway provisioning operation failed and rolled back. Try again.

**可能原因**：

同一個專案與區域中的 Agent Runtime 代理程式，共用與每個已設定 Agent Gateway 的單一繫結。當您在共用繫結設定完成之前，將多個代理程式繫結至同一個閘道時，其中一個部署或更新會設定該繫結，其餘則等待它。如果該部署或更新在繫結準備就緒之前失敗，Agent Runtime 會回復該繫結，而每個等待它的部署或更新都會以此錯誤失敗。設定該繫結的部署或更新會回報它自己的錯誤，該錯誤可能與 Agent Gateway 無關。

**建議解決方式**：

- 等待至少 10 分鐘，讓 Agent Runtime 完成回復失敗的設定，然後重試部署或更新。在回復完成之前開始的重試，可能會以 `504`、`DEADLINE_EXCEEDED` 狀態失敗。請參閱 [Agent Gateway 繫結逾時](https://docs.cloud.google.com/gemini-enterprise-agent-platform/troubleshooting/agent-deployment#agent-gateway-provision-timeout)。
- 若要重試多個部署或更新，請先重試一個，並等待該作業成功，然後再並行重試其餘作業。如果第一個作業失敗，它會傳回根本錯誤，而不是 `409`、`ABORTED`（例如 [Agent Gateway 繫結暫時無法使用](https://docs.cloud.google.com/gemini-enterprise-agent-platform/troubleshooting/agent-deployment#agent-gateway-provision-unavailable)或[容器映像建置失敗](https://docs.cloud.google.com/gemini-enterprise-agent-platform/troubleshooting/agent-deployment#build-failed)），您可以在[錯誤目錄](https://docs.cloud.google.com/gemini-enterprise-agent-platform/troubleshooting#error-catalog)中查詢該錯誤。

**不適用的解決方式**：

- 查看容器記錄或 Agent Gateway 流量記錄，不會顯示此失敗的錯誤，因為失敗發生在 Agent Runtime 啟動您的代理程式容器之前。
- 變更代理程式的程式碼、`requirements` 或 `resource_limits` 沒有幫助，因為此錯誤是由另一個部署或更新所造成，而不是您的代理程式。

### Agent Gateway 繫結暫時無法使用

**問題**：

部署或更新代理程式失敗，狀態為 `503`、`UNAVAILABLE`（`REASONING_ENGINE_AGENT_GATEWAY_PROVISION_UNAVAILABLE`），並顯示類似以下的訊息：

    The Reasoning Engine could not be bound to Agent Gateway `projects/PROJECT_NUMBER/locations/LOCATION/agentGateways/AGENT_GATEWAY_ID` because network provisioning encountered a transient upstream service error. Try again.

**可能原因**：

當專案與區域中的第一個代理程式繫結至 Agent Gateway 時，Agent Runtime 會設定共用的 Google 代管網路資源，將代理程式連線至閘道。如果此設定所依賴的 Google Cloud 服務在多次自動重試後仍持續傳回暫時性錯誤，Agent Runtime 會回復該設定，而部署或更新會以此錯誤失敗。等待同一個設定的其他部署或更新，則會以 `409`、`ABORTED` 狀態失敗。請參閱 [Agent Gateway 繫結已中止](https://docs.cloud.google.com/gemini-enterprise-agent-platform/troubleshooting/agent-deployment#agent-gateway-concurrent-provision-aborted)。

**建議解決方式**：

- 等待至少 10 分鐘，讓 Agent Runtime 完成回復失敗的設定，然後重試部署或更新。在回復完成之前開始的重試，可能會以 `504`、`DEADLINE_EXCEEDED` 狀態失敗。請參閱 [Agent Gateway 繫結逾時](https://docs.cloud.google.com/gemini-enterprise-agent-platform/troubleshooting/agent-deployment#agent-gateway-provision-timeout)。
- 如果在多次重試後錯誤仍持續發生，請[聯絡支援團隊](https://docs.cloud.google.com/gemini-enterprise-agent-platform/resources/agent-support)，並附上失敗作業的名稱，格式為 `projects/PROJECT_ID/locations/LOCATION/operations/OPERATION_ID`。

**不適用的解決方式**：

- 變更代理程式的程式碼、`requirements` 或 `resource_limits` 沒有幫助，因為失敗發生在 Agent Runtime 部署您的代理程式之前。
- 為您的專案請求提高配額沒有任何效果，因為這些網路資源是由 Google 管理。

### Private Service Connect 介面與 Agent Gateway 衝突

**問題**：

部署或更新代理程式失敗，狀態為 `400`、`FAILED_PRECONDITION`（`REASONING_ENGINE_PSC_INTERFACE_AGENT_GATEWAY_CONFLICT`），並顯示類似以下的訊息：

    The Reasoning Engine could not be deployed because `spec.deployment_spec.psc_interface_config` (network attachment `projects/PROJECT_ID/regions/LOCATION/networkAttachments/NETWORK_ATTACHMENT_NAME`) and `spec.deployment_spec.agent_gateway_config.agent_to_anywhere_config` (Agent Gateway `projects/PROJECT_NUMBER/locations/LOCATION/agentGateways/AGENT_GATEWAY_ID`) are both set, and outbound traffic can use only one of them. Clear one of them with `update_mask=spec.deployment_spec.psc_interface_config` or `update_mask=spec.deployment_spec.agent_gateway_config`, then try again.

**可能原因**：

您的代理程式同時具有[Private Service Connect 介面](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/private-service-connect-interface)網路連接與 Agent-to-Anywhere [Agent Gateway](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/agent-gateway-runtime-deploy.md.txt)。兩種設定都會路由您代理程式的輸出流量，而代理程式只能透過其中一種設定傳送輸出流量。部署代理程式時，Agent Runtime 不接受這種組合；但在該檢查實施之前更新過的代理程式，可能仍同時具有兩種設定。失敗的部署或更新不會變更正在執行的代理程式，它會繼續使用先前的設定提供服務。

**建議解決方式**：

決定您代理程式的輸出流量應透過 Agent Gateway 傳送，還是透過您的網路連接傳送，然後呼叫 [`reasoningEngines.patch`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.reasoningEngines/patch.md.txt) 方法，以空值清除另一項設定：

- 如要保留 Agent Gateway，請使用 `update_mask=spec.deployment_spec.psc_interface_config`，並在請求主體中省略 `psc_interface_config`。
- 如要保留 Private Service Connect 介面，請使用 `update_mask=spec.deployment_spec.agent_gateway_config`，並在請求主體中省略 `agent_gateway_config`。

更新成功後，請重試失敗的部署或更新。

**不適用的解決方式**：

- 未清除其中一項設定就重試部署或更新，仍會以相同方式失敗。
- 檢查容器記錄或 Agent Gateway 流量記錄不會顯示此失敗的錯誤，因為失敗發生在 Agent Runtime 部署您的代理程式之前。

## 網路連接專案缺少 Agent Platform Service Agent

**問題**：

部署或更新設定了 [Private Service Connect 介面](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/private-service-connect-interface)的代理程式失敗，狀態為 `400`、`FAILED_PRECONDITION`（`REASONING_ENGINE_PSC_INTERFACE_SERVICE_AGENT_NOT_FOUND`），並顯示類似以下的訊息：

    The Reasoning Engine could not configure Private Service Connect interface network attachment `projects/ATTACHMENT_PROJECT_ID/regions/LOCATION/networkAttachments/NETWORK_ATTACHMENT_NAME` because the Vertex AI service agent `service-ATTACHMENT_PROJECT_NUMBER@gcp-sa-aiplatform.iam.gserviceaccount.com` does not exist in project `ATTACHMENT_PROJECT_ID`.

**可能原因**：

當 `spec.deployment_spec.psc_interface_config.network_attachment` 參照某個網路連接時，Agent Runtime 會使用擁有該網路連接之專案的 Agent Platform Service Agent，更新該網路連接的[接受清單](https://docs.cloud.google.com/vpc/docs/about-network-attachments#connection-policies)，以接受來自 Agent Runtime 的連線。當網路連接位於不同的專案中（例如共用 VPC 主機專案）時，在您的服務專案中部署代理程式，並不會在網路連接的專案中建立 Agent Platform Service Agent。如果網路連接的專案從未啟用 Agent Platform API，或其服務代理程式尚未建立，Agent Runtime 就無法更新該網路連接。

**建議解決方式**：

在擁有網路連接的專案（<var translate="no">ATTACHMENT_PROJECT_ID</var>）中完成下列步驟：

1. 啟用 Agent Platform API：

   ```bash
   gcloud services enable aiplatform.googleapis.com --project=ATTACHMENT_PROJECT_ID
   ```
2. 建立 Agent Platform Service Agent：

   ```bash
   gcloud beta services identity create --service=aiplatform.googleapis.com --project=ATTACHMENT_PROJECT_ID
   ```
3. 將 Compute Network Admin 角色（`roles/compute.networkAdmin`）在 <var translate="no">ATTACHMENT_PROJECT_ID</var> 上授予 Agent Platform Service Agent（`service-ATTACHMENT_PROJECT_NUMBER@gcp-sa-aiplatform.iam.gserviceaccount.com`）。

4. 如果網路連接位於共用 VPC 主機專案中，請將主機專案上的 Compute Network User 角色（`roles/compute.networkUser`）授予您部署代理程式之服務專案的 Agent Platform Service Agent。

5. 使用相同的網路連接重試部署或更新您的代理程式。

或者，在您部署代理程式的服務專案中建立網路連接。請參閱[搭配共用 VPC 使用 Private Service Connect 介面](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/private-service-connect-interface#using-with-vpc-shared-vpc)。

**不適用的解決方式**：

- 在同一個專案中以不同名稱建立新的網路連接，卻未建立 Agent Platform Service Agent，仍會以相同方式失敗。
- 查看容器記錄不會顯示此失敗的錯誤，因為失敗發生在 Agent Runtime 啟動您的代理程式容器之前。

## 支援資源

如果您的問題仍未解決，請參閱我們的[支援指南](https://docs.cloud.google.com/gemini-enterprise-agent-platform/resources/agent-support.md.txt)以取得協助。
