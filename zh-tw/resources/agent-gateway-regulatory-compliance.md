---
title: "Agent Gateway 法規遵循"
original_title: "Agent Gateway Regulatory Compliance"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/resources/agent-gateway-regulatory-compliance"
lastmod: "2026-11-20T00:25:38+00:00"
---

本文件說明 Agent Gateway 中與受支援控管套件的控管措施相符的功能、設定與 API。本文件假設您正在使用 [Assured Workloads](https://docs.cloud.google.com/assured-workloads/docs/overview.md.txt)。
Show All Data Boundary for ITAR

## Data Boundary for ITAR

### 支援的服務

下表列出符合 Data Boundary for ITAR 要求的 Agent Gateway API 與版本。
Service Version Status networkservices.googleapis.com v1 SUPPORTED

### 支援遵循的區域

Agent Gateway 可在下列 Google Cloud 區域用於 Data Boundary for ITAR：

- us-central1
- us-central2
- us-east1
- us-east4
- us-east5
- us-south1
- us-west1
- us-west2
- us-west3
- us-west4

### 不適合放置敏感資料的欄位

下表提供不適合放置敏感資訊的欄位類別與特定欄位的說明清單。為維持遵循，請避免將受保護的資料放入這些欄位。如需完整清單，請聯絡您的 Google Cloud 代表。
Category Fields Filtering and pagination
- `filter`
- `pageToken`
Gateway network configuration
- `agentGateway.agentConnectivityTemplate`
- `agentGateway.networkConfig.dnsPeeringConfig.domains`
- `agentGateway.networkConfig.dnsPeeringConfig.targetNetwork`
- `agentGateway.networkConfig.dnsPeeringConfig.targetProject`
- `agentGateway.networkConfig.egress.networkAttachment`
Gateway proxy and registry references
- `agentGateway.registries`
- `agentGateway.selfManaged.resourceUri`
- `agentGateway.selfManaged.resourceUris`
Resource descriptions and metadata
- `agentConnectivityTemplate.description`
- `agentConnectivityTemplate.etag`
- `agentGateway.description`
- `agentGateway.etag`
- `etag`
- `updateMask.paths`
Resource identification
- `agentConnectivityTemplate.name`
- `agentConnectivityTemplateId`
- `agentGateway.name`
- `agentGatewayId`
- `name`
- `parent`
Resource labels
- `agentConnectivityTemplate.labels.key`
- `agentConnectivityTemplate.labels.value`
- `agentGateway.labels.key`
- `agentGateway.labels.value`
Template network configuration
- `agentConnectivityTemplate.egressNetworkConfig.dnsPeeringConfig.domain`
- `agentConnectivityTemplate.egressNetworkConfig.dnsPeeringConfig.domains`
- `agentConnectivityTemplate.egressNetworkConfig.dnsPeeringConfig.targetNetwork`
- `agentConnectivityTemplate.egressNetworkConfig.networkAttachment`
- `agentConnectivityTemplate.egressNetworkConfig.tlsConfig.trustConfig`
- `agentConnectivityTemplate.egressNetworkConfig.trustConfig`

## 後續步驟

- 瞭解更多 [Google Cloud 中的法規遵循](https://cloud.google.com/compliance)。
