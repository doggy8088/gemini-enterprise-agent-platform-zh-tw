---
title: "SemanticGovernancePolicyEngine"
original_title: "SemanticGovernancePolicyEngine"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/SemanticGovernancePolicyEngine"
lastmod: "2026-09-02T20:34:10+00:00"
---

在專案和位置下定義單一 SemanticGovernancePolicyEngine 資源。
欄位 `name` `string` 識別碼。SemanticGovernancePolicyEngine 的資源名稱。格式：projects/{project}/locations/{location}/semanticGovernancePolicyEngine
`createTime` ``string (`https://protobuf.dev/reference/protobuf/google.protobuf#timestamp` format)`` 僅供輸出。此 SemanticGovernancePolicyEngine 建立的時間戳記。

使用 RFC 3339，其中產生的輸出一定會經過 Z 正規化，並使用 0、3、6 或 9 位小數位數。除了 "Z" 以外的偏移量也接受。範例：`"2014-10-02T15:01:23Z"`、`"2014-10-02T15:01:23.045123456Z"` 或 `"2014-10-02T15:01:23+05:30"`。
`updateTime` ``string (`https://protobuf.dev/reference/protobuf/google.protobuf#timestamp` format)`` 僅供輸出。此 SemanticGovernancePolicyEngine 上次更新的時間戳記。

使用 RFC 3339，其中產生的輸出一定會經過 Z 正規化，並使用 0、3、6 或 9 位小數位數。除了 "Z" 以外的偏移量也接受。範例：`"2014-10-02T15:01:23Z"`、`"2014-10-02T15:01:23.045123456Z"` 或 `"2014-10-02T15:01:23+05:30"`。
`pscServiceAttachment` `string` 僅供輸出。SGP 提供的 PSC 附件資源 URI。格式：projects/{project}/regions/{region}/serviceAttachments/{serviceAttachment}
`ipAddress` `string` 僅供輸出。PSC 端點的私人 IPv4 位址。
`pscForwardingRule` `string` 僅供輸出。在客戶專案中建立的 PSC 端點資源 URI。格式：projects/{project}/regions/{region}/forwardingRules/{forwardingRule}
`state` ``enum (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/SemanticGovernancePolicyEngine#State`)`` 僅供輸出。SemanticGovernancePolicyEngine 的狀態。
`gatewayConfigs` ``map (key: string, value: object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/SemanticGovernancePolicyEngine#GatewayConfig`))`` 選填。閘道的設定。鍵是每個閘道的使用者自訂名稱。最多允許 5 個閘道設定。

| JSON 表示法 |
|---|
| ``` { "name": string, "createTime": string, "updateTime": string, "pscServiceAttachment": string, "ipAddress": string, "pscForwardingRule": string, "state": enum (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/SemanticGovernancePolicyEngine#State`), "gatewayConfigs": { string: { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/SemanticGovernancePolicyEngine#GatewayConfig`) }, ... } } ``` |

## State

SemanticGovernancePolicyEngine 的狀態。

生命週期為：INACTIVE -\> PROVISIONING -\> {ACTIVE, FAILED}，以及 ACTIVE -\> DEPROVISIONING -\> INACTIVE。FAILED 的引擎可以重新佈建或解除佈建。

| 列舉 ||
|---|---|
| `STATE_UNSPECIFIED` | 預設值。此值未使用。 |
| `PROVISIONING` | 佈建作業正在進行中。成功時引擎會轉換為 ACTIVE，失敗時則為 FAILED。 |
| `ACTIVE` | 引擎及其所有閘道設定皆已佈建，可開始提供流量。 |
| `DEPROVISIONING` | 解除佈建作業正在進行中。成功時引擎會轉換為 INACTIVE，失敗時則為 FAILED。 |
| `INACTIVE` | 引擎沒有已佈建的基礎架構：從未佈建，或已成功解除佈建。 |
| `FAILED` | 最近一次佈建或解除佈建作業失敗。引擎可能有需要明確解除佈建的部分基礎架構；可以重新佈建或解除佈建引擎以復原。 |

## GatewayConfig

單一閘道的設定。
欄位 `network` `string` 選填。要佈建 PSC-E 的網路資源 URI。若未提供，將使用 `default` 網路。格式：projects/{project}/global/networks/{network}
`subnetwork` `string` 選填。要佈建 PSC-E 的子網路資源 URI。若未提供，將使用同一 {location} 的 `default` 子網路。格式：projects/{project}/regions/{region}/subnetworks/{subnetwork}
`dnsZoneName` `string` 選填。要在其中建立閘道 A 記錄的私人 Cloud DNS 代管區域名稱。這是代管區域本身的名稱，而非其 DNS 名稱：對於提供 `example.internal.` 的區域，此欄位應填入區域名稱，例如 `my-private-zone`。

區域的 DNS 名稱會與產生的每個閘道標籤結合，形成記錄的完整網域名稱，必須保持在 255 個八位元組的 DNS 限制內。若完整名稱過長，嘗試建立 DNS 記錄時閘道佈建會失敗。
`state` ``enum (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/SemanticGovernancePolicyEngine#State_1`)`` 僅供輸出。Gateway 設定的狀態。
`ipAddress` `string` 僅供輸出。PSC 端點的私人 IP 位址。
`pscEndpoint` `string` 僅供輸出。Private Service Connect 端點轉送規則的自我連結或名稱。
`dnsRecord` `string` 僅供輸出。在 Cloud DNS 中建立的 A 記錄完整網域名稱。
`allowedProjects[]` `string` 選填。允許將自己的 PSC 端點附加至此閘道 ServiceAttachment 的其他消費者專案。這是「decoupled」模式，客戶在不同於此閘道 `network` 專案的專案中建立 PSC 端點。每個列出的專案都受 VPC-SC 強制執行：必須位於呼叫者的服務範圍內。擁有 SemanticGovernancePolicyEngine 的專案本身一律隱含允許，不需要列出。格式：`projects/{project}`（ID 或編號）。

| JSON 表示法 |
|---|
| ``` { "network": string, "subnetwork": string, "dnsZoneName": string, "state": enum (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/SemanticGovernancePolicyEngine#State_1`), "ipAddress": string, "pscEndpoint": string, "dnsRecord": string, "allowedProjects": [ string ] } ``` |

## State

Gateway 設定的狀態。

| 列舉 ||
|---|---|
| `STATE_UNSPECIFIED` | 預設值。若省略狀態，會使用此值。 |
| `PROVISIONING` | 閘道正在佈建中。 |
| `ACTIVE` | 閘道為啟用狀態，可以使用。 |
| `DEPROVISIONING` | 閘道正在解除佈建。 |
| `INACTIVE` | 閘道為停用狀態。 |
| `FAILED` | 閘道佈建失敗。 |
