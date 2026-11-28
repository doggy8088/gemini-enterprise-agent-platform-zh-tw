---
title: "建立負載平衡器"
original_title: "Create a load balancer"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/streamlit/create-loadbalancer"
lastmod: "2026-11-20T00:25:09+00:00"
---

在這個步驟中，您將建立一個 [Application Load Balancer](https://docs.cloud.google.com/load-balancing/docs/application-load-balancer.md.txt)，將流量分送到託管於 Cloud Run 的後端執行個體。在負載平衡器設定中，您會定義路由規則，決定負載平衡器如何導引流量。路由規則包括主機規則與路徑比對，兩者構成外部 Application Load Balancer 的 [URL 對應](https://docs.cloud.google.com/load-balancing/docs/url-map-concepts.md.txt) 設定元件。

請注意，如要完成這個步驟，您必須擁有有效的網域名稱，或有效的自管憑證。

## 為 Cloud Run 服務建立負載平衡器

1. 在 Google Cloud 控制台中，前往「**Load balancing**」頁面。

   [前往 Load balancing](https://console.cloud.google.com/net-services/loadbalancing/list/loadBalancers)
2. 按一下 **Create load balancer**。

3. 在「**Type of load balancer**」區段中，按一下 **Application Load Balancer (HTTP/HTTPS)**，然後按一下 **Next**。

4. 在「**Public facing or internal**」區段中，按一下 **Public facing (external)**，然後按一下 **Next**。

5. 在「**Global or single region deployment**」區段中，按一下 **Best for global workloads**，然後按一下 **Next**。

6. 在「**Load balancer generation**」區段中，按一下 **Global external Application Load Balancer**，然後按一下 **Next**。

7. 按一下 **Configure**。

8. 在「**Load Balancer name**」欄位中，輸入 `gemini-streamlit-app-lb`。

9. 依序完成「**Frontend configuration**」、「**Backend configuration**」與「**Routing rules**」區段，設定負載平衡器。

### Frontend Configuration

1. 指定下列「**Frontend configuration**」：

   - **Name**：輸入 `gemini-streamlit-app-frontend`。

   - **Protocol**：選取 **HTTPS (includes HTTP/2 and HTTP/3)**。

   - **Network Service Tier**：透過[保留新的外部靜態 IP 位址](https://docs.cloud.google.com/load-balancing/docs/https/setup-global-ext-https-serverless.md.txt#ip-address)設定 **IP address**。保留新的 IP 位址時，將 **Name** 指定為 `genai-app-ip`。

   - **Certificate**：執行下列步驟，建立新的 Google 代管憑證：

     1. 按一下 **Create a new certificate**。

     2. 指定下列詳細資訊：

        - **Name**：輸入 `my-genai-app-certificate`。

        - **Create mode**：按一下 **Create Google-managed certificate**。

        - **Domains**：輸入要佈建憑證的網域名稱。

     3. 按一下 **Create**。

     如要進一步瞭解 Google 代管的 SSL 憑證，請參閱[使用 Google 代管的 SSL 憑證](https://docs.cloud.google.com/load-balancing/docs/ssl-certificates/google-managed-certs.md.txt)。

   <!-- -->

   - 勾選 **Enable HTTP to HTTPS redirect** 核取方塊。
2. 按一下 **Done**。

3. 按一下 **Backend configuration**，設定後端。

### Backend configuration

1. 按一下「**Backend services \& backend buckets**」清單，然後輸入下列詳細資訊：

   - **Name**：輸入 `gemini-streamlit-app-backend`。

   - **Backend type**：按一下 **Serverless network endpoint group**。

   - **Backends**：在「**New Backend**」卡片上，執行下列步驟：

     1. 按一下「**Serverless network endpoint groups**」清單，然後按一下 **Create serverless network endpoint group**。

     2. 輸入下列詳細資訊：

        - **Name**：輸入 `streamlit-app-neg`。

        - **Region**：選取 `us-central1`。

        - **Serverless network endpoint group type**：選取 **Cloud Run**。

        - **Select service**：選取 `gemini-streamlit-cloudrun` Cloud Run 服務。

     3. 按一下 **Create**。

     4. 按一下 **Done**。

2. 清除 **Enable Cloud CDN** 核取方塊。

3. 在「**Policy name**」方塊中，輸入 `default-security-policy-gemini-app-backend`。

4. 按一下 **Create**，然後按一下 **OK**。

5. 按一下 **Routing rules**，設定路由規則。

### Routing rules

1. 按一下 **Advanced host and path rule**。

2. 在「**Host and path rules**」區段中，按一下 **(Default) Route traffic to backend "" for any unmatched hosts**，然後輸入下列詳細資訊：

   - **Action**：選取 **Route traffic to a single backend**。

   - **Backend**：選取 `gemini-streamlit-app-backend`。

     > [!NOTE]
     > **Note:** 這條規則會處理任何未比對主機的流量。

3. 按一下 **Done**。

4. 按一下 **Add host and path rule**，新增一條規則。

5. 在「**New host and path rule**」下方，輸入下列詳細資訊：

   - **Hosts**：輸入建立 Google 代管憑證時使用的網域名稱。

   - **Path Matcher**：複製下列 URL 對應設定：

         defaultService: projects/PROJECT_ID/global/backendServices/gemini-streamlit-app-backend
         name: matcher1
         routeRules:
           - matchRules:
               - prefixMatch: /gemini-streamlit-app
             priority: PRIORITY
             routeAction:
               weightedBackendServices:
                 - backendService: projects/PROJECT_ID/global/backendServices/gemini-streamlit-app-backend
                   weight: 100

     替換下列項目：
     - <var translate="no">PROJECT_ID</var>：您的 Google Cloud 專案 ID。

     - <var translate="no">PRIORITY</var>：指定後端服務的優先順序，路由規則會依此評估。在這個情境中，由於您只建立了一個後端服務，這個值可以設為任意值。

6. 按一下 **Done**。

7. 按一下 **Review and finalize**，檢查設定並建立負載平衡器。

### Review and finalize

1. 檢查負載平衡器設定。

2. 如要建立負載平衡器，按一下 **Create**。

## 將 IP 位址加入網域 DNS 記錄

更新您網域的 DNS 記錄，使其指向為負載平衡器建立的保留 IP 位址。您可能需要聯絡網域管理員，才能完成這個步驟。
