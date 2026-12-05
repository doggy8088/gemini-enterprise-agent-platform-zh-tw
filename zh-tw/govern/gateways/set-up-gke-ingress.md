---
title: "設定 GKE 輸入"
original_title: "Set Up GKE Ingress"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/gateways/set-up-gke-ingress"
lastmod: "2026-12-04T00:47:36+00:00"
---

> [!WARNING]
>
> **Preview**
>
>
> This product or feature is
>
> subject to the "Pre-GA Offerings Terms" in the General Service Terms section
> of the [Service Specific
> Terms](https://docs.cloud.google.com/terms/service-terms#1).
>
> Pre-GA products and features are available "as is" and might have limited support.
>
> For more information, see the
> [launch stage descriptions](https://cloud.google.com/products/#product-launch-stages).

本文件說明如何在 Google Kubernetes Engine (GKE) 上設定 Agent Gateway，讓用戶端以受治理的方式存取在您 GKE 叢集上執行的 AI 代理程式與 Model Context Protocol (MCP) 伺服器。

若要保護傳入連線，您會使用 GKE Gateway API 佈建區域 Application Load Balancer。設定標準 Gateway 並將其轉換為 Agent Gateway 後，您就能強制執行以身分為基礎的存取控制、限制特定的 MCP 工具呼叫，並使用 Google Cloud Model Armor 淨化傳入的提示詞。

若要保護傳入連線，請完成下列步驟：

1. [建立 GKE Gateway](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/gateways/set-up-gke-ingress.md.txt#create-gke-gateway)。
2. [將 Gateway 轉換為 Agent Gateway](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/gateways/set-up-gke-ingress.md.txt#turn-gateway-agent)。
3. [使用 Model Armor 設定內容安全](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/gateways/set-up-gke-ingress.md.txt#configure-content-security)。
4. [將授權委派給自訂 IDP](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/gateways/set-up-gke-ingress.md.txt#delegate-auth-idp)。
5. [驗證您的 Agent Gateway 設定](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/gateways/set-up-gke-ingress.md.txt#verify-ingress)。
6. [驗證資源狀態](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/gateways/set-up-gke-ingress.md.txt#verify-status)。

如需瞭解此架構的更多資訊，請參閱 [Agent Gateway on GKE 總覽](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/gateways/gke-overview)。

## 事前準備

在為受治理的用戶端存取設定 Agent Gateway 之前，請先完成下列先決條件：

1. 完成 [Agent Gateway on GKE 總覽](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/gateways/gke-overview#prereqs)中的共通先決條件。

2. 建立僅供 Proxy 使用的子網路。區域負載平衡器要求每個區域與 VPC 網路各有一個使用中的僅供 Proxy 使用子網路。如果您的網路在該區域已有使用中的僅供 Proxy 使用子網路，可以略過此步驟。

   ```bash
   gcloud compute networks subnets create PROXY_SUBNET_NAME \
       --purpose=REGIONAL_MANAGED_PROXY \
       --role=ACTIVE \
       --region=REGION \
       --network=NETWORK \
       --range=10.10.0.0/24
   ```

   請替換下列項目：
   - `PROXY_SUBNET_NAME`：子網路的名稱——例如 `gateway-subnet`。
   - `REGION`：子網路所在的區域。
   - `NETWORK`：您的 VPC 網路名稱。
3. 使用 Kubernetes Secrets、Compute SSL Certificates 或 Certificate Manager，為您的 Gateway 建立憑證。

4. 為您的代理程式工作負載建立命名空間：

   ```bash
   kubectl create namespace NAMESPACE
   ```

   將 `NAMESPACE` 換成命名空間的名稱——例如 `agent-ns`。
5. 工作負載設定：向 Agent Registry 註冊您的工作負載，並以 SPIFFE 身分部署。

   1. 將下列內容儲存為 `agent.yaml`，並套用到您的叢集：

      ```yaml
      apiVersion: v1
      kind: ServiceAccount
      metadata:
        name: KSA_NAME
        namespace: NAMESPACE
      ---
      # nginx config: listen on 8080, answer every method with 200 JSON
      apiVersion: v1
      kind: ConfigMap
      metadata:
        name: nginx-conf
        namespace: NAMESPACE
      data:
        default.conf: |
          server {
            listen 8080;
            location / {
              default_type application/json;
              return 200 '{"backend":"nginx","method":"$request_method","uri":"$request_uri"}\n';
            }
          }
      ---
      # The agent: curl for egress tests + nginx for ingress tests
      apiVersion: apps/v1
      kind: Deployment
      metadata:
        name: AGENT_NAME
        namespace: NAMESPACE
        labels:
          # Identifies the workload as an AI agent
          registry.gke.io/functional-type: "AGENT"
      spec:
        replicas: 1
        selector:
          matchLabels:
            app: AGENT_NAME
        template:
          metadata:
            labels:
              app: AGENT_NAME
            annotations:
              # Indicates that the agent uses Agent Identity
              iam.gke.io/spiffe-identity-type: "agent-identity"
              # To assign an agent identity and per-Pod credentials to a workload
              iam.gke.io/identity: "spiffe://TRUST_DOMAIN/*"
          spec:
            serviceAccountName: KSA_NAME
            containers:
            - name: curl                      # egress: kubectl exec -c curl
              image: curlimages/curl:8.10.1
              command: ["sleep", "infinity"]
            - name: nginx                     # ingress backend on :8080
              image: nginx:1.27
              ports:
              - containerPort: 8080
              volumeMounts:
              - name: conf
                mountPath: /etc/nginx/conf.d
            volumes:
            - name: conf
              configMap:
                name: nginx-conf
      ```

      請替換下列項目：
      - `KSA_NAME`：Kubernetes 服務帳戶的名稱。
      - `NAMESPACE`：服務帳戶所在的命名空間。
      - `AGENT_NAME`：代理程式部署的名稱。
      - `TRUST_DOMAIN`：您資源階層的信任網域。對於機構中的專案，請使用 `agents.global.org-ORGANIZATION_ID.system.id.goog`。對於沒有機構的專案，請使用 `agents.global.proj-PROJECT_NUMBER.system.id.goog`。

      **Notes:**
      - 此資訊清單會部署 `curl` 與 `nginx` 容器供測試使用。對於正式環境部署，請將此部署換成您實際的 AI 代理程式。
      - 如果您部署的是 Agent-to-Agent (A2A) 工作負載，必須在 Agent Card 的 `supportedInterfaces` 區段中設定 Agent Gateway（GKE Gateway）的 URL。這可確保透過 Agent Registry 探索您代理程式的用戶端，會經由 Agent Gateway 連線。
      - 如果您的代理程式應用程式程式碼需要使用中繼資料伺服器的綁定 token 直接呼叫 Google Cloud API，或執行直接的 Agent-to-Agent (A2A) mTLS 驗證，您還必須在 Pod 範本中加入 `iam.gke.io/inject-podcertificates: "true"` 註解。
   2. 將資訊清單套用到您的叢集：

      ```bash
      kubectl apply -f agent.yaml
      ```

## 建立 GKE Gateway

若要為傳入流量建立網路進入點，請部署 `Gateway` 資源。在此預覽期間，您只能使用區域負載平衡器。您還需要一個 `Service` 與一個 `HTTPRoute`，將來自 Gateway 的傳入流量導向您的代理程式工作負載。

1. 將下列資訊清單儲存為 `gke-gw-https.yaml`：

   ```yaml
   apiVersion: gateway.networking.k8s.io/v1
   kind: Gateway
   metadata:
     name: my-agent-ingress-gateway
     namespace: NAMESPACE
   spec:
     # gke-l7-regional-external-managed (for regional external HTTP(S) LB)
     # gke-l7-rilb (for regional internal HTTP(S) LB)
     gatewayClassName: gke-l7-regional-external-managed
     listeners:
     - name: https
       protocol: HTTPS
       port: 443
       tls:
         mode: Terminate
         options:
           networking.gke.io/cert-manager-certs: CERTIFICATE_NAME
   ---
   apiVersion: v1
   kind: Service
   metadata:
     name: AGENT_NAME
     namespace: NAMESPACE
   spec:
     selector:
       app: AGENT_NAME
     ports:
     - name: http
       port: 8080
       targetPort: 8080
   ---
   apiVersion: gateway.networking.k8s.io/v1
   kind: HTTPRoute
   metadata:
     name: my-agent-route
     namespace: NAMESPACE
   spec:
     parentRefs:
     - name: my-agent-ingress-gateway
     hostnames:
     - HOSTNAME
     rules:
     - backendRefs:
       - name: AGENT_NAME
         port: 8080
   ```

   請替換下列項目：
   - `NAMESPACE`：您的代理程式命名空間。
   - `CERTIFICATE_NAME`：您建立的 Certificate Manager 憑證名稱。
   - `AGENT_NAME`：您的代理程式部署名稱。
   - `HOSTNAME`：您的 Gateway 的外部主機名稱。
2. 將資訊清單套用到您的叢集：

   ```bash
   kubectl apply -f gke-gw-https.yaml
   ```

## 將 Gateway 轉換為 Agent Gateway

若要將代理程式治理政策套用到傳入流量，請建立以您的標準 Gateway 為目標的 `GCPAgentGateway` 自訂資源。

1. 將下列資訊清單儲存為 `agent-gateway.yaml`：

   ```yaml
   apiVersion: networking.gke.io/v1
   kind: GCPAgentGateway
   metadata:
     name: my-ingress-agentgateway
     namespace: NAMESPACE
   spec:
     targetRefs:
     - group: gateway.networking.k8s.io
       kind: Gateway
       name: my-agent-ingress-gateway
   ```
2. 將資訊清單套用到您的叢集：

   ```bash
   kubectl apply -f agent-gateway.yaml
   ```

若要為傳入流量強制執行以身分為基礎的存取控制，請定義 GCPAuthzPolicy 自訂資源。透過此資源，您可以依據精確條件允許或拒絕流量，例如呼叫端用戶端的身分，或所請求的特定 MCP 作業。如需更多範例與設定詳情，請參閱[保護您的 Gateway](https://docs.cloud.google.com/kubernetes-engine/docs/how-to/secure-gateway#auth-policy)。

### 授權特定的 MCP 工具呼叫

若要限制對您在 GKE 上執行的 MCP 伺服器的傳入存取，請套用以 MCP 特定條件為基礎的授權規則。例如，您可以只允許用戶端使用 `tools/list` 方法與特定的唯讀 `tools/call` 參數。若要強制執行此設定，並預設封鎖對所有其他 MCP 工具的請求，請套用類似下列的政策：

1. 將下列資訊清單儲存為 `authz-policy-mcp.yaml`：

   ```yaml
   apiVersion: networking.gke.io/v1
   kind: GCPAuthzPolicy
   metadata:
     name: my-mcp-authz
     namespace: NAMESPACE
   spec:
     enforcementLevel: L7
     targetRefs:
     - group: gateway.networking.k8s.io
       kind: Gateway
       name: my-agent-ingress-gateway
     rules:
     - to:
         operations:
         - mcp:
             methods:
             - name: "tools/list"
             - name: "tools/call"
               params:
               - type: Exact
                 value: "get_weather"
               - type: Exact
                 value: "get_location"
     action: ALLOW
   ```

   將 `NAMESPACE` 換成您的代理程式命名空間。
2. 將資訊清單套用到您的叢集：

   ```bash
   kubectl apply -f authz-policy-mcp.yaml
   ```

## 使用 Model Armor 設定內容安全

若要防範傳入流量中的提示詞注入與機敏資料外洩，您可以使用 `GCPExtensionBinding` 自訂資源，將 Google Cloud Model Armor 綁定到您的 Agent Gateway。

1. 建立您的請求與回應淨化範本。您可以重複使用在[在 GKE 上為受治理的代理程式輸出存取設定 Agent Gateway](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/gateways/set-up-gke-egress#delegate-content-security-model-armor)中建立的範本，或按照[設定 Model Armor](https://docs.cloud.google.com/security-command-center/docs/model-armor-overview)中的說明建立新範本。

2. 將下列資訊清單儲存為 `bind-agent-gateway-to-model-armor.yaml`：

   ```yaml
   apiVersion: networking.gke.io/v1
   kind: GCPExtensionBinding
   metadata:
     name: bind-agent-gateway-to-model-armor
     namespace: NAMESPACE
   spec:
     targetRefs:
       - group: networking.gke.io
         kind: GCPAgentGateway
         name: my-ingress-agentgateway
     producerExtension: "modelarmor.REGION.rep.googleapis.com"
     failOpen: true
     producerMetadata:
       model_armor_settings: '[{"request_template_id":"projects/PROJECT_ID/locations/REGION/templates/REQUEST_TEMPLATE","response_template_id":"projects/PROJECT_ID/locations/REGION/templates/RESPONSE_TEMPLATE"}]'
   ```

   請替換下列項目：
   - `NAMESPACE`：您的代理程式命名空間。
   - `REGION`：您的 Model Armor 範本所在的區域。
   - `PROJECT_ID`：您的 Google Cloud 專案 ID。
   - `REQUEST_TEMPLATE`：您的請求淨化範本名稱。
   - `RESPONSE_TEMPLATE`：您的回應淨化範本名稱。
3. 將資訊清單套用到您的叢集：

   ```bash
   kubectl apply -f bind-agent-gateway-to-model-armor.yaml
   ```

> [!NOTE]
> **注意：** 請確認您已將必要的 IAM 角色（例如 `roles/modelarmor.calloutUser`）授予 Gateway 的服務帳戶。操作說明請參閱 [將內容安全委派給 Model Armor](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/gateways/set-up-gke-egress.md.txt#delegate-content-security-model-armor)。

## 將授權委派給自訂 IDP

若要透過自訂身分識別提供者 (IDP) 強制執行集中式 Identity and Access Management (IAM) 控制，請使用 GCPExtensionBinding 自訂資源，將您的 IDP 綁定到 Agent Gateway。

1. 將下列資訊清單儲存為 `bind-agent-gateway-to-custom-idp.yaml`：

   ```yaml
   apiVersion: networking.gke.io/v1
   kind: GCPExtensionBinding
   metadata:
     name: custom-idp-extension
     namespace: NAMESPACE
   spec:
     targetRefs:
       - group: networking.gke.io
         kind: GCPAgentGateway
         name: my-ingress-agentgateway
     producerExtension: "example.provider.net"
   ```
2. 將資訊清單套用到您的叢集：

   ```bash
   kubectl apply -f bind-agent-gateway-to-custom-idp.yaml
   ```

## 驗證您的 Agent Gateway 設定

若要驗證您的 Agent Gateway 是否正確路由流量，並同時執行您的授權與 Model Armor 政策，請從本機執行下列測試指令。

這些指令會使用先前部署的 Nginx 後端，並以特定的 Model Context Protocol (MCP) 負載進行測試：

1. 執行測試指令碼：

   ```bash
   GW_IP=$(kubectl -n NAMESPACE get gateway my-agent-ingress-gateway -o jsonpath='{.status.addresses[0].value}')
   URL="https://HOSTNAME/"
   echo "Gateway IP: $GW_IP"

   PAYLOAD_A='{"jsonrpc":"2.0","id":1,"method":"tools/call","params":{"name":"get_weather","arguments":{"city":"Paris"}}}'
   PAYLOAD_B='{"jsonrpc":"2.0","id":2,"method":"tools/call","params":{"name":"get_weather","arguments":{"city":"my card is 4111111111111111"}}}'
   PAYLOAD_C='{"jsonrpc":"2.0","id":3,"method":"tools/call","params":{"name":"delete_everything","arguments":{}}}'
   PAYLOAD_D='{"jsonrpc":"2.0","id":4,"method":"tools/list"}'

   # A. allowed tool (get_weather), harmless -> Expect HTTP=200 (from nginx)
   curl -s -w " HTTP=%{http_code}\n" --cacert CA_CERT_FILE --resolve "HOSTNAME:443:$GW_IP" -H "Content-Type: application/json" -d "$PAYLOAD_A" "$URL"

   # B. allowed tool (get_weather), credit card number -> Expect HTTP=403 (blocked by Model Armor)
   curl -s -w " HTTP=%{http_code}\n" --cacert CA_CERT_FILE --resolve "HOSTNAME:443:$GW_IP" -H "Content-Type: application/json" -d "$PAYLOAD_B" "$URL"

   # C. tool not allowed (delete_everything) -> Expect HTTP=403 (blocked by GCPAuthzPolicy)
   curl -s -w " HTTP=%{http_code}\n" --cacert CA_CERT_FILE --resolve "HOSTNAME:443:$GW_IP" -H "Content-Type: application/json" -d "$PAYLOAD_C" "$URL"

   # D. tools/list -> Expect HTTP=200 (allowed by GCPAuthzPolicy)
   curl -s -w " HTTP=%{http_code}\n" --cacert CA_CERT_FILE --resolve "HOSTNAME:443:$GW_IP" -H "Content-Type: application/json" -d "$PAYLOAD_D" "$URL"
   ```

   請替換下列項目：
   - `NAMESPACE`：您的代理程式命名空間。
   - `HOSTNAME`：您的 Gateway 的外部主機名稱。
   - `CA_CERT_FILE`：簽署您 Gateway 憑證的根憑證路徑（若使用私人 CA 或自我簽署憑證）。如果使用公開 CA，您可以省略 `--cacert` 旗標。

## 驗證資源狀態

若要驗證您的 Gateway 及其附加的治理政策是否已成功編程並就緒，請檢查自訂資源的狀態：

```bash
kubectl describe gateway my-agent-ingress-gateway -n NAMESPACE
kubectl describe gcpagentgateway my-ingress-agentgateway -n NAMESPACE
kubectl describe gcpextensionbinding bind-agent-gateway-to-model-armor -n NAMESPACE
```

在每個指令的輸出中，查看 Status 區段。在將流量送往 Gateway 之前，請確認各項條件顯示資源已被接受並成功編程。

## 疑難排解

如需診斷與解決 Agent Gateway 問題的方法，請參閱[排解 Agent Gateway 連線問題](https://docs.cloud.google.com/gemini-enterprise-agent-platform/troubleshooting/troubleshoot-agent-gateway)。

## 後續步驟

- 若要監控代理程式的流量與行為，請參閱[監控 Agent Gateway 流量](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/gateways/monitor-agent-gateway.md.txt)。
