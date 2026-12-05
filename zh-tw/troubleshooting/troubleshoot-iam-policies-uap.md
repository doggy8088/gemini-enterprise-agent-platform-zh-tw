---
title: "IAM 政策 UAP 疑難排解"
original_title: "Troubleshoot IAM Policies UAP"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/troubleshooting/troubleshoot-iam-policies-uap"
lastmod: "2026-12-04T00:47:26+00:00"
---

本文件協助你診斷並解決在為
Agent Gateway 輸出流量設定及強制執行 IAM 統一存取政策（UAP）時常見的問題。

## 政策強制執行與存取失敗

本節說明強制執行方面的問題。

### 政策未被強制執行

**症狀**：即使已設定 IAM 拒絕規則或限制性的允許規則來封鎖存取，agent 仍可存取目的地工具、MCP 伺服器或端點。

**原因**：Agent Gateway 授權擴充功能正在以**試運行模式（dry-run mode）**執行，或政策綁定的範圍與目標資源不符。在試運行模式下，系統會評估存取決策並記錄下來以供稽核，但請求絕不會被封鎖。

**解決方法**：

1. **將試運行模式切換為強制執行模式**：在 Google Cloud console 中，編輯你的閘道，並在 **Access Authorization** 下選取 **Enforce policies**（建立閘道時會寫入 `iamEnforcementMode: "ENFORCED"`，更新現有閘道時則會移除 `iamEnforcementMode`）。或者，檢查你的授權擴充功能設定檔（`iap-request-authz-extension.yaml`）：如果 `iamEnforcementMode` 設為 `"DRY_RUN"`，請移除 `iamEnforcementMode`，並使用 gcloud CLI 重新匯入擴充功能：

   ```sh
   gcloud service-extensions authz-extensions import EXTENSION_NAME \
       --source=EXTENSION_FILE.yaml \
       --location=LOCATION
   ```

   請替換下列值：
   - `EXTENSION_NAME`：你的授權擴充功能名稱
   - `EXTENSION_FILE`：你的 YAML 擴充功能設定檔名
   - `LOCATION`：部署閘道的 Google Cloud 區域
2. **驗證閘道授權政策委派**：確認你的
   閘道授權政策（`policyProfile: REQUEST_AUTHZ`）已綁定至
   正確的 Agent Gateway 執行個體（`target.resources`）。

