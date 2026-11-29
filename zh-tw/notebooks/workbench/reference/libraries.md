---
title: "程式庫"
original_title: "Libraries"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/libraries"
lastmod: "2026-11-20T00:25:24+00:00"
---

本頁說明如何開始使用 Notebooks API 的 Cloud Client Libraries。用戶端程式庫可讓您更輕鬆地以支援的語言存取 Google Cloud API。雖然您可以直接向伺服器發出原始請求來使用 Google Cloud API，但用戶端程式庫提供了簡化功能，可大幅減少您需要撰寫的程式碼量。

如要進一步瞭解 Cloud Client Libraries 與較舊的 Google API Client Libraries，請參閱[用戶端程式庫說明](https://docs.cloud.google.com/apis/docs/client-libraries-explained.md.txt)。

## 安裝用戶端程式庫

### C++


如需瞭解此用戶端程式庫的需求條件與相依性安裝方式，請參閱 [GitHub `README`](https://github.com/googleapis/google-cloud-cpp/blob/main/README.md)。

### C#

```
Install-Package Google.Cloud.Notebooks.V1 -Pre
```

詳情請參閱[設定 C# 開發環境](https://docs.cloud.google.com/dotnet/docs/setup.md.txt)。

### Go

```
go get cloud.google.com/go/notebooks
```

詳情請參閱[設定 Go 開發環境](https://docs.cloud.google.com/go/docs/setup.md.txt)。

### Java

如果您使用 [Maven](https://maven.apache.org/)，請將以下內容加入 `pom.xml` 檔案。如需進一步瞭解 BOM，請參閱 [Google Cloud Platform Libraries BOM](https://cloud.google.com/java/docs/bom)。

```java
<dependencyManagement>
  <dependencies>
    <dependency>
      <groupId>com.google.cloud</groupId>
      <artifactId>libraries-bom</artifactId>
      <version>26.90.0</version>
      <type>pom</type>
      <scope>import</scope>
    </dependency>
  </dependencies>
</dependencyManagement>

<dependencies>
  <dependency>
    <groupId>com.google.cloud</groupId>
    <artifactId>google-cloud-notebooks</artifactId>
  </dependency>
</dependencies>
```

如果您使用 [Gradle](https://gradle.org/)，請將以下內容加入您的相依性：

```java
implementation platform('com.google.cloud:libraries-bom:26.90.0')

implementation 'com.google.cloud:google-cloud-notebooks'
```

如果您使用 [sbt](https://www.scala-sbt.org/)，請將以下內容加入您的相依性：

```java
libraryDependencies += "com.google.cloud" % "google-cloud-notebooks" % "1.100.0"
```

詳情請參閱[設定 Java 開發環境](https://docs.cloud.google.com/java/docs/setup.md.txt)。

### Node.js

```javascript
npm install @google-cloud/notebooks
```

詳情請參閱[設定 Node.js 開發環境](https://docs.cloud.google.com/nodejs/docs/setup.md.txt)。

### PHP

```
composer require google/cloud
```

詳情請參閱[在 Google Cloud 上使用 PHP](https://docs.cloud.google.com/php/docs.md.txt)。

### Python

**Mac/Linux**

<br />

```python
pip install virtualenv
virtualenv ENVIRONMENT_NAME
source ENVIRONMENT_NAME/bin/activate
ENVIRONMENT_NAME/bin/pip install google-cloud-notebooks
```

**Windows**

```python
pip install --upgrade google-cloud-notebooks
pip install virtualenv
virtualenv ENVIRONMENT_NAME
ENVIRONMENT_NAME\Scripts\activate
ENVIRONMENT_NAME\Scripts\pip.exe install google-cloud-notebooks
```

詳情請參閱[設定 Python 開發環境](https://docs.cloud.google.com/python/docs/setup.md.txt)。

### Ruby

```bash
gem install google-cloud-notebooks
```

詳情請參閱[設定 Ruby 開發環境](https://docs.cloud.google.com/ruby/docs/setup.md.txt)。

<br />

## 設定驗證

如要對 Google Cloud API 的呼叫進行驗證，用戶端程式庫支援[應用程式預設憑證 (ADC)](https://docs.cloud.google.com/docs/authentication/application-default-credentials.md.txt)；程式庫會在一組既定位置中尋找憑證，並使用這些憑證來驗證對 API 的請求。使用 ADC 時，您可以在本機開發或正式環境等多種環境中為應用程式提供憑證，無須修改應用程式程式碼。

在正式環境中，設定 ADC 的方式取決於服務與情境。詳情請參閱[設定應用程式預設憑證](https://docs.cloud.google.com/docs/authentication/provide-credentials-adc.md.txt)。

在本機開發環境中，您可以使用與 Google 帳戶相關聯的憑證來設定 ADC：

1.
   [安裝](https://docs.cloud.google.com/sdk/docs/install) Google Cloud CLI。

   安裝完成後，請執行下列指令來[初始化](https://docs.cloud.google.com/sdk/docs/initializing) Google Cloud CLI：

   ```bash
   gcloud init
   ```


   如果您使用外部身分識別提供者 (IdP)，必須先[使用同盟身分登入 gcloud CLI](https://docs.cloud.google.com/iam/docs/workforce-log-in-gcloud.md.txt)。
2.

   如果您使用本機殼層，請為您的使用者帳戶建立本機驗證憑證：

   ```bash
   gcloud auth application-default login
   ```

   如果您使用 Cloud Shell，則無須執行此步驟。


   如果傳回驗證錯誤，且您使用外部身分識別提供者 (IdP)，請確認您已[使用同盟身分登入 gcloud CLI](https://docs.cloud.google.com/iam/docs/workforce-log-in-gcloud.md.txt)。


   此時會顯示登入畫面。登入後，您的憑證會儲存在 [ADC 使用的本機憑證檔案](https://docs.cloud.google.com/docs/authentication/application-default-credentials.md.txt#personal)中。

## 使用用戶端程式庫


下列範例示範如何以部分可用的語言使用用戶端程式庫。

### C++

```c++
// Copyright 2022 Google LLC
//
// Licensed under the Apache License, Version 2.0 (the "License");
// you may not use this file except in compliance with the License.
// You may obtain a copy of the License at
//
// https://www.apache.org/licenses/LICENSE-2.0
//
// Unless required by applicable law or agreed to in writing, software
// distributed under the License is distributed on an "AS IS" BASIS,
// WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
// See the License for the specific language governing permissions and
// limitations under the License.

//! [all]
#include "google/cloud/notebooks/v2/notebook_client.h"
#include "google/cloud/location.h"
#include <iostream>

int main(int argc, char* argv[]) try {
  if (argc != 3) {
    std::cerr << "Usage: " << argv[0] << " project-id location-id\n";
    return 1;
  }

  auto const location = google::cloud::Location(argv[1], argv[2]);

  namespace notebooks = ::google::cloud::notebooks_v2;
  auto client = notebooks::NotebookServiceClient(
      notebooks::MakeNotebookServiceConnection());

  for (auto i : client.ListInstances(location.FullName())) {
    if (!i) throw std::move(i).status();
    std::cout << i->DebugString() << "\n";
  }

  return 0;
} catch (google::cloud::Status const& status) {
  std::cerr << "google::cloud::Status thrown: " << status << "\n";
  return 1;
}
//! [all]
```

### Node.js

```javascript
// Copyright 2026 Google LLC
//
// Licensed under the Apache License, Version 2.0 (the "License");
// you may not use this file except in compliance with the License.
// You may obtain a copy of the License at
//
//      http://www.apache.org/licenses/LICENSE-2.0
//
// Unless required by applicable law or agreed to in writing, software
// distributed under the License is distributed on an "AS IS" BASIS,
// WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
// See the License for the specific language governing permissions and
// limitations under the License.

'use strict';

async function main(projectId, location) {
  /**
   * TODO(developer): Uncomment these variables before running the sample.
   */
  // const projectId = 'my-project';
  // const location = 'global';

  // Imports the Google Cloud Some API library
  const {NotebookServiceClient} = require('@google-cloud/notebooks');
  const client = new NotebookServiceClient();
  async function listInstances() {
    const [instances] = await client.listInstances({
      parent: `projects/${projectId}/locations/${location}`,
    });
    for (const instance of instances) {
      console.info(`instance: ${instance.name}`);
    }
  }
  listInstances();
}

main(...process.argv.slice(2));
process.on('unhandledRejection', err => {
  console.error(err.message);
  process.exitCode = 1;
});
```

<br />

## 其他資源

### C++

下列清單包含與 C++ 用戶端程式庫相關的其他資源連結：

- [API 參考資料](https://docs.cloud.google.com/cpp/docs/reference/notebooks/latest.md.txt)
- [用戶端程式庫最佳做法](https://docs.cloud.google.com/apis/docs/client-libraries-best-practices.md.txt)
- [問題追蹤器](https://github.com/googleapis/google-cloud-cpp/issues)
- [在 Stack Overflow 上](https://stackoverflow.com/search?q=%5B%5D%5Bc%2B%2B%5D)
- [原始碼](https://github.com/googleapis/google-cloud-cpp)

### C#

下列清單包含與 C# 用戶端程式庫相關的其他資源連結：

- [API 參考資料](https://docs.cloud.google.com/dotnet/docs/reference/Google.Cloud.Notebooks.V1/latest.md.txt)
- [用戶端程式庫最佳做法](https://docs.cloud.google.com/apis/docs/client-libraries-best-practices.md.txt)
- [問題追蹤器](https://github.com/googleapis/google-cloud-dotnet/issues)
- [在 Stack Overflow 上](https://stackoverflow.com/search?q=%5B%5D+%5Bc%23%5D)
- [原始碼](https://github.com/googleapis/google-cloud-dotnet)

### Go

下列清單包含與 Go 用戶端程式庫相關的其他資源連結：

- [API 參考資料](https://pkg.go.dev/cloud.google.com/go/notebooks)
- [用戶端程式庫最佳做法](https://docs.cloud.google.com/apis/docs/client-libraries-best-practices.md.txt)
- [問題追蹤器](https://github.com/googleapis/google-cloud-go/issues)
- [在 Stack Overflow 上](https://stackoverflow.com/search?q=%5B%5D+%5Bgo%5D)
- [原始碼](https://github.com/googleapis/google-cloud-go)

### Java

下列清單包含與 Java 用戶端程式庫相關的其他資源連結：

- [API 參考資料](https://docs.cloud.google.com/java/docs/reference/google-cloud-notebooks/latest/overview.md.txt)
- [用戶端程式庫最佳做法](https://docs.cloud.google.com/apis/docs/client-libraries-best-practices.md.txt)
- [問題追蹤器](https://github.com/googleapis/google-cloud-java/issues)
- [在 Stack Overflow 上](https://stackoverflow.com/search?q=%5B%5D+%5Bjava%5D)
- [原始碼](https://github.com/googleapis/google-cloud-java)

### Node.js

下列清單包含與 Node.js 用戶端程式庫相關的其他資源連結：

- [API 參考資料](https://docs.cloud.google.com/nodejs/docs/reference/notebooks/latest.md.txt)
- [用戶端程式庫最佳做法](https://docs.cloud.google.com/apis/docs/client-libraries-best-practices.md.txt)
- [問題追蹤器](https://github.com/googleapis/google-cloud-node/issues)
- [在 Stack Overflow 上](https://stackoverflow.com/search?q=%5B%5D+%5Bnode.js%5D)
- [原始碼](https://github.com/googleapis/google-cloud-node)

### PHP

下列清單包含與 PHP 用戶端程式庫相關的其他資源連結：

- [API 參考資料](https://docs.cloud.google.com/php/docs/reference/cloud-notebooks/latest.md.txt)
- [用戶端程式庫最佳做法](https://docs.cloud.google.com/apis/docs/client-libraries-best-practices.md.txt)
- [問題追蹤器](https://github.com/googleapis/google-cloud-php/issues)
- [在 Stack Overflow 上](https://stackoverflow.com/search?q=%5B%5D+%5Bphp%5D)
- [原始碼](https://github.com/googleapis/google-cloud-php)

### Python

下列清單包含與 Python 用戶端程式庫相關的其他資源連結：

- [API 參考資料](https://docs.cloud.google.com/python/docs/reference/notebooks/latest.md.txt)
- [用戶端程式庫最佳做法](https://docs.cloud.google.com/apis/docs/client-libraries-best-practices.md.txt)
- [問題追蹤器](https://github.com/googleapis/google-cloud-python/issues)
- [在 Stack Overflow 上](https://stackoverflow.com/search?q=%5B%5D+%5Bpython%5D)
- [原始碼](https://github.com/googleapis/google-cloud-python)

### Ruby

下列清單包含與 Ruby 用戶端程式庫相關的其他資源連結：

- [API 參考資料](https://docs.cloud.google.com/ruby/docs/reference/google-cloud-notebooks/latest.md.txt)
- [用戶端程式庫最佳做法](https://docs.cloud.google.com/apis/docs/client-libraries-best-practices.md.txt)
- [問題追蹤器](https://github.com/googleapis/google-cloud-ruby/issues)
- [在 Stack Overflow 上](https://stackoverflow.com/search?q=%5B%5D+%5Bruby%5D)
- [原始碼](https://github.com/googleapis/google-cloud-ruby)

<br />