---
title: "查看專案拓撲"
original_title: "View Project Topology"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/topology/view-project-topology"
lastmod: "2026-11-20T00:25:38+00:00"
---

若要回答關於代理程式健康狀態、關係、相依性與政策法規遵循的問題，您可以執行查詢，將代理程式資料、流量資料及其他資源資料相互關聯。結果會以拓撲圖的形式呈現，供您探索。

拓撲圖可協助您完成下列事項：

- **對應資源關係：** 將與代理程式相關的資料視覺化呈現，包括 MCP 伺服器、底層基礎架構、端點、技能與身分。
- **找出註冊缺口：** 找出尚未在 Agent Registry 中註冊的探索到的運算工作負載。
- **驗證政策法規遵循：** 找出 Security Command Center 所識別的弱點與安全性問題。
- **分析變更的影響：** 評估對存取政策、端點憑證或代理程式資源所依賴基礎架構的變更所造成的影響。

您可以執行建議的查詢、自訂建議的查詢，或建立您自己的自訂查詢。

## 事前準備

1. 找出您要設定的 Google Cloud 專案。

   Security Command Center 提供的安全性與法規遵循資料，僅適用於 Google Cloud 組織中的專案。如果您要將專案遷移到組織，請參閱[遷移說明](https://docs.cloud.google.com/resource-manager/docs/handle-special-cases.md.txt#migrating_projects_no_org)。
2. 設定提供您要查詢之資源資料的服務：

   - 若要查看建構來源等軟體供應鏈資料，
     請[設定 Developer Connect 深入分析](https://docs.cloud.google.com/developer-connect/docs/set-up-insights.md.txt)。

   - 若要查看在 Agent Registry 中註冊的代理程式資源資料，
     請[設定 Agent Registry](https://docs.cloud.google.com/agent-registry/setup.md.txt) 並註冊您的代理程式
     資源。

   - 若要查看代理程式流量，
     請[為您的 AI 應用程式進行檢測](https://docs.cloud.google.com/stackdriver/docs/instrumentation/ai-agent-overview)。

   - 若要查看安全性與法規遵循資料，請為安全性與法規遵循資料設定 Security Command Center。在組織層級[啟用 Security Command Center](https://docs.cloud.google.com/security-command-center/docs/activate-scc-overview.md.txt)，並[設定](https://docs.cloud.google.com/security-command-center/docs/how-to-configure-security-command-center.md.txt)您要使用的功能。查詢 Security Command Center 的資料僅適用於
     [Premium 與 Enterprise 層級](https://docs.cloud.google.com/security-command-center/docs/service-tiers.md.txt)。


3.


   如果 App Hub、App Topology、Cloud Asset Inventory 與 Observability API 尚未啟用，請將其啟用。


   **啟用 API 所需的角色**


   若要啟用 API，您需要 `serviceusage.services.enable` 權限。如果專案是您建立的，您可能已透過 Owner 角色（`roles/owner`）擁有此權限。否則，您可以透過 Service Usage Admin 角色（`roles/serviceusage.serviceUsageAdmin`）取得此權限。
   [瞭解如何授予角色](https://docs.cloud.google.com/iam/docs/granting-changing-revoking-access.md.txt)。

   [啟用 API](https://console.cloud.google.com/apis/enableflow?apiid=apphub.googleapis.com,cloudasset.googleapis.com,apptopology.googleapis.com,observability.googleapis.com&redirect=https://console.cloud.google.com)
4.
   [確認您的 Google Cloud 專案已啟用計費功能](https://docs.cloud.google.com/billing/docs/how-to/verify-billing-enabled.md.txt#confirm_billing_is_enabled_on_a_project)。

5. 如果您在 VPC Service Controls 邊界內保護服務，請更新該邊界，將 App Topology 及提供底層資料的服務納入。[瞭解詳情](https://docs.cloud.google.com/app-topology/use-vpc-sc.md.txt)。

### 所需角色


若要取得查看拓撲圖所需的權限，

請管理員在您要使用 App Topology 的專案上，授予您
[App Topology Viewer](https://docs.cloud.google.com/iam/docs/roles-permissions/apptopology.md.txt#apptopology.viewer)（`roles/apptopology.viewer`）IAM 角色。


如需授予角色的詳細資訊，請參閱[管理專案、資料夾和組織的存取權](https://docs.cloud.google.com/iam/docs/granting-changing-revoking-access.md.txt)。


這個預先定義的角色包含

查看拓撲圖所需的權限。若要查看確切所需的權限，請展開**所需權限**一節：


#### 所需權限

查看拓撲圖需要下列權限：

- 取得探索到的資源資料：`apptopology.discoveredResourcesTopologies.generate`
- 取得資源資料：`apptopology.sreDomainTopologies.generate`


您也許還能透過[自訂角色](https://docs.cloud.google.com/iam/docs/creating-custom-roles.md.txt)或其他[預先定義的角色](https://docs.cloud.google.com/iam/docs/roles-overview.md.txt#predefined)取得這些權限。

## 關於查詢

App Topology 查詢由數個元件組成：

- **節點** - 探索到或已註冊的 Google Cloud 資源。節點範例包括：

  - Compute Engine VM
  - Artifact Registry 中的容器映像檔
  - 代理程式
  - Cloud Monitoring [警示](https://docs.cloud.google.com/monitoring/alerts.md.txt)
  - AI 應用程式
  - 弱點

  查詢建構工具會依服務將節點分組。
- **Where 子句**：套用於節點的篩選條件，依據節點的特定屬性來精細化查詢。

- **連線**：兩個節點之間的方向性關係。連線會感知情境，對於所選的節點類型，只會提供有效的關係。範例包括：

  - `contained in`
  - `sends traffic to`
  - `owns`
  - `depends on`

下列範例查詢會搜尋具有特定弱點的部署：
![Query example using a variety of components](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/images/topology-query.png) 使用多種元件的查詢範例

此查詢確立了調查的關鍵節點：
- `Agent`
- `Vulnerability`

連線 `contains` 表示節點之間的關係：

- `Agent contains Vulnerability`

Where 子句會篩選弱點結果，只顯示特定的 CVE。

- `Where Id = CVE-2026-24061`

## 使用或自訂建議的查詢

App Topology 提供查詢建議，您可以直接使用，無需任何變更，也可以自訂這些建議，以符合您的特定需求。

1. 在 Google Cloud 控制台中，前往 Topology 頁面。


   [前往 Topology](https://console.cloud.google.com/agent-platform/topology)

   <br />

2. 在專案選擇器中，選取包含您代理程式的專案。

3. 在 **Quick Queries** 下，按一下某個查詢，查看查詢元件的預覽。

4. 若要使用該查詢，請按一下 **Use suggestion**。查詢會出現在
   **Show** 區段中。

5. 若要變更查詢，請新增、編輯或移除元件。

   - 若要將元件加入查詢，請按一下節點旁邊的加號圖示 ()。
   - 若要移除元件，請按一下關閉圖示 。
   - 若要變更 `Where` 子句的值，請按一下該值。

   您可以按一下 **Undo** 還原
   變更，或按一下 **Redo**
   重新套用您以 **Undo** 還原的變更。

   在建構查詢的過程中，可用的節點、篩選條件與連線都會隨之更新。
6. 完成查詢編輯後，按一下 **Run query**。如果查詢結果包含 Google Cloud 探索到的資源，或在 Agent Registry 中註冊的資源，就會顯示拓撲圖。

   對於僅包含字串或計數等資料類型的查詢結果，無法提供圖表。

   您可以依據結果編輯查詢，然後按一下 **Run query**
   來更新拓撲圖。
7. 探索拓撲圖。此圖顯示符合查詢的資源，以及它們之間的關係。

   - 圖示代表節點，也就是探索到與已註冊的資源及其資源類型。
   - 線條代表連線，也就是節點之間的關係。

   ![An example topology graph with a selected node](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/images/topology-graph.png)

   您可以透過下列方式與拓撲互動：
   - 透過縮放或重新調整節點位置來變更視覺化呈現。
   - 將游標停留在兩個節點之間的連線上，查看該連線的標籤。
   - 選取節點或連線，取得相關資訊。
   - 按一下 **Toggle panel**，隱藏或顯示查詢面板。

如果沒有結果，請嘗試[精細化您的查詢](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/topology/troubleshoot.md.txt#no-data)。

### 建立自訂查詢

若要建立自訂查詢，您可以開始一個新查詢，或
[自訂現有的建議查詢](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/topology/view-project-topology.md.txt#suggested-query)，步驟如下：

1. 在 Google Cloud 控制台中，前往 Topology 頁面。


   [前往 Topology](https://console.cloud.google.com/agent-platform/topology)

   <br />

2. 在專案選擇器中，選取包含您代理程式的專案。

3. 在查詢建構工具中，按一下並
   選取一個資源或發現結果作為查詢的主要節點，然後
   按一下 **Continue**。

4. 若要精細化查詢，請按一下任何篩選條件或連線的切換開關，為所選節點啟用它。為您啟用的每個篩選條件定義值。

   > [!NOTE]
   > **注意：** 所有自訂項目都會感知情境。您只會看到對所選節點類型有效的篩選條件與連線。

5. 若要變更查詢，請新增、編輯或移除元件。

   - 若要將元件加入查詢，請按一下節點旁邊的加號圖示 ()。
   - 若要移除元件，請按一下關閉圖示 。
   - 若要變更 `Where` 子句的值，請按一下該值。

   您可以按一下 **Undo** 還原
   變更，或按一下 **Redo**
   重新套用您以 **Undo** 還原的變更。

   在建構查詢的過程中，可用的節點、篩選條件與連線都會隨之更新。
6. 完成查詢編輯後，按一下 **Run query**。如果查詢結果包含 Google Cloud 探索到的資源，或在 Agent Registry 中註冊的資源，就會顯示拓撲圖。

   對於僅包含字串或計數等資料類型的查詢結果，無法提供圖表。

   您可以依據結果編輯查詢，然後按一下 **Run query**
   來更新拓撲圖。
7. 探索拓撲圖。此圖顯示符合查詢的資源，以及它們之間的關係。

   - 圖示代表節點，也就是探索到與已註冊的資源及其資源類型。
   - 線條代表連線，也就是節點之間的關係。

   ![An example topology graph with a selected node](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/images/topology-graph.png)

   您可以透過下列方式與拓撲互動：
   - 透過縮放或重新調整節點位置來變更視覺化呈現。
   - 將游標停留在兩個節點之間的連線上，查看該連線的標籤。
   - 選取節點或連線，取得相關資訊。
   - 按一下 **Toggle panel**，隱藏或顯示查詢面板。

查詢適用部分[限制](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/topology.md.txt#limitations)。如果沒有結果，
請嘗試[精細化您的查詢](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/topology/troubleshoot.md.txt#no-data)。

## 後續步驟

- 在 Agent Registry 中[註冊探索到的代理程式](https://docs.cloud.google.com/agent-registry/register-agents.md.txt)。