3. **檢查政策綁定範圍**：確認 IAM
   UAP 已綁定至專案，或綁定至負責處理該流量的特定
   Agent Gateway 執行個體（請參閱[列出政策
   綁定](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/policies/manage-iam-policies-uap#list-policy-bindings)）。

4. **檢查規則優先順序**：評估適用的政策時，IAP 會先評估拒絕規則，再評估允許規則：

   - **同一範圍內，拒絕規則會覆寫允許規則**：如果拒絕規則與允許規則同時適用於同一項請求，拒絕規則優先，封鎖存取權。例如，如果綁定至 `gateway-1` 的 UAP 有一條允許規則，授予 agent 存取已註冊 MCP 伺服器的權限，同時有一條拒絕規則封鎖該 MCP 伺服器上的 `deleteRecord` 工具，則透過 `gateway-1` 對 `deleteRecord` 的呼叫會遭到封鎖。

   - **較寬鬆的允許規則會覆寫限制性的允許規則**：與拒絕規則不同，如果另一條適用的允許規則授予了較寬鬆的存取權，限制性的允許規則不會封鎖存取權。如果你設定了一條限制性的允許規則（預期其他請求會依預設遭到封鎖），卻未使用明確的拒絕規則，請檢查是否有較寬鬆的允許規則在下列任一範圍內允許該請求：

     - **專案層級與閘道層級的政策綁定**：綁定至專案的 UAP 適用於該專案中的所有 Agent Gateway 執行個體。例如，如果綁定至 `gateway-1` 的政策僅允許使用 MCP 伺服器上的 `getRecord` 工具，但綁定至專案的另一項政策允許使用該 MCP 伺服器上的所有工具且未設工具條件，則透過 `gateway-1` 路由的 agent 仍可呼叫該伺服器上的每一項工具。

     - **整個登錄檔與個別資源的目的地規則**：已綁定政策內部或跨政策的允許規則具有累加效果。例如，如果一條允許規則將 agent 限制為只能使用特定 MCP 伺服器上的 `getRecord` 工具，但另一條允許規則授予整個登錄檔的存取權（`destination.is_registered == true`）且未設工具限制，則整個登錄檔的允許規則會允許 agent 呼叫該 MCP 伺服器上的任何工具。如要封鎖特定工具或目的地，而又存在較寬鬆的允許規則，請使用明確的拒絕規則。

### 強制執行的政策封鎖 agent 存取

**症狀**：啟用 Agent Gateway 政策強制執行後，agent 的輸出請求失敗，並出現 HTTP `403 Forbidden` 或
`PERMISSION_DENIED` 錯誤。

**原因**：

- UAP 中未指定該 agent 的身分。

- 該 agent 的身分未在目的地資源上獲得 `iap.resources.egressViaIAP`
  權限。

- 確切的目的地主機名稱未在
  Agent Registry 中註冊

- 請求屬性不符合 UAP 中的 Common Expression Language（CEL）
  條件。

**解決方法**：

1. **切換至試運行模式以進行不中斷服務的偵錯**：診斷失敗原因期間，暫時將授權擴充功能切換為**試運行
   模式**（`iamEnforcementMode: "DRY_RUN"`），讓你在檢查稽核記錄時，不會封鎖使用中的 agent 流量。
2. **查詢 Cloud Audit Logs**：查詢 Cloud Audit Logs，檢查
   確切的授權檢查與 CEL 屬性評估結果：

   ### gcloud

   執行下列 `gcloud logging read` 指令：

   ```sh
   gcloud logging read \
       'protoPayload.serviceName="iap.googleapis.com" AND protoPayload.authorizationInfo.permission="iap.resources.egressViaIAP" AND protoPayload.status.code!=0' \
       --project=PROJECT_ID \
       --limit=20
   ```

   將 `PROJECT_ID` 替換為你的專案 ID。

   ### Console

   1. 在 Google Cloud console 中，前往 **Logs Explorer** 頁面。
   2. 選取你的專案。
   3. 在查詢編輯器中，輸入下列查詢：

      ```text
          protoPayload.serviceName="iap.googleapis.com"
          protoPayload.authorizationInfo.permission="iap.resources.egressViaIAP"
          protoPayload.status.code!=0
          
      ```
   4. 按一下 **Run query**。
   5. 展開記錄項目，檢查 `protoPayload.authorizationInfo`，查看哪個目標資源 URI 與權限未通過評估。
3. **驗證主機名稱完全相符**：Agent Gateway 會**完全精確地**比對
   目的地主機名稱。Google API 或第三方服務可能會依 SDK
   版本、區域用戶端設定或 mTLS 使用情形，解析出多種主機名稱變化——例如
   `us-central1-aiplatform.googleapis.com` 與
   `us-central1-aiplatform.mtls.googleapis.com` 與
   `aiplatform.googleapis.com`。

   - 如果你仰賴已註冊的目標，請確保每一個確切的主機名稱變化都已在 Agent Registry 中註冊。
   - 如果 agent 存取未註冊的端點，請確認[未註冊端點政策](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/policies/iam-overview-uap.md.txt)有為該主機與路徑授予 `iap.resources.egressViaIAP`。
4. **驗證政策綁定涵蓋的範圍**：確認你的
   UAP 已綁定至專案，或綁定至處理該流量的特定
   Agent Gateway 執行個體，並檢查三種支援的目的地範圍中是否有任一範圍存在授予 `iap.resources.egressViaIAP` 權限的規則：

   - **整個登錄檔**：授予登錄檔中所有 agent、MCP 伺服器與端點的存取權。
   - **個別資源**：授予特定已註冊 MCP 伺服器、端點或 agent 的存取權。
   - **未註冊端點**：授予 Agent Registry 之外目的地的存取權。
   - *注意*：在[列出或搜尋政策
     綁定](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/policies/manage-iam-policies-uap#list-policy-bindings)時，如果針對目標專案或 Agent Gateway 執行個體傳回的輸出是沒有任何綁定的空清單，表示沒有 IAM UAP 綁定至該目標。
5. **驗證 CEL 條件屬性值**：將 Cloud Audit Logs 中記錄的請求屬性
   值，與你的
   UAP 條件運算式中的字面值進行比對：

   - **區分大小寫的字串比對**：CEL 條件中的字串比較會區分大小寫。請確認複製或輸入的值——例如 MCP 工具名稱（`destination.agent_registry.mcp_server.tool.name`）、MCP 伺服器或 agent 資源名稱（`destination.agent_registry.mcp_server.name`、`destination.agent_registry.agent.name`），或 HTTP 方法（`destination.unregistered.method`）——與請求中的大小寫及拼寫完全一致。
   - **未註冊目的地的 host 與 path 變化**：如果輸出目的地包含通訊埠（例如 `destination.unregistered.host` 為 `example.com:443`）、子網域或可變的 URL 路徑（`destination.unregistered.path`），除非完整字串相符，否則完全相等檢查（`==`）會失敗。對於 `destination.unregistered.host` 與 `destination.unregistered.path`，你可以使用 `.startsWith()`、`.endsWith()` 或 `.contains()`，而不必使用完全相等（`==`）：
     - 使用 `.startsWith()` 依前綴篩選 URL 路徑（例如 `destination.unregistered.path.startsWith('/v2/process')`）。
     - 使用 `.endsWith()` 授予或拒絕所有共用指定後綴的子網域存取權（例如 `destination.unregistered.host.endsWith('.example.com')`）。

## 常見的 UI、gcloud 與 REST API 錯誤訊息

本節說明錯誤訊息及其解決方法。

### 找不到政策

**錯誤訊息**：

- **Console UI**：*"The requested policy doesn't exist. Verify that the policy
  exists for the selected resource."*
- **API / gcloud**：`POLICY_NOT_FOUND` / `HTTP 404 Not Found`

**原因**：你的更新請求或政策
綁定中指定的 UAP ID 不存在於該專案或位置，或已被刪除。

**解決方法**：使用
`gcloud iam access-policies list --project=<var>PROJECT_ID</var> --location=global`
列出專案中所有可用的 UAP，
在綁定或更新前確認確切的政策 ID 與位置。

### 目標綁定數量超過上限

**錯誤訊息**：

- **Console UI**：*"The selected target has reached its limit for access
  policy bindings. Delete an existing binding before adding a new one."*
- **API / gcloud**：`TOO_MANY_ACCESS_POLICY_BINDINGS_PER_TARGET`

**原因**：你嘗試附加到目標資源
（例如專案或 Agent Gateway 執行個體）的政策綁定數量，超過了每個
目標允許的上限。

**解決方法**：不要為每條個別規則分別建立 UAP 與
綁定，而是將多條允許或拒絕規則整合到綁定至專案或
Agent Gateway 執行個體的單一 UAP 中。使用 `gcloud iam
policy-bindings delete` 移除未使用的綁定。

### 政策綁定數量超過上限

**錯誤訊息**：

- **Console UI**：*"The selected policy has reached its limit for bindings.
  Delete an existing binding before adding a new one."*
- **API / gcloud**：`TOO_MANY_ACCESS_POLICY_BINDINGS_TO_POLICY`

**原因**：單一 UAP 附加到的不同
目標資源數量過多，遍及你的整個專案。

**解決方法**：將政策綁定在專案範圍
（`//cloudresourcemanager.googleapis.com/projects/<var>PROJECT_ID</var>`），讓專案中的所有 Agent Gateway 執行個體都強制執行該政策，而不必為每個個別的
Agent Gateway 執行個體建立各自的綁定。接著，使用 CEL 屬性條件（例如
`destination.agent_registry.mcp_server.name`）在政策規則中治理個別
工具的存取。

### 條件數量超過上限

**錯誤訊息**：

- **Console UI**：*"This policy has reached the maximum number of attribute
  conditions. Remove some conditions to save your changes."*
- **API / gcloud**：`TOO_MANY_CONDITIONS` / Condition limit exceeded for rule in policy.

**原因**：單一允許或拒絕規則包含的細粒度存取控制
（FGAC）屬性條件或複雜子運算式數量，超過單一規則的支援上限。

**解決方法**：使用 CEL 邏輯運算子（`&&`、
`||`）或集合包含查找（`in`）整合屬性檢查，或將運算式拆分到同一個 UAP 內的多條
規則中。

### 規則詳細資料已過時

**錯誤訊息**：

- **Console UI**：*"Rule details are outdated. This rule was modified by
  another user after this page was loaded. Refresh the page to fetch the
  current details before editing or deleting."*
- **API / gcloud**：`HTTP 412 Precondition Failed` / `ABORTED`，原因是 `etag` 不符。

**原因**：另一位管理員或自動化程序在你擷取
UAP 後修改了它，導致你請求的
`etag` 與
伺服器目前的狀態不同。

**解決方法**：重新整理 Console 頁面，擷取目前的政策詳細資料
與 `etag` 後再儲存編輯內容。使用 REST API 時，先執行 `GET`
請求擷取目前的 `"etag"` 值，並將其包含在你的
`PATCH` 請求酬載中。

### 無法刪除政策中的最後一條規則

**錯誤訊息**：

- **Console UI**：*"Cannot delete this rule. The 'Default policy' must contain
  at least one rule. To remove this rule, delete the policy instead."* 或 *"This is the last rule in \<policy name\>. Deleting it will also delete
  the policy and permanently remove all associated bindings, which can affect
  agent access to resources."*

**原因**：IAM UAP 無法以零條規則
儲存。

**解決方法**：如果你想移除政策中唯一的規則，請刪除
整個政策。請記住，在刪除政策本身之前，你必須先刪除所有參照
該政策的政策綁定。

### 自訂 CEL 運算式保留在 Advanced 分頁中

**錯誤訊息**：

- **Console UI**：*"The custom CEL expression could not be converted into
  standard UI selections. Your expression is preserved in the Advanced tab."*

**原因**：你在 **Condition
editor**（Advanced 分頁）中輸入了複雜的 CEL 條件或函式，無法對應到標準條件建構工具的簡化下拉式選取器。

**解決方法**：這則訊息僅供參考。你的自訂 CEL
條件有效且已保留。請直接在
**Condition editor** 分頁中繼續進行任何編輯。

### 函式無法在目標屬性上呼叫

**錯誤訊息**：

- **API / gcloud**：`Function '<var>FUNCTION_NAME</var>' cannot be called on the target '<var>ATTRIBUTE_NAME</var>' in namespace 'iap.googleapis.com'.`（錯誤代碼 `3` / `INVALID_ARGUMENT`）

**原因**：政策規則條件在不支援該函式的屬性上使用了 CEL 函式（例如 `.startsWith()`、
`.endsWith()` 或 `.contains()`），或嘗試在布林屬性或
不支援的欄位上呼叫字串函式。在 UAP 中，字串比對函式
僅支援 `destination.unregistered.host` 與
`destination.unregistered.path`。

**解決方法**：更新你的 CEL 條件運算式，只使用目標屬性支援的
運算：

- **未註冊的 host 與 path 屬性**（`destination.unregistered.host`、`destination.unregistered.path`）：使用 `==`、`!=`、`in`、`.startsWith()`、`.endsWith()` 或 `.contains()`。
- **其他字串屬性**（`destination.unregistered.method` 與 `destination.agent_registry.*` 字串屬性）：使用 `==`、`!=` 或 `in`。
- **布林屬性**（例如 `destination.is_registered`、工具註解）：使用邏輯比較（`==`、`!=`）。

如需完整的屬性與支援運算清單，請參閱
[UAP 的 CEL 屬性](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/policies/cel-attributes-uap.md.txt)。

### 政策中指名的使用者不屬於獲准的客戶

**錯誤訊息**：

- **API / gcloud**：`One or more users named in the policy do not belong to a permitted customer.`（錯誤代碼 `3` / `INVALID_ARGUMENT`）

**原因**：IAM UAP 預設對加入 `ALLOW` 規則的主體強制執行內建、
不可設定的網域限制共用（DRS）。`ALLOW` 規則的 `principals`
陣列中指定的一個或多個主體身分（例如 agent 身分、工作負載身分、使用者
身分或服務帳戶），不屬於與建立或更新政策的專案相同的 Google Cloud
組織。這項內建檢查不依賴組織政策限制（例如
`constraints/iam.allowedPolicyMemberDomains` 或
`constraints/iam.managed.allowedPolicyMembers`），且無法停用。

> [!NOTE]
> **錯誤為何提到「users」：**雖然錯誤
> 訊息寫的是「users」，但在 Agent Gateway 輸出流量
> 與 UAP 的脈絡下，這則訊息適用於政策規則中的所有主體身分，
> 包括 AI agent、工作負載身分、使用者
> 身分與服務帳戶。這則訊息源自共用的、
> 基礎 IAM 錯誤目錄。

**解決方法**：檢查政策
設定檔（例如以 `gcloud iam access-policies create` 或 `update` 的
`--details-rules` 旗標指定的 JSON 或 YAML 檔案）中 `ALLOW` 規則的 `principals` 陣列。
移除所有外部主體，並確保所有指定的主體
身分都屬於與你的專案相同的 Google Cloud 組織。

## 後續步驟

- [UAP 的 CEL 屬性](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/policies/cel-attributes-uap.md.txt)
- [建立 IAM UAP](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/policies/configure-iam-policies-uap.md.txt)
- [管理 IAM UAP](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/policies/manage-iam-policies-uap.md.txt)
- [跨控制措施稽核試運行政策違規](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/policies/dry-run-report.md.txt)
