---
title: "設定"
original_title: "Setup"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/agents/governance/agent-gateway-cross-cloud/setup"
lastmod: "2026-11-20T00:25:38+00:00"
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

本指南說明如何在標準 Kubernetes 叢集上部署 Agent Gateway for cross-cloud，將 Gemini Enterprise Agent Platform 的治理能力延伸至您的環境。如需三平面架構的總覽，請參閱 [Agent Gateway for cross-cloud 總覽](https://docs.cloud.google.com/gemini-enterprise-agent-platform/agents/governance/agent-gateway-cross-cloud/overview.md.txt)。

## 開始之前

開始之前，請確認您已具備下列項目：

- 符合雲端原生運算基金會 (CNCF) 標準的 Kubernetes 叢集。
- 叢集中已設定現有的服務網格或網路堆疊。
- 叢集能透過 HTTPS (TCP 通訊埠 `443`) 對外連線至 Google Cloud API。
- 已安裝 Google Cloud CLI 591.0.0 版或更新版本。如要更新至最新版本，請執行 `gcloud components update`。
- 在 Google Cloud 專案上具備所需的 Identity and Access Management (IAM) 角色，以便啟用 API、建立工作負載身分集區與供應商，以及授予 IAM 角色。

## 啟用 API 並註冊叢集

啟用所需的 Google Cloud API，然後註冊您的外部叢集。

### 啟用所需的 API

如要啟用 Agent Gateway for cross-cloud 所需的 API，請執行下列指令：

```
gcloud services enable \
    agentregistry.googleapis.com \
    apphubendpoint.googleapis.com \
    cloudresourcemanager.googleapis.com \
    cloudtrace.googleapis.com \
    iam.googleapis.com \
    iamcredentials.googleapis.com \
    iap.googleapis.com \
    logging.googleapis.com \
    modelarmor.googleapis.com \
    monitoring.googleapis.com \
    networkservices.googleapis.com \
    serviceextensions.googleapis.com \
    sts.googleapis.com \
    telemetry.googleapis.com \
    trafficdirector.googleapis.com \
    --project=PROJECT_ID
```

將 `PROJECT_ID` 替換為您的 Google Cloud 專案 ID。

### 擷取 Kubernetes API 伺服器公開金鑰

如要註冊叢集，您需要叢集用來簽署服務帳戶 token 的公開金鑰。如要擷取公開金鑰，請執行下列操作：

1. 將目前的 `kubectl` 環境設為您要註冊的叢集。

2. 擷取叢集的 JSON Web Key Set (JWKS)，然後將第一把 RSA 金鑰轉換為名為 `pubkey.pem` 的公開金鑰檔案：

   ```
   kubectl get --raw /openid/v1/jwks > cluster-jwks.json

   N_HEX=$(jq -r '[.keys[] | select((.kty // "" | ascii_upcase) == "RSA" and (.n // "") != "" and (.e // "") != "")][0].n | gsub("-";"+") | gsub("_";"/") | . + ("==="[:(4 - length % 4) % 4])' cluster-jwks.json | base64 -d | od -An -tx1 | tr -d ' \n')
   E_HEX=$(jq -r '[.keys[] | select((.kty // "" | ascii_upcase) == "RSA" and (.n // "") != "" and (.e // "") != "")][0].e | gsub("-";"+") | gsub("_";"/") | . + ("==="[:(4 - length % 4) % 4])' cluster-jwks.json | base64 -d | od -An -tx1 | tr -d ' \n')

   openssl asn1parse -genconf <(printf "asn1=SEQUENCE:rsa_key\n[rsa_key]\nmodulus=INTEGER:0x%s\nexponent=INTEGER:0x%s\n" "$N_HEX" "$E_HEX") -noout -out /dev/stdout \
     | openssl rsa -RSAPublicKey_in -inform DER -pubout -out pubkey.pem
   ```

   這些指令需要 Bash shell 以及 `jq` 與 `openssl` 工具程式。

### 註冊叢集

如要註冊叢集，請執行下列操作：

1. 擷取叢集的 OpenID Connect (OIDC) 發行者 URL：

   ```
   kubectl get --raw /.well-known/openid-configuration | jq -r '.issuer'
   ```

   輸出為叢集 Kubernetes API 伺服器的 `--service-account-issuer` 旗標值。此值可能與 Kubernetes API 伺服器的外部 URL 不同。請完整複製輸出，不要新增或移除結尾的斜線。
2. 註冊叢集：

   ```
   gcloud alpha network-services registered-clusters create CLUSTER_NAME \
       --project=PROJECT_ID \
       --location=LOCATION \
       --oidc-issuer-url=OIDC_ISSUER_URL \
       --api-server-public-key="$(cat pubkey.pem)"
   ```

   請替換下列值：
   - `CLUSTER_NAME`：已註冊叢集的名稱。
   - `PROJECT_ID`：您的 Google Cloud 專案 ID。
   - `LOCATION`：已註冊叢集的 Google Cloud 區域，例如 `us-central1`。
   - `OIDC_ISSUER_URL`：您在前一個步驟擷取的確切發行者 URL。URL 必須以 `https://` 開頭。

### 防止資源遭到意外刪除

在跨雲端工作負載運作期間刪除 Google Cloud 專案或取消註冊已註冊的叢集，會使叢集內的控制器中斷連線，並干擾政策的強制執行。如要保護 Google Cloud 資源，避免遭到意外刪除，請套用下列防護措施：

- **以留置權保護 Google Cloud 專案**：對託管已註冊叢集、[Agent Registry](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/agent-registry.md.txt) 與聯盟身分集區的 Google Cloud 專案套用[專案留置權](https://docs.cloud.google.com/resource-manager/docs/project-liens.md.txt)，在所有跨雲端叢集除役之前封鎖意外的專案刪除。
- **限制破壞性 IAM 權限**：將可刪除已註冊叢集或閘道資源的權限（例如 `networkservices.registeredClusters.delete` 與 `networkservices.agentGateways.delete`）限制為專門的平台管理員角色。
- **保留 Kubernetes 資源 finalizer**：不要移除由 `agent-governance-cross-cloud-controller` 控制器管理的叢集內自訂資源上的 finalizer。finalizer 可確保在移除本機叢集資源之前，妥善取消佈建對應的 Google Cloud 控制平面註冊。
- **在移除控制器之前先刪除自訂資源**：在解除安裝 `agent-governance-cross-cloud` Helm chart 或刪除 Kubernetes 叢集之前，請先刪除所有 `GCPExtensionBinding` 與 `GCPAgentGateway` 自訂資源，並等待刪除完成。若先移除控制器，對應的 Agent Gateway 資源會在 Network Services 中成為孤立資源。孤立的閘道會封鎖代理程式連線範本與已註冊叢集的刪除。

## 設定 Workload Identity Federation

Agent Gateway for cross-cloud 的叢集內元件（`agent-governance-cross-cloud-controller` 控制器、遙測收集器與 Proxy）使用 Workload Identity Federation 向 Google Cloud API 進行驗證。每個元件都會將其 Kubernetes 服務帳戶 (KSA) token 交換為聯盟存取 token。您直接將 IAM 角色授予這些聯盟身分，因此無需建立 Google Cloud 服務帳戶，也無需在叢集中儲存服務帳戶金鑰。

與每個 Proxy 一同執行的 Agent Identity Runtime (AIR) sidecar 會使用工作負載身分集區，為您的代理程式工作負載提供 SPIFFE 身分。這些身分即為您代理程式的 [Agent Identities](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/agent-identity-overview.md.txt)。Model Armor 與 IAP 政策以代理程式的 Agent Identity 來識別代理程式，而非叢集內元件的聯盟身分。如需主體格式，請參閱[識別代理程式主體](https://docs.cloud.google.com/gemini-enterprise-agent-platform/agents/governance/agent-gateway-cross-cloud/enforce-policies.md.txt#identify-agent-principal)。
**重要事項：** 不要將 Google Cloud 專案 IAM 角色授予工作負載身分集區上的代理程式工作負載命名空間或代理程式 Kubernetes 服務帳戶。只有專用的控制平面命名空間 (`geap-system`) 與專用的閘道命名空間會取得 Google Cloud IAM 角色繫結。不要在這些命名空間中執行任何其他工作負載。代理程式工作負載僅將其 Kubernetes 服務帳戶 token 交換為受 IAP 與 Model Armor 政策治理的範圍限定 Agent Identity。

### 建立工作負載身分集區與供應商

如要為叢集建立工作負載身分集區與 OIDC 供應商，請執行下列操作：

1. 若叢集的 OIDC 發行者 URL 無法從公開網路連線，請將叢集的 JSON Web Key Set (JWKS) 儲存為檔案：

   ```
   kubectl get --raw /openid/v1/jwks > cluster-jwks.json
   ```

   當您向供應商提供 JWKS 時，Google Cloud 無需連線至叢集的 OIDC 發行者，即可驗證 KSA token。
2. 建立工作負載身分集區：

   ```
   gcloud iam workload-identity-pools create POOL_ID \
       --project=PROJECT_ID \
       --location=global \
       --display-name="POOL_DISPLAY_NAME"
   ```
3. 在集區中建立 OIDC 供應商：

   ```
   gcloud iam workload-identity-pools providers create-oidc PROVIDER_ID \
       --project=PROJECT_ID \
       --location=global \
       --workload-identity-pool=POOL_ID \
       --issuer-uri=OIDC_ISSUER_URL \
       --jwk-json-path=cluster-jwks.json \
       --attribute-mapping="google.subject=assertion.sub,attribute.namespace=assertion['kubernetes.io']['namespace'],attribute.service_account=assertion['kubernetes.io']['serviceaccount']['name']"
   ```

   > [!NOTE]
   > **附註：** 若叢集的 OIDC 發行者 URL 無法從公開網路連線，您必須指定 `--jwk-json-path` 旗標。若發行者可從公開網路連線，您可以省略此旗標，Google Cloud 會從發行者擷取 JWKS。

   不要指定 `--allowed-audiences` 旗標。跨雲端元件會為預設對象請求 token，該對象即為供應商的完整資源名稱：
   `//iam.googleapis.com/projects/PROJECT_NUMBER/locations/global/workloadIdentityPools/POOL_ID/providers/PROVIDER_ID`。

請替換下列值：

- `POOL_ID`：工作負載身分集區的 ID。
- `PROJECT_ID`：您的 Google Cloud 專案 ID。
- `POOL_DISPLAY_NAME`：集區的顯示名稱。
- `PROVIDER_ID`：OIDC 供應商的 ID。
- `OIDC_ISSUER_URL`：您在[註冊叢集](https://docs.cloud.google.com/gemini-enterprise-agent-platform/agents/governance/agent-gateway-cross-cloud/setup.md.txt#register-cluster)時擷取的確切 OIDC 發行者 URL。此值必須與您傳遞給 `--oidc-issuer-url` 的值相符，包括是否以結尾斜線結尾。

## 部署控制平面

使用提供的 Helm chart，在 `geap-system` 命名空間中部署叢集內控制器 `agent-governance-cross-cloud-controller` 與遙測收集器。

### 確保控制器的連線能力

請確保叢集的防火牆、Proxy、輸出規則與網路政策允許下列連線：

- **Google Cloud API**：`agent-governance-cross-cloud-controller` 控制器 Pod 與遙測收集器必須能在 TCP 通訊埠 `443` 上對 `*.googleapis.com` 建立向外的 HTTPS 與 gRPC 連線。
- **Kubernetes API 伺服器**：控制器 Pod 必須能連線至 Kubernetes API 伺服器，以監看 Kubernetes 服務、工作負載與自訂資源。
- **所有命名空間中的代理程式工作負載**：控制器 Pod 必須能呼叫叢集內任何命名空間中的代理程式與 MCP 伺服器 Pod。控制器會從每個代理程式工作負載擷取 Agent Card，以便在 Agent Registry 中註冊代理程式。

### 將 IAM 角色授予控制器與遙測收集器

將 IAM 角色授予在 `geap-system` 命名空間中執行的 `agent-governance-cross-cloud-controller` 控制器與遙測收集器的聯盟身分：

- Satellite Operator (`roles/networkservices.satelliteOperator`)
- Cloud Telemetry Writer (`roles/telemetry.writer`)

> [!CAUTION]
> **注意：** `geap-system` 命名空間中的每個 Kubernetes 服務帳戶都會取得這些 IAM 角色。您必須將 `geap-system` 專門保留給 Agent Gateway for cross-cloud 的控制平面與遙測元件：
>
> - 不要在 `geap-system` 中部署代理程式工作負載、MCP 伺服器或其他應用程式 Pod。
> - 將在 `geap-system` 中建立或修改 Pod、部署、服務帳戶與密鑰的 Kubernetes RBAC 權限，限制為受信任的叢集管理員。
> - 在 `geap-system` 的 `default` 服務帳戶上設定 `automountServiceAccountToken: false`。

如要授予角色，請執行下列指令：

```
for ROLE in \
    roles/networkservices.satelliteOperator \
    roles/telemetry.writer; do
  gcloud projects add-iam-policy-binding PROJECT_ID \
      --role="${ROLE}" \
      --member="principalSet://iam.googleapis.com/projects/PROJECT_NUMBER/locations/global/workloadIdentityPools/POOL_ID/attribute.namespace/geap-system"
done
```

請替換下列值：

- `PROJECT_ID`：您的 Google Cloud 專案 ID。
- `PROJECT_NUMBER`：您的 Google Cloud 專案編號。
- `POOL_ID`：[工作負載身分集區](https://docs.cloud.google.com/gemini-enterprise-agent-platform/agents/governance/agent-gateway-cross-cloud/setup.md.txt#create-pool-provider)的 ID。

### 安裝控制平面 Helm chart

如要安裝控制平面，請執行下列操作：

1. 在 `geap-system` 命名空間中安裝 `agent-governance-cross-cloud` Helm chart：

   **重要事項：** 您必須將控制平面安裝在 `geap-system` 命名空間中。控制平面不支援其他命名空間，且您在上一節授予的 IAM 角色繫結僅適用於 `geap-system`。不要變更 `--namespace` 旗標的值。

   ```
   helm upgrade --install agent-governance-cross-cloud \
       oci://gcr.io/gke-release/agent-governance-cross-cloud \
       --version 0.1.0-preview \
       --namespace geap-system \
       --create-namespace \
       --set gcp.projectId=PROJECT_ID \
       --set-string gcp.projectNumber=PROJECT_NUMBER \
       --set-string gcp.orgId=ORGANIZATION_ID \
       --set gcp.location=LOCATION \
       --set gcp.registeredCluster=CLUSTER_NAME \
       --set gcp.workloadIdentityPool=POOL_ID \
       --set gcp.identityProvider=PROVIDER_ID
   ```

   請替換下列值：
   - `PROJECT_ID`：您的 Google Cloud 專案 ID。
   - `PROJECT_NUMBER`：您的 Google Cloud 專案編號。
   - `ORGANIZATION_ID`：您的 Google Cloud 機構 ID。若您的專案未與機構建立關聯，請省略 `--set-string gcp.orgId` 旗標。
   - `LOCATION`：您[註冊叢集](https://docs.cloud.google.com/gemini-enterprise-agent-platform/agents/governance/agent-gateway-cross-cloud/setup.md.txt#register-cluster)的區域，例如 `us-central1`。
   - `CLUSTER_NAME`：已註冊叢集的名稱。
   - `POOL_ID`：[工作負載身分集區](https://docs.cloud.google.com/gemini-enterprise-agent-platform/agents/governance/agent-gateway-cross-cloud/setup.md.txt#create-pool-provider)的 ID。
   - `PROVIDER_ID`：[工作負載身分集區供應商](https://docs.cloud.google.com/gemini-enterprise-agent-platform/agents/governance/agent-gateway-cross-cloud/setup.md.txt#create-pool-provider)的 ID。

   若叢集的節點帶有汙點 (taint)（例如大多數雲端供應商（包括 Google Cloud、AWS 與 Azure）上的 arm64 節點），請在 `k8s.tolerations` Helm 值中設定 Pod 容忍 (toleration)。這些容忍會套用至控制器、OpenTelemetry (OTel) 收集器，以及控制器建立的閘道部署。例如，將下列內容儲存為 `tolerations-values.yaml`，然後在前述指令中加入 `--values tolerations-values.yaml`：

   ```
   k8s:
     tolerations:
     - key: "kubernetes.io/arch"
       operator: "Equal"
       value: "arm64"
       effect: "NoSchedule"
   ```

   > [!CAUTION]
   > **注意：** 請在建立 `GCPAgentGateway` 資源之前設定容忍。執行 `helm upgrade` 會更新控制器與 OTel 收集器的部署，但控制器不會更新既有的閘道部署。若您在建立閘道之後才加入容忍，請參閱[為既有閘道加入容忍](https://docs.cloud.google.com/gemini-enterprise-agent-platform/agents/governance/agent-gateway-cross-cloud/setup.md.txt#add-tolerations)。

2. 等待控制器部署就緒：

   ```
   kubectl rollout status deployment/agent-governance-cross-cloud-controller \
       --namespace geap-system --timeout=180s
   ```

## 部署資料平面

透過建立 `GCPAgentGateway` 自訂資源，部署 Agent Gateway for cross-cloud Proxy (Envoy Proxy)。Proxy 會檢查流量，並為其治理的代理程式工作負載強制執行政策。每個 Proxy 都會搭配 Agent Identity Runtime (AIR) sidecar 執行，由 sidecar 為 Proxy 仲介工作負載身分、Secret Discovery Service (SDS) 憑證與本機 token 交換。

您必須將 Agent Gateway for cross-cloud 部署在專用命名空間中（例如 `agent-gateway-system`），該命名空間不得包含代理程式工作負載、MCP 伺服器或其他應用程式 Pod。此專用命名空間中的單一閘道，即可治理來自整個叢集代理程式工作負載的向外流量。

### 將 IAM 角色授予閘道

將 IAM 角色授予 Agent Gateway for cross-cloud Proxy 的聯盟身分。此繫結適用於閘道命名空間中的所有 KSA，因此請為每個閘道命名空間授予這些角色：

- Traffic Director Client (`roles/trafficdirector.client`)
- App Hub Endpoint Viewer (`roles/apphubendpoint.viewer`)
- Agent Registry Viewer (`roles/agentregistry.viewer`)
- Service Extensions Editor (`roles/serviceextensions.editor`)，讓 Proxy 能呼叫 Service Extensions 政策叫用

> [!CAUTION]
> **注意：** `GATEWAY_NAMESPACE` 中的每個 Kubernetes 服務帳戶都會取得這些 IAM 角色，且該命名空間中的 Pod 可以掛接閘道的 TLS 檢查 CA `Secret`。請對 `GATEWAY_NAMESPACE` 強制執行下列控制措施：
>
> - 不要在 `GATEWAY_NAMESPACE` 中部署代理程式工作負載、MCP 伺服器或任何其他非閘道 Pod。
> - 將在 `GATEWAY_NAMESPACE` 中建立或修改 Pod、工作負載控制器、服務帳戶與密鑰的 Kubernetes RBAC 權限，限制為受信任的叢集管理員與 `agent-governance-cross-cloud-controller` 服務帳戶。
> - 在 `GATEWAY_NAMESPACE` 的 `default` 服務帳戶上設定 `automountServiceAccountToken: false`。

如要授予角色，請執行下列指令：

```
for ROLE in \
    roles/trafficdirector.client \
    roles/apphubendpoint.viewer \
    roles/agentregistry.viewer \
    roles/serviceextensions.editor; do
  gcloud projects add-iam-policy-binding PROJECT_ID \
      --role="${ROLE}" \
      --member="principalSet://iam.googleapis.com/projects/PROJECT_NUMBER/locations/global/workloadIdentityPools/POOL_ID/attribute.namespace/GATEWAY_NAMESPACE"
done
```

請替換下列值：

- `PROJECT_ID`：您的 Google Cloud 專案 ID。
- `PROJECT_NUMBER`：您的 Google Cloud 專案編號。
- `POOL_ID`：[工作負載身分集區](https://docs.cloud.google.com/gemini-enterprise-agent-platform/agents/governance/agent-gateway-cross-cloud/setup.md.txt#create-pool-provider)的 ID。
- `GATEWAY_NAMESPACE`：閘道專用的命名空間。此命名空間不得包含代理程式工作負載。

> [!NOTE]
> **附註：** 若您想將繫結範圍限定於單一閘道服務帳戶，而非專用閘道命名空間，請將 `--member` 設為 `principal://iam.googleapis.com/projects/PROJECT_NUMBER/locations/global/workloadIdentityPools/POOL_ID/subject/system:serviceaccount:GATEWAY_NAMESPACE:GATEWAY_NAME`，其中 `GATEWAY_NAME` 是您在[建立閘道](https://docs.cloud.google.com/gemini-enterprise-agent-platform/agents/governance/agent-gateway-cross-cloud/setup.md.txt#create-gateway)時計畫給予閘道的名稱。

### 建立代理程式連線範本

每個閘道都會參照一個代理程式連線範本，這是參照您[已註冊叢集](https://docs.cloud.google.com/gemini-enterprise-agent-platform/agents/governance/agent-gateway-cross-cloud/setup.md.txt#register-cluster)的 Google Cloud 資源。您無需為每個閘道建立個別的範本：多個閘道可以對應至單一範本。您也可以為同一個叢集建立多個範本。

若您已有要使用的叢集代理程式連線範本，請略過至[建立閘道](https://docs.cloud.google.com/gemini-enterprise-agent-platform/agents/governance/agent-gateway-cross-cloud/setup.md.txt#create-gateway)。

如要建立代理程式連線範本，請執行下列操作：

1. 將下列範本定義儲存為 `act.yaml`：

   ```
   description: "Agent connectivity template for CLUSTER_NAME"
   agentCompute: K8S
   registeredCluster: "projects/PROJECT_ID/locations/LOCATION/registeredClusters/CLUSTER_NAME"
   ```
2. 匯入範本：

   ```
   gcloud alpha network-services agent-connectivity-templates import ACT_NAME \
       --project=PROJECT_ID \
       --location=LOCATION \
       --source=act.yaml
   ```

請替換下列值：

- `CLUSTER_NAME`：[已註冊叢集](https://docs.cloud.google.com/gemini-enterprise-agent-platform/agents/governance/agent-gateway-cross-cloud/setup.md.txt#register-cluster)的名稱。
- `PROJECT_ID`：您的 Google Cloud 專案 ID。
- `LOCATION`：您[註冊叢集](https://docs.cloud.google.com/gemini-enterprise-agent-platform/agents/governance/agent-gateway-cross-cloud/setup.md.txt#register-cluster)的區域。
- `ACT_NAME`：代理程式連線範本的名稱。

### 建立閘道

如要建立閘道，請執行下列操作：

1. 若閘道命名空間尚不存在，請建立它：

   ```
   kubectl create namespace GATEWAY_NAMESPACE
   ```

   將 `GATEWAY_NAMESPACE` 替換為您在[將角色授予閘道](https://docs.cloud.google.com/gemini-enterprise-agent-platform/agents/governance/agent-gateway-cross-cloud/setup.md.txt#grant-gateway-roles)時使用的閘道專用命名空間。
2. 將下列資訊清單儲存為 `agent-gateway.yaml`：

   ```
   apiVersion: networkservices.googleapis.com/v1alpha1
   kind: GCPAgentGateway
   metadata:
     name: GATEWAY_NAME
     namespace: GATEWAY_NAMESPACE
   spec:
     agentConnectivityTemplateUri: "projects/PROJECT_ID/locations/LOCATION/agentConnectivityTemplates/ACT_NAME"
   ```

   請替換下列值：
   - `GATEWAY_NAME`：閘道的名稱。
   - `GATEWAY_NAMESPACE`：您在[將角色授予閘道](https://docs.cloud.google.com/gemini-enterprise-agent-platform/agents/governance/agent-gateway-cross-cloud/setup.md.txt#grant-gateway-roles)時使用的閘道專用命名空間。
   - `PROJECT_ID`：您的 Google Cloud 專案 ID。
   - `LOCATION`：代理程式連線範本所在的區域。此區域必須與您[註冊叢集](https://docs.cloud.google.com/gemini-enterprise-agent-platform/agents/governance/agent-gateway-cross-cloud/setup.md.txt#register-cluster)的區域相符。
   - `ACT_NAME`：[代理程式連線範本](https://docs.cloud.google.com/gemini-enterprise-agent-platform/agents/governance/agent-gateway-cross-cloud/setup.md.txt#create-act)的名稱。
3. 套用資訊清單：

   ```
   kubectl apply -f agent-gateway.yaml
   ```
4. 等待閘道完成部署並就緒：

   ```
   kubectl wait --for=condition=Reconciled=True \
       gcpagentgateway/GATEWAY_NAME \
       -n GATEWAY_NAMESPACE \
       --timeout=300s
   ```

   閘道就緒時，指令會傳回 `gcpagentgateway.networkservices.googleapis.com/GATEWAY_NAME condition met`。

   > [!NOTE]
   > **附註：** `Reconciled` 條件可能會在閘道開始於通訊埠 `8443` 接受連線前最多兩分鐘就變為 `True`。在此期間，傳送至閘道的請求會以連線錯誤失敗。請稍候再傳送流量，或重試失敗的請求。

5. 設定您的服務網格，透過閘道轉送向外的代理程式流量，例如大型語言模型 (LLM)、Model Context Protocol (MCP) 與 Agent-to-Agent (A2A) 請求。

### 為既有閘道加入容忍

若您在建立 `GCPAgentGateway` 資源之後才加入 `k8s.tolerations` Helm 值，請執行下列操作，讓控制器以新的容忍重新建立閘道部署：

1. 執行[安裝控制平面 Helm chart](https://docs.cloud.google.com/gemini-enterprise-agent-platform/agents/governance/agent-gateway-cross-cloud/setup.md.txt#install-control-plane)中的 `helm upgrade --install` 指令，並加上 `--values tolerations-values.yaml`。

2. 刪除既有的閘道部署：

   ```
   kubectl delete deployment GATEWAY_NAME \
       --namespace GATEWAY_NAMESPACE
   ```

   對叢集中的每個閘道重複此步驟。
3. 重新啟動控制器，讓它重新建立閘道部署：

   ```
   kubectl rollout restart deployment/agent-governance-cross-cloud-controller \
       --namespace geap-system
   ```

此程序不會影響 Google Cloud `AgentGateway` 資源或任何附加的 `GCPExtensionBinding` 資源。在控制器重新建立閘道部署之前，透過閘道的向外流量會中斷。

### 允許對外連線至 Google API

請確保 Agent Gateway for cross-cloud Proxy Pod 能在 TCP 通訊埠 `443` 上對 `*.googleapis.com` 建立向外的 HTTPS 與 gRPC 連線。

## 設定 TLS 檢查

設定傳輸層安全性 (TLS) 檢查，確保 Agent Gateway for cross-cloud 能檢查並治理向外流量。

### 保護 TLS 檢查 CA 密鑰

Agent Gateway for cross-cloud 使用根憑證授權單位 (CA)，核發它在檢查向外 TLS 流量時出示的憑證。控制器在啟動時建立此 CA。此 CA（包括其私密金鑰）儲存在兩個命名空間的 Kubernetes `Secret` 資源中：控制器命名空間 (`geap-system`)，以及部署 Agent Gateway for cross-cloud Proxy 與 AIR sidecar 的閘道命名空間。任何能讀取這些 `Secret` 資源的人，都能對您的代理程式工作負載冒充外部端點。如要保護 CA，請套用下列防護措施：

- **限制對 `Secret` 的 RBAC 存取**：將 `geap-system` 與閘道命名空間中 `Secret` 資源的 `get`、`list` 與 `watch` 權限，限制為 Agent Gateway for cross-cloud 服務帳戶與專門的平台管理員。`list` 與 `watch` 權限同樣會暴露 `Secret` 內容。
- **隔離控制器與閘道命名空間**：能在命名空間中建立 Pod 的使用者，可以掛接該命名空間中的任何 `Secret`。請僅在 `geap-system` 命名空間與閘道命名空間中執行 Agent Gateway for cross-cloud 元件。不要在這些命名空間中部署代理程式工作負載或其他 Pod。將在這些命名空間中建立或修改 Pod、部署與其他工作負載資源的權限，限制為受信任的管理員。
- **加密靜態 `Secret` 資料**：為叢集 etcd 資料存放區中的 `Secret` 資源啟用[靜態加密](https://kubernetes.io/docs/tasks/administer-cluster/encrypt-data/)。在可能的情況下，使用 [KMS 供應商](https://kubernetes.io/docs/tasks/administer-cluster/kms-provider/)來管理加密金鑰。
- **稽核對 `Secret` 的存取**：啟用 [Kubernetes 稽核記錄](https://kubernetes.io/docs/tasks/debug/debug-cluster/audit/)，並監控對 CA `Secret` 的讀取存取。

## 後續步驟

- [部署並註冊跨雲端代理程式](https://docs.cloud.google.com/gemini-enterprise-agent-platform/agents/governance/agent-gateway-cross-cloud/deploy-agents.md.txt)
- [強制執行跨雲端治理政策](https://docs.cloud.google.com/gemini-enterprise-agent-platform/agents/governance/agent-gateway-cross-cloud/enforce-policies.md.txt)
- [設定跨雲端代理程式可觀測性](https://docs.cloud.google.com/gemini-enterprise-agent-platform/agents/governance/agent-gateway-cross-cloud/observability.md.txt)
