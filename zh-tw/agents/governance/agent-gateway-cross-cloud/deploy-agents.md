---
title: "部署代理程式"
original_title: "Deploy Agents"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/agents/governance/agent-gateway-cross-cloud/deploy-agents"
lastmod: "2026-11-20T00:25:24+00:00"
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

本指南說明如何將您的代理程式工作負載與 Model Context Protocol (MCP) 工具部署至受治理的命名空間，並在 Gemini Enterprise Agent Platform 中向 [Agent Registry](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/agent-registry.md.txt) 註冊。部署代理程式之前，請先確認您已在叢集上[設定 Agent Gateway for cross-cloud](https://docs.cloud.google.com/gemini-enterprise-agent-platform/agents/governance/agent-gateway-cross-cloud/setup.md.txt)。

## 為工作負載加上標籤以自動註冊

`agent-governance-cross-cloud-controller` 控制器會自動在 Agent Registry 中註冊代理程式與 MCP 伺服器。如要註冊工作負載，請將 `apphub.cloud.google.com/functional-type` 標籤加入其 `Deployment` 資訊清單的 `metadata.labels` 欄位：

- 對於代理程式，將標籤設為 `AGENT`。
- 對於 MCP 伺服器，將標籤設為 `MCP_SERVER`。

例如：

```yaml
metadata:
  labels:
    apphub.cloud.google.com/functional-type: "AGENT"
```

> [!CAUTION]
> **注意：** Agent Registry 要求每個代理程式與 MCP 伺服器的 URL（例如 Agent Card 中的 URL）在註冊至同一個 Google Cloud 專案的所有叢集之間必須唯一。`SERVICE.NAMESPACE.svc.cluster.local` 這類叢集內 URL 在不同叢集之間並不唯一，因此若同一個專案中的兩個叢集執行了名稱與命名空間相同的服務，第二個服務的註冊會失敗，並出現 `Interface URL ... is already in use by another service` 錯誤。若已刪除叢集的註冊項目未被移除，也會發生相同錯誤。請在各叢集之間使用唯一的服務名稱或命名空間，並在叢集除役時刪除該叢集的 Agent Registry 項目。

### 指定 Agent Card 位置

控制器註冊代理程式時，會擷取該代理程式的 Agent Card，以填入代理程式的註冊項目。如要指定控制器擷取 Agent Card 的位置，請將 `a2a-protocol.org/agent-card` 註解加入部署。若缺少此註解，控制器會使用下列預設值：

- 通訊協定：`HTTP`
- 通訊埠：`8080`
- 端點：`/.well-known/agent-card.json`

例如：

```yaml
metadata:
  labels:
    apphub.cloud.google.com/functional-type: "AGENT"
  annotations:
    a2a-protocol.org/agent-card: |
      card:
        endpoint: /.well-known/agent-card.json
        protocol: HTTP
        port: 8080
```

> [!NOTE]
> **附註：** 若您的代理程式工作負載要求對其 Agent Card 的請求進行驗證，Agent Card 的擷取將會失敗。代理程式仍會在 Agent Registry 中註冊，但其註冊項目不會包含 Agent Card 中的詳細資訊。

### 說明 MCP 伺服器功能

對於 MCP 伺服器，控制器會從部署上的 `modelcontextprotocol.info/urls` 與 `modelcontextprotocol.info/capabilities` 註解擷取伺服器的功能。

例如：

```yaml
metadata:
  labels:
    apphub.cloud.google.com/functional-type: "MCP_SERVER"
  annotations:
    modelcontextprotocol.info/urls: |
      - http://my-mcp-server.default.svc.cluster.local:8080/mcp
    modelcontextprotocol.info/capabilities: |
      card:
        endpoint: "/mcp"
        protocol: "HTTP"
        port: 8080
```

在 `modelcontextprotocol.info/urls` 註解中，列出控制器可以連線至您的 MCP 伺服器的端點 URL。

若您只指定 `modelcontextprotocol.info/urls` 註解，控制器會為 MCP 伺服器功能使用下列預設值：

- 通訊協定：`HTTP`
- 通訊埠：`8080`
- 端點：`/mcp`

> [!NOTE]
> **附註：** 若缺少 `modelcontextprotocol.info/urls` 註解，或您的 MCP 伺服器要求對請求進行驗證，MCP 伺服器功能的擷取將會失敗。MCP 伺服器仍會在 Agent Registry 中註冊，但其註冊項目不會包含 MCP 伺服器功能中的詳細資訊。

### 尋找已註冊的服務資源

控制器註冊工作負載時，會將 `agentregistry.cloud.google.com/service-uri` 註解加入工作負載的部署。此註解包含在 Agent Registry 中註冊的服務資源 URI。如要取得 URI，請執行下列指令：

```
SERVICE_URI=$(kubectl get deployment DEPLOYMENT_NAME \
    --namespace=NAMESPACE \
    -o jsonpath='{.metadata.annotations.agentregistry\.cloud\.google\.com/service-uri}')
echo $SERVICE_URI
```

請替換下列值：

- `DEPLOYMENT_NAME`：您的代理程式或 MCP 伺服器部署的名稱。
- `NAMESPACE`：部署所在的命名空間。

若指令未傳回任何輸出，表示控制器尚未註冊該工作負載。

## 附加投射的 KSA OIDC token

您的代理程式工作負載必須使用投射的 Kubernetes 服務帳戶 (KSA) OpenID Connect (OIDC) token 向 Agent Gateway for cross-cloud 進行驗證，該 token 會透過 Workload Identity Federation 交換。token 的對象必須是您的工作負載身分集區供應商。

如要附加 token，請執行下列操作：

1. 在您的代理程式容器中掛接投射的 KSA token：

   ```
   spec:
     template:
       spec:
         containers:
         - name: AGENT_CONTAINER_NAME
           volumeMounts:
           - name: ksa-token-vol
             mountPath: /var/run/secrets/tokens
             readOnly: true
         volumes:
         - name: ksa-token-vol
           projected:
             sources:
             - serviceAccountToken:
                 path: ksa-token
                 expirationSeconds: 3600
                 audience: "//iam.googleapis.com/projects/PROJECT_NUMBER/locations/global/workloadIdentityPools/POOL_ID/providers/PROVIDER_ID"
   ```

   請替換下列值：
   - `AGENT_CONTAINER_NAME`：您的代理程式容器的名稱。
   - `PROJECT_NUMBER`：您的 Google Cloud 專案編號。
   - `POOL_ID`：您在[設定期間建立](https://docs.cloud.google.com/gemini-enterprise-agent-platform/agents/governance/agent-gateway-cross-cloud/setup.md.txt#create-pool-provider)的工作負載身分集區 ID。
   - `PROVIDER_ID`：您在[設定期間建立](https://docs.cloud.google.com/gemini-enterprise-agent-platform/agents/governance/agent-gateway-cross-cloud/setup.md.txt#create-pool-provider)的工作負載身分集區供應商 ID。
2. 在工作負載傳送至 Agent Gateway for cross-cloud Proxy 的每個請求中加入 token，涵蓋通訊埠 `80`、`443` 與 `8443` 上的 HTTP 與 HTTPS 流量。從 `/var/run/secrets/tokens/ksa-token` 讀取 token，並以 Bearer token 的形式在 `Proxy-Authorization` 標頭中傳遞：

   ```
   Proxy-Authorization: Bearer KSA_TOKEN
   ```

   將 `KSA_TOKEN` 替換為 `/var/run/secrets/tokens/ksa-token` 的內容。kubelet 會在 token 到期前將其重新整理，因此請針對每個請求從檔案讀取 token，不要將其快取。

## 透過 Agent Gateway for cross-cloud 路由代理程式流量

Agent Gateway for cross-cloud Proxy 負責治理向外的代理程式流量，例如大型語言模型 (LLM)、Model Context Protocol (MCP) 與 Agent-to-Agent (A2A) 請求。閘道支援下列模式：

- **正向 Proxy**：您設定代理程式工作負載，透過 HTTP 或 HTTPS `CONNECT` 將流量傳送至閘道，再由閘道將流量轉送至目的地。對於 HTTPS 請求，閘道會執行 [TLS 檢查](https://docs.cloud.google.com/gemini-enterprise-agent-platform/agents/governance/agent-gateway-cross-cloud/setup.md.txt#configure-tls-inspection)，以便檢查並治理請求。
- **透明 Proxy**：向外流量會在不使用 HTTP `CONNECT` 通道的情況下重新導向至閘道，例如使用 `iptables` 重新導向規則或 `curl --connect-to` 選項。

閘道僅在通訊埠 `8443` 上接受正向 Proxy (HTTP `CONNECT`) 流量，透明 Proxy 流量則僅在 HTTPS 的通訊埠 `443` 與 HTTP 的通訊埠 `80` 上接受。其他通訊埠無法使用，即使您變更閘道 Kubernetes 資源（例如其 `Service` 或 `Deployment`）的規格也一樣。

本節說明如何設定正向 Proxy 模式。

> [!NOTE]
> **附註：** 流量攔截並非 Agent Gateway for cross-cloud 的一部分。如要使用透明 Proxy 模式，請設定您現有的服務網格或網路堆疊，將向外的代理程式流量重新導向至閘道。

如要透過閘道路由流量，請將代理程式工作負載中的 HTTP 用戶端設定為使用 Agent Gateway for cross-cloud Kubernetes 服務作為其正向 Proxy。許多 HTTP 用戶端程式庫會讀取標準 Proxy 環境變數。例如，您可以在部署資訊清單中設定這些變數：

```
spec:
  template:
    spec:
      containers:
      - name: AGENT_CONTAINER_NAME
        env:
        - name: HTTPS_PROXY
          value: "https://GATEWAY_NAME.GATEWAY_NAMESPACE.svc:8443"
        - name: HTTP_PROXY
          value: "http://GATEWAY_NAME.GATEWAY_NAMESPACE.svc:8443"
        - name: NO_PROXY
          value: "NO_PROXY_HOSTS"
```

請替換下列值：

- `AGENT_CONTAINER_NAME`：您的代理程式容器的名稱。
- `GATEWAY_NAME`：您在[設定期間建立](https://docs.cloud.google.com/gemini-enterprise-agent-platform/agents/governance/agent-gateway-cross-cloud/setup.md.txt#create-gateway)的 `GCPAgentGateway` 資源名稱。閘道的 Kubernetes Service 與 `GCPAgentGateway` 資源同名。
- `GATEWAY_NAMESPACE`：`GCPAgentGateway` 資源所在的命名空間。
- `NO_PROXY_HOSTS`：應繞過閘道的主機的逗號分隔清單，例如 Kubernetes API 伺服器與叢集內服務，例如 `.cluster.local,.svc,10.0.0.0/8`。

Agent Gateway for cross-cloud 服務在通訊埠 `8443` 上接受 Proxy 流量。`HTTP_PROXY` 使用 `http://` 架構，`HTTPS_PROXY` 使用 `https://` 架構。若您的 HTTP 用戶端程式庫不讀取這些環境變數，請直接在用戶端中設定 Proxy 位址。

在正向 Proxy 模式下，`Proxy-Authorization` 標頭負責向閘道驗證您的工作負載。閘道會在轉送請求之前移除 `Proxy-Authorization` 標頭，因此目的地永遠不會收到您的 KSA token。如要向目的地進行驗證，請在標準 `Authorization` 標頭中傳遞目的地的憑證，閘道會原封不動地轉送該標頭：

```
Authorization: Bearer DESTINATION_TOKEN
```

將 `DESTINATION_TOKEN` 替換為目的地接受的 token。

### 信任 TLS 檢查根 CA

由於閘道會檢查 TLS 流量，您的代理程式工作負載必須信任 Agent Gateway for cross-cloud 用於核發憑證的根 CA 憑證。當 `agent-governance-cross-cloud-controller` 控制器啟動時，會建立此 CA，並將公開的根 CA 憑證發布在 `geap-system` 命名空間中名為 `air-root-ca` 的 `ConfigMap` 中。

如要設定代理程式工作負載信任根 CA，請執行下列操作：

1. 將公開的根 CA 憑證複製到代理程式執行所在的每個命名空間中的 `ConfigMap`：

   ```
   CA_DATA="$(kubectl get configmap air-root-ca --namespace=geap-system \
       -o jsonpath='{.data.ca\.crt}')"
   kubectl create configmap air-root-ca \
       --namespace=AGENT_NAMESPACE \
       --from-literal=ca.crt="${CA_DATA}" \
       --dry-run=client -o yaml | kubectl apply -f -
   ```

   將 `AGENT_NAMESPACE` 替換為您的代理程式工作負載所在的命名空間。

   > [!CAUTION]
   > **注意：** 僅複製公開憑證。切勿將包含私密金鑰的 CA `Secret` 複製到代理程式命名空間。

2. 在您的代理程式容器中掛接 `ConfigMap`：

   ```
   spec:
     template:
       spec:
         containers:
         - name: AGENT_CONTAINER_NAME
           volumeMounts:
           - name: agent-gateway-ca
             mountPath: /etc/agent-gateway-ca
             readOnly: true
         volumes:
         - name: agent-gateway-ca
           configMap:
             name: air-root-ca
   ```
3. 設定您的工作負載信任 `/etc/agent-gateway-ca/ca.crt`。具體做法取決於您的語言執行階段與 HTTP 用戶端程式庫。許多執行階段與程式庫會讀取下列環境變數：

   ```
   spec:
     template:
       spec:
         containers:
         - name: AGENT_CONTAINER_NAME
           env:
           - name: SSL_CERT_FILE
             value: "/etc/agent-gateway-ca/ca.crt"
           - name: REQUESTS_CA_BUNDLE
             value: "/etc/agent-gateway-ca/ca.crt"
           - name: CURL_CA_BUNDLE
             value: "/etc/agent-gateway-ca/ca.crt"
           - name: NODE_EXTRA_CA_CERTS
             value: "/etc/agent-gateway-ca/ca.crt"
   ```

   > [!WARNING]
   > **警告：** `SSL_CERT_FILE`、`REQUESTS_CA_BUNDLE` 與 `CURL_CA_BUNDLE` 變數會取代預設信任存放區，而非新增至其中。只有 `NODE_EXTRA_CA_CERTS` 會將憑證新增至預設信任存放區。`NO_PROXY_HOSTS` 中的主機會繞過閘道並出示自己的憑證，因此若您的工作負載會連線至這些主機，請將這些變數指向同時包含根 CA 與您預設 CA 憑證的套件組合。

### 信任目的地的私有 CA

當閘道透過 TLS 將請求轉送至目的地時，會驗證目的地的憑證。閘道預設僅信任公開 CA。若目的地使用的憑證是由私有或自我簽署 CA 核發，請修改閘道的 `Deployment`，將該 CA 加入閘道的信任套件組合。`Deployment` 與 `GCPAgentGateway` 資源同名。

> [!NOTE]
> **附註：** `agent-governance-cross-cloud-controller` 控制器不會還原您對閘道 `Deployment` 所做的變更。套用變更會重新啟動閘道。

如要將私有 CA 加入閘道的信任套件組合，請執行下列操作：

1. 在閘道的命名空間中建立包含 CA 憑證的 `ConfigMap`：

   ```
   kubectl create configmap DESTINATION_CA_CONFIGMAP \
       --namespace=GATEWAY_NAMESPACE \
       --from-file=ca.crt=CA_CERT_FILE
   ```

   請替換下列值：
   - `DESTINATION_CA_CONFIGMAP`：`ConfigMap` 的名稱。
   - `GATEWAY_NAMESPACE`：`GCPAgentGateway` 資源所在的命名空間。
   - `CA_CERT_FILE`：PEM 編碼 CA 憑證的路徑。

   若目的地使用的憑證是由您 Kubernetes 叢集的 CA 核發，請略過此步驟，改用 Kubernetes 在每個命名空間中建立的 `kube-root-ca.crt` `ConfigMap`。
2. 取得閘道容器的映像：

   ```
   kubectl get deployment GATEWAY_NAME \
       --namespace=GATEWAY_NAMESPACE \
       -o jsonpath='{.spec.template.spec.containers[?(@.name=="agent-gateway")].image}'
   ```

   將 `GATEWAY_NAME` 替換為 `GCPAgentGateway` 資源的名稱。
3. 編輯閘道的 `Deployment`，加入一個 init 容器，將預設 CA 套件組合與您的 CA 合併，並將合併後的套件組合掛接到閘道容器中。init 容器使用閘道映像，確保合併後的套件組合只包含閘道的預設 CA 與您的 CA：

   ```
   spec:
     template:
       spec:
         initContainers:
         - name: init-ca-bundle
           image: GATEWAY_IMAGE
           command: ["/bin/sh", "-c"]
           args:
           - cat /etc/ssl/certs/ca-certificates.crt /etc/custom-ca/ca.crt > /var/run/envoy-certs/ca-certificates.crt
           volumeMounts:
           - name: custom-private-ca-vol
             mountPath: /etc/custom-ca
             readOnly: true
           - name: envoy-ca-bundle-vol
             mountPath: /var/run/envoy-certs
         containers:
         - name: agent-gateway
           volumeMounts:
           - name: envoy-ca-bundle-vol
             mountPath: /etc/ssl/certs/ca-certificates.crt
             subPath: ca-certificates.crt
             readOnly: true
         volumes:
         - name: custom-private-ca-vol
           configMap:
             name: DESTINATION_CA_CONFIGMAP
         - name: envoy-ca-bundle-vol
           emptyDir: {}
   ```

   請替換下列值：
   - `GATEWAY_IMAGE`：前一個步驟取得的映像。
   - `DESTINATION_CA_CONFIGMAP`：第一個步驟的 `ConfigMap`，或 `kube-root-ca.crt`。

## 後續步驟

- [強制執行跨雲端治理政策](https://docs.cloud.google.com/gemini-enterprise-agent-platform/agents/governance/agent-gateway-cross-cloud/enforce-policies.md.txt)
- [設定跨雲端代理程式可觀測性](https://docs.cloud.google.com/gemini-enterprise-agent-platform/agents/governance/agent-gateway-cross-cloud/observability.md.txt)
- [進一步瞭解 Agent Registry](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/agent-registry)
