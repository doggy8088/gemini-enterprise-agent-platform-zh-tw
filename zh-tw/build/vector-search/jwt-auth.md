---
title: "使用 JWT 驗證查詢索引"
original_title: "JWT Auth"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search/jwt-auth"
lastmod: "2026-11-20T00:25:09+00:00"
---

Vector Search 支援使用
[自行簽署的 JSON Web Token (JWT)](https://docs.cloud.google.com/docs/authentication/token-types.md.txt#sa-jwts)
進行驗證的索引端點。
為了控管索引端點的存取權，端點設定為
只接受由特定授權 Google 服務帳戶簽發的已簽署 JWT。
這表示只有使用這些指定帳戶的用戶端才能與端點互動。

本頁說明設定具有 JSON
Web Token (JWT) 驗證的索引端點，以及對其執行查詢所需的步驟。

## 限制

- JWT 驗證僅支援搭配 [VPC 對等互連](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search/vpc.md.txt) 或 [Private Service Connect (PSC)](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search/private-service-connect.md.txt) 的私有端點。
- JWT 驗證僅支援透過 gRPC 呼叫的資料平面 RPC API（例如 MatchService）。本頁的 RPC 範例使用開放原始碼的 [`grpc_cli`](https://github.com/grpc/grpc/blob/master/doc/command_line_tool.md) 工具，將 gRPC 請求傳送至已部署的索引伺服器。
- 用於建立、部署及管理索引的 Admin API，則透過[預先定義的 IAM 角色](https://docs.cloud.google.com/iam/docs/understanding-roles)來保護。

## 建立並使用 JWT 查詢索引

請按照下列步驟建立索引端點，並使用自行簽署的 JWT 對其進行查詢。

### 建立索引

按照[建立索引](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search/create-manage-index.md.txt)中的說明，建立 Vector Search 索引。

### 建立私有端點

按照下列其中一份文件頁面中的說明，建立私有端點：

- [設定 VPC 網路對等互連連線](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search/vpc.md.txt)
- [Vector Search Private Service Connect](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search/private-service-connect.md.txt)

### 建立服務帳戶

建立服務帳戶，並將
[Service Account Token Creator](https://docs.cloud.google.com/iam/docs/roles-permissions/iam.md.txt#iam.serviceAccountTokenCreator)
IAM 角色授予該帳戶。

1. 啟用 IAM Service Account Credentials API 並建立
   服務帳戶：

   ```bash
   gcloud services enable iamcredentials.googleapis.com --project="PROJECT_ID"
   gcloud iam service-accounts create SERVICE_ACCOUNT_ID --project="PROJECT_ID"
   ```

   請替換下列值：
   - <var translate="no">PROJECT_ID</var>：要在其中建立服務帳戶的專案。
   - <var translate="no">SERVICE_ACCOUNT_ID</var>：服務帳戶的 ID。

   瞭解如何
   [建立服務帳戶](https://docs.cloud.google.com/iam/docs/service-accounts-create.md.txt)。
2. 使用下列其中一個指令，將
   `iam.serviceAccountTokenCreator` IAM 角色授予您的
   服務帳戶：

   - 下列指令讓您可以從已附加該服務帳戶的 Compute Engine VM，使用
     服務帳戶建立 JWT：

     ```bash
     gcloud iam service-accounts add-iam-policy-binding \
        "SERVICE_ACCOUNT_ID@PROJECT_ID.iam.gserviceaccount.com" \
        --role "roles/iam.serviceAccountTokenCreator" \
        --member "serviceAccount:SERVICE_ACCOUNT_ID@PROJECT_ID.iam.gserviceaccount.com" \
        --project "PROJECT_ID"
     ```

     請替換下列值：
     - <var translate="no">SERVICE_ACCOUNT_ID</var>：服務帳戶的 ID。
     - <var translate="no">PROJECT_ID</var>：要在其中建立服務帳戶的專案。
   - 下列指令授予您從自己的 Google 帳戶（在您的工作站上）使用
     服務帳戶建立 JWT 的權限：

     ```bash
     gcloud iam service-accounts add-iam-policy-binding \
        "SERVICE_ACCOUNT_ID@PROJECT_ID.iam.gserviceaccount.com" \
        --role "roles/iam.serviceAccountTokenCreator" \
        --member "user:EMAIL_ADDRESS" \
        --project PROJECT_ID
     ```

     請替換下列值：
     - <var translate="no">SERVICE_ACCOUNT_ID</var>：服務帳戶的 ID。
     - <var translate="no">PROJECT_ID</var>：要在其中建立服務帳戶的專案。
     - <var translate="no">EMAIL_ADDRESS</var>：您的電子郵件地址。

### 使用 JWT 驗證設定將索引部署至端點

1. 如下列範例所示，將索引部署至私有端點：

   ```bash
   gcloud ai index-endpoints deploy-index INDEX_ENDPOINT_ID \
      --index=INDEX_ID \
      --deployed-index-id=DEPLOYED_INDEX_ID \
      --display-name=DEPLOYED_INDEX_NAME \
      --audiences=AUDIENCES \
      --allowed-issuers="SERVICE_ACCOUNT_ID@PROJECT_ID.iam.gserviceaccount.com" \
      --project=PROJECT_ID \
      --region=LOCATION
   ```

   請替換下列值：
   - <var translate="no">INDEX_ENDPOINT_ID</var>：索引端點的 ID。
   - <var translate="no">INDEX_ID</var>：索引的 ID。
   - <var translate="no">DEPLOYED_INDEX_ID</var>：由使用者指定的字串，用於唯一識別已部署的索引。必須以英文字母開頭，且只能包含英文字母、數字或底線。格式規範請參閱 [DeployedIndex.id](https://cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1#google.cloud.aiplatform.v1.DeployedIndex)。
   - <var translate="no">DEPLOYED_INDEX_NAME</var>：已部署索引的顯示名稱。
   - <var translate="no">AUDIENCES</var>：描述性字串，用於識別您的服務、工作負載或應用程式的預期對象，例如 `"123456-my-app"`。
   - <var translate="no">SERVICE_ACCOUNT_ID</var>：服務帳戶的 ID。
   - <var translate="no">PROJECT_ID</var>：您的 Google Cloud [專案 ID](https://docs.cloud.google.com/resource-manager/docs/creating-managing-projects.md.txt#identifying_projects)。
   - <var translate="no">LOCATION</var>：您使用 Agent Platform 的區域。

### 使用自行簽署的 JWT 查詢索引

在高層次上，所需步驟如下：

1. 建立 JWT 酬載。
2. 使用先前建立的服務帳戶簽署 token。
3. 使用 gRPC 呼叫查詢索引，並在 authorization 標頭中傳遞 token。

### Python

#### 建立並簽署 JWT 酬載

本範例使用 Python IAM API Credentials 程式庫的 [`sign_jwt` 方法](https://docs.cloud.google.com/python/docs/reference/iam/latest/google.cloud.iam_credentials_v1.services.iam_credentials.IAMCredentialsClient.md.txt#google_cloud_iam_credentials_v1_services_iam_credentials_IAMCredentialsClient_sign_jwt)
來取得已簽署的 token。如要瞭解如何安裝及使用這個
程式庫，請參閱 [IAM API 用戶端程式庫文件](https://docs.cloud.google.com/iam/docs/reference/libraries.md.txt#credentials-install)。

```python
   from google.cloud import iam_credentials_v1
   from datetime import datetime, timezone
   import json

   def sign_jwt(issuer: str, audience: str):
      client = iam_credentials_v1.IAMCredentialsClient()
      payload = {
            'aud': audience,
            'sub': audience,
            'iss': issuer,
            'iat': int(datetime.now(timezone.utc).timestamp()),
            'exp': int(datetime.now(timezone.utc).timestamp()) + 600,
      }
      response = client.sign_jwt(name="projects/-/serviceAccounts/" + issuer,
                                 payload=json.dumps(payload))
      return response.signed_jwt

   sign_jwt("SERVICE_ACCOUNT_ID@PROJECT_ID.iam.gserviceaccount.com",
            "AUDIENCES")
```

### 命令列

#### 建立 JWT 酬載

Vector Search 驗證接受由預先授權的服務帳戶、針對預先定義的對象所簽署的
JWT。當索引部署至私有端點時，
呼叫端必須指定服務帳戶與對象。
索引以這些設定部署後，所有
傳送至該端點的 gRPC API 請求都必須包含
authorization 標頭，其中含有由簽發者
（服務帳戶）簽署、並以所提供對象為目標的 JWT。已簽署的 JWT 會以 bearer token 的形式，在
gRPC 請求的 `authorization` 標頭中傳遞。除了由
服務帳戶簽署之外，JWT 還必須包含下列聲明：

- `iss`（允許的簽發者）聲明應為服務帳戶電子郵件地址，
  例如：

  ```json
  "iss": "SERVICE_ACCOUNT_ID@PROJECT_ID.iam.gserviceaccount.com"
  ```
- `aud`（對象）與 `sub`（主體）聲明應設為
  相同的值。這是描述性字串，用於識別您的服務、工作負載或應用程式的預期
  對象，例如：

  ```json
  "aud": "123456-my-app",
  "sub": "123456-my-app"
  ```

  此值必須與部署索引時傳遞的 `--audiences` 引數相符。
- `iat`（簽發時間）聲明應設為 token 的簽發時間。
  `exp`（到期時間）聲明應設為稍晚的短時間（約
  一小時）。這些值以 Unix epoch 時間表示，例如：

  ```json
  "iat": 1698966927, // unix time since epoch eg via date +%s
  "exp": 1698967527 // iat + a few mins (eg 600 seconds)
  ```

下列範例在單一 JWT 酬載中顯示這些聲明：

```json
{
   "iss": "SERVICE_ACCOUNT_ID@PROJECT_ID.iam.gserviceaccount.com",
   "aud": "123456-my-app",
   "sub": "123456-my-app",
   "iat": 1698956084,
   "exp": 1698960084
}
```

JWT 酬載會使用 `iss` 聲明中指定的服務帳戶來簽署。

#### 建立 JWT

1. 請確認您（呼叫端）可以在服務帳戶上使用
   `roles/iam.serviceAccountTokenCreator` 角色。

2. 建立名為 `jwt_in.json` 的 JSON 檔案，其中包含原始 JWT：

   ```bash
   SA="serviceAccount:SERVICE_ACCOUNT_ID@PROJECT_ID.iam.gserviceaccount.com"
   cat << EOF > jwt_in.json
   {
     "aud": "AUDIENCES",
     "sub": "AUDIENCES",
     "iss": "${SA}",
     "iat": $(date +%s),
     "exp": $(expr $(date +%s) + 600)
   }
   EOF
   ```

   請替換下列值：
   - <var translate="no">SERVICE_ACCOUNT_ID</var>：服務帳戶的 ID。
   - <var translate="no">PROJECT_ID</var>：您的 Google Cloud [專案 ID](https://docs.cloud.google.com/resource-manager/docs/creating-managing-projects.md.txt#identifying_projects)。
   - <var translate="no">AUDIENCES</var>：描述性字串，用於識別您的服務、工作負載或應用程式的預期對象，例如 `"123456-my-app"`。

#### 簽署 JWT (REST API)

1. 使用 [`jq` 工具](https://jqlang.github.io/jq/)，將 JWT 編碼為字串，
   以建立 `curl`
   請求酬載：

   ```bash
   cat jwt_in.json | jq -Rsa >request.json
   ```
2. 將請求酬載傳遞至
   [signJwt](https://docs.cloud.google.com/iam/docs/reference/credentials/rest/v1/projects.serviceAccounts/signJwt.md.txt)
   REST API 方法，以簽署 token。

   ```bash
   SA="serviceAccount:SERVICE_ACCOUNT_ID@PROJECT_ID.iam.gserviceaccount.com"
   curl -X POST \
      -H "Authorization: Bearer $(gcloud auth print-access-token)" \
      -H "Content-Type: application/json; charset=utf-8" \
      -d @request.json \
      "https://iamcredentials.googleapis.com/v1/projects/-/serviceAccounts/$SA:signJwt"
   ```

   請替換下列值：
   - <var translate="no">SERVICE_ACCOUNT_ID</var>：服務帳戶的 ID。
   - <var translate="no">PROJECT_ID</var>：您的 Google Cloud [專案 ID](https://docs.cloud.google.com/resource-manager/docs/creating-managing-projects.md.txt#identifying_projects)。

   將傳回的 `signedJwt` 值存入名為
   `signedJwt` 的環境變數中。

#### 簽署 JWT (gcloud CLI)

或者，您也可以將 `jwt_in.json` 檔案直接傳遞至 gcloud CLI 的
[`sign-jwt`](https://docs.cloud.google.com/sdk/gcloud/reference/iam/service-accounts/sign-jwt) 方法，以簽署 JWT。

```bash
gcloud iam service-accounts sign-jwt jwt_in.json jwt_out \
   --iam-account=SERVICE_ACCOUNT_ID@PROJECT_ID.iam.gserviceaccount.com
```

請替換下列值：

- <var translate="no">SERVICE_ACCOUNT_ID</var>：服務帳戶的 ID。
- <var translate="no">PROJECT_ID</var>：您的 Google Cloud [專案 ID](https://docs.cloud.google.com/resource-manager/docs/creating-managing-projects.md.txt#identifying_projects)。

已簽署的 JWT 會傳回至 `jwt_out` 輸出檔案中。將其存入
名為 `signedJwt` 的環境變數中。


#### 將已簽署的 JWT 傳送至索引端點

### Python

如要瞭解如何安裝或更新 Vertex AI SDK for Python，請參閱[安裝 Vertex AI SDK for Python](https://docs.cloud.google.com/vertex-ai/docs/start/use-vertex-ai-python-sdk)。

如需更多資訊，請參閱
[Python API 參考文件](https://docs.cloud.google.com/python/docs/reference/aiplatform/latest.md.txt)。

    def vector_search_match_jwt(
        project: str,
        location: str,
        index_endpoint_name: str,
        deployed_index_id: str,
        queries: List[List[float]],
        num_neighbors: int,
        signed_jwt: str,
    ) -> List[List[aiplatform.matching_engine.matching_engine_index_endpoint.MatchNeighbor]]:
        """Query the vector search index.

        Args:
            project (str): Required. Project ID
            location (str): Required. The region name
            index_endpoint_name (str): Required. Index endpoint to run the query
            against. The endpoint must be a private endpoint.
            deployed_index_id (str): Required. The ID of the DeployedIndex to run
            the queries against.
            queries (List[List[float]]): Required. A list of queries. Each query is
            a list of floats, representing a single embedding.
            num_neighbors (int): Required. The number of neighbors to return.
            signed_jwt (str): Required. The signed JWT token for the private
            endpoint. The endpoint must be configured to accept tokens from JWT's
            issuer and encoded audience.

        Returns:
            List[List[aiplatform.matching_engine.matching_engine_index_endpoint.MatchNeighbor]] - A list of nearest neighbors for each query.
        """
        # Initialize the Vertex AI client
        aiplatform.init(project=project, location=location)

        # Create the index endpoint instance from an existing endpoint.
        my_index_endpoint = aiplatform.MatchingEngineIndexEndpoint(
            index_endpoint_name=index_endpoint_name
        )

        # Query the index endpoint for matches.
        resp = my_index_endpoint.match(
            deployed_index_id=deployed_index_id,
            queries=queries,
            num_neighbors=num_neighbors,
            signed_jwt=signed_jwt,
        )
        return resp

### 命令列

從同一個 VPC 網路中的 Compute Engine VM，呼叫 `MatchService`
`gRPC` 端點，並在 `authorization` 標頭中傳遞 `signedJwt` token，
如下列範例所示：

```bash
./grpc_cli call ${TARGET_IP}:10000 google.cloud.aiplatform.container.v1.MatchService.Match \
   '{deployed_index_id: "${DEPLOYED_INDEX_ID}", float_val: [-0.1,..]}' \
   --metadata "authorization: Bearer $signedJwt"
```

如要執行這個指令，您需要設定下列環境變數：

- <var translate="no">TARGET_IP</var> 是已部署索引伺服器的 IP 地址。如要瞭解如何擷取這個值，請參閱[查詢索引以取得最近鄰](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search/query-index-vpc.md.txt)。
- <var translate="no">DEPLOYED_INDEX_ID</var>：由使用者指定的字串，用於唯一識別已部署的索引。必須以英文字母開頭，且只能包含英文字母、數字或底線。格式規範請參閱 [DeployedIndex.id](https://cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.cloud.aiplatform.v1#google.cloud.aiplatform.v1.DeployedIndex)。

`signedJwt` 是包含您已簽署 JWT 的環境變數。


## 疑難排解

下表列出一些常見的 `gRPC` 錯誤訊息。

| gRPC 錯誤訊息 | 原因 |
|---|---|
| Authorization header not found for index '<var translate="no">INDEX_ID</var>' | gRPC 中繼資料不包含 authorization 標頭 |
| JWT is invalid format | token 格式錯誤，無法正確解析 |
| JWT authentication failed | token 已過期，或不是由正確的服務帳戶簽署 |
| JWT issuer should be in the allowed issuers list | token 的 `iss` 不在 `auth_config` 允許的簽發者清單中 |
| Permission check fail for index '<var translate="no">INDEX_ID</var>' | token 的 `aud` 或 `sub` 聲明不在 `auth_config` 的對象清單中 |

## 後續步驟

- 如要進一步瞭解 JWT 與 token 聲明結構，請參閱 [RFC 7519](https://datatracker.ietf.org/doc/html/rfc7519)。
- 瞭解如何[建立自行簽署的 JSON Web Token (JWT)](https://docs.cloud.google.com/iam/docs/create-short-lived-credentials-direct.md.txt#sa-credentials-jwt)
- 瞭解如何[更新及重建索引](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search/update-rebuild-index.md.txt)
- 瞭解如何[監控索引](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search/monitor.md.txt)
