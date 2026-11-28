---
title: "刪除脈絡快取"
original_title: "Delete a context cache"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/context-cache/context-cache-delete"
lastmod: "2026-11-20T00:25:38+00:00"
---

如要刪除脈絡快取，您需要它的快取 ID、該脈絡快取所屬的 Google Cloud 專案 ID，以及處理[建立脈絡快取](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/context-cache/context-cache-create.md.txt)請求的區域。建立脈絡快取時，系統會傳回該脈絡快取的快取 ID。您也可以使用[脈絡快取清單指令](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/context-cache/context-cache-getinfo.md.txt#get-context-cache-list)，取得與專案相關聯的每個脈絡快取的快取 ID。

## 刪除脈絡快取範例

下列範例說明如何刪除脈絡快取。

### Python

#### 安裝

```
pip install --upgrade google-genai
```


詳情請參閱
[SDK 參考文件](https://googleapis.github.io/python-genai/).


設定環境變數，以便搭配 Vertex AI 使用 Google Gen AI SDK：

```bash
# Replace the `GOOGLE_CLOUD_PROJECT` and `GOOGLE_CLOUD_LOCATION` values
# with appropriate values for your project.
export GOOGLE_CLOUD_PROJECT=GOOGLE_CLOUD_PROJECT
export GOOGLE_CLOUD_LOCATION=global
export GOOGLE_GENAI_USE_ENTERPRISE=True
```

<br />

    from google import genai

    client = genai.Client()
    # Delete content cache using name
    # E.g cache_name = 'projects/111111111111/locations/.../cachedContents/1111111111111111111'
    client.caches.delete(name=cache_name)
    print("Deleted Cache", cache_name)
    # Example response
    #   Deleted Cache projects/111111111111/locations/.../cachedContents/1111111111111111111

### Go

了解如何安裝或更新 [Go](https://docs.cloud.google.com/vertex-ai/generative-ai/docs/sdks/overview)。


詳情請參閱
[SDK 參考文件](https://pkg.go.dev/google.golang.org/genai).


設定環境變數，以便搭配 Vertex AI 使用 Google Gen AI SDK：

```bash
# Replace the `GOOGLE_CLOUD_PROJECT` and `GOOGLE_CLOUD_LOCATION` values
# with appropriate values for your project.
export GOOGLE_CLOUD_PROJECT=GOOGLE_CLOUD_PROJECT
export GOOGLE_CLOUD_LOCATION=global
export GOOGLE_GENAI_USE_ENTERPRISE=True
```

<br />

    import (
    	"context"
    	"fmt"
    	"io"

    	genai "google.golang.org/genai"
    )

    // deleteContentCache shows how to delete content cache.
    func deleteContentCache(w io.Writer, cacheName string) error {
    	ctx := context.Background()

    	client, err := genai.NewClient(ctx, &genai.ClientConfig{
    		HTTPOptions: genai.HTTPOptions{APIVersion: "v1"},
    	})
    	if err != nil {
    		return fmt.Errorf("failed to create genai client: %w", err)
    	}

    	_, err = client.Caches.Delete(ctx, cacheName, &genai.DeleteCachedContentConfig{})
    	if err != nil {
    		return fmt.Errorf("failed to delete content cache: %w", err)
    	}

    	fmt.Fprintf(w, "Deleted cache %q\n", cacheName)

    	// Example response:
    	// Deleted cache "projects/111111111111/locations/us-central1/cachedContents/1111111111111111111"

    	return nil
    }

### Java

了解如何安裝或更新 [Java](https://docs.cloud.google.com/vertex-ai/generative-ai/docs/sdks/overview)。


詳情請參閱
[SDK 參考文件](https://central.sonatype.com/artifact/com.google.genai/google-genai).


設定環境變數，以便搭配 Vertex AI 使用 Google Gen AI SDK：

```bash
# Replace the `GOOGLE_CLOUD_PROJECT` and `GOOGLE_CLOUD_LOCATION` values
# with appropriate values for your project.
export GOOGLE_CLOUD_PROJECT=GOOGLE_CLOUD_PROJECT
export GOOGLE_CLOUD_LOCATION=global
export GOOGLE_GENAI_USE_ENTERPRISE=True
```

<br />


    import com.google.genai.Client;
    import com.google.genai.types.HttpOptions;

    public class ContentCacheDelete {

      public static void main(String[] args) {
        // TODO(developer): Replace these variables before running the sample.
        // E.g cacheName = "projects/111111111111/locations/global/cachedContents/1111111111111111111"
        String cacheName = "your-cache-name";
        contentCacheDelete(cacheName);
      }

      // Deletes the cache using the specified cache name
      public static void contentCacheDelete(String cacheName) {
        // Initialize client that will be used to send requests. This client only needs to be created
        // once, and can be reused for multiple requests.
        try (Client client =
            Client.builder()
                .location("global")
                .vertexAI(true)
                .httpOptions(HttpOptions.builder().apiVersion("v1").build())
                .build()) {

          client.caches.delete(cacheName, null);
          System.out.println("Deleted cache: " + cacheName);
          // Example response
          // Deleted cache: projects/111111111111/locations/global/cachedContents/1111111111111111111

        }
      }
    }

### Node.js

#### 安裝

```
npm install @google/genai
```


詳情請參閱
[SDK 參考文件](https://googleapis.github.io/js-genai/).


設定環境變數，以便搭配 Vertex AI 使用 Google Gen AI SDK：

```bash
# Replace the `GOOGLE_CLOUD_PROJECT` and `GOOGLE_CLOUD_LOCATION` values
# with appropriate values for your project.
export GOOGLE_CLOUD_PROJECT=GOOGLE_CLOUD_PROJECT
export GOOGLE_CLOUD_LOCATION=global
export GOOGLE_GENAI_USE_ENTERPRISE=True
```

<br />

    const {GoogleGenAI} = require('@google/genai');

    const GOOGLE_CLOUD_PROJECT = process.env.GOOGLE_CLOUD_PROJECT;
    const GOOGLE_CLOUD_LOCATION = process.env.GOOGLE_CLOUD_LOCATION || 'global';

    async function deleteContentCache(
      projectId = GOOGLE_CLOUD_PROJECT,
      location = GOOGLE_CLOUD_LOCATION,
      cacheName = 'example-cache'
    ) {
      const client = new GoogleGenAI({
        vertexai: true,
        project: projectId,
        location: location,
        httpOptions: {
          apiVersion: 'v1',
        },
      });

      console.log('Removing cache');
      const contentCache = await client.caches.delete({
        name: cacheName,
      });

      console.log(contentCache.text);

      return contentCache;
    }
    // Example response
    //    Deleted Cache projects/111111111111/locations/us-central1/cachedContents/1111111111111111111

### REST


以下說明如何使用 REST，向發布者模型端點傳送 DELETE 請求，刪除與 Google Cloud 專案相關聯的脈絡快取。


使用任何請求資料之前，請先進行下列替換：

- <var class="edit" scope="PROJECT_ID" translate="no">PROJECT_ID</var>：您的[專案 ID](https://docs.cloud.google.com/resource-manager/docs/creating-managing-projects.md.txt#identifiers)。 .
- <var class="edit" scope="LOCATION" translate="no">LOCATION</var>：處理[建立脈絡快取](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/context-cache/context-cache-create.md.txt)請求的區域，也是快取內容的儲存位置。
- <var class="edit" scope="CACHE_ID" translate="no">CACHE_ID</var>：要刪除的脈絡快取 ID。建立脈絡快取時，系統會傳回脈絡快取 ID。您也可以列出 Google Cloud 專案的脈絡快取來查找脈絡快取 ID。詳情請參閱[建立脈絡快取](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/context-cache/context-cache-create.md.txt)與[列出脈絡快取](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/context-cache/context-cache-getinfo.md.txt#get-context-cache-list)。


HTTP 方法與 URL：

```
DELETE https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/cachedContents/CACHE_ID
```

如要傳送請求，請選擇下列其中一種方式：

#### curl

> [!NOTE]
> **注意：** 下列指令假設您已執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt) ，以使用者帳戶登入 `gcloud` CLI，或使用會自動為您登入 `gcloud` CLI 的 [Cloud Shell](https://docs.cloud.google.com/shell/docs.md.txt)。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt) 檢查目前使用中的帳戶。


執行下列指令：

```
curl -X DELETE \
     -H "Authorization: Bearer $(gcloud auth print-access-token)" \
     "https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/cachedContents/CACHE_ID"
```

#### PowerShell

> [!NOTE]
> **注意：** 下列指令假設您已執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt) ，以使用者帳戶登入 `gcloud` CLI。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt) 檢查目前使用中的帳戶。


執行下列指令：

```
$cred = gcloud auth print-access-token
$headers = @{ "Authorization" = "Bearer $cred" }

Invoke-WebRequest `
    -Method DELETE `
    -Headers $headers `
    -Uri "https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/cachedContents/CACHE_ID" | Select-Object -Expand Content
```

如果刪除作業成功，回應會是空的：

#### 回應

```
{ }
```

### curl 指令範例

```bash
LOCATION="us-central1"
PROJECT_ID="PROJECT_ID"
CACHE_ID="CACHE_ID"

curl \
-X DELETE \
-H "Authorization: Bearer $(gcloud auth print-access-token)" \
https://${LOCATION}-aiplatform.googleapis.com/v1/projects/${PROJECT_ID}/locations/${LOCATION}/${CACHE_ID}
```

<br />

## 後續步驟

- 了解如何[建立新的脈絡快取](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/context-cache/context-cache-create.md.txt)。
- 了解如何[取得與 Google Cloud 專案相關聯的所有脈絡快取資訊](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/context-cache/context-cache-getinfo.md.txt)。