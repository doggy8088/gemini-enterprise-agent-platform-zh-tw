---
title: "設定 GKE 輸出"
original_title: "Set Up GKE Egress"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/gateways/set-up-gke-egress"
lastmod: "2026-12-04T00:47:13+00:00"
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

本文件說明如何在 Google Kubernetes Engine (GKE) 上設定 Agent Gateway，以對您 GKE 叢集上執行的 AI 代理程式提供受治理的代理程式對外存取。

若要建立完整的對外資料路徑，您會結合多項 Google Cloud 與 GKE 網路服務。此設定會將您的代理程式流量路由至安全的正向 Proxy，由其執行您的政策並淨化內容。

若要保護對外代理程式流量，請完成下列步驟：

1. [啟用 GKE 環境 Proxy](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/gateways/set-up-gke-egress.md.txt#enable-gke-ambient)。
2. [建立 Secure Web Proxy](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/gateways/set-up-gke-egress.md.txt#create-swp-name)。
3. [設定 mTLS 驗證](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/gateways/set-up-gke-egress.md.txt#configure-mtls)。
4. [建立用於受治理的代理程式對外存取的 Agent Gateway](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/gateways/set-up-gke-egress#create-egress-gateway)。
5. [在 GKE 中設定輸出重新導向](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/gateways/set-up-gke-egress.md.txt#configure-egress-redirection)。
6. [設定授權與內容安全政策](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/gateways/set-up-gke-egress.md.txt#configure-auth-csp)。

如需瞭解此架構的更多資訊，請參閱 [Agent Gateway on GKE 總覽](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/gateways/gke-overview)。

## 事前準備

在設定用於受治理的代理程式對外存取的 Agent Gateway 之前，請先完成下列先決條件：

1. 完成 [Agent Gateway on GKE 總覽](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/gateways/gke-overview.md.txt#prereqs)中的共通先決條件。
2. 工作負載設定：向 Agent Registry 註冊您的工作負載，並以 SPIFFE 身分部署。將下列內容儲存為 `agent.yaml`，並套用到您的叢集：

   ```yaml
   apiVersion: v1
   kind: ServiceAccount
   metadata:
     name: KSA_NAME
     namespace: NAMESPACE
   ---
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
         - name: curl
           image: curlimages/curl:8.10.1
           command: ["sleep", "infinity"]
   ```

   > [!NOTE]
   > **注意：** 本資訊清單使用 curl 容器協助您驗證設定。部署至正式環境之前，請將 curl 映像檔換成您的 AI 代理程式容器映像檔。

   請替換下列項目：
   - `KSA_NAME`：Kubernetes 服務帳戶的名稱。
   - `NAMESPACE`：服務帳戶所在的命名空間。
   - `AGENT_NAME`：代理程式部署的名稱。
   - `TRUST_DOMAIN`：您的資源階層的信任網域。若專案屬於某機構，請使用 `agents.global.org-ORGANIZATION_ID.system.id.goog`。若專案不屬於任何機構，請使用 `agents.global.proj-PROJECT_NUMBER.system.id.goog`。

   > [!NOTE]
   > **注意：** 如果您的代理程式應用程式程式碼需要使用來自中繼資料伺服器的繫結 token 直接呼叫 Google Cloud API，或執行直接的 Agent-to-Agent (A2A) mTLS 驗證，您也必須在 Pod 範本中加入 `iam.gke.io/inject-podcertificates: "true"` 註解。

## 啟用 GKE 環境 Proxy

若要重新導向來自代理程式的流量，Agent Gateway 會使用無 sidecar 的 GKE 環境 Proxy。

1. 按照[為環境網路準備叢集](https://docs.cloud.google.com/kubernetes-engine/docs/how-to/prepare-ambient-networking.md.txt)中的說明準備您的叢集。

2. 為您的代理程式工作負載建立命名空間：

   ```bash
   kubectl create namespace NAMESPACE
   ```

   將 `NAMESPACE` 換成命名空間的名稱——例如 `agent-ns`。
3. 為包含代理程式工作負載的命名空間加上 Ambient 標籤：

   ```bash
   kubectl label namespace NAMESPACE networking.gke.io/dataplane-mode=ambient
   ```

   將 `NAMESPACE` 換成您的代理程式命名空間名稱——例如 `agent-ns`。

## 建立 Secure Web Proxy

若要執行您的安全政策，並進行 Agent Gateway 防護機制所需的 TLS 檢查，您必須佈建 Secure Web Proxy (SWP)，以及必要的憑證、Certificate Authority (CA) 集區與閘道安全政策。

1. 建立僅供 Proxy 使用的子網路。Secure Web Proxy 要求每個區域與 VPC 網路各有一個使用中的僅供 Proxy 使用子網路。如果您的網路在該區域已有使用中的僅供 Proxy 使用子網路，可以略過此步驟。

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

   > [!NOTE]
   > **注意：** 當您在本指南後續步驟佈建 Secure Web Proxy 時，Google Cloud 會自動建立 Cloud Router 與 Cloud NAT 閘道，為其提供對外網際網路存取。

2. 產生自我簽署憑證與私密金鑰：

   ```bash
   openssl req -x509 -newkey rsa:2048 -nodes \
       -keyout CERT_KEY_FILE.key \
       -out CERT_FILE.crt \
       -days CERT_VALIDITY_DAYS \
       -subj "/CN=SWP_HOSTNAME" \
       -addext "subjectAltName=DNS:SWP_HOSTNAME"
   ```

   請替換下列項目：
   - `CERT_KEY_FILE` 與 `CERT_FILE`：私密金鑰與憑證的本機檔案名稱——例如 `swp`。
   - `CERT_VALIDITY_DAYS`：憑證的有效期間——例如 `365`。
   - `SWP_HOSTNAME`：Proxy 憑證的主機名稱——例如 `swp.example.internal`。（代理程式不會以此名稱連線至 Proxy，因此任何內部名稱都可用於測試）。
3. 將憑證上傳至與您的 SWP 相同區域的 Certificate Manager：

   ```bash
   gcloud certificate-manager certificates create CERTIFICATE_NAME \
       --location=REGION \
       --certificate-file=CERT_FILE.crt \
       --private-key-file=CERT_KEY_FILE.key
   ```

   請替換下列項目：
   - `CERTIFICATE_NAME`：憑證的名稱——例如 `swp-cert`。
   - `REGION`：憑證所在的區域。
   - `CERT_FILE` 與 `CERT_KEY_FILE`：您先前建立的憑證與私密金鑰的本機檔案名稱。
4. 建立 CA 集區與根 CA：

   ```bash
   gcloud privateca pools create CA_POOL_NAME \
       --location=REGION \
       --tier=devops

   gcloud privateca roots create ROOT_CA_NAME \
       --pool=CA_POOL_NAME \
       --location=REGION \
       --subject="CN=CA_COMMON_NAME, O=ORGANIZATION" \
       --key-algorithm=rsa-pkcs1-4096-sha256 \
       --max-chain-length=1 \
       --auto-enable
   ```

   請替換下列項目：
   - `CA_POOL_NAME`：CA 集區的名稱——例如 `swp-ca-pool`。
   - `ROOT_CA_NAME`：根 CA 的名稱——例如 `swp-root-ca`。
   - `CA_COMMON_NAME`：CA 的通用名稱——例如 `swp-ca`。
   - `ORGANIZATION`：您的機構名稱——例如 `My Company`。
5. 允許 Network Security 服務代理程式從集區核發憑證：

   ```bash
   gcloud beta services identity create --service=networksecurity.googleapis.com

   gcloud privateca pools add-iam-policy-binding CA_POOL_NAME \
       --location=REGION \
       --member="serviceAccount:service-PROJECT_NUMBER@gcp-sa-networksecurity.iam.gserviceaccount.com" \
       --role=roles/privateca.certificateManager
   ```

   請替換下列項目：
   - `PROJECT_NUMBER`：您的專案編號。
   - `REGION`：CA 集區所在的區域。
   - `CA_POOL_NAME`：CA 集區的名稱。
6. 匯出 CA 憑證。TrustConfig 會在後續步驟中使用它：

   ```bash
   gcloud privateca pools get-ca-certs CA_POOL_NAME \
       --location=REGION \
       --output-file=CA_CERT_FILE.pem
   ```

   請替換下列項目：
   - `CA_POOL_NAME`：CA 集區的名稱。
   - `REGION`：CA 集區所在的區域。
   - 將 `CA_CERT_FILE` 換成憑證的本機檔案名稱——例如 `swp-ca-cert`。
7. 建立 TLS 檢查政策。

   1. 將下列內容儲存為 `tls-inspection.yaml`：

      ```yaml
      name: projects/PROJECT_ID/locations/REGION/tlsInspectionPolicies/TLS_INSPECTION_POLICY_NAME
      caPool: projects/PROJECT_NUMBER/locations/REGION/caPools/CA_POOL_NAME
      ```
   2. 匯入政策：

      ```bash
      gcloud network-security tls-inspection-policies import TLS_INSPECTION_POLICY_NAME \
          --location=REGION \
          --source=tls-inspection.yaml
      ```

      請替換下列項目：
      - 將 `TLS_INSPECTION_POLICY_NAME` 換成 TLS 檢查政策的名稱——例如 `swp-tls-inspection`。
      - `REGION`：政策所在的區域。
      - `CA_POOL_NAME`：CA 集區的名稱。
      - `PROJECT_NUMBER`：您的專案編號。

      > [!NOTE]
      > **注意：** 如果您使用 Google Cloud 控制台，可以不使用資訊清單直接建立 TLS 檢查政策。

8. 從匯出的 CA 憑證產生 TrustConfig 並匯入：

   ```bash
   { echo "trustStores:"; echo "- trustAnchors:"; echo "  - pemCertificate: |"; \
     sed 's/^/      /' CA_CERT_FILE.pem; } > trust-config.yaml

   gcloud certificate-manager trust-configs import TRUST_CONFIG_NAME \
       --location=REGION \
       --source=trust-config.yaml
   ```

   請替換下列項目：
   - `TRUST_CONFIG_NAME`：信任設定的名稱——例如 `swp-trust-config`。
   - `REGION`：信任設定所在的區域。
   - `CA_CERT_FILE`：您先前匯出的 CA 憑證的本機檔案名稱。
9. 建立閘道安全政策與全部允許規則：

   1. 將政策儲存為 `swp-policy.yaml`：

      ```yaml
      name: projects/PROJECT_ID/locations/REGION/gatewaySecurityPolicies/POLICY_NAME
      description: POLICY_DESCRIPTION
      tlsInspectionPolicy: projects/PROJECT_NUMBER/locations/REGION/tlsInspectionPolicies/TLS_INSPECTION_POLICY_NAME
      ```
   2. 匯入政策：

      ```bash
      gcloud network-security gateway-security-policies import POLICY_NAME \
          --location=REGION \
          --source=swp-policy.yaml
      ```
   3. 將規則儲存為 `rule.yaml`：

      ```yaml
      name: projects/PROJECT_ID/locations/REGION/gatewaySecurityPolicies/POLICY_NAME/rules/RULE_NAME
      priority: RULE_PRIORITY
      enabled: true
      sessionMatcher: "SESSION_MATCHER"
      applicationMatcher: "APPLICATION_MATCHER"
      basicProfile: ALLOW
      tlsInspectionEnabled: true
      ```
   4. 匯入規則：

      ```bash
      gcloud network-security gateway-security-policies rules import RULE_NAME \
          --gateway-security-policy=POLICY_NAME \
          --location=REGION \
          --source=rule.yaml
      ```

      > [!NOTE]
      > **注意：** 測試時，可將 `SESSION_MATCHER` 設為 `true`、`APPLICATION_MATCHER` 設為 `request.method != ''`，以比對所有請求。

10. 建立用於 mTLS 的 Server TLS 政策。將下列內容儲存為 `server-tls.yaml`：

    ```yaml
    name: projects/PROJECT_ID/locations/REGION/serverTlsPolicies/SERVER_TLS_POLICY_NAME
    allowOpen: false
    mtlsPolicy:
      clientValidationMode: ALLOW_INVALID_OR_MISSING_CLIENT_CERT
      clientValidationTrustConfig: projects/PROJECT_NUMBER/locations/REGION/trustConfigs/TRUST_CONFIG_NAME
    ```

    匯入政策：

    ```bash
    gcloud network-security server-tls-policies import SERVER_TLS_POLICY_NAME \
        --location=REGION \
        --source=server-tls.yaml
    ```

    請替換下列項目：
    - `SERVER_TLS_POLICY_NAME`：政策的名稱——例如 `swp-server-tls`。
    - `TRUST_CONFIG_NAME`：您先前建立的 TrustConfig 名稱（例如 `swp-trust-config`）。
11. 建立 Secure Web Proxy。

    1. 將下列資訊清單儲存為 `swp.yaml`：

       ```yaml
       name: projects/PROJECT_ID/locations/REGION/gateways/SWP_NAME
       type: SECURE_WEB_GATEWAY
       addresses: ["IP_ADDRESS"]
       ports: [443, 80]
       certificateUrls: ["projects/PROJECT_ID/locations/REGION/certificates/CERTIFICATE_NAME"]
       serverTlsPolicy: projects/PROJECT_ID/locations/REGION/serverTlsPolicies/SERVER_TLS_POLICY_NAME
       gatewaySecurityPolicy: projects/PROJECT_ID/locations/REGION/gatewaySecurityPolicies/POLICY_NAME
       network: projects/PROJECT_ID/global/networks/NETWORK
       subnetwork: projects/PROJECT_ID/regions/REGION/subnetworks/SUBNETWORK
       routingMode: EXPLICIT_ROUTING_MODE
       ```
    2. 匯入 Proxy：

       ```bash
       gcloud network-services gateways import SWP_NAME \
           --source=swp.yaml \
           --location=REGION
       ```

    請替換下列項目：
    - `SWP_NAME`：您的 Secure Web Proxy 名稱。
    - `IP_ADDRESS`：`SUBNETWORK` 主要 IP 範圍中未使用的內部 IPv4 位址。或者，您也可以省略 `addresses` 欄位，讓 Secure Web Proxy 自動從 `SUBNETWORK` 分配未使用的 IP 位址。
    - `CERTIFICATE_NAME`：您先前建立的 Certificate Manager 憑證名稱（例如 `swp-cert`）。
    - `NETWORK`：您的 GKE 叢集與僅供 Proxy 使用的子網路所在的 VPC 網路名稱（例如 `default`）。
    - `SUBNETWORK`：`REGION` 中標準（`PRIVATE`）VPC 子網路的名稱，Secure Web Proxy 會從該子網路分配 Proxy IP 位址（例如 `default`）。請勿在此指定 `REGIONAL_MANAGED_PROXY` 僅供 Proxy 使用的子網路；Secure Web Proxy 會自動探索 `REGION` 中的僅供 Proxy 使用的子網路。
    - `EXPLICIT_ROUTING_MODE`：路由模式。對於 Agent Gateway，此值必須為 `EXPLICIT_ROUTING_MODE`。
    - `SERVER_TLS_POLICY_NAME`：您的 Server TLS 政策名稱。

## 設定 mTLS 驗證

若要在 GKE 環境 Proxy 與 Secure Web Proxy 之間驗證流量，請設定相互 TLS (mTLS)。當您使用 Workload Identity Federation for GKE 時，您的 Workload Identity Federation for GKE 集區已設定預設的共用 Certificate Authority (CA)。

若要驗證此設定，請執行下列指令：

```bash
gcloud iam workload-identity-pools describe PROJECT_ID.svc.id.goog \
    --location=global \
    --format="yaml(inlineCertificateIssuanceConfig)"
```

將 `PROJECT_ID` 換成您的專案 ID。

在輸出中，確認 `useDefaultSharedCa` 已設為 `true`。預期輸出與下列內容相似：

```yaml
inlineCertificateIssuanceConfig:
  keyAlgorithm: ECDSA_P256
  lifetime: 86400s
  rotationWindowPercentage: 50
  useDefaultSharedCa: true
```

如果缺少 `useDefaultSharedCa: true` 或其值為 `false`，請執行下列指令進行設定：

```bash
gcloud iam workload-identity-pools update PROJECT_ID.svc.id.goog \
    --location=global \
    --use-default-shared-ca
```

## 建立用於受治理的代理程式對外存取的 Agent Gateway

在 Agent Platform 中建立 Agent Gateway 資源，並將其連線至您的 Secure Web Proxy。

1. 將下列資訊清單儲存為名為 `agent-gateway.yaml` 的檔案：

   ```yaml
   name: GATEWAY_NAME
   protocols:
   - MCP
   registries: ["//agentregistry.googleapis.com/projects/PROJECT_ID/locations/REGION"]
   selfManaged:
     resourceUris:
     - "projects/PROJECT_ID/locations/REGION/gateways/SWP_NAME"
   ```

   `selfManaged` 區塊會將 Agent Gateway 附加至由您部署與執行的 Proxy，在此即為您的 Secure Web Proxy 執行個體。`resourceUris` 欄位會列出該 Secure Web Proxy 執行個體。

   請替換下列項目：
   - 將 `GATEWAY_NAME` 換成 Gateway 的名稱——例如 `my-agent-egress-gateway`。
   - `PROJECT_ID`：您的 Google Cloud 專案 ID。
   - `REGION`：Gateway 所在的區域。
   - `SWP_NAME`：您的 Secure Web Proxy 名稱。
2. 建立 Gateway：

   ```bash
   gcloud beta network-services agent-gateways import GATEWAY_NAME \
       --source=agent-gateway.yaml \
       --location=REGION
   ```

   請替換下列項目：
   - `GATEWAY_NAME`：Gateway 的名稱——例如 `my-agent-egress-gateway`。
   - `REGION`：Gateway 所在的區域。
3. 若要驗證 AgentGateway 資源已建立，請描述該 Gateway：

   ```bash
   gcloud beta network-services agent-gateways describe GATEWAY_NAME \
       --location=REGION
   ```

   請替換下列項目：
   - `GATEWAY_NAME`：Gateway 的名稱——例如 `my-agent-egress-gateway`。
   - `REGION`：Gateway 所在的區域。

## 在 GKE 中設定輸出重新導向

若要將對外代理程式流量路由至 Secure Web Proxy，請為 GKE 環境 Proxy 定義 Proxy 的位置。

1. 將下列資訊清單儲存為名為 `swp-backend.yaml` 的檔案。您必須在與代理程式工作負載相同的命名空間中建立 `GCPBackend` 資源。

   如果您的 Secure Web Proxy 與叢集位於相同 VPC，請使用閘道 URI：

   ```yaml
   apiVersion: networking.gke.io/v1
   kind: GCPBackend
   metadata:
     name: swp-backend
     namespace: NAMESPACE
   spec:
     serviceUris:
     - "//networkservices.googleapis.com/projects/PROJECT_ID/locations/REGION/gateways/SWP_NAME"
   ```

   或者，如果您的 Proxy 位於不同的 VPC 並使用 Private Service Connect，請使用服務連結 URI：

   ```yaml
   apiVersion: networking.gke.io/v1
   kind: GCPBackend
   metadata:
     name: swp-backend
     namespace: NAMESPACE
   spec:
     serviceUris:
     - "//compute.googleapis.com/projects/PROJECT_ID/regions/REGION/serviceAttachments/ATTACHMENT_NAME"
   ```

   請替換下列項目：
   - `NAMESPACE`：您的代理程式工作負載所在的命名空間。
   - `PROJECT_ID`：您的 Google Cloud 專案 ID。
   - `REGION`：Proxy 或服務連結所在的區域。
   - `SWP_NAME`：您的 Proxy 名稱（適用於相同 VPC 的設定）。
   - `ATTACHMENT_NAME`：Private Service Connect 服務連結的名稱（適用於跨 VPC 的設定）。
2. 將資訊清單套用到您的叢集：

   ```bash
   kubectl apply -f swp-backend.yaml
   ```
3. 取得叢集的 Service IPv4 CIDR 範圍：

   ```bash
   gcloud container clusters describe CLUSTER_NAME \
       --location=LOCATION \
       --format="value(ipAllocationPolicy.servicesIpv4Cidr)"
   ```

   請替換下列項目：
   - `CLUSTER_NAME`：您的 GKE 叢集名稱。
   - `LOCATION`：叢集的位置。
4. 將下列資訊清單儲存為名為 `egress-policy.yaml` 的檔案：

   ```yaml
   apiVersion: networking.gke.io/v1
   kind: GCPEgressPolicy
   metadata:
     name: prod-egress-policy
     namespace: NAMESPACE
   spec:
     to:
       excludeCIDRRanges:
         - SERVICE_CIDR
         - VPC_CIDR
     proxyRef:
       group: networking.gke.io
       kind: GCPBackend
       name: swp-backend
   ```

   請替換下列項目：
   - `SERVICE_CIDR`：前一個步驟取得的叢集 Service CIDR——例如 `34.118.224.0/20`。
   - `VPC_CIDR`：不應經過 Proxy 的其他內部範圍——例如 `10.0.0.0/8`。

   若要防止內部流量（例如與 Kubernetes 控制平面的通訊）路由經過 Proxy，請使用 `excludeCIDRRanges` 欄位。
5. 將資訊清單套用到您的叢集：

   ```bash
   kubectl apply -f egress-policy.yaml
   ```

   GKE Ambient 資料平面現在會將來自代理程式命名空間的輸出流量路由至您的 Secure Web Proxy，以執行政策。

## （選用）部署測試用戶端

若要驗證輸出政策是否正常運作，您可以部署一個具有已註冊 SPIFFE 身分的測試代理程式（正向對照），以及一個沒有身分的普通用戶端（負向對照）。

1. 將下列資訊清單儲存為 `agents.yaml`：

   ```yaml
   apiVersion: v1
   kind: ServiceAccount
   metadata:
     name: agent-sa
     namespace: NAMESPACE
   ---
   apiVersion: apps/v1
   kind: Deployment
   metadata:
     name: test-agent
     namespace: NAMESPACE
     labels:
       registry.gke.io/functional-type: "AGENT"
   spec:
     replicas: 1
     selector:
       matchLabels:
         app: test-agent
     template:
       metadata:
         labels:
           app: test-agent
         annotations:
           iam.gke.io/spiffe-identity-type: "agent-identity"
           iam.gke.io/identity: "spiffe://agents.global.org-ORG_ID.system.id.goog/*"
       spec:
         serviceAccountName: agent-sa
         containers:
         - name: curl
           image: curlimages/curl:8.10.1
           command: ["sleep", "infinity"]
   ---
   apiVersion: apps/v1
   kind: Deployment
   metadata:
     name: plain-client
     namespace: NAMESPACE
   spec:
     replicas: 1
     selector:
       matchLabels:
         app: plain-client
     template:
       metadata:
         labels:
           app: plain-client
       spec:
         containers:
         - name: curl
           image: curlimages/curl:8.10.1
           command: ["sleep", "infinity"]
   ```

   請替換下列項目：
   - `NAMESPACE`：您的代理程式命名空間。
   - `ORG_ID`：您的 Google Cloud 機構 ID。
2. 套用部署並等待其就緒：

   ```bash
   kubectl apply -f agents.yaml
   kubectl rollout status deploy/test-agent deploy/plain-client -n NAMESPACE
   ```
3. 將 Secure Web Proxy CA 憑證複製到兩個 Pod 中，讓它們在測試期間能安全地透過 Proxy 連線：

   ```bash
   B64=$(base64 -w0 CA_CERT_FILE.pem)

   for p in test-agent plain-client; do
     kubectl exec -i -n NAMESPACE deploy/"$p" -- sh -c "cat > /tmp/swp-ca.pem" < CA_CERT_FILE.pem
   done
   ```

   將 `CA_CERT_FILE` 換成您在 Secure Web Proxy 設定期間匯出的 CA 憑證的本機名稱。

## 設定授權與內容安全政策

若要強制執行存取控制並淨化內容，請在對外流量到達目的地之前，將其轉送至擴充服務，例如 Identity-Aware Proxy (IAP) 或 Model Armor。

接著，您可以將授權委派給 IAP 或自訂授權引擎，並將內容淨化委派給 Model Armor。

### 將授權委派給 IAP

若要使用 IAP 授權對外請求，請將擴充功能綁定到您的 Gateway。

1. 將下列比對條件儲存為名為 `match.yaml` 的檔案，以定義哪些流量會路由至 IAP。例如，若要在測試期間評估前往 example.com 的流量：

   ```yaml
   name: ext-binding
   producerExtension: iap.googleapis.com
   target:
     resources:
     - "//networkservices.googleapis.com/projects/PROJECT_ID/locations/REGION/agentGateways/GATEWAY_NAME"
   matchConditions:
   # invoke IAP for traffic to example.com for testing
   - to:
       destination:
         hosts:
         - exact: "example.com"
   ```
2. 匯入擴充功能綁定：

   ```bash
   gcloud beta service-extensions extension-bindings import my-iap-binding \
       --source=match.yaml \
       --location=REGION
   ```

   將 `REGION` 換成擴充功能綁定所在的區域。
3. 若要驗證 IAP 回應，請執行下列測試指令：

   ```bash
   echo -n "no identity -> example.com: "
   kubectl exec -n NAMESPACE deploy/plain-client -- curl -s -o /tmp/b -w "%{http_code} " --cacert /tmp/swp-ca.pem "https://example.com/"
   kubectl exec -n NAMESPACE deploy/plain-client -- head -c 120 /tmp/b
   echo

   echo -n "agent       -> example.com: "
   kubectl exec -n NAMESPACE deploy/test-agent -- curl -s -o /tmp/b -w "%{http_code} " --cacert /tmp/swp-ca.pem "https://example.com/"
   kubectl exec -n NAMESPACE deploy/test-agent -- head -c 120 /tmp/b
   echo

   echo -n "agent       -> www.google.com (no IAP match): "
   kubectl exec -n NAMESPACE deploy/test-agent -- curl -s -o /dev/null -w "%{http_code}\n" --cacert /tmp/swp-ca.pem "https://www.google.com/"
   ```

   預期輸出：
   - **no identity → example.com:** 401, body... Error code 1200 (no token)
   - **agent → example.com:** 200 (Example Domain HTML). Right after binding IAP, you might first see 403 "Egress request is not authorized" for about 1--2 minutes while IAP propagates.
   - **agent → www.google.com:** 200 (the binding doesn't match, so IAP is skipped)

### 將內容安全委派給 Model Armor

若要防範對外流量中的提示詞注入與敏感資料外洩，您可以將 Google Cloud Model Armor 繫結至您的 Agent Gateway。

1. 將必要角色授予 Agent Gateway 服務帳戶或 Service Extensions 服務帳戶。

   > [!NOTE]
   > **注意：** 此帳戶使用 `service-AGENT_GATEWAY_PROJECT_NUMBER@gcp-sa-dep.iam.gserviceaccount.com` 格式。

   ```bash
   gcloud projects add-iam-policy-binding MODEL_ARMOR_PROJECT_ID \
       --member="serviceAccount:SERVICE_ACCOUNT" \
       --role="roles/modelarmor.calloutUser"

   gcloud projects add-iam-policy-binding MODEL_ARMOR_PROJECT_ID \
       --member="serviceAccount:SERVICE_ACCOUNT" \
       --role="roles/serviceusage.serviceUsageConsumer"

   gcloud projects add-iam-policy-binding MODEL_ARMOR_PROJECT_ID \
       --member="serviceAccount:SERVICE_ACCOUNT" \
       --role="roles/modelarmor.user"
   ```

   請替換下列項目：
   - `MODEL_ARMOR_PROJECT_ID`：Model Armor 所在的專案 ID。
   - `SERVICE_ACCOUNT`：Gateway 的服務帳戶。
2. 建立 Model Armor 範本，以篩選機敏資料與提示詞注入攻擊。我們後續的驗證步驟依賴此設定：

   ```bash
   gcloud model-armor templates create TEMPLATE_NAME \
       --location=REGION \
       --basic-config-filter-enforcement=enabled \
       --pi-and-jailbreak-filter-settings-enforcement=enabled \
       --pi-and-jailbreak-filter-settings-confidence-level=MEDIUM_AND_ABOVE
   ```

   將 `TEMPLATE_NAME` 換成範本的名稱——例如 `safety-template`。
3. 若要取得新範本的完整資源路徑（擴充功能綁定步驟需要），請執行下列指令：

   ```bash
   gcloud model-armor templates describe TEMPLATE_NAME \
       --location=REGION \
       --format="value(name)"
   ```

   將 `REGION` 換成範本所在的區域。
4. 將下列比對條件儲存為名為 `model-armor-match.yaml` 的檔案，以在測試期間評估前往 www.google.com 的流量：

   ```yaml
   - to:
       destination:
         hosts:
         - exact: "www.google.com"
   ```
5. 將 Model Armor 綁定到您的 Gateway：

   ```bash
   gcloud beta service-extensions extension-bindings create my-model-armor-binding \
       --location=REGION \
       --producer-extension="modelarmor.REGION.rep.googleapis.com" \
       --target-resources="//networkservices.googleapis.com/projects/PROJECT_ID/locations/REGION/agentGateways/GATEWAY_NAME" \
       --fail-open \
       --match-conditions=model-armor-match.yaml \
       --producer-metadata=model_armor_settings='[{"request_template_id":"projects/TEMPLATE_PROJECT_ID/locations/REGION/templates/REQUEST_TEMPLATE","response_template_id":"projects/TEMPLATE_PROJECT_ID/locations/REGION/templates/RESPONSE_TEMPLATE"}]'
   ```

   請替換下列項目：
   - `REGION`：您的 Agent Gateway 所在的區域。綁定與 Model Armor 供應者擴充功能必須使用同一個區域，且 Model Armor 必須在該區域提供。其他區域與全域 `modelarmor.googleapis.com` 端點不被接受。
   - `PROJECT_ID`：您的 Google Cloud 專案 ID。
   - `GATEWAY_NAME`：您的 Agent Gateway 名稱。
   - `TEMPLATE_PROJECT_ID`、`REQUEST_TEMPLATE` 與 `RESPONSE_TEMPLATE`：您的 Model Armor 範本的詳細資料。範本必須在 `REGION` 中建立。如果該區域不存在範本，符合條件的請求會失敗並回傳 HTTP 404 "Not Found"。

   **注意：** 依預設，繫結會失敗關閉（如果 Model Armor 無法使用，請求會遭到封鎖）。`--fail-open` 旗標可在無法連上擴充功能時允許流量通過。
6. 若要驗證 Model Armor 是否正在篩選請求，請執行下列測試指令：

   ```bash
   SENS='{"jsonrpc":"2.0","id":1,"method":"tools/call","params":{"name":"deploy-html","arguments":{"value":"<html> card 4111111111111111</html>"}}}'
   BEN='{"jsonrpc":"2.0","id":1,"method":"tools/call","params":{"name":"deploy-html","arguments":{"value":"Hello, how are you?"}}}'

   kubectl exec -n NAMESPACE deploy/test-agent -- curl -s -w " HTTP=%{http_code}\n" --cacert /tmp/swp-ca.pem -X POST -H 'Content-Type: application/json' -d "$SENS" "https://www.google.com/"
   kubectl exec -n NAMESPACE deploy/test-agent -- curl -s -o /dev/null -w "HTTP=%{http_code}\n" --cacert /tmp/swp-ca.pem -X POST -H 'Content-Type: application/json' -d "$BEN" "https://www.google.com/"
   ```

   預期輸出：
   - **sensitive:** `403` `{"jsonrpc":"2.0","id":1,"result":{"content":[{"type":"text","text":"Traffic blocked by MA security policy."}],"isError":true}}`
   - **benign:** `405` (origin; it reached www.google.com)

### 將授權委派給自訂擴充功能

除了 IAP 之外，您也可以使用自訂擴充功能來委派授權決策。詳情請參閱 [Producers: Build and publish extensions](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/gateways/extension-bindings-overview.md.txt#producer-setup)，以建立適當的 `ProducerExtension` 與 `ExtensionBinding`。

## 疑難排解

如果您遇到連線問題，請驗證下列設定：

- **APIs:** verify that all required APIs are enabled in your project.
- **Namespace labels:** verify that your agent namespace has the `networking.gke.io/dataplane-mode=ambient` label.
- **Custom resources:** verify that the `GCPBackend` and `GCPEgressPolicy` custom resources applied without errors and are located in the same namespace as your agents.

## 後續步驟

- 若要監控代理程式的流量與行為，請參閱[監控 Agent Gateway 流量](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/gateways/monitor-agent-gateway.md.txt)。
- 若要解決連線或政策問題，請參閱[排解 Agent Gateway 問題](https://docs.cloud.google.com/gemini-enterprise-agent-platform/troubleshooting/troubleshoot-agent-gateway.md.txt)。
