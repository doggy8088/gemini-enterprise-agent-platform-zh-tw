---
title: "設計代理程式"
original_title: "Design agents"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/agent-studio/design-agents"
lastmod: "2026-11-23T22:50:00+00:00"
---

<br />

> [!WARNING]
> **Preview**
>
> The design agents feature in Agent Studio is subject to the "Pre-GA Offerings Terms" in the General Service Terms section of the
> [Service Specific Terms](https://cloud.google.com/terms/service-terms#1).
> Pre-GA features are available "as is" and might have limited support. For more information, see the
> [launch stage descriptions](https://cloud.google.com/products#product-launch-stages).
>
>
> Relationship to Other Terms. The design agents feature in Agent Studio helps Customers design "AI Agents" as defined in the Service Specific Terms and thus the "Agentic AI Services" Service Specific Terms apply. When using Google Search as a tool in Agent Studio, the section entitled "Grounding with Google Search" in the Service Specific Terms also applies, except that the first reference to 'Gemini Enterprise or Agentspace' in subsection (iv) of the "Agentic AI Services" section is replaced with 'Gemini Enterprise Agent Platform'. Please ensure you review the terms of any other tools used in Agent Studio and verify that your agent is appropriate for deployment in Agent Runtime before utilizing that feature.

<br />

本頁面概述如何在 Google Cloud 控制台中使用
[Agent Studio](https://console.cloud.google.com/agent-platform/studio/agent-designer/)。

Agent Studio 是 Google Cloud 控制台中的低程式碼視覺化設計工具，
可簡化代理程式的開發。您可以視覺化地規劃代理程式工作流程、即時測試
回應，並在部署或轉換為程式碼之前，嘗試不同的設定。

本文件概述 Agent Studio，並說明如何設定
您的環境、建立與測試代理程式，以及將它們直接部署到
生產環境執行階段。

## 設定您的環境

使用 Agent Studio 之前，請先完成 [Google Cloud
設定](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/runtime/setup#project)。

### 取得必要角色


如要取得
使用 Agent Studio 所需的權限，

請管理員在您的專案上授予您
[Agent Platform User](https://docs.cloud.google.com/iam/docs/roles-permissions/aiplatform.md.txt#aiplatform.user)（`roles/aiplatform.user`）IAM 角色。


如需進一步了解如何授予角色，請參閱 [管理專案、資料夾和機構的存取權](https://docs.cloud.google.com/iam/docs/granting-changing-revoking-access.md.txt)。


您或許也可以透過 [自訂
角色](https://docs.cloud.google.com/iam/docs/creating-custom-roles) 或其他 [預先定義的
角色](https://docs.cloud.google.com/iam/docs/roles-overview#predefined) 取得
必要權限。

## 建立代理程式

> [!NOTE]
> **注意：**所有已建立代理程式的設定檔都儲存在 `us-west1` 區域。如果貴機構的政策禁止您使用這個區域，您可能無法建立代理程式。如需進一步資訊，請參閱 [限制資源位置](https://docs.cloud.google.com/organization-policy/restrict-locations.md.txt)。

您可以在 Agent Studio 中使用提示詞或流程建構工具來建立代理程式。

### 使用提示詞建立代理程式

使用下列步驟，透過提示詞建立代理程式：

1. 在 Google Cloud 控制台中，前往 **Agents** 頁面。  

   [前往 Agents](https://console.cloud.google.com/agent-platform/studio/agent-designer)

   <br />

2. 按一下 **Create agent**，為新代理程式開啟 Agent Studio 畫布。

3. 在聊天框中，輸入一個提示詞，說明代理程式的用途與預期
   行為。

4. 按一下 。

5. 視您的提示詞而定，會發生下列其中一種情況：

   - **成功**：流程建構工具會立即更新，顯示
     代理程式的即時預覽，聊天中也會提供所做修改的
     摘要。所有變更都會自動儲存。

   - **需要釐清**：如果您的提示詞含義不明確，助理會在
     聊天中提出釐清問題，以便更了解您想
     建構的內容。

   - **錯誤：**如果助理無法套用您的提示詞，錯誤訊息
     會請您重新表述您的請求。

6. 您可以繼續使用提示詞或
   [流程建構工具](https://docs.cloud.google.com/gemini-enterprise-agent-platform/agent-studio/design-agents.md.txt#create-agent-flow-builder) 更新代理程式。

7. 如要儲存代理程式，請按一下畫布標頭中的 **Save**，並
   依照提示操作。如需詳細資訊，請參閱 [儲存代理程式](https://docs.cloud.google.com/gemini-enterprise-agent-platform/agent-studio/design-agents.md.txt#save-agent)。

8. 如要在建構代理程式的過程中測試其功能與回應，請按一下
   **Preview** 分頁，與您的代理程式聊天。

#### 限制

使用提示詞建立代理程式時，適用下列限制：

| 功能 | 限制 |
| Knowledge | 無法為代理程式新增知識。您可以使用流程建構工具介面為代理程式新增知識。 |
|---|---|

### 使用流程建構工具建立代理程式

使用下列步驟，透過流程建構工具設計與測試代理程式：

1. 在 Google Cloud 控制台中，前往 **Agents** 頁面。  

   [前往 Agents](https://console.cloud.google.com/agent-platform/studio/agent-designer)

   <br />

2. 按一下 **Create agent**，開啟 Agent Studio 畫布。 for a new agent.

3. 在 Agent Studio 畫布中設計並儲存您的代理程式。您可以建立一個
   主代理程式並新增子代理程式。主代理程式一律是*本機代理程式*。
   子代理程式可以是*本機代理程式*或 *Agent Registry 代理程式*：

   - **本機代理程式：**其指示、模型與工具直接在 Agent Studio 畫布中撰寫與設定的代理程式。
   - **Agent Registry 代理程式：**在 [Agent Registry](https://docs.cloud.google.com/agent-registry/overview.md.txt) 中註冊並發布的代理程式。您可以將這些代理程式用作主代理程式流程中的遠端子代理程式。

   設計時，您可以在下列 **Flow** 與
   **Preview** 分頁之間切換：

   ### Flow

   使用代理程式工作流程與控制邏輯的視覺化呈現，建立主代理程式與子代理程式。
   1. 按一下代理程式，開啟該代理程式的 **Details** 面板。您也可以按一下 **Add a subagent**（+）來新增子代理程式。
   2. 在 **Details** 面板中設定您的主代理程式與子代理程式：

      **主代理程式與本機子代理程式：**
      1. **Name：**新增名稱以協助識別代理程式。
      2. **Description：**代理程式用途的摘要。
      3. **Instructions：**新增指示以引導您的代理程式。
      4. **Model：**選取為代理程式提供動力的模型。
      5. **Tools：**按一下 **Add tools**（+），新增讓代理程式完成任務的工具。如需進一步資訊，請參閱 [設定並
         新增工具](https://docs.cloud.google.com/gemini-enterprise-agent-platform/agent-studio/design-agents#set-up-tools)。

      **子代理程式（本機或來自 Agent Registry）：**
      1. **Subagent source：**選取子代理程式的來源：

         - **Local：**直接在畫布上撰寫子代理程式的指示、模型與工具。
         - **Agent Registry：**從 [Agent Registry](https://docs.cloud.google.com/agent-registry/overview.md.txt) 選取已註冊的代理程式作為遠端子代理程式。這個選項只有在您儲存代理程式後才能使用。如需詳細資訊，請參閱 [儲存代理程式](https://docs.cloud.google.com/gemini-enterprise-agent-platform/agent-studio/design-agents.md.txt#save-agent)。

         當您選取已註冊的代理程式時，其名稱與說明
         會從註冊表匯入，並在畫布上變成唯讀
         。父代理程式會根據
         其 Agent Card，將任務路由至這個子代理程式。

         如要執行或部署父代理程式，父代理程式的身分
         必須具備探索與呼叫 A2A 子代理程式的權限。
         權限對話框會自動處理這個動作。如果您需要手動管理權限，請參閱
         [授予 Agent-to-Agent（A2A）委派的存取權](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/agent-identity.md.txt#a2a-delegation)。
   3. 如要儲存代理程式，請按一下畫布標頭中的 **Save**，並
      依照提示操作。如需詳細資訊，請參閱 [儲存代理程式](https://docs.cloud.google.com/gemini-enterprise-agent-platform/agent-studio/design-agents.md.txt#save-agent)。

   ### Preview

   在預覽窗格中與您的代理程式聊天，測試其功能與
   回應。
   - 如要預覽已儲存的代理程式，Agent Studio 會驗證代理程式的身分權限。如果缺少必要角色，畫面會出現通知。按一下 **Manage**，開啟[權限對話框](https://docs.cloud.google.com/gemini-enterprise-agent-platform/agent-studio/design-agents.md.txt#permissions-dialog-behavior)，並[管理代理程式身分權限](https://docs.cloud.google.com/gemini-enterprise-agent-platform/agent-studio/design-agents.md.txt#grant-permissions)。
   - 您可以檢查每次代理程式執行的事件，藉此偵錯代理程式的行為。如需進一步資訊，請參閱 [檢查代理程式事件](https://docs.cloud.google.com/gemini-enterprise-agent-platform/agent-studio/design-agents.md.txt#inspect-agent-events)。
4. 按一下 **Get code** 查看您的代理程式程式碼。如果您想在
   其他地方繼續開發您的代理程式，可以複製程式碼並貼到
   您選擇的程式碼編輯器中。

   如果您的代理程式使用來自
   [Agent Registry](https://docs.cloud.google.com/agent-registry/overview.md.txt) 的遠端子代理程式，生成的
   Python 程式碼會包含對 `AgentRegistry.get_remote_a2a_agent` 的呼叫，以便
   在執行階段動態解析子代理程式。

當您的代理程式完成後，您可以直接從 Agent Studio 部署它。
如需進一步資訊，請參閱 [從 Agent Studio 部署代理程式](https://docs.cloud.google.com/gemini-enterprise-agent-platform/agent-studio/design-agents.md.txt#deploy-agent)。

### 使用 Studio 提示詞中的 Agents 模式切換建立代理程式

您可以從 Agent Studio 歡迎提示詞直接開始建構代理程式，只要
切換至 **Agents** 模式即可。啟用後，提交您的提示詞便會直接
在代理程式設計工具畫布中啟動代理程式建構工具。

使用下列步驟，從 Studio 提示詞建構代理程式：

1. 在 Google Cloud 控制台中，前往 **Agent Studio**。

2. 在歡迎工作區的主要提示詞輸入區域中，找到模式
   切換開關。

3. 將切換開關切換至 **Agents** 模式。

4. 輸入一個提示詞，說明您想設計的代理程式的用途、工作流程與行為
   。

5. 按一下 。

Agent Studio 會直接在代理程式設計工具畫布中啟動代理程式建構工作，
並根據您的提示詞預先填入代理程式流程與設定。
接著您可以繼續編輯指示、選取模型，以及新增工具
或子代理程式。

## 檢查代理程式事件

檢查事件有助於您偵錯代理程式的行為，並排解問題與
追蹤代理程式的推理過程與模型請求。

您可以透過檢查 Agent Studio **Preview** 分頁中的代理程式事件，來偵錯代理程式的執行
。這個動作讓您能診斷代理程式在執行期間產生的個別
事件中的問題。

如要檢查代理程式事件，請依照下列步驟操作：

1. 在 Agent Studio 畫布中開啟您的代理程式，並開啟 **Preview** 分頁。
2. 在預覽窗格中與您的代理程式開始聊天，以啟動一次執行。
3. 在對話中選取一個事件，開啟其詳細資料。可用的
   詳細資料取決於事件，可能包括下列項目：

   - **Author：**產生該事件的代理程式或子代理程式。使用 author 來識別在多代理程式工作流程中，哪個子代理程式執行了某個步驟。
   - **Request and response：**傳送至模型的酬載與傳回的回應。
   - **Tool calls：**在代理程式執行期間傳遞給工具的引數。
   - **Metadata：**其他診斷資訊，例如模型名稱、token 使用量與時間戳記。

如果代理程式在預覽期間傳回錯誤，該錯誤會出現在
**Preview** 分頁中，讓您診斷問題。

## 儲存代理程式

您必須先儲存代理程式，才能預覽它、部署它，或上傳
知識檔案，因為未儲存的代理程式還沒有身分。
這項要求同樣適用於
[Agent Registry](https://docs.cloud.google.com/agent-registry/overview.md.txt) 子代理程式。

此外，您也必須先儲存代理程式，才能新增在 Agent Registry 中發布的 MCP 伺服器
作為節點層級工具。

如要首次儲存代理程式：

1. 在 Agent Studio 畫布中，按一下 **Save**。

2. 在 **Save Agent** 對話框中，輸入 **Agent name**。

3. 按一下 **Save**。

首次儲存之後，Agent Studio 會自動儲存您所做的任何進一步變更
。如果您在儲存新代理程式之前嘗試離開畫布，
Agent Studio 會提示您先儲存它。

## 更新代理程式

使用下列步驟更新代理程式：

1. 在 Google Cloud 控制台中，前往 **Agents** 頁面。  

   [前往 Agents](https://console.cloud.google.com/agent-platform/studio/agent-designer)

   <br />

2. 在您想更新的代理程式上，按一下
   ，然後按一下 **Edit**。

3. 使用提示詞或流程建構工具更新代理程式。

Agent Studio 會自動儲存您的變更。

## 在 Agent Studio 中設定並新增工具

您可以為代理程式設定下列工具：

- **Google Search：**讓代理程式使用 Google Search 執行網路搜尋。
  預設為開啟。

- **URL context：**讓模型分析傳送至代理程式的提示詞中的 URL。
  預設為開啟。

- **MCP Server from Agent Registry：**將在
  [Agent Registry](https://docs.cloud.google.com/agent-registry/overview.md.txt) 中發布的 MCP 伺服器附加為節點層級工具。
  這個選項只有在您儲存代理程式後才能使用。如需詳細資訊，請參閱
  [儲存代理程式](https://docs.cloud.google.com/gemini-enterprise-agent-platform/agent-studio/design-agents.md.txt#save-agent)。

  > [!NOTE]
  > **注意：**直接連線至 MCP 伺服器的做法已淘汰，改以 Agent Registry MCP 伺服器取代。如需進一步資訊，請參閱 [遷移舊版工具](https://docs.cloud.google.com/gemini-enterprise-agent-platform/agent-studio/design-agents.md.txt#migrate-legacy-tools)。

  1. 按一下 **MCP Server from Agent Registry** 旁的 **Add**（+）。
  2. **Location：**選取區域，以篩選已註冊的工具。
  3. **MCP Server：**從清單中選取已註冊的 Google MCP 伺服器。
  4. **Auth Config：**選取 **None**，以使用透過 IAM 繫結解析的標準服務存取方式。
  5. 按一下 **Add**。
  6. 如果您是首次儲存代理程式，請按一下畫布標頭中的 **Save**。後續變更會自動儲存。

  您的代理程式可以使用已連線 MCP 伺服器中的所有工具。

## 遷移舊版工具

為了協助強化安全性，並透過
Agent Registry 標準化工具管理，Agent Studio 淘汰了與
Vertex AI Search 資料存放區及直接 Model Context Protocol（MCP）伺服器的直接整合。

對於現有代理程式，這些已淘汰的工具為唯讀。如要維持完整
功能，請遷移至來自
Agent Registry 的 MCP 伺服器。

### 從舊版 Vertex AI Search 資料存放區遷移

如果您的代理程式使用已淘汰的 Agent Platform Search Data Store 工具，
請遷移至 Agent Registry 中提供的
Agent Search MCP 伺服器。這個工具在 Agent Registry 中顯示為
`discoveryengine.googleapis.com`。

當您連線 Agent Search MCP 伺服器時，必須在代理程式的指示中定義
目標服務設定。此外，代理程式
身分需要存取權限。

如要遷移，請依照下列步驟操作：

1. 在 Agent Studio 畫布中開啟您的代理程式。
2. 在 **Tools** 面板中找到 Vertex AI Search Data Store 工具。
3. 記下該工具的設定，例如專案 ID、位置與資料存放區 ID。
4. [建立新的代理程式](https://docs.cloud.google.com/gemini-enterprise-agent-platform/agent-studio/design-agents.md.txt#use-agent-studio)，並[儲存它](https://docs.cloud.google.com/gemini-enterprise-agent-platform/agent-studio/design-agents.md.txt#save-agent)。
5. 將 Discovery Engine Viewer（`roles/discoveryengine.viewer`）角色授予代理程式身分。我們建議直接在目標資料存放區或搜尋應用程式上授予這個角色。不過，為了排解問題，您也可以在專案上授予它。如要找到代理程式的身分主體並授予角色，請參閱 [手動管理角色](https://docs.cloud.google.com/gemini-enterprise-agent-platform/agent-studio/design-agents.md.txt#manual-permissions)。代理程式還需要 MCP Tool User 角色（`roles/mcp.toolUser`），[權限對話框](https://docs.cloud.google.com/gemini-enterprise-agent-platform/agent-studio/design-agents.md.txt#permissions-dialog-behavior) 會自動授予這個角色。
6. 在 **Tools** 面板中，按一下 **MCP Server from Agent Registry** 旁的 **Add**（+）。
7. 指定下列項目：
   1. **Location：**選取您的工具註冊所在的區域。
   2. **MCP Server：**從已註冊的 MCP 伺服器清單中，選取 **Agent Search** 或 `discoveryengine.googleapis.com`。
   3. **Auth Config：**選取 **None**。存取權會透過標準 IAM 繫結解析。
   4. 按一下 **Add**。
8. 在新代理程式的指示中，使用您在步驟 3 記下的值，指定目標服務
   設定。例如：

       Use the search tool to answer questions about YOUR_TOPIC.
       When using the search tool, use this servingConfig:
       projects/PROJECT_ID/locations/LOCATION/collections/default_collection/dataStores/DATA_STORE_ID/servingConfigs/default_search

   若是搜尋應用程式，請將 `dataStores/DATA_STORE_ID`
   換成 `engines/APP_ID`。如需支援的格式與
   引數，請參閱
   [MCP Tools Reference: discoveryengine.googleapis.com](https://docs.cloud.google.com/generative-ai-app-builder/docs/reference/mcp/search.md.txt)。

### 從舊版直接 MCP 伺服器遷移

如果您的代理程式使用端點 URL 直接連線至 MCP 伺服器，您
必須先在 Agent Registry 中註冊您的 MCP 伺服器目錄。

如要遷移您的工具，請依照下列步驟操作：

1. 確認您的 MCP 伺服器已在 [Agent Registry](https://docs.cloud.google.com/agent-registry/overview.md.txt) 中註冊。
2. 在 Agent Studio 中更新您的代理程式：
   1. 在 Agent Studio 畫布中開啟您的代理程式。
   2. 找到並移除舊版直接 MCP 伺服器連線。
   3. 按一下 **MCP Server from Agent Registry** 旁的 **Add**（+）。
   4. 從清單中選取您已註冊的 MCP 伺服器。
   5. 按一下 **Add**。
   6. 如果您是首次儲存代理程式，請按一下畫布標頭中的 **Save**。後續變更會自動儲存。

## 使用知識檔案為代理程式接地

在 Agent Studio 中上傳靜態參考文件，讓代理程式的回應有所依據（接地）：

1. 在畫布上選取您想附加參考檔案的父代理程式節點。請注意，您無法將知識檔案附加至子代理程式。
2. 在該節點的 **Details** 面板中，找到 **Knowledge** 區段。**Knowledge** 區段只有在您首次儲存代理程式後才會出現。如需詳細資訊，請參閱 [儲存代理程式](https://docs.cloud.google.com/gemini-enterprise-agent-platform/agent-studio/design-agents.md.txt#save-agent)。
3. 按一下檔案上傳元件，瀏覽並選取您的參考檔案。每個代理程式最多可附加 10 個檔案。檔案大小不得超過 2 MB（2 MB）。上傳畫布支援下列檔案類型：
   - PDF
   - 純文字
4. 如果您是首次儲存代理程式，請按一下畫布
   標頭中的 **Save**，將檔案儲存在專屬的 Cloud Storage 值區中，路徑
   前置字元與父代理程式的 `AGENT_ID` 相符。後續變更
   會自動儲存。

   > [!CAUTION]
   > **注意：**上傳的知識檔案儲存在您 Google Cloud 專案中的 Cloud Storage 值區裡。任何能存取該專案或該值區的人都能查看這些檔案。請勿上傳含有您不希望與所有能存取該專案的主體共用的資訊的檔案。

   權限對話框會將 Storage Object Viewer 角色
   （`roles/storage.objectViewer`）授予代理程式在該值區上的身分。
5. 前往 **Preview** 分頁，提交測試查詢，驗證
   代理程式是否使用檔案內容為其回應接地，且不產生
   幻覺。

6. 選用：您可以按一下 **Get code**，複製生成的 Python 程式碼
   （`agent.py`），並檢查接地檔案設定。
   您可以略過這個步驟。

## 管理代理程式身分權限

Agent Studio 中的每個代理程式都有獨一無二的身分，可作為
IAM 主體來存取其他 Google Cloud 資源。

主體格式如下：

    principal://agents.global.org-ORGANIZATION_ID.system.id.goog/resources/aiplatform/projects/PROJECT_NUMBER/locations/LOCATION/reasoningEngines/REASONING_ENGINE_ID

請替換下列項目：

- `ORGANIZATION_ID`：貴機構的數字 ID。
- `PROJECT_NUMBER`：您 Google Cloud 專案的專案編號。
- `LOCATION`：部署代理程式的區域。
- `REASONING_ENGINE_ID`：您的推理引擎的資源 ID。

如需進一步了解代理程式身分的背景資訊，請參閱
[使用代理程式身分建立代理程式](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/agent-identity.md.txt)
與 [代理程式身分總覽](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/agent-identity-overview.md.txt)。

### 權限對話框行為

當您按一下 **Deploy**，或為已儲存的代理程式開啟 **Preview** 分頁時，
Agent Studio 會自動檢查代理程式的身分是否具備
成功執行所需的 IAM 角色集。某些缺少的權限
若未正確設定，可能導致您的代理程式失敗。將這些
權限授予代理程式的身分，有助於它如預期般運作。

如果系統偵測到任何權限問題，權限對話框會顯示
錯誤訊息。

- **缺少角色：**如果缺少必要角色，畫面會出現對話框，列出詳細的角色。在對話框中按一下 **Grant All**，即可透過單一動作自動將所有必要角色授予代理程式的身分。如要在不授予角色的情況下預覽或部署代理程式，請按一下 **Proceed anyway**。
- **所有角色皆已授予：**如果所有必要角色都已授予，權限對話框不會出現。
- **未儲存的代理程式：**未儲存的代理程式還沒有身分。權限對話框不會出現，**Preview** 分頁與 **Deploy** 選項在您儲存代理程式之前都會停用。

#### 必要角色

權限對話框會自動授予下列角色清單：

- `roles/storage.objectViewer`：若代理程式使用上傳的檔案，則為必要角色。這個角色必須授予在代理程式檔案專用的 Cloud Storage 值區上（例如 `{projectNumber}_{location}_agent_studio_files`）。
- `roles/mcp.toolUser`：若代理程式使用 Agent Registry MCP 工具，則為必要角色。
- `roles/agentregistry.viewer`：若代理程式使用 Agent Registry MCP 工具或子代理程式，則為必要角色。
- `roles/iamconnectors.user`：若 Agent Registry MCP 工具指定了 `authProviderName`，則為必要角色。
- `roles/aiplatform.viewer`：若代理程式透過 Agent-to-Agent（A2A）委派呼叫遠端子代理程式，則為必要角色。

### 在 Google Cloud 控制台中手動管理角色

權限對話框會自動授予必要角色。不過，如果您
偏好手動管理角色，或需要排解權限問題，
請依照下列步驟操作：

1. 複製代理程式的獨一無二身分主體。在 Agent Studio 畫布
   標頭中，按一下代理程式名稱旁的下拉式選單，並複製
   主體字串。

   主體格式看起來如下列範例：

   `principal://agents.global.org-ORG_ID.system.id.goog/resources/aiplatform/projects/PROJECT_NUMBER/locations/LOCATION/reasoningEngines/REASONING_ENGINE_ID`
2. 在 Google Cloud 控制台中，前往 **IAM**：


   [前往 IAM](https://console.cloud.google.com/iam-admin/iam)

   <br />

3. 在主體清單中搜尋代理程式身分主體。您可以
   使用主體字串末尾的特定
   `REASONING_ENGINE_ID` 來搜尋
   。如要取得代理程式身分主體，您有下列其中一種選項：

   - 如果代理程式身分主體已列出，請按一下該代理程式身分旁的 **Edit principal**。
   - 如果代理程式身分主體未列出，請按一下 **Grant access**，將它新增為新主體。
4. 為您的設定新增或修改必要角色，例如
   `roles/storage.objectViewer` 或 `roles/mcp.toolUser`。

5. 按一下 **Save**。

視您的設定而定，您可能需要手動授予權限對話框不會自動處理的其他
角色。例如，如果
您已註冊的 MCP 工具會存取其他 Google Cloud 資源，例如從 BigQuery 查詢
資料，您就必須手動將必要角色，
例如 BigQuery Data Viewer（`roles/bigquery.dataViewer`）角色，授予代理程式的
身分。

## 從 Agent Studio 部署代理程式

建立並預覽代理程式後，您可以將它部署至生產環境。使用
下列步驟，從 Agent Studio 部署代理程式：

1. 在 **Agents** 清單頁面中，按一下您想部署的代理程式。所選代理程式的 Agent 詳細資料頁面隨即出現。
2. 按一下 **Deploy**，開啟 **Deploy to an Agent Runtime instance**
   對話框。

   如果代理程式的身分缺少必要權限，
   [權限對話框](https://docs.cloud.google.com/gemini-enterprise-agent-platform/agent-studio/design-agents.md.txt#permissions-dialog-behavior) 會出現並
   自動處理這個動作。如果您需要手動管理權限，請參閱
   [管理代理程式身分權限](https://docs.cloud.google.com/gemini-enterprise-agent-platform/agent-studio/design-agents.md.txt#grant-permissions) 與
   [授予 Agent-to-Agent（A2A）委派的存取權](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/agent-identity.md.txt#a2a-delegation)。
3. 在部署設定視窗中，設定下列選項：

   - **Display name** 與 **Description**：編輯顯示名稱，並視需要為您的代理程式新增說明。
   - **Deploy as A2A**：勾選這個核取方塊，即可將代理程式部署為 Agent-to-Agent（A2A）資產，供其他代理程式重複使用。若是獨立應用程式，請勿勾選這個核取方塊，將代理程式封裝為標準 ADK 應用程式。
4. 從可用區域清單中選取部署區域，然後按一下
   **OK**。

5. 按一下 **Deploy**。

部署會建立新的執行階段執行個體，最多可能需要五分鐘才能
完成。成功後，Agent Studio 畫布的 **Flow** 分頁上會出現一則訊息。您的代理程式現在已可在生產環境中使用，並能
安全地與您的外部應用程式整合。

## 查看已部署的代理程式

如要查看您已部署的代理程式：

1. 在 Google Cloud 控制台中，前往 Agent Platform **Deployments**
   頁面。  

   [前往 Deployments](https://console.cloud.google.com/agent-platform/runtimes)

   <br />

2. 使用 **Region** 清單，依部署區域篩選。

3. 屬於所選專案的已部署代理程式會出現在清單中。

4. 按一下指定代理程式的名稱。該代理程式的 **Metrics** 頁面隨即開啟。

5. 選取 **Playground** 分頁，測試您的代理程式。

6. 在聊天窗格中輸入測試查詢，驗證代理程式是否成功執行。

如需進一步了解代理程式可用的指標，請參閱 [查看已部署代理程式的指標](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/monitoring.md.txt#view-metrics)。
