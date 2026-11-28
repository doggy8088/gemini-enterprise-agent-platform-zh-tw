---
title: "查看 Agent Registry 拓撲"
original_title: "View Agent Registry Topology"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/topology/view-agent-registry-topology"
lastmod: "2026-11-20T00:25:24+00:00"
---

在 [Agent Registry](https://docs.cloud.google.com/agent-registry/overview.md.txt) 中，您可以查看拓撲圖，顯示代理程式或 AI 應用程式的進出流量。分析此圖有助於瞭解代理程式或 AI 應用程式是否正與受信任的代理程式、MCP 伺服器及端點通訊。

若要取得更多關於代理程式資源的深入分析，請在 [Topology 頁面](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/topology/view-project-topology.md.txt)上使用查詢建構工具。您可以將與代理程式相關的可觀測性、安全性、軟體供應鏈及基礎架構資源資料視覺化呈現。

拓撲資料適用部分[限制](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/topology.md.txt#limitations)。

## 事前準備

本說明假設您已
[設定 Agent Registry](https://docs.cloud.google.com/agent-registry/setup.md.txt) 並註冊您的代理程式
資源。

1. 若要查看代理程式流量，
   請[為您的 AI 應用程式進行檢測](https://docs.cloud.google.com/stackdriver/docs/instrumentation/ai-agent-overview)。


2.


   如果 App Hub、App Topology、Cloud Asset Inventory 與 Observability API 尚未啟用，請將其啟用。


   **啟用 API 所需的角色**


   若要啟用 API，您需要 `serviceusage.services.enable` 權限。如果專案是您建立的，您可能已透過 Owner 角色（`roles/owner`）擁有此權限。否則，您可以透過 Service Usage Admin 角色（`roles/serviceusage.serviceUsageAdmin`）取得此權限。
   [瞭解如何授予角色](https://docs.cloud.google.com/iam/docs/granting-changing-revoking-access.md.txt)。

   [啟用 API](https://console.cloud.google.com/apis/enableflow?apiid=apphub.googleapis.com,cloudasset.googleapis.com,apptopology.googleapis.com,observability.googleapis.com&redirect=https://console.cloud.google.com)
3.
   [確認您的 Google Cloud 專案已啟用計費功能](https://docs.cloud.google.com/billing/docs/how-to/verify-billing-enabled.md.txt#confirm_billing_is_enabled_on_a_project)。

4. 如果您在 VPC Service Controls 邊界內保護服務，請更新該邊界，將 App Topology 及提供底層資料的服務納入。[瞭解詳情](https://docs.cloud.google.com/app-topology/use-vpc-sc.md.txt)。

### 所需角色


若要取得在 Agent Registry 中查看拓撲圖所需的權限，

請管理員在您要使用 App Topology 的專案上，授予您下列 IAM 角色：

- [App Topology Viewer](https://docs.cloud.google.com/iam/docs/roles-permissions/apptopology.md.txt#apptopology.viewer)（`roles/apptopology.viewer`）
- [Agent Registry API Viewer](https://docs.cloud.google.com/iam/docs/roles-permissions/agentregistry.md.txt#agentregistry.viewer)（`roles/agentregistry.viewer`）


如需授予角色的詳細資訊，請參閱[管理專案、資料夾和組織的存取權](https://docs.cloud.google.com/iam/docs/granting-changing-revoking-access.md.txt)。


這些預先定義的角色包含

在 Agent Registry 中查看拓撲圖所需的權限。若要查看確切所需的權限，請展開**所需權限**一節：


#### 所需權限

在 Agent Registry 中查看拓撲圖需要下列權限：

- 取得探索到的資源資料：`apptopology.discoveredResourcesTopologies.generate`
- 取得資源資料：`apptopology.sreDomainTopologies.generate`


您也許還能透過[自訂角色](https://docs.cloud.google.com/iam/docs/creating-custom-roles.md.txt)或其他[預先定義的角色](https://docs.cloud.google.com/iam/docs/roles-overview.md.txt#predefined)取得這些權限。

## 查看代理程式拓撲

1. 在 Google Cloud 控制台中，前往 Agent Registry 頁面。


   [前往 Agent Registry](https://console.cloud.google.com/agent-platform/agent-registry/agents)

   <br />

2. 在專案選擇器中，選取包含您代理程式的專案。

3. 在 **Agents** 分頁中，按一下您要查看的代理程式名稱。

4. 按一下 **Topology** 分頁。

5. 在 **Quick Queries** 區段中，按一下某個查詢。如果有符合查詢的結果，就會顯示拓撲圖。

6. 探索拓撲圖。此圖顯示符合查詢的資源，以及它們之間的關係。

   - 圖示代表節點，也就是探索到與已註冊的資源及其資源類型。
   - 線條代表連線，也就是節點之間的關係。

   ![An example topology graph with a selected node](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/images/topology-graph.png)

   您可以透過下列方式與拓撲互動：
   - 透過縮放或重新調整節點位置來變更視覺化呈現。
   - 將游標停留在兩個節點之間的連線上，查看該連線的標籤。
   - 選取節點或連線，取得相關資訊。
   - 按一下 **Toggle panel**，隱藏或顯示查詢面板。

若要查看所選代理程式的其他資料，請查看
[Application Monitoring](https://docs.cloud.google.com/monitoring/docs/application-monitoring-ai-resources.md.txt) 中的資訊主頁。

## 查看 AI 應用程式拓撲

1. 在 Google Cloud 控制台中，前往 Agent Registry 頁面。


   [前往 Agent Registry](https://console.cloud.google.com/agent-platform/agent-registry/agents)

   <br />

2. 在專案選擇器中，選取包含您 AI 應用程式的專案。

3. 在 **AI applications** 分頁中，按一下您要查看的代理程式名稱。

4. 按一下 **Topology** 分頁。

5. 在 **Quick Queries** 區段中，按一下某個查詢。如果有符合查詢的結果，就會顯示拓撲圖。

6. 探索拓撲圖。此圖顯示符合查詢的資源，以及它們之間的關係。

   - 圖示代表節點，也就是探索到與已註冊的資源及其資源類型。
   - 線條代表連線，也就是節點之間的關係。

   ![An example topology graph with a selected node](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/images/topology-graph.png)

   您可以透過下列方式與拓撲互動：
   - 透過縮放或重新調整節點位置來變更視覺化呈現。
   - 將游標停留在兩個節點之間的連線上，查看該連線的標籤。
   - 選取節點或連線，取得相關資訊。
   - 按一下 **Toggle panel**，隱藏或顯示查詢面板。

若要查看所選應用程式的其他資料，請查看
[Application Monitoring](https://docs.cloud.google.com/monitoring/docs/application-monitoring-ai-resources.md.txt) 中的資訊主頁。

## 後續步驟

- 在 [Topology 頁面](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/topology/view-project-topology.md.txt)上視覺化呈現更多關於代理程式資源的資料。
