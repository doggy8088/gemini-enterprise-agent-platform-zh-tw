---
title: "自訂容器需求"
original_title: "Custom container requirements"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/predictions/custom-container-requirements"
lastmod: "2026-11-20T00:24:58+00:00"
---

> [!NOTE]
> 如要查看使用自訂容器的範例，請在下列其中一個環境中執行「Vertex AI Inference: Deploying Iris-detection model using FastAPI and custom container serving」筆記本：
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-logo-32px.png)在 Colab 中開啟](https://colab.research.google.com/github/GoogleCloudPlatform/vertex-ai-samples/blob/main/notebooks/official/custom/SDK_Custom_Container_Prediction.ipynb)
>
>
> \|
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-enterprise-logo-32px.png)在 Colab Enterprise 中開啟](https://console.cloud.google.com/agent-platform/colab/import/https%3A%2F%2Fraw.githubusercontent.com%2FGoogleCloudPlatform%2Fvertex-ai-samples%2Fmain%2Fnotebooks%2Fofficial%2Fcustom%2FSDK_Custom_Container_Prediction.ipynb)
>
>
> \|
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/vertex-ai-workbench-logo-32px.png)在 Agent Platform Workbench 中開啟](https://console.cloud.google.com/agent-platform/workbench/deploy-notebook?download_url=https://raw.githubusercontent.com/GoogleCloudPlatform/vertex-ai-samples/main/notebooks/official/custom/SDK_Custom_Container_Prediction.ipynb)
>
>
> \|
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/github-logo-32px.png)在 GitHub 上查看](https://github.com/GoogleCloudPlatform/vertex-ai-samples/blob/main/notebooks/official/custom/SDK_Custom_Container_Prediction.ipynb)

> [!NOTE]
> **注意：**這是本文件的 1.0.0 版。本文件會依據[語意化版本](https://semver.org/)進行更新。

如要使用自訂容器來提供自訂訓練模型的推論服務，您必須向 Gemini Enterprise Agent Platform 提供一個可執行 HTTP 伺服器的 Docker 容器映像檔。本文件說明容器映像檔必須符合哪些需求，才能與 Gemini Enterprise Agent Platform 相容。本文件也說明 Agent Platform 在您的自訂容器開始執行後如何與其互動。換句話說，本文件說明了設計要搭配 Agent Platform 使用的容器映像檔時需要考量的事項。

如要逐步瞭解如何使用自訂容器映像檔來提供推論服務，請參閱[使用自訂容器](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/predictions/use-custom-container)。

## 容器映像檔需求

當您的 Docker 容器映像檔以容器形式執行時，容器必須執行 HTTP 伺服器。具體而言，容器必須監聽並回應存活檢查、健康狀態檢查與推論請求。以下各小節會詳細說明這些需求。

只要符合本節的需求，您可以使用任何程式設計語言、以任何方式實作 HTTP 伺服器。例如，您可以使用 [Flask](https://flask.palletsprojects.com/) 等網路框架撰寫自訂 HTTP 伺服器，或使用可執行 HTTP 伺服器的機器學習（ML）服務軟體，例如 [TensorFlow Serving](https://www.tensorflow.org/tfx/guide/serving)、[TorchServe](https://pytorch.org/serve/) 或 [KServe Python Server](https://github.com/kserve/kserve/tree/master/python/kserve#kserve-python-server)。

### 執行 HTTP 伺服器

您可以在用來建構容器映像檔的 Dockerfile 中，使用 [`ENTRYPOINT` 指示](https://docs.docker.com/engine/reference/builder/#entrypoint)、[`CMD` 指示](https://docs.docker.com/engine/reference/builder/#cmd)，或同時使用兩者來執行 HTTP 伺服器。請參閱[`CMD` 與 `ENTRYPOINT` 之間的互動方式](https://docs.docker.com/engine/reference/builder/#understand-how-cmd-and-entrypoint-interact)。

或者，您也可以在建立 `Model` 資源時指定 [`containerSpec.command`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.models.md.txt#Model.ModelContainerSpec.FIELDS.command) 與 [`containerSpec.args`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.models.md.txt#Model.ModelContainerSpec.FIELDS.args) 欄位，以分別覆寫容器映像檔的 `ENTRYPOINT` 與 `CMD`。指定其中一個欄位後，您便可使用原本因 `ENTRYPOINT` 或 `CMD` 不相容（或不存在）而不符合需求的容器映像檔。

無論您以何種方式決定容器啟動時要執行的指令，請務必確保這個 `ENTRYPOINT` 指示會無限期執行。例如，請勿執行會在背景啟動 HTTP 伺服器後隨即結束的指令；否則容器會在開始執行後立即結束。

您的 HTTP 伺服器必須在 `0.0.0.0` 上監聽請求，並使用您自行選擇的通訊埠。建立 `Model` 時，請在 [`containerSpec.ports` 欄位](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.models#Model.ModelContainerSpec.FIELDS.ports)中指定這個通訊埠。如要瞭解容器如何存取這個值，請參閱本文件中關於 [`AIP_HTTP_PORT` 環境變數](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/predictions/custom-container-requirements#aip-variables)一節。

### 存活檢查

Agent Platform 會在您的容器啟動時執行存活檢查，以確認伺服器正在執行。當您[將自訂訓練模型部署至 `Endpoint` 資源](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.endpoints/deployModel)時，Agent Platform 會使用 [TCP 存活探測](https://kubernetes.io/docs/tasks/configure-pod-container/configure-liveness-readiness-startup-probes/#define-a-tcp-liveness-probe)嘗試在已設定的通訊埠上與您的容器建立 TCP 連線。探測最多會嘗試建立 4 次連線，每次失敗後等待 10 秒。如果探測到此時仍未建立連線，Agent Platform 會重新啟動您的容器。

您的 HTTP 伺服器不需要執行任何特殊行為來處理這些檢查。只要它正在已設定的通訊埠上監聽請求，存活探測就能建立連線。

### 健康狀態檢查

您可以選擇性指定 [`startup_probe`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/ModelContainerSpec.md.txt#FIELDS.startup_probe) 或 [`health_probe`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/ModelContainerSpec.md.txt#FIELDS.health_probe)。

**啟動探測**會檢查容器應用程式是否已啟動。如果未提供啟動探測，就不會有啟動探測，健康狀態檢查會立即開始。如果提供了啟動探測，則要等到啟動探測成功後才會執行健康狀態檢查。

首次初始化時可能需要額外啟動時間的舊版應用程式應設定啟動探測。例如，如果應用程式需要從外部來源複製模型構件，應將啟動探測設定為在該初始化完成時傳回成功。

**健康狀態探測**會檢查容器是否已就緒可以接受流量。如果未提供健康狀態探測，Agent Platform 會使用[預設健康狀態檢查](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/predictions/custom-container-requirements.md.txt#default-health)中所述的預設健康狀態檢查。

不會傳回 `200 OK` 來表示模型已載入且可接受流量的舊版應用程式應設定健康狀態探測。例如，應用程式即使回應主體中的實際模型載入狀態顯示模型可能尚未載入、因此可能尚未就緒可以接受流量，仍可能傳回 `200 OK` 來表示成功。在這種情況下，應將健康狀態探測設定為只有在模型已載入且可提供流量服務時才傳回成功。

如要執行探測，Agent Platform 會在目標容器中執行指定的 `exec` 指令。如果指令成功執行，會傳回 0，容器即被視為存活且健康。

#### 預設健康狀態檢查

根據預設，Agent Platform 會在您的 HTTP 伺服器執行期間間歇性地對其執行健康狀態檢查，以確認它已就緒可以處理推論請求。服務會使用健康狀態探測，將 HTTP `GET` 請求傳送至您伺服器上可設定的健康狀態檢查路徑。建立 `Model` 時，請在 [`containerSpec.healthRoute` 欄位](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.models#Model.ModelContainerSpec.FIELDS.health_route)中指定這個路徑。如要瞭解容器如何存取這個值，請參閱本文件中關於 [`AIP_HEALTH_ROUTE` 環境變數](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/predictions/custom-container-requirements#aip-variables)一節。

請將 HTTP 伺服器設定為依下列方式回應每項健康狀態檢查請求：

- **如果伺服器已就緒可以處理推論請求，**請在 10 秒內以狀態碼 `200 OK` 回應健康狀態檢查請求。回應主體的內容不重要；Agent Platform 會忽略這些內容。

  這個回應表示伺服器是健康的。
- **如果伺服器尚未就緒可以處理推論請求，**請勿在 10 秒內回應健康狀態檢查請求，或以 `200 OK` 以外的任何狀態碼回應。例如，以狀態碼 `503 Service Unavailable` 回應。

  這個回應（或缺少回應）表示伺服器是不健康的。

如果健康狀態探測收到伺服器的不健康回應（包括在 10 秒內未收到回應），它會以 10 秒的間隔再傳送最多 3 次健康狀態檢查。在此期間，Agent Platform 仍將您的伺服器視為健康。如果探測在其中任何一次檢查中收到健康回應，探測會立即恢復間歇性的健康狀態檢查排程。然而，如果探測連續收到 4 次不健康回應，Agent Platform 會停止將推論流量導向至該容器。（如果 `DeployedModel` 資源已擴充為使用多個推論節點，Agent Platform 會將推論請求導向至其他健康的容器。）

Agent Platform 不會重新啟動容器；健康狀態探測會改為繼續向不健康的伺服器間歇性傳送健康狀態檢查請求。如果收到健康回應，它會將該容器標示為健康，並重新開始將推論流量導向至該容器。

#### 實務指引

在某些情況下，容器中的 HTTP 伺服器一律以狀態碼 `200 OK` 回應健康狀態檢查就已足夠。如果您的容器會在啟動伺服器之前載入資源，容器在啟動期間以及 HTTP 伺服器故障的任何期間都會是不健康的。在所有其他時間，它都會回應為健康。

如要採用更精細的設定，您可能會想刻意設計 HTTP 伺服器，讓它在特定時間以不健康的狀態回應健康狀態檢查。例如，您可能會想在一段時間內阻擋流向某個節點的推論流量，以便容器執行維護作業。

### 推論請求

設定模型伺服器路由有兩種模式。一種由 Gemini Enterprise Agent Platform 定義（`/predict`），另一種則允許完整自訂，讓您可以直接套用所選擇的模型伺服器（`/invoke`）。

#### Vertex 定義的 /predict 路由

當用戶端向 Agent Platform API 傳送 [`projects.locations.endpoints.predict` 請求](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.endpoints/predict)時，Agent Platform 會將此請求以 HTTP `POST` 請求的形式轉送至您伺服器上可設定的推論路徑。建立 `Model` 時，請在 [`containerSpec.predictRoute` 欄位](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.models#Model.ModelContainerSpec.FIELDS.predict_route)中指定這個路徑。如要瞭解容器如何存取這個值，請參閱本文件中關於 [`AIP_PREDICT_ROUTE` 環境變數](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/predictions/custom-container-requirements#aip-variables)一節。

##### 請求需求

如果模型部署至共用公開端點，每個推論請求的大小必須為 1.5 MB 以下。HTTP 伺服器必須接受含有 `Content-Type: application/json` HTTP 標頭，且 JSON 主體格式如下的推論請求：

```json
{
  "instances": INSTANCES,
  "parameters": PARAMETERS
}
```

在這些請求中：

- <var translate="no">INSTANCES</var> 是由一或多個任何類型的 JSON 值組成的陣列。每個值代表一個您要提供推論的執行個體。

- <var translate="no">PARAMETERS</var> 是 JSON 物件，包含容器在為執行個體提供推論服務時所需的任何參數。Agent Platform 將 `parameters` 欄位視為選用，因此您可以設計容器來要求提供此欄位、只在提供時使用，或忽略它。

進一步瞭解[請求主體需求](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.endpoints/predict.md.txt#request-body)。

##### 回應需求

如果模型部署至共用公開端點，每個推論回應的大小必須為 1.5 MB 以下。HTTP 伺服器必須傳送 JSON 主體符合下列格式的回應：

```json
{
  "predictions": INFERENCES
}
```

在這些回應中，請將 <var translate="no">INFERENCES</var> 替換為 JSON 值陣列，代表容器針對對應請求中每個 <var translate="no">INSTANCES</var> 所產生的推論。

HTTP 伺服器傳送此回應後，Agent Platform 會先在回應中加入 [`deployedModelId` 欄位](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.endpoints/predict#body.PredictResponse.FIELDS.deployed_model_id)，再將回應傳回給用戶端。這個欄位會指定 `Endpoint` 上的哪個 [`DeployedModel`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.endpoints.md.txt#deployedmodel)正在傳送回應。進一步瞭解[回應主體格式](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.endpoints/predict#response-body)。

> [!NOTE]
> **注意：**如果您的容器不符合這些接收請求與傳送回應的需求，您仍可將該容器用於[原始推論](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.endpoints/rawPredict.md.txt)。

#### 自訂推論路由

如果模型伺服器實作了多個推論路由，建議使用 invoke API 來存取多個推論路由。您可以在上傳模型時，將 [`Model.containerSpec.invokeRoutePrefix` 欄位](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/ModelContainerSpec#FIELDS.invoke_route_prefix)設為 "/\*" 來啟用 Invoke API。部署完成後，傳送至 `/invoke/foo/bar` 路由的 HTTP 請求會被轉送至模型伺服器的 `/foo/bar` 路徑。如要進一步瞭解相關細節，請參閱[使用任意自訂路由](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/predictions/use-arbitrary-custom-routes.md.txt)。

## 容器映像檔發布需求

如要搭配 Agent Platform 使用容器映像檔，您必須將容器映像檔推送至 [Artifact Registry](https://docs.cloud.google.com/artifact-registry/docs/overview.md.txt)。瞭解如何[將容器映像檔推送至 Artifact Registry](https://docs.cloud.google.com/artifact-registry/docs/docker/pushing-and-pulling)。

特別是，您的容器映像檔與存放區必須符合以下位置、URI 格式與權限需求。

### 位置

使用 Artifact Registry 時，存放區必須使用與您計畫建立 `Model` 所在的[區域端點](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/locations.md.txt)相符的[區域](https://docs.cloud.google.com/artifact-registry/docs/repo-locations)。例如，如果您計畫在 `us-central1-aiplatform.googleapis.com` 端點上建立 `Model`，容器映像檔的完整名稱必須以 `us-central1-docker.pkg.dev/` 開頭。請勿為容器映像檔使用多區域存放區。

### 映像檔 URI 格式

建立 `Model` 時，請以下列其中一種格式指定 [`containerSpec.imageUri`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/ModelContainerSpec.md.txt#FIELDS.image_uri)：

- **依摘要**：`LOCATION-docker.pkg.dev/PROJECT_ID/REPOSITORY/IMAGE@sha256:DIGEST`
- **依標記**：`LOCATION-docker.pkg.dev/PROJECT_ID/REPOSITORY/IMAGE:TAG`
- **不含標記或摘要**（預設為 `:latest`）：`LOCATION-docker.pkg.dev/PROJECT_ID/REPOSITORY/IMAGE`

請勿在同一個 URI 中同時包含標記與摘要（例如 `IMAGE:TAG@sha256:DIGEST`）。Agent Platform 會在模型上傳期間拒絕同時結合標記與摘要的映像檔 URI。

### 權限

建立 `Model` 時，Agent Platform 必須具備提取容器映像檔的權限。具體而言，您專案的 Agent Platform Service Agent 必須具備容器映像檔存放區的 [Artifact Registry Reader 角色（`roles/artifactregistry.reader`）](https://docs.cloud.google.com/artifact-registry/docs/access-control#roles)權限。

Agent Platform 會使用您專案的 Agent Platform Service Agent 與其他 Google Cloud 服務互動。這個服務帳戶的電子郵件地址為 `service-PROJECT_NUMBER@gcp-sa-aiplatform.iam.gserviceaccount.com`，其中 <var translate="no">PROJECT_NUMBER</var> 會替換為您 Agent Platform 專案的[專案編號](https://docs.cloud.google.com/resource-manager/docs/creating-managing-projects#identifying_projects)。

如果您已將容器映像檔推送至與使用 Agent Platform 相同的 Google Cloud 專案，就不需要設定任何權限。授予 Agent Platform Service Agent 的預設權限已足夠。

另一方面，如果您已將容器映像檔推送至與使用 Agent Platform 不同的 Google Cloud 專案，則必須將 [Artifact Registry 存放區的 Artifact Registry Reader 角色](https://docs.cloud.google.com/artifact-registry/docs/access-control#grant-repo)授予 Agent Platform Service Agent。

> [!NOTE]
> **注意：**即使您計畫[在自訂容器中使用自訂服務帳戶](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/custom-service-account)，也無須授予自訂服務帳戶 Artifact Registry 權限；只有服務代理需要這些權限。Agent Platform 不會使用您的自訂服務帳戶來提取容器映像檔，只會使用自訂服務帳戶來執行模型服務程式碼。

## 存取模型構件

建立不含自訂容器的自訂訓練 `Model` 時，您必須將含有[模型構件](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/exporting-model-artifacts)的 Cloud Storage 目錄 URI 指定為 [`artifactUri` 欄位](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.models#Model.FIELDS.artifact_uri)。建立含有自訂容器的 `Model` 時，在 Cloud Storage 中提供模型構件為選用。

如果容器映像檔已包含提供推論服務所需的模型構件，就不需要從 Cloud Storage 載入檔案。不過，如果您確實透過指定 `artifactUri` 欄位來提供模型構件，容器必須在開始執行時載入這些構件。Agent Platform 啟動您的容器時，會將 `AIP_STORAGE_URI` 環境變數設為以 `gs://` 開頭的 Cloud Storage URI。容器的 `ENTRYPOINT` 指示可以下載這個 URI 指定的目錄，以存取模型構件。

請注意，`AIP_STORAGE_URI` 環境變數的值與您建立 `Model` 時在 `artifactUri` 欄位中指定的 Cloud Storage URI 並不相同。`AIP_STORAGE_URI` 指向的是模型構件目錄的複本，該複本位於由 Agent Platform 管理的另一個 Cloud Storage bucket 中。Agent Platform 會在您建立 `Model` 時填入這個目錄。您無法更新該目錄的內容。如果想使用新的模型構件，必須建立新的 `Model`。

容器預設使用的服務帳戶具備從這個 URI 讀取的權限。

另一方面，如果您在將 `Model` 部署至 `Endpoint` 時[指定自訂服務帳戶](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/custom-service-account)，Agent Platform 會自動將該 URI 的 Cloud Storage bucket 的 [Storage Object Viewer（`roles/storage.objectViewer`）角色](https://docs.cloud.google.com/storage/docs/access-control/iam-roles)授予您指定的服務帳戶。

請使用任何支援[應用程式預設憑證（ADC）](https://docs.cloud.google.com/docs/authentication#adc)的程式庫來載入模型構件；您不需要明確設定驗證。

## 容器中可用的環境變數

執行時，容器的 `ENTRYPOINT` 指示可以參照您手動設定的環境變數，以及由 Agent Platform 自動設定的環境變數。本節說明設定環境變數的各種方式，並提供 Agent Platform 自動設定的變數詳細資訊。

### 在容器映像檔中設定的變數

如要在建構容器映像檔時於其中設定環境變數，請使用 Docker 的 [`ENV` 指示](https://docs.docker.com/engine/reference/builder/#env)。請勿設定任何以 `AIP_` 前置詞開頭的環境變數。

容器的 `ENTRYPOINT` 指示可以使用這些環境變數，但您無法在 `Model` 的任何 [API 欄位](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.models)中參照它們。

### 由 Agent Platform 設定的變數

Agent Platform 開始執行容器時，會在容器環境中設定下列環境變數。每個變數都以 `AIP_` 前置詞開頭。請勿手動設定任何使用此外置詞的環境變數。


容器的 `ENTRYPOINT` 指示可以存取這些變數。如要瞭解哪些 Agent Platform API 欄位也可以參照這些變數，請參閱 [`ModelContainerSpec` 的 API 參考資料](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.models#modelcontainerspec)。

> [!NOTE]
> **注意：**用來建構容器映像檔的 Docker 指示（例如 [`RUN`](https://docs.docker.com/engine/reference/builder/#run)）無法存取這些變數，因為您必須先建構容器映像檔，才能將其提供給 Agent Platform。

<br />

> [!NOTE]
> **注意：**當您將 `Model` 以 `DeployedModel` 部署至 `Endpoint` 時，Agent Platform 會設定下列部分變數的值。建立 `Model` 時，您可以在其他 API 欄位中參照這些變數，每次部署 `Model` 時，值都會展開。

| 變數名稱 | 預設值 | 如何設定值 | 詳細說明 |
|---|---|---|---|
| AIP_ACCELERATOR_TYPE | 未設定 | 將 `Model` 以 `DeployedModel` 部署至 `Endpoint` 資源時，請設定 [`dedicatedResources.machineSpec.acceleratorType` 欄位](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/MachineSpec#FIELDS.accelerator_type)。 | 如適用，這個變數會指定容器所執行之虛擬機器（VM）執行個體所使用的加速器類型。 |
| AIP_DEPLOYED_MODEL_ID | 由數字組成的字串，用來識別這個容器的 `Model` 已部署至的 `DeployedModel`。 | 不可設定 | 這個值是 `DeployedModel` 的 [`id` 欄位](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.endpoints.md.txt#DeployedModel.FIELDS.id)。 |
| AIP_ENDPOINT_ID | 由數字組成的字串，用來識別容器的 `Model` 已部署至的 `Endpoint`。 | 不可設定 | 這個值是 `Endpoint` 的 [`name` 欄位](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.endpoints.md.txt#Endpoint.FIELDS.name)的最後一個區段（位於 `endpoints/` 之後）。 |
| AIP_FRAMEWORK | `CUSTOM_CONTAINER` | 不可設定 |   |
| AIP_HEALTH_ROUTE | `/v1/endpoints/ENDPOINT/deployedModels/DEPLOYED_MODEL` 在這個字串中，請將 <var translate="no">ENDPOINT</var> 替換為 `AIP_ENDPOINT_ID` 變數的值，並將 <var translate="no">DEPLOYED_MODEL</var> 替換為 `AIP_DEPLOYED_MODEL_ID` 變數的值。 | 建立 `Model` 時，請設定 [`containerSpec.healthRoute` 欄位](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.models.md.txt#Model.ModelContainerSpec.FIELDS.health_route)。 | 這個變數會指定容器上的 HTTP 路徑，Agent Platform 會將[健康狀態檢查](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/predictions/custom-container-requirements.md.txt#health)傳送至該路徑。 |
| AIP_HTTP_PORT | `8080` | 建立 `Model` 時，請設定 [`containerSpec.ports` 欄位](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.models.md.txt#Model.ModelContainerSpec.FIELDS.ports)。這個欄位的第一個項目會成為 `AIP_HTTP_PORT` 的值。 | Agent Platform 會將存活檢查、健康狀態檢查與推論請求傳送至容器的這個通訊埠。容器的 HTTP 伺服器必須在這個通訊埠上監聽請求。 |
| AIP_MACHINE_TYPE | 無預設值，必須設定 | 將 `Model` 以 `DeployedModel` 部署至 `Endpoint` 資源時，請設定 [`dedicatedResources.machineSpec.machineType` 欄位](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/MachineSpec#FIELDS.machine_type)。 | 這個變數會指定容器所執行的 VM 類型。 |
| AIP_MODE | `PREDICTION` | 不可設定 | 這個變數表示容器正在 Agent Platform 上執行以提供線上推論服務。您可以使用這個環境變數為容器加入自訂邏輯，讓容器可以在多種運算環境中執行，但只有在 Agent Platform 上執行時才使用特定的程式碼路徑。 |
| AIP_MODE_VERSION | `1.0.0` | 不可設定 | 這個變數表示 Agent Platform 預期容器符合的自訂容器需求（本文件）版本。本文件會依據[語意化版本](https://semver.org)進行更新。 |
| AIP_MODEL_NAME | `AIP_ENDPOINT_ID` 變數的值 | 不可設定 | 請參閱 `AIP_ENDPOINT_ID` 列。這個變數的存在是為了相容性。 |
| AIP_PREDICT_ROUTE | `/v1/endpoints/ENDPOINT/deployedModels/DEPLOYED_MODEL:predict` 在這個字串中，請將 <var translate="no">ENDPOINT</var> 替換為 `AIP_ENDPOINT_ID` 變數的值，並將 <var translate="no">DEPLOYED_MODEL</var> 替換為 `AIP_DEPLOYED_MODEL_ID` 變數的值。 | 建立 `Model` 時，請設定 [`containerSpec.predictRoute` 欄位](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.models.md.txt#Model.ModelContainerSpec.FIELDS.predict_route)。 | 這個變數會指定容器上的 HTTP 路徑，Agent Platform 會將推論請求[轉送](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/predictions/custom-container-requirements.md.txt#inference)至該路徑。 |
| AIP_PROJECT_NUMBER | 您使用 Agent Platform 的 Google Cloud 專案的[專案編號](https://docs.cloud.google.com/resource-manager/docs/creating-managing-projects.md.txt#identifying_projects) | 不可設定 |   |
| AIP_STORAGE_URI | - **如果您建立 `Model` 時未設定 [`artifactUri` 欄位](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.models.md.txt#Model.FIELDS.artifact_uri)：**空字串 - **如果您建立 `Model` 時確實設定了 `artifactUri` 欄位：**Cloud Storage URI（以 `gs://` 開頭），指定由 Agent Platform 管理的 bucket 中的目錄 | 不可設定 | 這個變數會指定[包含模型構件複本的目錄](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/predictions/custom-container-requirements.md.txt#artifacts)（如適用）。 |
| AIP_VERSION_NAME | `AIP_DEPLOYED_MODEL_ID` 變數的值 | 不可設定 | 請參閱 `AIP_DEPLOYED_MODEL_ID` 列。這個變數的存在是為了相容性。 |

### 在 `Model` 資源中設定的變數

建立 `Model` 時，您可以在 [`containerSpec.env` 欄位](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.models#Model.ModelContainerSpec.FIELDS.env)中設定其他環境變數。


容器的 `ENTRYPOINT` 指示可以存取這些變數。如要瞭解哪些 Agent Platform API 欄位也可以參照這些變數，請參閱 [`ModelContainerSpec` 的 API 參考資料](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.models#modelcontainerspec)。

> [!NOTE]
> **注意：**用來建構容器映像檔的 Docker 指示（例如 [`RUN`](https://docs.docker.com/engine/reference/builder/#run)）無法存取這些變數，因為您必須先建構容器映像檔，才能將其提供給 Agent Platform。

<br />

## 後續步驟

- [進一步瞭解如何使用自訂容器提供推論服務](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/predictions/use-custom-container)，包括在匯入模型時如何指定與容器相關的 API 欄位。