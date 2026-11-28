---
title: "試運行報告"
original_title: "Dry Run Report"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/policies/dry-run-report"
lastmod: "2026-11-20T00:25:09+00:00"
---

在 Identity-Aware Proxy 中設定以稽核為優先的受治理登陸區時，您可以先以試運行（僅稽核）模式部署存取、內容安全與周界控制措施。在試運行模式下，每項控制措施都會評估即時的代理程式流量，並將違規記錄寫入 Cloud Logging，但不會封鎖請求。

本頁說明企業安全與治理管理員如何在將政策切換為主動強制執行之前，跨控制措施查詢試運行記錄，並在 Observability Analytics 或 BigQuery 中產生一份彙整的「原本會被封鎖」違規報告。

## 各控制措施的試運行與強制執行模式

以稽核為優先的 IAP 登陸區通常會在閘道、內容與網路周界等層級結合多項政策控制措施。下表彙整了每項控制措施的試運行模式與主動強制執行如何設定與記錄：

| Governance control | Dry-run (audit-only) configuration | Active enforcement configuration | Log stream (`logName`) |
|---|---|---|---|
| Agent Gateway 上的 [Identity and Access Management (IAM) Unified Access Policies (UAPs)](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/policies/configure-iam-policies-uap.md.txt)（由 Identity-Aware Proxy (IAP) 評估） | **Google Cloud console**：在 **Access Authorization** 下選取 **Audit-only**。**Google Cloud CLI、API 或 Terraform**：在授權擴充功能的 `metadata` 區塊中設定 `iamEnforcementMode: "DRY_RUN"`。 | **Google Cloud console**：選取 **Enforce policies**（建立閘道時會寫入 `iamEnforcementMode: "ENFORCED"`，更新現有閘道時則會移除 `iamEnforcementMode`）。**gcloud CLI、API 或 Terraform**：從 `metadata` 區塊中移除 `iamEnforcementMode` 欄位。 | `projects/PROJECT_ID/logs/cloudaudit.googleapis.com%2Fdata_access` |
| Agent Gateway 上的 [Semantic Governance policies](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/policies/configure-semantic-governance.md.txt) | 在授權擴充功能的 `metadata` 區塊中設定 `sgpEnforcementMode: "DRY_RUN"`。 | 從 `metadata` 中移除 `sgpEnforcementMode`，或設定 `sgpEnforcementMode: "ENFORCE"`。 | `projects/PROJECT_ID/logs/semantic-governance-policy` |
| Agent Gateway 上的 [Model Armor content security](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/configure-model-armor.md.txt) | 在您的 Model Armor 範本上設定 `template_metadata.enforcement_type: "INSPECT_ONLY"` 與 `template_metadata.log_sanitize_operations: true`。 | 在您的 Model Armor 範本上設定 `template_metadata.enforcement_type: "INSPECT_AND_BLOCK"`。 | `projects/PROJECT_ID/logs/modelarmor.googleapis.com%2Fsanitize_operations` |
| [VPC Service Controls service perimeters](https://docs.cloud.google.com/vpc-service-controls/docs/manage-dry-run-configurations.md.txt) | 建立或更新試運行服務周界設定（`spec` 區塊搭配 `useExplicitDryRunSpec: true`）。 | 使用 `gcloud access-context-manager perimeters dry-run enforce` 強制執行試運行周界設定。 | `projects/PROJECT_ID/logs/cloudaudit.googleapis.com%2Fpolicy` |
| [Organization Policy Service constraints](https://docs.cloud.google.com/organization-policy/test-policies.md.txt) | 建立或更新帶有試運行規格的組織政策（使用 `--dry-run` 旗標的 `dryRunSpec`）。 | 將政策規格套用為強制執行的 `spec`。 | `projects/PROJECT_ID/logs/cloudaudit.googleapis.com%2Fpolicy` |

### 瞭解 UI 與 API 中的 `iamEnforcementMode` 值

當您為 Agent Gateway 設定 IAP 授權擴充功能時，視您是在 Google Cloud console 中管理擴充功能，還是透過 gcloud CLI、Terraform 與 REST API 管理，可能會遇到不同的行為：

- **試運行（僅稽核）模式**：Google Cloud console（當您選取 **Audit-only** 時）與 gcloud CLI 都會在授權擴充功能的 `metadata` 對應表中設定 `iamEnforcementMode: "DRY_RUN"`。
- **主動強制執行模式**：當您在 Google Cloud console 中選取 **Enforce policies** 時，console 會在建立閘道時將 `iamEnforcementMode: "ENFORCED"` 寫入授權擴充功能的 `metadata` 對應表，或在更新現有閘道時從 `metadata` 中刪除 `iamEnforcementMode` 鍵。然而，IAP 第一方 API 驗證器會拒絕任何 `"DRY_RUN"` 以外的明確 `iamEnforcementMode` 值。在執行階段，只要 `iamEnforcementMode` 被省略或不等於 `"DRY_RUN"`，資料平面就會強制執行政策。

當您使用 gcloud CLI、Terraform 或 REST API 管理授權擴充功能時，請一律透過從 `metadata` 區塊中移除 `iamEnforcementMode` 欄位來啟用主動強制執行。

## 事前準備

在產生跨控制措施的試運行違規報告之前，請先在您的 Google Cloud 專案中確認下列先決條件：

1. **啟用所需的記錄設定**：
   - **Agent Gateway 上的 IAP**：閘道授權評估會產生 `iap.googleapis.com` 的 Cloud Audit Logs Data Access 記錄。
   - **Model Armor**：請確認您的 Model Armor 範本已將 `template_metadata.enforcement_type` 設定為 `"INSPECT_ONLY"`，並將 `template_metadata.log_sanitize_operations` 設定為 `true`，如此檢查結果才會寫入 Logging，且不會封鎖酬載。
2. **準備您的查詢環境**：
   - 如要在 Logging 中直接執行 SQL 查詢，請[將 `_Default` 記錄值區升級為使用 Observability Analytics](https://docs.cloud.google.com/logging/docs/buckets#upgrade-bucket)。
   - 如要在 BigQuery 中執行 SQL 查詢，請[設定記錄接收器](https://docs.cloud.google.com/logging/docs/export/configure_export_v2)，將記錄從您的治理專案路由至 BigQuery 資料集，或將資料集連結至已啟用 Observability Analytics 的記錄值區。
3. **確認所需的 IAM 角色**：
   - 如要查看 Cloud Audit Logs Data Access 記錄並查詢 `_Default._AllLogs`：Private Logs Viewer（`roles/logging.privateLogViewer`）與 View Accessor（`roles/logging.viewAccessor`）。
   - 如要查詢匯出至 BigQuery 的記錄：BigQuery Data Viewer（`roles/bigquery.dataViewer`）與 BigQuery Job User（`roles/bigquery.jobUser`）。

## 在 Logs Explorer 中逐項控制措施查詢試運行違規

如要在 **Logs Explorer** 中檢查個別的試運行違規項目，請前往 Google Cloud console 的 [**Logs Explorer** 頁面](https://console.cloud.google.com/logs)，選取您的治理專案，並針對您要稽核的控制措施執行篩選條件：

- **IAM UAPs（`iamEnforcementMode: "DRY_RUN"`）**：
  找出 IAP 以試運行模式評估 UAP 並判定存取原本會被拒絕（`granted=false`）的請求，同時仍允許該請求通過閘道：

  ```text
  log_id("cloudaudit.googleapis.com/data_access")
  protoPayload.serviceName="iap.googleapis.com"
  protoPayload.metadata.dryRun=true
  protoPayload.authorizationInfo.granted=false
  ```

  在相符的記錄項目中，檢查 `protoPayload.authenticationInfo.principalEmail` 以瞭解呼叫端代理程式身分、檢查 `protoPayload.resourceName` 以瞭解目標目的地，並檢查 `protoPayload.authorizationInfo` 以瞭解所評估的權限（`iap.resources.egressViaIAP`）。
- **Semantic Governance policies（`sgpEnforcementMode: "DRY_RUN"`）**：
  找出在政策擴充功能以試運行模式運作時，違反自然語言限制（`verdict="DENY"`）的工具呼叫：

  ```text
  log_id("semantic-governance-policy")
  jsonPayload.verdict="DENY"
  ```

  在相符的記錄項目中，檢查 `jsonPayload.toolName` 以瞭解所呼叫的 MCP 工具，並檢查 `jsonPayload.evaluations` 以瞭解限制的 `id` 與 `rationale`。
- **Model Armor content security（`template_metadata.enforcement_type: "INSPECT_ONLY"`）**：
  找出在僅檢查評估期間，符合已設定內容安全或機密資料篩選條件（`filterMatchState="MATCH_FOUND"`）的提示詞或工具回應：

  ```text
  log_id("modelarmor.googleapis.com/sanitize_operations")
  jsonPayload.sanitizationResult.filterMatchState="MATCH_FOUND"
  ```

  在相符的記錄項目中，檢查 `jsonPayload.sanitizationResult.filterResults`，以辨識是哪個偵測器（例如提示詞注入、越獄或機密資料保護）觸發了相符結果。
- **VPC Service Controls 試運行服務周界**：
  找出違反試運行服務周界的輸入或輸出請求（`dryRun="true"`）：

  ```text
  log_id("cloudaudit.googleapis.com/policy")
  protoPayload.metadata.dryRun="true"
  protoPayload.metadata.violationReason!=""
  ```

  在相符的記錄項目中，檢查 `protoPayload.metadata.violationReason`、`protoPayload.metadata.ingressViolations` 與 `protoPayload.metadata.egressViolations`。

## 產生彙整的「原本會被封鎖」報告

在將控制措施轉換為主動強制執行之前，請跨所有治理記錄串流執行一份彙整 SQL 查詢，產生單一摘要，列出在您的稽核期間內原本會被封鎖的每一個代理程式請求。

### Observability Analytics

1. 在 Google Cloud console 中，前往 **Observability Analytics** 頁面。

   [Go to Observability Analytics](https://console.cloud.google.com/logs/analytics)
2. 將下列 SQL 查詢貼入查詢編輯器，以跨 IAM UAPs、Semantic Governance policies、Model Armor 與 VPC Service Controls 彙整試運行違規：

```sql
   WITH dry_run_violations AS (
   /* 1. IAM UAPs (IAP on Agent Gateway in DRY_RUN mode) */
   SELECT
     timestamp,
     'IAM_UAP_IAP' AS control_layer,
     IFNULL(
       proto_payload.audit_log.authentication_info.principal_email,
       JSON_VALUE(proto_payload.audit_log.authentication_info.third_party_principal, '$.payload.sub')
     ) AS principal_or_agent,
     proto_payload.audit_log.resource_name AS target_or_tool,
     CONCAT(
       'Permission denied in dry-run: ',
       IFNULL(auth.permission, 'iap.resources.egressViaIAP')
     ) AS violation_detail
   FROM
     `PROJECT_ID.global._Default._AllLogs`
   LEFT JOIN
     UNNEST(proto_payload.audit_log.authorization_info) AS auth
   WHERE
     log_id = 'cloudaudit.googleapis.com/data_access'
     AND proto_payload.audit_log.service_name = 'iap.googleapis.com'
     AND JSON_VALUE(proto_payload.audit_log.metadata, '$.dryRun') = 'true'
     AND IFNULL(auth.granted, FALSE) = FALSE

   UNION ALL

   /* 2. Semantic Governance policies (sgpEnforcementMode: DRY_RUN) */
   SELECT
     timestamp,
     'SEMANTIC_GOVERNANCE' AS control_layer,
     IFNULL(
       JSON_VALUE(json_payload, '$.agentId'),
       JSON_VALUE(resource.labels, '$.gateway_name')
     ) AS principal_or_agent,
     IFNULL(JSON_VALUE(json_payload, '$.toolName'), 'mcp_tool_call') AS target_or_tool,
     CONCAT(
       'Verdict DENY: ',
       IFNULL(JSON_VALUE(json_payload, '$.evaluations[0].rationale'), 'Constraint violation')
     ) AS violation_detail
   FROM
     `PROJECT_ID.global._Default._AllLogs`
   WHERE
     log_id = 'semantic-governance-policy'
     AND JSON_VALUE(json_payload, '$.verdict') = 'DENY'

   UNION ALL

   /* 3. Model Armor content security (INSPECT_ONLY template matches) */
   SELECT
     timestamp,
     'MODEL_ARMOR' AS control_layer,
     IFNULL(
       JSON_VALUE(resource.labels, '$.template_id'),
       'model_armor_template'
     ) AS principal_or_agent,
     IFNULL(
       JSON_VALUE(resource.labels, '$.location'),
       'sanitize_operation'
     ) AS target_or_tool,
     CONCAT(
       'Filter match state: ',
       IFNULL(JSON_VALUE(json_payload, '$.sanitizationResult.filterMatchState'), 'MATCH_FOUND')
     ) AS violation_detail
   FROM
     `PROJECT_ID.global._Default._AllLogs`
   WHERE
     log_id = 'modelarmor.googleapis.com/sanitize_operations'
     AND JSON_VALUE(json_payload, '$.sanitizationResult.filterMatchState') = 'MATCH_FOUND'

   UNION ALL

   /* 4. VPC Service Controls dry-run service perimeters */
   SELECT
     timestamp,
     'VPC_SERVICE_CONTROLS' AS control_layer,
     proto_payload.audit_log.authentication_info.principal_email AS principal_or_agent,
     proto_payload.audit_log.resource_name AS target_or_tool,
     CONCAT(
       'Perimeter violation: ',
       IFNULL(JSON_VALUE(proto_payload.audit_log.metadata, '$.violationReason'), 'DRY_RUN_VIOLATION')
     ) AS violation_detail
   FROM
     `PROJECT_ID.global._Default._AllLogs`
   WHERE
     log_id = 'cloudaudit.googleapis.com/policy'
     AND JSON_VALUE(proto_payload.audit_log.metadata, '$.dryRun') = 'true'
     AND JSON_VALUE(proto_payload.audit_log.metadata, '$.violationReason') IS NOT NULL
   )
   SELECT
   control_layer,
   principal_or_agent,
   target_or_tool,
   violation_detail,
   COUNT(*) AS would_have_blocked_count,
   MIN(timestamp) AS first_seen,
   MAX(timestamp) AS last_seen
   FROM
   dry_run_violations
   WHERE
   timestamp >= TIMESTAMP_SUB(CURRENT_TIMESTAMP(), INTERVAL 7 DAY)
   GROUP BY
   control_layer,
   principal_or_agent,
   target_or_tool,
   violation_detail
   ORDER BY
   would_have_blocked_count DESC,
   last_seen DESC;
   ```
   請將 `PROJECT_ID` 替換為您的 Google Cloud 專案 ID。
3. 點按 **Run query**。

### BigQuery ( Linked dataset )

如果您已將 BigQuery 資料集連結至已啟用 Observability Analytics 的 `_Default` 記錄值區，您可以在 **BigQuery Studio** 編輯器中執行相同的跨控制措施查詢，方法是參照連結的 `_AllLogs` 資料表：

1. 在 Google Cloud console 中，前往 **BigQuery** 頁面。

   [Go to BigQuery](https://console.cloud.google.com/bigquery)
2. 在查詢編輯器中，執行 **Observability Analytics** 分頁中的查詢，並將 `PROJECT_ID.global._Default._AllLogs` 替換為您連結的資料集資料表路徑：`PROJECT_ID.LINKED_DATASET_ID._AllLogs`。

## 將控制措施從試運行模式轉換為主動強制執行

請檢視彙整報告，並解決合法代理程式工作流程的任何非預期封鎖（例如，將缺少的目標主機名稱加入 Agent Registry、更新 UAP CEL 條件，或調整 Semantic Governance 自然語言規則）。

在您確認試運行違規報告中只出現未經授權或不安全的請求後，請將每項控制措施轉換為主動強制執行：

1. **Agent Gateway 上的 IAM UAPs**：

   - **Google Cloud console**：前往 **Agent Gateway** 頁面，編輯您的閘道，並在 **Access Authorization** 下選取 **Enforce policies**（此操作會從擴充功能的 `metadata` 中移除 `iamEnforcementMode`，啟用主動強制執行）。
   - **gcloud CLI 或 Terraform**：在您的 IAP 授權擴充功能設定（`iap-request-authz-extension.yaml`）中，從 `metadata` 區塊移除 `iamEnforcementMode: "DRY_RUN"`，並重新匯入該擴充功能：

     ```sh
     gcloud service-extensions authz-extensions import EXTENSION_NAME \
         --source=iap-request-authz-extension.yaml \
         --location=LOCATION
     ```
2. **Semantic Governance policies**：在您的 Semantic Governance 授權擴充功能設定中，從 `metadata` 區塊移除 `sgpEnforcementMode: "DRY_RUN"`（或設定 `sgpEnforcementMode: "ENFORCE"`），並重新匯入該擴充功能。如需操作說明，請參閱 [Configure Semantic Governance policies](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/policies/configure-semantic-governance)。

3. **Model Armor content security**：在您的 Model Armor 範本上，將 `template_metadata.enforcement_type` 從 `"INSPECT_ONLY"` 更新為 `"INSPECT_AND_BLOCK"`。如需操作說明，請參閱 [Configure Model Armor on a gateway](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/configure-model-armor)。

4. **VPC Service Controls service perimeters**：依照 [Manage dry-run configurations](https://docs.cloud.google.com/vpc-service-controls/docs/manage-dry-run-configurations#enforce-configuration) 中的說明，強制執行您的試運行周界設定。

## 後續步驟

- [Monitor traffic through Agent Gateway](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/gateways/monitor-agent-gateway.md.txt)
- [Create IAM UAPs](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/policies/configure-iam-policies-uap.md.txt)
- [Monitor Semantic Governance policies](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/policies/monitor-semantic-governance.md.txt)
- [Monitor content security](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/monitor-content-security.md.txt)
- [Troubleshoot IAM UAPs](https://docs.cloud.google.com/gemini-enterprise-agent-platform/troubleshooting/troubleshoot-iam-policies-uap.md.txt)
