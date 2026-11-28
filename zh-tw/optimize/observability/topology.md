---
title: "拓撲"
original_title: "Topology"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/optimize/observability/topology"
lastmod: "2026-09-16T08:01:13+00:00"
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

您可以在 Gemini Enterprise Agent Platform 中查看代理程式關係，包括代理程式之間的通訊，
以及代理程式與 MCP 伺服器之間的通訊。

使用提供的查詢，您可以將查詢結果以拓撲圖或
表格形式探索。代理程式關係相關資訊可以幫助您瞭解
依附關係，並支援代理程式治理。

您可以查看已探索代理程式，以及已向
[Agent Registry](https://docs.cloud.google.com/agent-registry/overview) 註冊的代理程式的資料。Gemini Enterprise Agent Platform 會使用
彙總的追蹤資料來判定關係。

### 限制

- 查詢結果只包含符合下列條件的元件：
  - 代理程式的 [functional type](https://docs.cloud.google.com/app-hub/docs/reference/rest/v1/FunctionalType) 必須設定為 `AGENT`，且使用 ADK、Gemini Enterprise 或 Cloud Run 部署；或使用 GKE 部署並向 [Agent Registry](https://docs.cloud.google.com/agent-registry/overview) 註冊。
  - MCP 伺服器的 [functional type](https://docs.cloud.google.com/app-hub/docs/reference/rest/v1/FunctionalType) 必須設定為 `MCP`。包含使用 OneMCP、GKE 或 Cloud Run 部署的第一方 MCP 伺服器。其他 MCP 伺服器必須向 [Agent Registry](https://docs.cloud.google.com/agent-registry/overview) 註冊才會納入。
  - 其他元件，例如工具與模型，或 Workspace Agents，不會納入結果。
- 當 MCP 伺服器向 Agent Registry 註冊時，App Hub 會將其分類為共用資源，不會在拓撲圖中顯示連往其他節點的邊。此限制只適用於 MCP 伺服器被分類為共用資源的情況，不適用於應用程式專屬資源，例如 Gemini Enterprise 資料連接器或託管在 Cloud Run 上的 MCP 伺服器。

## 開始之前

1.


   啟用 App Hub、App Topology、Observability 與 Trace API。


   **啟用 API 所需的角色**


   如要啟用 API，您需要 `serviceusage.services.enable` 權限。若您
   建立了該專案，您很可能已經透過
   Owner 角色 (`roles/owner`) 擁有此權限。否則，您可以透過
   Service Usage Admin 角色 (`roles/serviceusage.serviceUsageAdmin`) 取得此權限。
   [瞭解如何授予角色](https://docs.cloud.google.com/iam/docs/granting-changing-revoking-access)。

   [啟用 API](https://console.cloud.google.com/apis/enableflow?apiid=apphub.googleapis.com,apptopology.googleapis.com,observability.googleapis.com,trace.googleapis.com&redirect=https://console.cloud.google.com)
2. 若您已將其他專案加入您的 [trace scope](https://docs.cloud.google.com/trace-scope/create-and-manage)，建議您也為那些專案啟用 Observability API。拓撲圖只會顯示與所選專案位於相同組織中的 trace scope 專案的追蹤資料。
3. [使用 OpenTelemetry 為您的 AI 應用程式進行檢測](https://docs.cloud.google.com/stackdriver/docs/instrumentation/ai-agent-overview)。

### 所需角色


如要取得
查看拓撲圖所需的權限，

請要求您的管理員在該專案上授予您
下列 IAM 角色：

- 查看圖表：[App Topology Viewer](https://docs.cloud.google.com/iam/docs/roles-permissions/apptopology#apptopology.viewer) (`roles/apptopology.viewer`)
- 查看已註冊代理程式資料：Agent Registry API Viewer (`agentregistry.viewer`)


如需授予角色的更多資訊，請參閱 [管理專案、資料夾與組織的存取權](https://docs.cloud.google.com/iam/docs/granting-changing-revoking-access)。


您也許還可以透過 [自訂
角色](https://docs.cloud.google.com/iam/docs/creating-custom-roles) 或其他 [預先定義的
角色](https://docs.cloud.google.com/iam/docs/roles-overview#predefined) 取得
所需權限。

## 查看專案的圖表

1. 在 Google Cloud 主控台中，前往 Topology 頁面。


   [前往 Topology](https://console.cloud.google.com/agent-platform/topology)

   <br />

2. 在專案挑選器中，選取包含您代理程式的專案。

3. 在 **Queries** 區段中，按一下查詢。

4. **Graph** 區段會顯示所選查詢的結果。

   拓撲圖完全可互動。您可以放大、縮小並拖曳
   節點，幫助您視覺化關係。如要開啟提供圖中節點其他詳細資訊的面板，請按一下該節點。
5. 如要以表格形式查看查詢結果，請按一下 **Table**。

   - 如要選取表格顯示的欄，請按一下 **Column display options**
   - 如要依特定屬性篩選表格，請在 **Filter** 欄位中選取屬性。
   - 您也可以依遞增或遞減順序排序每一欄。
6. 如要精修或自訂查詢，您可以在 Cloud Hub 中編輯所選查詢，並
   將結果以拓撲圖形式查看。按一下
   **Edit in Cloud Hub**。

如要查看所選專案中代理程式的其他資料，請查看
[Application Monitoring](https://docs.cloud.google.com/monitoring/docs/application-monitoring-ai-resources) 中的資訊主頁。

## 查看已註冊代理程式的圖表

1. 在 Google Cloud 主控台中，前往 Agent Registry 頁面。


   [前往 Agent Registry](https://console.cloud.google.com/agent-platform/agent-registry/agents)

   <br />

2. 在專案挑選器中，選取包含您代理程式的專案。

3. 在 **Agents** 分頁上，按一下您要查看的代理程式名稱。

4. 按一下 **Topology** 分頁。

5. 在 **Queries** 區段中，按一下查詢。

6. **Graph** 區段會顯示所選查詢的結果。

   拓撲圖完全可互動。您可以放大、縮小並拖曳
   節點，幫助您視覺化關係。如要開啟提供圖中節點其他詳細資訊的面板，請按一下該節點。
7. 如要以表格形式查看查詢結果，請按一下 **Table**。

   - 如要選取表格顯示的欄，請按一下 **Column display options**
   - 如要依特定屬性篩選表格，請在 **Filter** 欄位中選取屬性。
   - 您也可以依遞增或遞減順序排序每一欄。
8. 如要精修或自訂查詢，您可以在 Cloud Hub 中編輯所選查詢，並
   將結果以拓撲圖形式查看。按一下
   **Edit in Cloud Hub**。

如要查看所選代理程式的其他資料，請查看
[Application Monitoring](https://docs.cloud.google.com/monitoring/docs/application-monitoring-ai-resources) 中的資訊主頁。

## 後續步驟

- 在 Agent Registry 中 [註冊已探索的代理程式](https://docs.cloud.google.com/agent-registry/register-agents)。
- 在 [Cloud Hub](https://docs.cloud.google.com/hub/docs/app-topology) 中，為代理程式資料與其他資源建立自訂查詢。
