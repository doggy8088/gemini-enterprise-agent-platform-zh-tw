---
title: "設定 Model Armor"
original_title: "Configure Model Armor"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/configure-model-armor"
lastmod: "2026-11-20T00:25:16+00:00"
---

Model Armor 協助您確保 AI 代理程式遵循您的安全性與治理標準，無需直接在代理程式內實作篩選邏輯。當您搭配 Agent Gateway 設定 Model Armor 時，Model Armor 會檢查所有通過閘道的提示詞與回應，套用您組織的內容安全防護措施。這項功能讓您能在所有受閘道治理的代理程式之間，一致地強制執行內容安全防護措施。Model Armor 可協助您降低提示詞注入、越獄（jailbreak）嘗試、敏感資訊外洩與有害內容生成等風險。詳情請參閱 [Model Armor 篩選器](https://docs.cloud.google.com/model-armor/overview#ma-filters)。

### Model Armor 範本

若要在閘道上設定 Model Armor，請建立範本，指定如何篩檢 AI 代理程式接收與傳回的提示詞與回應。範本為多個安全與保全類別提供自訂的篩選器與門檻。詳情請參閱 [Model Armor 範本](https://docs.cloud.google.com/model-armor/overview.md.txt#ma-templates)。

Model Armor 將篩檢能力直接嵌入 Agent Gateway 治理的通訊路徑。閘道將內容通過 Model Armor，藉此強制執行您的內容安全範本。在範本中，您可以設定 Model Armor 遮蔽（redact）或封鎖違反範本的內容。

## 輸入與輸出流量

透過 Agent Gateway，Model Armor 可協助保護下列流量流程。

### 用戶端至代理程式（代理程式輸入）

您定義範本，供 Model Armor 評估用戶端至代理程式流量中的請求與回應。您可以將單一範本同時套用於兩個方向，或為每個方向設定不同的範本。

Model Armor 依範本篩檢下列內容：

- 從*用戶端*（終端使用者或呼叫端應用程式）傳入您的 AI 代理程式的請求
- 從 AI 代理程式傳回用戶端的回應

當用戶端將提示詞傳送給代理程式時，Agent Gateway 會攔截流量，並將酬載傳送給 Model Armor 進行清理（sanitization）。若 Model Armor 發出 `ALLOW` 判定，Agent Gateway 會將提示詞傳送給 AI 代理程式。若 Model Armor 發出 `BLOCK` 判定，用戶端會收到錯誤，流程在到達 AI 代理程式之前即結束。

AI 代理程式處理請求並產生回應後，Agent Gateway 會在傳出串流到達用戶端之前將其攔截。Model Armor 評估回應並發出判定。Agent Gateway 會依據判定，允許或完全封鎖該回應。

### 代理程式至任意目的地（代理程式輸出）

您定義範本，供 Model Armor 評估代理程式至任意目的地流量中的請求與回應。您可以將單一範本同時套用於兩個方向，或為每個方向設定不同的範本。

Model Armor 依範本篩檢您的 AI 代理程式與外部系統之間的通訊，包括下列對象：

- 外部大型語言模型（LLM）
- 第三方 AI 代理程式
- Model Context Protocol（MCP）伺服器

當 AI 代理程式與外部系統通訊時，Agent Gateway 會攔截輸出流量並呼叫 Model Armor。Model Armor 依據您設定的輸出範本評估酬載。

若傳出資料違反您的安全政策，Model Armor 會發出 `BLOCK` 判定。Agent Gateway 隨即終止連線，防止有害或敏感資料到達 LLM、工具或外部 AI 代理程式。

## 事前準備


若尚未啟用 Model Armor API，請先啟用。


**啟用 API 所需的角色**


若要啟用 API，您需要 `serviceusage.services.enable` 權限。如果專案是由您建立的，您可能已透過擁有者角色（`roles/owner`）擁有此權限。否則，您可以透過 Service Usage Admin 角色（`roles/serviceusage.serviceUsageAdmin`）取得此權限。[瞭解如何授予角色](https://docs.cloud.google.com/iam/docs/granting-changing-revoking-access.md.txt)。

[啟用 API](https://console.cloud.google.com/apis/enableflow?apiid=modelarmor.googleapis.com)

### 必要角色


若要取得建立 Model Armor 範本所需的權限，

請管理員在專案上將 [Model Armor Admin](https://docs.cloud.google.com/iam/docs/roles-permissions/modelarmor.md.txt#modelarmor.admin)（`roles/modelarmor.admin`）IAM 角色授予您。


如需授予角色的詳細資訊，請參閱[管理專案、資料夾與組織的存取權](https://docs.cloud.google.com/iam/docs/granting-changing-revoking-access.md.txt)。


您也可能可以透過[自訂角色](https://docs.cloud.google.com/iam/docs/creating-custom-roles)或其他[預先定義的角色](https://docs.cloud.google.com/iam/docs/roles-overview#predefined)取得必要權限。

使用 Agent Gateway 所需的角色，請參閱 Agent Gateway 文件中的[必要角色](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/gateways/set-up-agent-gateway#required-roles)。

通過閘道的受支援與不受支援酬載資訊，請參閱本文件中的[受支援與不受支援的酬載](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/configure-model-armor#supported-unsupported-payloads)。

## 在閘道上設定 Model Armor

若要在閘道上設定 Model Armor，請按照下列步驟操作：

1. 在您要建立 Model Armor 範本的專案中，[啟用 Model Armor API](https://docs.cloud.google.com/model-armor/manage-templates.md.txt#enable-apis)。
2. 在您計畫加入閘道的相同區域中，[建立一或多個 Model Armor 範本](https://docs.cloud.google.com/model-armor/manage-templates#create-ma-template)。您可以將同一個範本同時用於輸入與輸出流量。

   請記下範本名稱。若要在 Google Cloud 控制台中複製範本名稱，請[查看範本詳細資料](https://docs.cloud.google.com/model-armor/manage-templates#view-ma-template)，並按一下範本名稱旁的「**複製到剪貼簿**」。

   如果您建立 Model Armor 範本的專案，與包含 AI 代理程式或 Agent Gateway 的專案不同，且您使用 VPC Service Controls，則兩個專案必須位於同一個 [VPC Service Controls 服務周邊](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/gateways/set-up-vpc-connectivity#vpc-sc-compliance)內。
3. 在 Model Armor 範本存放的相同區域中設定 Agent Gateway。對於[用戶端至代理程式（輸入）閘道](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/gateways/set-up-agent-gateway#config-client-to-agent)，請指定您為輸入流量建立的 Model Armor 範本。對於[代理程式至任意目的地（輸出）閘道](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/gateways/set-up-agent-gateway#config-agent-to-anywhere)，請指定您為輸出流量建立的 Model Armor 範本。您可以將同一個範本用於兩種流量流程。

4. 將必要 IAM 角色授予適當的服務代理程式（service agent）：

   - **用戶端至代理程式（輸入）**：將下列角色授予 [AI Platform Reasoning Engine Service Agent](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/manage-agent-access#service-agent) 服務代理程式：

     - 包含 AI 代理程式之專案中的 Model Armor Callout User（`roles/modelarmor.calloutUser`）角色。

     - 包含 Model Armor 範本之專案中的 Model Armor User（`roles/modelarmor.user`）角色。

     ```
     gcloud projects add-iam-policy-binding AGENT_RUNTIME_PROJECT_ID \
         --member=serviceAccount:service-AGENT_RUNTIME_PROJECT_NUMBER@gcp-sa-aiplatform-re.iam.gserviceaccount.com \
         --role=roles/modelarmor.calloutUser
     gcloud projects add-iam-policy-binding MODEL_ARMOR_PROJECT_ID \
         --member=serviceAccount:service-AGENT_RUNTIME_PROJECT_NUMBER@gcp-sa-aiplatform-re.iam.gserviceaccount.com \
         --role=roles/modelarmor.user
     ```

     請替換下列項目：
     - `AGENT_RUNTIME_PROJECT_ID`：您建立代理程式之專案的專案 ID。
     - `AGENT_RUNTIME_PROJECT_NUMBER`：您建立代理程式之專案的專案編號。
     - `MODEL_ARMOR_PROJECT_ID`：包含 Model Armor 範本之專案的專案 ID。
   - **代理程式至任意目的地（輸出）**：將下列角色授予 Service Extensions 服務代理程式：

     - 包含閘道之專案中的 Model Armor Callout User（`roles/modelarmor.calloutUser`）與 Service Usage Consumer（`roles/serviceusage.serviceUsageConsumer`）角色。
     - 包含 Model Armor 範本之專案中的 Model Armor User（`roles/modelarmor.user`）角色。

     ```
     gcloud projects add-iam-policy-binding GATEWAY_PROJECT_ID \
         --member=serviceAccount:service-GATEWAY_PROJECT_NUMBER@gcp-sa-dep.iam.gserviceaccount.com \
         --role=roles/modelarmor.calloutUser
     gcloud projects add-iam-policy-binding GATEWAY_PROJECT_ID \
         --member=serviceAccount:service-GATEWAY_PROJECT_NUMBER@gcp-sa-dep.iam.gserviceaccount.com \
         --role=roles/serviceusage.serviceUsageConsumer
     gcloud projects add-iam-policy-binding MODEL_ARMOR_PROJECT_ID \
         --member=serviceAccount:service-GATEWAY_PROJECT_NUMBER@gcp-sa-dep.iam.gserviceaccount.com \
         --role=roles/modelarmor.user
     ```

     請替換下列項目：
     - `GATEWAY_PROJECT_ID`：您建立閘道之專案的專案 ID。
     - `GATEWAY_PROJECT_NUMBER`：您建立閘道之專案的專案編號。
     - `MODEL_ARMOR_PROJECT_ID`：包含 Model Armor 範本之專案的專案 ID。

     操作說明請參閱[將授權委派給 Model Armor](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/gateways/delegate-authorization#configure-authz-ma)。

   如需授予角色的一般資訊，請參閱[授予單一 IAM 角色](https://docs.cloud.google.com/iam/docs/granting-changing-revoking-access#grant-single-role)。

   > [!TIP]
   > **提示：** 您可以使用 Terraform（`google_model_armor_template`、`google_model_armor_floorsetting`、`google_network_services_authz_extension` 與 `google_network_security_authz_policy`），在單一或多專案環境中以宣告式方式佈建這些資源。操作說明請參閱[建立 Model Armor 範本](https://docs.cloud.google.com/model-armor/manage-templates#create-ma-template)、[設定下限設定（floor settings）](https://docs.cloud.google.com/model-armor/configure-floor-settings#configure-floor-settings)與[將授權委派給 Model Armor](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/gateways/delegate-authorization#configure-authz-ma)。

### 選用：部署前範本驗證檢查

在將範本部署到閘道之前，您可以執行部署前檢查，確認範本設定能正確強制執行您的安全政策。

您可以使用一組測試提示詞，直接查詢 `sanitizeUserPrompt` 方法來驗證範本。如需如何執行此部署前檢查以及已驗證的測試提示詞清單，請參閱[測試 Model Armor 範本](https://docs.cloud.google.com/model-armor/manage-templates#test-ma-template)。

## 從請求與回應中遮蔽敏感資料

您可以指示 Model Armor 從酬載中遮蔽敏感資料，例如國家身分證號碼與電話號碼。若要使用此功能，請按照下列步驟操作：

- 在 Model Armor 範本中設定[進階 Sensitive Data Protection 設定](https://docs.cloud.google.com/model-armor/manage-templates#set-sdp-settings)，並加入[去識別化範本](https://docs.cloud.google.com/sensitive-data-protection/docs/creating-templates-deid)。

- 將 Model Armor 範本的[強制執行類型](https://docs.cloud.google.com/model-armor/manage-templates#define-template-enforcement-type)設為 `INSPECT_AND_BLOCK`。

如果您使用 `INSPECT_AND_BLOCK` 強制執行類型，將發生下列其中一種情況：

- 若酬載僅違反 Sensitive Data Protection 偵測器，Model Armor 會依據您的進階 Sensitive Data Protection 設定與去識別化範本遮蔽該酬載。

- 若酬載違反多個偵測器，Model Armor 不會執行遮蔽，而是封鎖整個酬載。

如果您改用 `INSPECT_ONLY` 強制執行類型而非 `INSPECT_AND_BLOCK`，Model Armor 不會遮蔽酬載。

無論您的強制執行類型為何（`INSPECT_ONLY` 或 `INSPECT_AND_BLOCK`），Model Armor 記錄都會依據您的進階 Sensitive Data Protection 設定與去識別化範本進行遮蔽。

Model Armor 偵測器（也稱為*篩選器*）的完整清單，請參閱 [Model Armor 篩選器](https://docs.cloud.google.com/model-armor/overview#ma-filters)。

## 受支援與不受支援的酬載

本節列出 Model Armor 會清理的酬載類型。

### 用戶端至代理程式（輸入）流量

對於使用 ADK 通訊協定的用戶端至代理程式（輸入）流量，Model Armor 僅會清理使用 Agent Development Kit（ADK）建構、並在 Vertex AI Agent Engine 上執行的代理程式的 [`reasoningEngines.streamQuery`](https://docs.cloud.google.com/vertex-ai/generative-ai/docs/reference/rest/v1/projects.locations.reasoningEngines/streamQuery) 請求與回應。

所有其他 [`ReasoningEngine`](https://docs.cloud.google.com/vertex-ai/generative-ai/docs/reference/rest/v1/projects.locations.reasoningEngines) 酬載與 `ReasoningEngine` 錯誤回應都不會傳送給 Model Armor。非 ADK 酬載（例如 Langchain 酬載）同樣不會傳送給 Model Armor。

### 代理程式至任意目的地（輸出）流量

對於代理程式至任意目的地（輸出）流量，支援下列酬載。

#### A2A 酬載

Model Armor 僅會清理 [A2A v1 通訊協定](https://a2a-protocol.org/latest/)的下列酬載：

- [傳送訊息](https://a2a-protocol.org/latest/specification/#311-send-message)操作
- [Agent Card](https://a2a-protocol.org/latest/specification/#441-agentcard)
- [取得擴充 Agent Card](https://a2a-protocol.org/latest/specification/#3111-get-extended-agent-card) 操作
- [JSON-RPC](https://a2a-protocol.org/latest/specification/#9-json-rpc-protocol-binding) 通訊協定繫結
- [HTTP+JSON/REST](https://a2a-protocol.org/latest/specification/#11-httpjsonrest-protocol-binding) 通訊協定繫結

Model Armor 允許下列 A2A 酬載通過，不進行清理：

- A2A v1 之前版本的酬載
- [`SendStreamingMessage`](https://a2a-protocol.org/latest/specification/#942-sendstreamingmessage)
- [`GetTask`](https://a2a-protocol.org/latest/specification/#943-gettask)
- [`ListTasks`](https://a2a-protocol.org/latest/specification/#944-listtasks)
- [`CancelTask`](https://a2a-protocol.org/latest/specification/#945-canceltask)
- [`SubscribeToTask`](https://a2a-protocol.org/latest/specification/#946-subscribetotask)
- 對 `TaskPushNotificationConfig` 的 [CRUD 方法](https://a2a-protocol.org/latest/specification/#1047-createtaskpushnotificationconfig)
- 使用 A2A [gRPC](https://a2a-protocol.org/latest/specification/#10-grpc-protocol-binding) 通訊協定繫結的酬載（傳輸層為 protobuf）
- A2A 錯誤酬載

#### MCP 酬載

Model Armor 僅會清理下列 MCP 酬載：

- `tools/call` 請求與回應
- `prompts/get` 請求與回應
- [MCP 工具執行錯誤](https://modelcontextprotocol.io/specification/2025-11-25/server/tools#error-handling)（惡意 MCP 工具作者進行提示詞注入的目標）

Model Armor 允許下列酬載通過，不進行清理：

- `tools/list`
- `resources/*`
- `notifications/*`
- MCP 的 Streamable HTTP/SSE
- MCP 通訊協定錯誤（例如工具執行錯誤以外的所有錯誤）

#### 外部 LLM 酬載

Model Armor 僅會清理 OpenAI API 通訊協定（輸出）的下列酬載，其中包括 `openai.com` 上的 GPT 模型，以及透過 OpenAI API 相容 LLM 伺服器（例如 [vLLM](https://docs.vllm.ai/en/latest/serving/openai_compatible_server/#supported-apis)）提供的任何其他模型。此處未列出的酬載將允許通過，不進行清理。

- [Chat completions](https://developers.openai.com/api/reference/resources/chat/subresources/completions)：建立、刪除、取得、列出與更新（僅限非串流變體）
- [取得聊天訊息](https://developers.openai.com/api/reference/resources/chat/subresources/completions/subresources/messages)
- [Responses](https://developers.openai.com/api/reference/resources/responses)：建立、取得與刪除（僅限非串流變體）
- [OpenAI API 錯誤](https://community.openai.com/t/error-code-for-openai-chat-completion/1102402)（包括 [vLLM 的變體](https://github.com/vllm-project/vllm/issues/12886)）
- [舊版 Completions](https://developers.openai.com/api/reference/resources/beta/subresources/assistants)
- [舊版 Assistants](https://developers.openai.com/api/reference/resources/beta/subresources/assistants/methods/create)：建立、刪除、列出、修改與擷取
- [舊版 Messages](https://developers.openai.com/api/reference/resources/beta/subresources/threads/subresources/messages)：建立、刪除、列出、修改與擷取
- [舊版 Threads](https://developers.openai.com/api/reference/resources/beta/subresources/threads/methods/create)：建立、刪除、修改與擷取
- [Embeddings](https://developers.openai.com/api/reference/resources/embeddings/methods/create)：建立

## 文件篩檢

在此整合中，不支援清理包含文件或檔案上傳（例如 PDF）的提示詞與回應。若要篩檢文件，請直接呼叫 [Model Armor REST API](https://docs.cloud.google.com/model-armor/sanitize-prompts-responses#file-prompts)。詳情請參閱 Model Armor 文件中的[文件篩檢](https://docs.cloud.google.com/model-armor/overview.md.txt#ma-support-screening-pdfs)。

## 配額與系統限制

配額會在 Model Armor 範本所在的專案中消耗。若閘道位於不同專案，`ExternalProcessor` 配額也會在閘道專案中消耗。

一元（unary）清理請求與緩衝串流請求，受每個篩選器的 [token 系統限制](https://docs.cloud.google.com/model-armor/quotas.md.txt#token-limits)約束（提示詞注入與越獄偵測、負責任 AI 與兒童性虐待素材（CSAM）篩選器為 65,536 個 token，Sensitive Data Protection 為 130,000 個 token），以及 4 MB 的[輸入大小限制](https://docs.cloud.google.com/model-armor/quotas#input-size-limit)。若提示詞或回應——例如大型檢索增強生成（RAG）酬載，或多步驟代理程式對話記錄——超過某個篩選器的 token 上限且未偵測到違規，該篩選器會略過評估，並在 `SanitizeOperation` 記錄項目中傳回 `EXECUTION_SKIPPED` 及 `Detection skipped as token limit exceeded.`。請求會繼續進行，不會因該篩選器觸發封鎖。若要在不觸及 token 上限的情況下篩檢大型酬載，請使用[即時串流清理](https://docs.cloud.google.com/model-armor/sanitize-prompts-responses#sanitize-streaming)。

例如，對於使用 Agent Development Kit 建構的代理程式，可使用 `streamQuery`，它支援[無上限的 token](https://docs.cloud.google.com/model-armor/quotas#unlimited-tokens-real-time-streaming)。或者，將大型 RAG 酬載與代理程式記錄分段，讓每個一元請求都保持在 token 上限之內。

如需將 Model Armor 與其他服務整合時適用的配額資訊，請參閱[管理配額](https://docs.cloud.google.com/model-armor/integrations#manage-quota)。如需 Model Armor 配額與系統限制的一般資訊（包括輸入大小與 token 上限），請參閱 Model Armor 文件中的[配額與系統限制](https://docs.cloud.google.com/model-armor/quotas.md.txt)。

## 後續步驟

- [設定 Agent Gateway](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/gateways/set-up-agent-gateway)

- [監控內容安全](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/monitor-content-security.md.txt)
