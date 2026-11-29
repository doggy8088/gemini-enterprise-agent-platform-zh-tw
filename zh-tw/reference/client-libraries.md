---
title: "用戶端程式庫"
original_title: "Client libraries"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/client-libraries"
lastmod: "2026-11-20T00:25:24+00:00"
---

用戶端程式庫提供經過最佳化的開發人員體驗，可用來呼叫 Agent Platform API。用戶端程式庫採用各支援語言的自然慣例，並減少您必須編寫的樣板程式碼。以下指南說明如何安裝程式庫，並設定驗證以便在本機開發環境中使用。

## 開始之前

1.

   如果您使用本機殼層，請為您的使用者帳戶建立本機驗證憑證：

   ```bash
   gcloud auth application-default login
   ```

   如果您使用 Cloud Shell，則不需要這麼做。


   如果傳回驗證錯誤，且您使用的是外部身分識別提供者 (IdP)，請確認您已
   [使用同盟身分識別登入 gcloud CLI](https://docs.cloud.google.com/iam/docs/workforce-log-in-gcloud.md.txt)。

<br />

## 用戶端程式庫

Agent Platform 提供下列語言的用戶端程式庫。請選取您要使用的語言。

### C#

執行下列指令，將 `Google.Cloud.AIPlatform.V1` 套件參考加入您的專案檔案：

```bash
dotnet add package Google.Cloud.AIPlatform.V1
```

### 試用程式碼範例

如要查看或取得個別程式碼範例，請前往
[dotnet-aiplatform](https://github.com/GoogleCloudPlatform/dotnet-docs-samples/tree/main/aiplatform/api)
GitHub 存放區。

### 用戶端程式庫文件

如需更多資訊，請參閱
[Agent Platform .NET 用戶端程式庫文件](https://docs.cloud.google.com/dotnet/docs/reference/Google.Cloud.AIPlatform.V1/latest.md.txt)。

### Java

如果您使用 Maven，請將下列內容加入您的相依性：

```java
<dependency>
  <groupId>com.google.cloud</groupId>
  <artifactId>google-cloud-aiplatform</artifactId>
  <version>3.35.0</version>
</dependency>
```

如果您使用 [Gradle](https://gradle.org/)，請將下列內容加入您的相依性：

    compile 'com.google.cloud:google-cloud-aiplatform:3.35.0'

如果您使用 [sbt](https://www.scala-sbt.org/)，請將下列內容加入您的相依性：

    libraryDependencies += "com.google.cloud" % "google-cloud-aiplatform" % "3.35.0"

### 試用程式碼範例

如要查看或取得個別程式碼範例，請前往
[java-aiplatform](https://github.com/GoogleCloudPlatform/java-docs-samples/tree/main/aiplatform/src/main/java/aiplatform)
GitHub 存放區。

### 用戶端程式庫文件

如需更多資訊，請參閱
[Agent Platform Java 用戶端程式庫文件](https://docs.cloud.google.com/java/docs/reference/google-cloud-aiplatform/latest/overview)。

### Node.js

安裝程式庫之前，請先為 [Node.js 開發](https://docs.cloud.google.com/nodejs/docs/setup)準備環境。

在您的環境中執行下列指令來安裝用戶端程式庫：

    npm install @google-cloud/aiplatform

### 用戶端程式庫文件

如需更多資訊，請參閱 [Agent Platform Node.js 用戶端程式庫文件](https://docs.cloud.google.com/nodejs/docs/reference/aiplatform/latest)。

### Python

安裝 Vertex AI SDK for Python 時，就會一併安裝 Gemini Enterprise Agent Platform Python 用戶端程式庫。

如需更多資訊，請參閱
[安裝 Vertex AI SDK for Python](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/start/install-sdk.md.txt)。

### Go

安裝程式庫之前，請先
[為 Go 開發準備環境](https://docs.cloud.google.com/go/docs/setup.md.txt)。

### 查看可用的套件

查看可用的 Gemini Enterprise Agent Platform API Go 套件，判斷哪個套件最符合您專案的需求：

- 套件
  [**cloud.google.com/go/vertexai**](https://pkg.go.dev/cloud.google.com/go/vertexai)
  （**建議使用**）

  `vertexai` 是人工撰寫的套件，提供常用功能與特性的存取權。

  對於大多數使用 Gemini Enterprise Agent Platform API 進行開發的開發人員，建議以這個套件作為起點。如要存取這個套件尚未涵蓋的功能與特性，請改用自動產生的 `aiplatform`。
- 套件
  [**cloud.google.com/go/aiplatform**](https://pkg.go.dev/cloud.google.com/go/aiplatform)

  `aiplatform` 是自動產生的套件。

  這個套件適用於需要存取 Gemini Enterprise Agent Platform API 功能與特性，但人工撰寫的 `vertexai` 套件尚未提供的專案。

### 安裝

- 套件
  [**cloud.google.com/go/vertexai**](https://pkg.go.dev/cloud.google.com/go/vertexai)
  （**建議使用**）

  執行下列指令，在您的環境中安裝這個套件：

  ```bash
  go get cloud.google.com/go/vertexai
  ```
- 套件
  [**cloud.google.com/go/aiplatform**](https://pkg.go.dev/cloud.google.com/go/aiplatform)

  執行下列指令，在您的環境中安裝這個套件：

  ```bash
  go get cloud.google.com/go/aiplatform
  ```

### 範例

- 套件
  [**cloud.google.com/go/vertexai**](https://pkg.go.dev/cloud.google.com/go/vertexai)
  （**建議使用**）

  使用這個套件的範例位於 `golang-samples` GitHub 存放區頂層的 `vertexai` 目錄中：

  [github.com/GoogleCloudPlatform/golang-samples](https://github.com/GoogleCloudPlatform/golang-samples/)
  \>
  [vertexai](https://github.com/GoogleCloudPlatform/golang-samples/tree/main/vertexai)
- 套件
  [**cloud.google.com/go/aiplatform**](https://pkg.go.dev/cloud.google.com/go/aiplatform)

  使用這個套件的範例位於 `golang-samples` GitHub 存放區頂層的 `aiplatform` 目錄中：

  [github.com/GoogleCloudPlatform/golang-samples](https://github.com/GoogleCloudPlatform/golang-samples/)
  \>
  [aiplatform](https://github.com/GoogleCloudPlatform/golang-samples/tree/main/aiplatform)

### 用戶端程式庫文件

如需進一步瞭解這個程式庫，請參閱 Agent Platform Go 用戶端程式庫文件：

- 套件
  [**cloud.google.com/go/vertexai**](https://pkg.go.dev/cloud.google.com/go/vertexai)
  （**建議使用**）

  - Gemini Enterprise Agent Platform `cloud.google.com/go/vertexai` [API 參考](https://docs.cloud.google.com/go/docs/reference/cloud.google.com/go/vertexai/latest.md.txt)
- 套件
  [**cloud.google.com/go/aiplatform**](https://pkg.go.dev/cloud.google.com/go/aiplatform)

  - Gemini Enterprise Agent Platform `cloud.google.com/go/aiplatform` v1 [API 參考](https://docs.cloud.google.com/go/docs/reference/cloud.google.com/go/aiplatform/latest/apiv1.md.txt)
  - Gemini Enterprise Agent Platform `cloud.google.com/go/aiplatform` v1beta1 [API 參考](https://docs.cloud.google.com/go/docs/reference/cloud.google.com/go/aiplatform/latest/apiv1beta1.md.txt)
