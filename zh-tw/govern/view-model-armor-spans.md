---
title: "查看 Model Armor 區間"
original_title: "View Model Armor Spans"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/view-model-armor-spans"
lastmod: "2026-11-20T00:25:24+00:00"
---

> [!WARNING]
>
> **Preview
> --- Model Armor trace spans**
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

本文件說明追蹤記錄中的 Model Armor 區間，以及如何查看其詳細資料。如需進一步瞭解追蹤記錄，請參閱[查看代理程式追蹤記錄](https://docs.cloud.google.com/gemini-enterprise-agent-platform/optimize/observability/traces)。

## 關於 Cloud Trace 與代理程式可觀測性

[*追蹤記錄*](https://docs.cloud.google.com/trace/docs/traces-and-spans.md.txt)代表一個請求在分散式應用程式各部分之間流經的路徑。也就是說，每筆追蹤記錄代表一項單一的端對端作業。由於追蹤記錄是由*區間*組成（區間是單一函式或作業的紀錄），您可以藉此追蹤請求的流向並檢查延遲資料。這些資訊有助於您找出問題的根本原因。

Cloud Trace 是 Google Cloud 的分散式追蹤系統，提供[探索追蹤記錄](https://docs.cloud.google.com/trace/docs/finding-traces.md.txt)或[以 SQL 分析追蹤資料](https://docs.cloud.google.com/trace/docs/analytics.md.txt)等功能。不過，許多 Google Cloud 服務，例如 [Application Monitoring](https://docs.cloud.google.com/monitoring/docs/about-application-monitoring.md.txt) 與 Agent Registry，都能顯示 Cloud Trace 所管理的資料。這些服務讓您可以在所使用的服務情境中查看追蹤資料。

## 事前準備

1.


   啟用 Cloud Trace、Cloud Logging、Telemetry 與 Model Armor API（如有尚未啟用者）。


   **啟用 API 所需的角色**


   如要啟用 API，您需要 `serviceusage.services.enable` 權限。如果專案是您建立的，您很可能已透過 Owner 角色（`roles/owner`）擁有此權限。否則，您可以透過 Service Usage Admin 角色（`roles/serviceusage.serviceUsageAdmin`）取得此權限。
   [瞭解如何授予角色](https://docs.cloud.google.com/iam/docs/granting-changing-revoking-access.md.txt)。

   [啟用 API](https://console.cloud.google.com/apis/enableflow?apiid=cloudtrace.googleapis.com,logging.googleapis.com,telemetry.googleapis.com,modelarmor.googleapis.com)
2. 為您的代理程式[設定追蹤功能](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/tracing.md.txt)。
3. 在閘道上[設定 Model Armor](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/configure-model-armor)，或在 [Google Cloud MCP 伺服器](https://docs.cloud.google.com/model-armor/model-armor-mcp-google-cloud-integration)上設定。

### 所需的角色


如要取得查看追蹤資料所需的權限，

請管理員在您的專案上授予您
下列 IAM 角色：

- [Cloud Trace User](https://docs.cloud.google.com/iam/docs/roles-permissions/cloudtrace.md.txt#cloudtrace.user)（`roles/cloudtrace.user`）
- [Logs Viewer](https://docs.cloud.google.com/iam/docs/roles-permissions/logging.md.txt#logging.viewer)（`roles/logging.viewer`）


如需進一步瞭解如何授予角色，請參閱[管理專案、資料夾和機構的存取權](https://docs.cloud.google.com/iam/docs/granting-changing-revoking-access.md.txt)。


您也可以透過[自訂角色](https://docs.cloud.google.com/iam/docs/creating-custom-roles)或其他[預先定義的角色](https://docs.cloud.google.com/iam/docs/roles-overview#predefined)取得所需權限。

如需瞭解您可能需要的其他角色，請參閱 [Cloud Trace 存取控制](https://docs.cloud.google.com/trace/docs/iam)與 [Cloud Logging 存取控制](https://docs.cloud.google.com/logging/docs/access-control)。

## 支援的酬載

如需支援的酬載清單，請參閱[支援與不支援的酬載](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/configure-model-armor#supported-unsupported-payloads)。

對於包含不支援酬載的請求，Model Armor 會產生一個帶有錯誤的區間。

## Model Armor 區間名稱與屬性

可用的 Model Armor 區間如下：

- 父區間：`apply_guardrail "Google Cloud Model Armor"`
- 子區間：`Request Path`
- 子區間：`Response Path`

以下各節列出 Model Armor 區間的所有可能屬性。並非每個區間都會出現所有屬性。
這些屬性名稱可能會有所變更。

### 父區間屬性

父區間 `apply_guardrail "Google Cloud Model Armor"` 具有下列屬性：

- `cloud.provider`：與該作業相關聯的雲端服務供應商。
- `cloud.region`：作業發生的 Google Cloud 區域。
- `gcp.project_id`：作業發生的專案 ID。
- `rpc.system`：該作業所使用的底層遠端程序呼叫（RPC）架構或通訊協定，例如 `grpc`。
- `service.name`：與該作業相關聯的 Google Cloud 服務。對於 Model Armor 區間，此欄位的值為 `modelarmor`。

### Request Path 屬性

`Request Path` 子區間具有下列屬性：

- `gen_ai.security.target.type`：防護措施所套用的內容或動作類型。在 `Request Path` 區間中，此值一律為 `input`。
- `gen_ai.security.decision.type`：Model Armor 所套用的判定或動作。值為 `modify` 表示 Model Armor 已依照所提供的範本，將內容中的敏感資料遮蓋（*去識別化*）。
- `gen_ai.security.decision.code`：安全性決策的數字代碼。
- `gen_ai.security.decision.reason`：使用者可讀的決策原因。
- `gen_ai.security.policy.id`：Model Armor 範本的完整資源名稱，格式為 `projects/PROJECT_ID/locations/LOCATION/templates/MODEL_ARMOR_TEMPLATE_ID`。
- `gen_ai.security.policy.name`：該作業所使用的 Model Armor 範本名稱。
- `gcp.modelarmor.filter.match.state`：內容是否違反任何 [Model Armor 篩選器](https://docs.cloud.google.com/model-armor/overview.md.txt#ma-filters)（也稱為*偵測器*）。
- `gcp.modelarmor.violations`：內容所違反的 Model Armor 篩選器。值為 `deidentified` 表示 Model Armor 已依照所提供的範本，將內容中的敏感資料遮蓋。
- `gcp.modelarmor.rai.violations`：內容所違反的負責任 AI 類別。如需進一步資訊，請參閱[負責任 AI 安全篩選器](https://docs.cloud.google.com/model-armor/overview#ma-responsible-ai-safety-categories)。
- `gcp.modelarmor.sdp.info_types`：Sensitive Data Protection 篩選器所識別出的敏感資料類型（例如 `EMAIL_ADDRESS` 或 `PHONE_NUMBER`）。
- `error.type`：所發生錯誤的識別碼。

### Response Path 屬性

`Response Path` 子區間具有下列屬性：

- `gen_ai.security.target.type`：防護措施所套用的內容或動作類型。在 `Response Path` 區間中，此值一律為 `output`。
- `gen_ai.security.decision.type`：Model Armor 所套用的判定或動作。值為 `modify` 表示 Model Armor 已依照所提供的範本，將內容中的敏感資料遮蓋（*去識別化*）。
- `gen_ai.security.decision.code`：安全性決策的數字代碼。
- `gen_ai.security.decision.reason`：使用者可讀的決策原因。
- `gen_ai.security.policy.id`：Model Armor 範本的完整資源名稱，格式為 `projects/PROJECT_ID/locations/LOCATION/templates/MODEL_ARMOR_TEMPLATE_ID`。
- `gen_ai.security.policy.name`：該作業所使用的 Model Armor 範本名稱。
- `gcp.modelarmor.filter.match.state`：內容是否違反任何 [Model Armor 篩選器](https://docs.cloud.google.com/model-armor/overview.md.txt#ma-filters)（也稱為*偵測器*）。
- `gcp.modelarmor.violations`：內容所違反的 Model Armor 篩選器。值為 `deidentified` 表示 Model Armor 已依照所提供的範本，將內容中的敏感資料遮蓋。
- `gcp.modelarmor.rai.violations`：內容所違反的負責任 AI 類別。如需進一步資訊，請參閱[負責任 AI 安全篩選器](https://docs.cloud.google.com/model-armor/overview#ma-responsible-ai-safety-categories)。
- `gcp.modelarmor.sdp.info_types`：Sensitive Data Protection 篩選器所識別出的敏感資料類型（例如 `EMAIL_ADDRESS` 或 `PHONE_NUMBER`）。
- `error.type`：所發生錯誤的識別碼。

## 查看 Model Armor 區間的詳細資料

如要查看 Model Armor 區間及其詳細資料（包括其屬性與 DAG），請按照下列步驟操作：

1. 在 Google Cloud 控制台中，前往 Agent Registry。[前往 Agent Registry](https://console.cloud.google.com/projectselector2/agent-platform/agent-registry?supportedpurview=project)

2. 選取您的專案。
3. 按一下代理程式的名稱。
4. 按一下 **Traces** 分頁標籤。
5. 按一下您要查看的追蹤記錄 ID。如果該追蹤記錄涉及 Model Armor 區間，追蹤記錄中會包含 `apply_guardrail "Google Cloud Model Armor"` 區間。
6. 探索追蹤記錄：

   - 如要以有向無環圖（DAG）形式查看追蹤記錄，請按一下 **Graph** 檢視。此檢視會將代理程式的執行追蹤記錄呈現為節點連結圖。DAG 著重呈現不同追蹤區間之間的因果關係與相依性，並顯示一個作業如何觸發下一個作業。圖中的每個節點都是一個區間。
   - 如要以時間軸形式查看追蹤記錄，請按一下 **Timeline** 檢視。時間軸中的每個長條都代表一個區間。
7. 按一下區間即可查看其屬性。

或者，按一下 **View in Cloud Trace**，透過 **Trace explorer** 查看專案中的所有區間。[套用區間篩選器](https://docs.cloud.google.com/trace/docs/finding-traces#apply-span-filters)即可搜尋 `apply_guardrail "Google Cloud Model Armor"` 區間。

## 後續步驟

- [為您的代理程式設定追蹤功能](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/tracing.md.txt)
- [在閘道上設定 Model Armor](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/configure-model-armor.md.txt)
- [監控內容安全性](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/monitor-content-security.md.txt)
- [查看代理程式追蹤記錄](https://docs.cloud.google.com/gemini-enterprise-agent-platform/optimize/observability/traces.md.txt)
