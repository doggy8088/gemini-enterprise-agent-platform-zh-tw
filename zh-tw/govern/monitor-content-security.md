---
title: "監控內容安全"
original_title: "Monitor Content Security"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/monitor-content-security"
lastmod: "2026-11-20T00:35:26+00:00"
---

> [!WARNING]
>
> **Preview
> --- Model Armor insights**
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

本文件說明如何查看來自 [Model Armor](https://docs.cloud.google.com/model-armor/overview.md.txt) 的內容安全深入分析，適用於[支援的 AI 代理程式](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/monitor-content-security#supported-agents)。

Model Armor 會篩查請求與回應中的安全風險，例如間接提示詞注入攻擊、機敏資料外洩，以及有害內容的產生或提供。詳情請參閱 [Model Armor](https://docs.cloud.google.com/model-armor/overview.md.txt)。

您可以在以下層級查看 Model Armor 作業的結果：

- [頂層檢視](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/monitor-content-security.md.txt#view-security-insights-all-agents)：專案中所有支援的 AI 代理程式的深入分析
- [代理程式層級檢視](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/monitor-content-security.md.txt#view-security-insights-single-agent)：單一 AI 代理程式的深入分析

## 事前準備

1. 在專案中[於一或多個閘道上設定 Model Armor](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/configure-model-armor)。
2. 若要監控與 Google Cloud MCP 伺服器通訊的代理程式，請[為 MCP 伺服器設定 Model Armor](https://docs.cloud.google.com/model-armor/model-armor-mcp-google-cloud-integration)。
3. 為您的代理程式[設定追蹤](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/tracing)。

<br />

### 必要角色


若要取得監控內容安全違規所需的權限，

請管理員在專案上授予您下列 IAM 角色：

- [Observability View Accessor](https://docs.cloud.google.com/iam/docs/roles-permissions/observability.md.txt#observability.viewAccessor) (`roles/observability.viewAccessor`)
- [Observability Analytics User](https://docs.cloud.google.com/iam/docs/roles-permissions/observability.md.txt#observability.analyticsUser) (`roles/observability.analyticsUser`)
- [Logs Viewer](https://docs.cloud.google.com/iam/docs/roles-permissions/logging.md.txt#logging.viewer) (`roles/logging.viewer`)
- [Logs View Accessor](https://docs.cloud.google.com/iam/docs/roles-permissions/logging.md.txt#logging.viewAccessor) (`roles/logging.viewAccessor`)


如需瞭解如何授予角色，請參閱[管理專案、資料夾與機構的存取權](https://docs.cloud.google.com/iam/docs/granting-changing-revoking-access.md.txt)。


這些預先定義的角色包含

監控內容安全違規所需的權限。若要查看確切所需的權限，請展開 **Required permissions** 區段：


#### 必要權限

監控內容安全違規需要下列權限：

- `monitoring.monitoredResourceDescriptors.list`
- `monitoring.metricDescriptors.list`


您也可能透過[自訂角色](https://docs.cloud.google.com/iam/docs/creating-custom-roles.md.txt)或其他[預先定義的角色](https://docs.cloud.google.com/iam/docs/roles-overview.md.txt#predefined)取得這些權限。

### 支援的代理程式

**Security** 分頁只會填入下列代理程式的 Model Armor 深入分析：

- 部署於 Agent Runtime、且受[已設定 Model Armor 的閘道](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/configure-model-armor)治理的代理程式。
- 部署於 Agent Runtime、且[與 Google Cloud MCP 伺服器通訊](https://docs.cloud.google.com/model-armor/model-armor-mcp-google-cloud-integration)的代理程式。
- 部署於 Agent Runtime、且所在專案已[設定 Model Armor 下限設定](https://docs.cloud.google.com/model-armor/configure-floor-settings#configure-floor-settings)的代理程式。

## 查看專案中支援的 AI 代理程式的內容深入分析（頂層檢視）

若要查看專案中所有支援的 AI 代理程式的內容安全深入分析，請按照下列步驟操作：

1. 在 Google Cloud 控制台中，前往 Gemini Enterprise Agent Platform 的 **Security** 分頁。

   [前往 Security](https://console.cloud.google.com/projectselector2/agent-platform/security?supportedpurview=project)
2. 選取您的專案。

如果 **Security** 分頁上沒有顯示內容安全深入分析，且您的專案中有[支援的 AI 代理程式](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/monitor-content-security.md.txt#supported-agents)，請[確認您已為代理程式設定追蹤](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/tracing)。

## 查看 AI 代理程式的內容深入分析（代理程式層級檢視）

若要查看支援的代理程式的內容安全深入分析，請按照下列步驟操作：

1. 在 Google Cloud 控制台中，前往 Agent Registry。[前往 Agent Registry](https://console.cloud.google.com/projectselector2/agent-platform/agent-registry?supportedpurview=project)

2. 選取您的專案。
3. 按一下代理程式的名稱。
4. 按一下 **Security** 分頁。

## 查看被標記或被封鎖的互動次數

前往[頂層](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/monitor-content-security.md.txt#view-security-insights-all-agents)或[代理程式層級](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/monitor-content-security.md.txt#view-security-insights-single-agent)的 **Security** 分頁。

在 **Security** 分頁上，查看互動次數，包括被標記與被封鎖的互動。**Security** 分頁會顯示下列指標：

- **Total interactions**：由 Model Armor 分析的提示詞與回應總數。
- **Interactions flagged**：違反 Model Armor 範本或下限設定中所設定政策的互動次數。
- **Interactions blocked**：若您將 Model Armor 設定為 [`INSPECT_AND_BLOCK`](https://docs.cloud.google.com/model-armor/manage-templates.md.txt#templates-metadata) 模式，則為被封鎖的互動次數。這些被封鎖的互動違反了下限設定或範本。

> [!NOTE]
> **Note:** When Model Armor is configured in `INSPECT_ONLY` mode, violations are logged, but requests proceed to the model. In this mode, you can check what actions Model Armor might take, and because requests aren't blocked, you can also check if the model refused the request independently. Check the `SanitizeOperationLogEntry` records in Cloud Logging and not just the response body.

## 監控內容安全違規

前往[頂層](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/monitor-content-security.md.txt#view-security-insights-all-agents)或[代理程式層級](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/monitor-content-security.md.txt#view-security-insights-single-agent)的 **Security** 分頁。

在 **Violations over time** 圖表中，監控一段時間內偵測到的違規次數。

偵測到的違規會歸類為下列領域：

- **Prompt injections and jailbreaks**：內容違規，表示存在含有惡意指令或越獄嘗試的提示詞。詳情請參閱[提示詞注入與越獄偵測](https://docs.cloud.google.com/model-armor/overview.md.txt#ma-prompt-injection)。
- **Malicious URL**：內容違規，表示存在惡意 URL。詳情請參閱[惡意 URL 偵測](https://docs.cloud.google.com/model-armor/overview#ma-malicious-url-detection)。
- **Responsible AI**：由安全篩選器偵測到的內容違規，例如騷擾與仇恨言論。完整的負責任 AI 類別清單請參閱[負責任 AI 安全篩選器](https://docs.cloud.google.com/model-armor/overview#ma-responsible-ai-safety-categories)。
- **Sensitive data**：涉及[機敏資訊類型](https://docs.cloud.google.com/sensitive-data-protection/docs/infotypes-reference.md.txt)或您自行定義的[自訂資訊類型](https://docs.cloud.google.com/sensitive-data-protection/docs/creating-custom-infotypes)存在的內容違規。詳情請參閱 [Sensitive Data Protection](https://docs.cloud.google.com/model-armor/overview.md.txt#ma-sensitive-data-prot)。

  > [!NOTE]
  > **Note:** Counts for sensitive data content violations are included in the total violations count but aren't displayed in a separate category.

如需瞭解這些偵測器的更多資訊，請參閱 [Model Armor 篩選器](https://docs.cloud.google.com/model-armor/overview#ma-filters)。

## 找出違規次數最多的代理程式

前往[頂層](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/monitor-content-security.md.txt#view-security-insights-all-agents)的 **Security** 分頁。

**Security** 分頁會顯示違規次數最多的前 10 名代理程式。清單會顯示每個代理程式的代理程式 ID，以及為該代理程式偵測到的違規次數。

若要查看清單中特定代理程式的 Model Armor 深入分析，請前往 Agent Registry 以代理程式 ID 搜尋該代理程式。接著，前往該代理程式的[代理程式層級](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/monitor-content-security.md.txt#view-security-insights-single-agent) **Security** 分頁。

[前往 Agent Registry](https://console.cloud.google.com/projectselector2/agent-platform/agent-registry?supportedpurview=project)

## 使用 SQL 查詢與分析遙測資料

若要查詢與分析來自 Model Armor 的遙測資料，請使用 Observability Analytics，它提供以 SQL 為基礎的查詢介面。

1. 前往[頂層](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/monitor-content-security.md.txt#view-security-insights-all-agents) **Security** 分頁。
2. 針對您要查詢的檢視，按一下 **More chart options \> Explore in Observability Analytics**。

如需使用 Observability Analytics 的一般說明，請參閱[使用 Observability Analytics 查詢與分析遙測資料](https://docs.cloud.google.com/stackdriver/docs/observability/analytics)。

## 將違規資料下載為 PNG 或 CSV 檔案

若要將違規資料下載為 PNG 或 CSV 檔案，請按照下列步驟操作：

1. 在 **Security** 分頁的 **Violations over time** 檢視中，選取您要下載資料的期間。
2. 按一下 **More chart options \> Download**。
3. 按一下 **Download PNG** 或 **Download CSV**，以下載您偏好格式的資料。

## 在 Logs Explorer 中查看非結構化安全記錄項目

若要在 **Logs Explorer** 中查詢原始文字安全記錄項目，您可以使用 `logName` 欄位搜尋 Model Armor 淨化內容結果。

若要查詢這些記錄，請完成下列步驟：

1. 在 Google Cloud 控制台中，前往 **Logs Explorer** 頁面。

   [前往 Logs Explorer](https://console.cloud.google.com/logs)
2. 按一下 **Show query** 切換開關。

3. 將下列內容貼到查詢欄位中：

   ```
   logName="projects/PROJECT_ID/logs/modelarmor.googleapis.com%2Fsanitize_operations"
   ```

   將 `PROJECT_ID` 換成您的 Google Cloud 專案 ID。
4. 按一下 **Run query**。

如需瞭解記錄篩選器與新鮮度視窗如何影響結果，請參閱閘道監控頁面上的[記錄新鮮度警告](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/gateways/monitor-agent-gateway.md.txt#log-names)。

## 後續步驟

Guide

### [Model Armor 稽核記錄](https://docs.cloud.google.com/model-armor/audit-logging-model-armor.md.txt)


瞭解 Model Armor 的稽核記錄。

Guide

### [設定 Model Armor 的記錄功能](https://docs.cloud.google.com/model-armor/configure-logging.md.txt)


瞭解如何設定 Model Armor 的記錄功能。

Troubleshooting

### [排解 Model Armor 問題](https://docs.cloud.google.com/model-armor/troubleshooting.md.txt)


瞭解如何排解 Model Armor 問題。
