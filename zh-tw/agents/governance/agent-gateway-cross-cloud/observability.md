---
title: "可觀測性"
original_title: "Observability"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/agents/governance/agent-gateway-cross-cloud/observability"
lastmod: "2026-11-20T00:24:58+00:00"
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

> [!NOTE]
> **申請存取權：** Agent Gateway for cross-cloud 目前為有限預覽版。如要使用這項功能，請填寫[存取權申請表單](https://docs.google.com/forms/d/e/1FAIpQLSeUpnNRtYQjLRblii-KoUbJJ7DjEV6fvQAfO21IAXgVSqFjpw/viewform)。

本指南說明如何為 Gemini Enterprise Agent Platform 中的 [Agent Gateway for cross-cloud](https://docs.cloud.google.com/gemini-enterprise-agent-platform/agents/governance/agent-gateway-cross-cloud/overview.md.txt) 設定可觀測性與遙測。

跨雲端代理程式可觀測性預設透過 OpenTelemetry (OTel) 收集器啟用，該收集器會將存取記錄與代理程式遙測資料傳送至 Cloud Logging 與 Cloud Trace。收集器在 `geap-system` 命名空間中執行。它會接收大型語言模型 (LLM)、Model Context Protocol (MCP) 與 Agent-to-Agent (A2A) 流量的第 8 層 (L8) 代理程式訊號，並連同每個代理程式的 Agent Identity 一併匯出。

## 查看 Agent Gateway 存取記錄

Agent Gateway for cross-cloud 會為通過閘道的每個請求，在 Cloud Logging 中寫入一筆存取記錄。這些記錄項目使用 `networkservices.googleapis.com/AgentGateway` 資源類型。

如要讀取存取記錄，請執行下列指令：

```
gcloud logging read \
    'resource.type="networkservices.googleapis.com/AgentGateway"
    resource.labels.location="LOCATION"
    logName="projects/PROJECT_ID/logs/networkservices.googleapis.com%2Fagent_gateway_hybrid_access"' \
    --project=PROJECT_ID
```

請替換下列值：

- `LOCATION`：您[註冊叢集](https://docs.cloud.google.com/gemini-enterprise-agent-platform/agents/governance/agent-gateway-cross-cloud/setup.md.txt#register-cluster)的區域。
- `PROJECT_ID`：您的 Google Cloud 專案 ID。

## 設定代理程式發出追蹤

您可以設定代理程式發出遵循 OpenTelemetry [生成式 AI 代理程式 span 語意慣例](https://opentelemetry.io/docs/specs/semconv/gen-ai/gen-ai-agent-spans/)的追蹤 span。OTel 收集器會將這些 span 轉送至 Cloud Trace。

如要將 span 傳送至收集器，請將代理程式的 OTel 匯出器設定為使用下列其中一個 OTLP 端點。收集器同時接受透過 gRPC 與 HTTP 傳輸的 OTLP：

- **gRPC**：`http://gboc.geap-system.svc.cluster.local:4317`
- **HTTP**：`http://gboc.geap-system.svc.cluster.local:4318`

許多 OTel SDK 會讀取 `OTEL_EXPORTER_OTLP_ENDPOINT` 與 `OTEL_EXPORTER_OTLP_PROTOCOL` 環境變數。例如，如要透過 gRPC 匯出：

```
env:
- name: OTEL_EXPORTER_OTLP_ENDPOINT
  value: "http://gboc.geap-system.svc.cluster.local:4317"
- name: OTEL_EXPORTER_OTLP_PROTOCOL
  value: "grpc"
```

如要透過 HTTP 匯出：

```
env:
- name: OTEL_EXPORTER_OTLP_ENDPOINT
  value: "http://gboc.geap-system.svc.cluster.local:4318"
- name: OTEL_EXPORTER_OTLP_PROTOCOL
  value: "http/protobuf"
```

發出遙測資料的代理程式必須[已在 Agent Registry 中註冊](https://docs.cloud.google.com/gemini-enterprise-agent-platform/agents/governance/agent-gateway-cross-cloud/deploy-agents.md.txt#annotate-workloads)。

## 後續步驟

- [查看 Agent Gateway for cross-cloud 總覽](https://docs.cloud.google.com/gemini-enterprise-agent-platform/agents/governance/agent-gateway-cross-cloud/overview.md.txt)
- [強制執行跨雲端治理政策](https://docs.cloud.google.com/gemini-enterprise-agent-platform/agents/governance/agent-gateway-cross-cloud/enforce-policies.md.txt)
- [監控 Agent Gateway 流量](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/gateways/monitor-agent-gateway)
- [查看代理程式追蹤](https://docs.cloud.google.com/gemini-enterprise-agent-platform/optimize/observability/traces.md.txt)
