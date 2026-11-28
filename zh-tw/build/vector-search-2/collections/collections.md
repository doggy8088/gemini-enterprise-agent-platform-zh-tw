---
title: "Collections"
original_title: "Collections"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/collections/collections"
lastmod: "2026-11-20T00:25:30+00:00"
---

在 Agent Retrieval（前身為 Vector Search 2.0）中，*Collections* 用於儲存相關的 Data Objects。
它們提供單一事實來源，您可以透過查詢來確定其中
Data Objects 的確切狀態。

## Collection Schema

建立 Collection 時，您必須提供下列
[JSON schemas](https://json-schema.org/)：

- data schema（資料架構），提供由使用者定義的資料結構。

- vector schema（向量架構），定義並設定 Data Objects 的向量
  欄位。

這兩者合稱為 *Collection Schema*。

> [!NOTE]
> **注意：** Schema 必須遵循 JSON Schema draft-07 規格。   
>
> 為了確保資料完整性與高速效能，系統會強制執行嚴格的架構驗證政策。當您為 Collection 定義 JSON schema 時，無論您在架構中如何定義，`additionalProperties` 關鍵字一律視為 `false`。

## 建立 Collection

下列範例示範如何建立 ID 為
`COLLECTION_ID` 的 Collection，同時指定 data schema 與 vector schema。

### REST


使用任何請求資料之前，
請進行下列替換：

- <var translate="no">COLLECTION_ID</var>: Collection 的 ID。
- <var translate="no">LOCATION</var>: 您使用 Agent Platform 的區域。
- <var translate="no">PROJECT_ID</var>: 您的 Google Cloud [專案 ID](https://docs.cloud.google.com/resource-manager/docs/creating-managing-projects.md.txt#identifying_projects)。


HTTP 方法與 URL：

```
POST https://vectorsearch.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/collections?collection_id=COLLECTION_ID
```


請求 JSON 主體：

```
{
  "data_schema": {
    "type": "object",
    "properties": {
      "year": {
        "type": "number"
      },
      "genre": {
        "type": "string"
      },
      "director": {
        "type": "string"
      },
      "title": {
        "type": "string"
      }
    }
  },
  "vector_schema": {
    "plot_embedding": {
      "dense_vector": {
        "dimensions": 3
      }
    },
    "soundtrack_embedding": {
      "dense_vector": {
        "dimensions": 5
      }
    },
    "genre_embedding": {
      "dense_vector": {
        "dimensions": 4
      }
    },
    "sparse_embedding": {
      "sparse_vector": {}
    }
  },
  "labels": {
    "fookey": "barvalue"
  }
}
```

如要傳送請求，請展開下列其中一個選項：

#### curl (Linux, macOS, or Cloud Shell)

> [!NOTE]
> **注意：** 下列指令假設您已透過執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt) 以使用者帳戶登入 `gcloud` CLI，或使用會自動為您登入 `gcloud` CLI 的 [Cloud Shell](https://docs.cloud.google.com/shell/docs.md.txt)。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt) 來查看目前使用中的帳戶。


將請求主體儲存在名為 `request.json` 的檔案中，
並執行下列指令：

```
curl -X POST \
     -H "Authorization: Bearer $(gcloud auth print-access-token)" \
     -H "Content-Type: application/json; charset=utf-8" \
     -d @request.json \
     "https://vectorsearch.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/collections?collection_id=COLLECTION_ID"
```

#### PowerShell (Windows)

> [!NOTE]
> **注意：** 下列指令假設您已透過執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt) 以使用者帳戶登入 `gcloud` CLI。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt) 來查看目前使用中的帳戶。


將請求主體儲存在名為 `request.json` 的檔案中，
並執行下列指令：

```
$cred = gcloud auth print-access-token
$headers = @{ "Authorization" = "Bearer $cred" }

Invoke-WebRequest `
    -Method POST `
    -Headers $headers `
    -ContentType: "application/json; charset=utf-8" `
    -InFile request.json `
    -Uri "https://vectorsearch.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/collections?collection_id=COLLECTION_ID" | Select-Object -Expand Content
```

您應該會收到類似下列的 JSON 回應：

```
{
  "name": "projects/PROJECT_ID/locations/LOCATION/operations/OPERATION_ID",
  "metadata": {
    "@type": "type.googleapis.com/google.cloud.vectorsearch.v1.OperationMetadata",
    "createTime": "2026-01-23T17:17:29.687753204Z",
    "target": "projects/PROJECT_ID/locations/LOCATION/collections/COLLECTION_ID",
    "verb": "create",
    "requestedCancellation": false,
    "apiVersion": "v1"
  },
  "done": false
}
```

<br />

### gcloud


使用下列任何指令資料之前，
請進行下列替換：

- <var translate="no">DATA_SCHEMA_FILE</var>：data objects 資料部分 JSON schema 檔案的本機路徑。

  檔案內容範例：

  ```json
  {
    "type": "object",
    "properties": {
      "year": { "type": "number" },
      "genre": { "type": "string" },
      "director": { "type": "string" },
      "title": { "type": "string" }
    }
  }
  ```
- <var translate="no">VECTOR_SCHEMA_FILE</var>：向量欄位 JSON schema 檔案的本機路徑。

  檔案內容範例：

  ```json
  {
    "plot_embedding": {
      "denseVector": { "dimensions": 3 }
    },
    "soundtrack_embedding": {
      "denseVector": { "dimensions": 5 }
    },
    "genre_embedding": {
      "denseVector": { "dimensions": 4 }
    },
    "sparse_embedding": {
      "sparseVector": {}
    }
  }
  ```
- <var translate="no">COLLECTION_ID</var>: Collection 的 ID。
- <var translate="no">LOCATION</var>: 您使用 Agent Platform 的區域。
- <var translate="no">PROJECT_ID</var>: 您的 Google Cloud [專案 ID](https://docs.cloud.google.com/resource-manager/docs/creating-managing-projects.md.txt#identifying_projects)。


執行下列

指令：

#### Linux, macOS, or Cloud Shell

> [!NOTE]
> **注意：** 請確認您已執行 [gcloud init](https://docs.cloud.google.com/sdk/gcloud/reference/init)，或執行 [gcloud auth login](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt) 與 [gcloud config set project](https://docs.cloud.google.com/sdk/gcloud/reference/config/set.md.txt)，完成 Google Cloud CLI 的驗證與專案初始化。

```bash
gcloud vector-search collections create COLLECTION_ID \
  --data-schema=DATA_SCHEMA_FILE \
  --vector-schema=VECTOR_SCHEMA_FILE \
  --labels=fookey=barvalue \
  --location=LOCATION \
  --project=PROJECT_ID
```

#### Windows (PowerShell)

> [!NOTE]
> **注意：** 請確認您已執行 [gcloud init](https://docs.cloud.google.com/sdk/gcloud/reference/init)，或執行 [gcloud auth login](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt) 與 [gcloud config set project](https://docs.cloud.google.com/sdk/gcloud/reference/config/set.md.txt)，完成 Google Cloud CLI 的驗證與專案初始化。

```bash
gcloud vector-search collections create COLLECTION_ID `
  --data-schema=DATA_SCHEMA_FILE `
  --vector-schema=VECTOR_SCHEMA_FILE `
  --labels=fookey=barvalue `
  --location=LOCATION `
  --project=PROJECT_ID
```

#### Windows (cmd.exe)

> [!NOTE]
> **注意：** 請確認您已執行 [gcloud init](https://docs.cloud.google.com/sdk/gcloud/reference/init)，或執行 [gcloud auth login](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt) 與 [gcloud config set project](https://docs.cloud.google.com/sdk/gcloud/reference/config/set.md.txt)，完成 Google Cloud CLI 的驗證與專案初始化。

```bash
gcloud vector-search collections create COLLECTION_ID ^
  --data-schema=DATA_SCHEMA_FILE ^
  --vector-schema=VECTOR_SCHEMA_FILE ^
  --labels=fookey=barvalue ^
  --location=LOCATION ^
  --project=PROJECT_ID
```

您應該會收到類似下列的回應：

```
Created collection [COLLECTION_ID].
```

<br />

### Python

```python
from google.cloud import vectorsearch_v1

# Create the client
vector_search_service_client = vectorsearch_v1.VectorSearchServiceClient()

# The JSON schema for the data
data_schema = {
    "type": "object",
    "properties": {
        "year": {"type": "number"},
        "genre": {"type": "string"},
        "director": {"type": "string"},
        "title": {"type": "string"},
    },
}

# The JSON schema for the vector
vector_schema = {
    "plot_embedding": {"dense_vector": {"dimensions": 3}},
    "soundtrack_embedding": {"dense_vector": {"dimensions": 5}},
    "genre_embedding": {"dense_vector": {"dimensions": 4}},
    "sparse_embedding": {"sparse_vector": {}},
}

collection = vectorsearch_v1.Collection(
    data_schema=data_schema,
    vector_schema=vector_schema,
)
request = vectorsearch_v1.CreateCollectionRequest(
    parent="projects/PROJECT_ID/locations/LOCATION",
    collection_id="COLLECTION_ID",
    collection=collection,
)

# Create the collection
operation = vector_search_service_client.create_collection(request=request)
operation.result()
```

在此範例中，請求的 `collection_id` 設定為 `COLLECTION_ID`，且
請求主體包含下列內容：

1. `data_schema`：指定 Data Object 的結構。

2. `vector_schema`：設定並定義向量欄位。

架構中的所有欄位都必須明確定義。JSON schema 選項
`additionalProperties` 不受支援。

> [!NOTE]
> **注意：** 在 Preview 期間，當您使用自動嵌入（auto-embeddings）時，呼叫 Gemini Enterprise Agent Platform 嵌入服務將會收費。

## 取得 Collection

下列範例示範如何取得 ID 為 `COLLECTION_ID` 的現有
Collection 參照。

### REST


使用任何請求資料之前，
請進行下列替換：

- <var translate="no">COLLECTION_ID</var>: Collection 的 ID。
- <var translate="no">LOCATION</var>: 您使用 Agent Platform 的區域。
- <var translate="no">PROJECT_ID</var>: 您的 Google Cloud [專案 ID](https://docs.cloud.google.com/resource-manager/docs/creating-managing-projects.md.txt#identifying_projects)。


HTTP 方法與 URL：

```
GET https://vectorsearch.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/collections/COLLECTION_ID
```


請求 JSON 主體：

```
{
  "data_schema": {
    "type": "object",
    "properties": {
      "year": {
        "type": "number"
      },
      "genre": {
        "type": "string"
      },
      "director": {
        "type": "string"
      },
      "title": {
        "type": "string"
      }
    }
  },
  "vector_schema": {
    "plot_embedding": {
      "dense_vector": {
        "dimensions": 3
      }
    },
    "soundtrack_embedding": {
      "dense_vector": {
        "dimensions": 5
      }
    },
    "genre_embedding": {
      "dense_vector": {
        "dimensions": 4
      }
    },
    "sparse_embedding": {
      "sparse_vector": {}
    }
  },
  "labels": {
    "fookey": "barvalue"
  }
}
```

如要傳送請求，請展開下列其中一個選項：

#### curl (Linux, macOS, or Cloud Shell)

> [!NOTE]
> **注意：** 下列指令假設您已透過執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt) 以使用者帳戶登入 `gcloud` CLI，或使用會自動為您登入 `gcloud` CLI 的 [Cloud Shell](https://docs.cloud.google.com/shell/docs.md.txt)。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt) 來查看目前使用中的帳戶。


將請求主體儲存在名為 `request.json` 的檔案中，
並執行下列指令：

```
curl -X GET \
     -H "Authorization: Bearer $(gcloud auth print-access-token)" \
     -H "Content-Type: application/json; charset=utf-8" \
     -d @request.json \
     "https://vectorsearch.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/collections/COLLECTION_ID"
```

#### PowerShell (Windows)

> [!NOTE]
> **注意：** 下列指令假設您已透過執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt) 以使用者帳戶登入 `gcloud` CLI。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt) 來查看目前使用中的帳戶。


將請求主體儲存在名為 `request.json` 的檔案中，
並執行下列指令：

```
$cred = gcloud auth print-access-token
$headers = @{ "Authorization" = "Bearer $cred" }

Invoke-WebRequest `
    -Method GET `
    -Headers $headers `
    -ContentType: "application/json; charset=utf-8" `
    -InFile request.json `
    -Uri "https://vectorsearch.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/collections/COLLECTION_ID" | Select-Object -Expand Content
```

您應該會收到類似下列的 JSON 回應：

```
{
  "name": "projects/PROJECT_ID/locations/LOCATION/collections/COLLECTION_ID",
  "createTime": "2026-01-23T17:17:29.681218929Z",
  "updateTime": "2026-01-23T17:17:30.402200642Z",
  "labels": {
    "fookey": "barvalue"
  },
  "vectorSchema": {
    "genre_embedding": {
      "denseVector": {
        "dimensions": 4
      }
    },
    "sparse_embedding": {
      "sparseVector": {}
    },
    "plot_embedding": {
      "denseVector": {
        "dimensions": 3
      }
    },
    "soundtrack_embedding": {
      "denseVector": {
        "dimensions": 5
      }
    }
  },
  "dataSchema": {
    "type": "object",
    "properties": {
      "title": {
        "type": "string"
      },
      "year": {
        "type": "number"
      },
      "genre": {
        "type": "string"
      },
      "director": {
        "type": "string"
      }
    }
  }
}
```

<br />

### gcloud


使用下列任何指令資料之前，
請進行下列替換：

- <var translate="no">COLLECTION_ID</var>: Collection 的 ID。
- <var translate="no">LOCATION</var>: 您使用 Agent Platform 的區域。
- <var translate="no">PROJECT_ID</var>: 您的 Google Cloud [專案 ID](https://docs.cloud.google.com/resource-manager/docs/creating-managing-projects.md.txt#identifying_projects)。


執行下列

指令：

#### Linux, macOS, or Cloud Shell

```bash
gcloud vector-search collections describe COLLECTION_ID \
--location=LOCATION \
--project=PROJECT_ID
```

#### Windows (PowerShell)

```bash
gcloud vector-search collections describe COLLECTION_ID `
--location=LOCATION `
--project=PROJECT_ID
```

#### Windows (cmd.exe)

```bash
gcloud vector-search collections describe COLLECTION_ID ^
--location=LOCATION ^
--project=PROJECT_ID
```

您應該會收到類似下列的回應：

```
createTime: '2026-01-23T17:17:29.681218929Z'
dataSchema:
  properties:
    director:
      type: string
    genre:
      type: string
    title:
      type: string
    year:
      type: number
  type: object
labels:
  fookey: barvalue
name: projects/PROJECT_ID/locations/LOCATION/collections/COLLECTION_ID
updateTime: '2026-01-23T17:17:30.402200642Z'
vectorSchema:
  genre_embedding:
    denseVector:
      dimensions: 4
  plot_embedding:
    denseVector:
      dimensions: 3
  soundtrack_embedding:
    denseVector:
      dimensions: 5
  sparse_embedding:
    sparseVector: {}
```

<br />

### Python

```python
from google.cloud import vectorsearch_v1

# Create the client
vector_search_service_client = vectorsearch_v1.VectorSearchServiceClient()

# Initialize request
request = vectorsearch_v1.GetCollectionRequest(
    name="projects/PROJECT_ID/locations/LOCATION/collections/COLLECTION_ID",
)

# Make the request
response = vector_search_service_client.get_collection(request=request)

# Handle the response
print(response)
```

## 列出 Collections

下列範例示範如何擷取現有
Collections 的清單。

### REST


使用任何請求資料之前，
請進行下列替換：

- <var translate="no">LOCATION</var>: 您使用 Agent Platform 的區域。
- <var translate="no">PROJECT_ID</var>: 您的 Google Cloud [專案 ID](https://docs.cloud.google.com/resource-manager/docs/creating-managing-projects.md.txt#identifying_projects)。


HTTP 方法與 URL：

```
GET https://vectorsearch.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/collections
```

如要傳送請求，請展開下列其中一個選項：

#### curl (Linux, macOS, or Cloud Shell)

> [!NOTE]
> **注意：** 下列指令假設您已透過執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt) 以使用者帳戶登入 `gcloud` CLI，或使用會自動為您登入 `gcloud` CLI 的 [Cloud Shell](https://docs.cloud.google.com/shell/docs.md.txt)。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt) 來查看目前使用中的帳戶。


執行下列指令：

```
curl -X GET \
     -H "Authorization: Bearer $(gcloud auth print-access-token)" \
     "https://vectorsearch.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/collections"
```

#### PowerShell (Windows)

> [!NOTE]
> **注意：** 下列指令假設您已透過執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt) 以使用者帳戶登入 `gcloud` CLI。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt) 來查看目前使用中的帳戶。


執行下列指令：

```
$cred = gcloud auth print-access-token
$headers = @{ "Authorization" = "Bearer $cred" }

Invoke-WebRequest `
    -Method GET `
    -Headers $headers `
    -Uri "https://vectorsearch.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/collections" | Select-Object -Expand Content
```

您應該會收到類似下列的 JSON 回應：

```
{
  "collections": [
    {
      "name": "projects/PROJECT_ID/locations/LOCATION/collections/COLLECTION_ID",
      "createTime": "2026-01-23T17:17:29.681218929Z",
      "updateTime": "2026-01-23T17:17:30.402200642Z",
      "labels": {
        "fookey": "barvalue"
      },
      "vectorSchema": {
        "genre_embedding": {
          "denseVector": {
            "dimensions": 4
          }
        },
        "sparse_embedding": {
          "sparseVector": {}
        },
        "plot_embedding": {
          "denseVector": {
            "dimensions": 3
          }
        },
        "soundtrack_embedding": {
          "denseVector": {
            "dimensions": 5
          }
        }
      },
      "dataSchema": {
        "type": "object",
        "properties": {
          "year": {
            "type": "number"
          },
          "genre": {
            "type": "string"
          },
          "director": {
            "type": "string"
          },
          "title": {
            "type": "string"
          }
        }
      }
    }
  ]
}
```

<br />

### gcloud


使用下列任何指令資料之前，
請進行下列替換：

- <var translate="no">LOCATION</var>: 您使用 Agent Platform 的區域。
- <var translate="no">PROJECT_ID</var>: 您的 Google Cloud [專案 ID](https://docs.cloud.google.com/resource-manager/docs/creating-managing-projects.md.txt#identifying_projects)。


執行下列

指令：

#### Linux, macOS, or Cloud Shell

```bash
gcloud vector-search collections list \
--location=LOCATION \
--project=PROJECT_ID
```

#### Windows (PowerShell)

```bash
gcloud vector-search collections list `
--location=LOCATION `
--project=PROJECT_ID
```

#### Windows (cmd.exe)

```bash
gcloud vector-search collections list ^
--location=LOCATION ^
--project=PROJECT_ID
```

您應該會收到類似下列的回應：

```
---
createTime: '2026-01-23T17:17:29.681218929Z'
dataSchema:
  properties:
    director:
      type: string
    genre:
      type: string
    title:
      type: string
    year:
      type: number
  type: object
labels:
  fookey: barvalue
name: projects/PROJECT_ID/locations/LOCATION/collections/COLLECTION_ID
updateTime: '2026-01-23T17:17:30.402200642Z'
vectorSchema:
  genre_embedding:
    denseVector:
      dimensions: 4
  plot_embedding:
    denseVector:
      dimensions: 3
  soundtrack_embedding:
    denseVector:
      dimensions: 5
  sparse_embedding:
    sparseVector: {}
```

<br />

### Python

```python
from google.cloud import vectorsearch_v1

# Create the client
vector_search_service_client = vectorsearch_v1.VectorSearchServiceClient()

# Initialize request argument
request = vectorsearch_v1.ListCollectionsRequest(
    parent="projects/PROJECT_ID/locations/LOCATION",
)

# Make the request
page_result = vector_search_service_client.list_collections(request=request)

# Handle the response
for response in page_result:
    print(response)
```

## 更新 Collection

`UpdateCollection` 方法可讓您修改現有的 Collection 資源。
您可以透過 `update_mask` 控制要更新哪些欄位。如果您未
提供更新遮罩，更新請求中出現的任何欄位都會覆寫
Collection 中對應的欄位。

更新遮罩中指定的欄位是相對於 Collection 資源的路徑。如要
以請求中提供的資源完全取代整個 Collection 資源，
請使用 `*` 作為更新遮罩。

您可以更新下列欄位：

- `display_name`
- `description`
- `labels`
- `data_schema`
- `vector_schema`

您可以對 `data_schema` 與 `vector_schema` 進行下列更新：

- 新增欄位。
- 從 `vector_schema` 元素中移除 `vertex_embedding_config` 欄位。其他所有欄位都無法移除。
- 在 `update__mask` 中指定子欄位路徑，以更新 `data_schema`
  與 `vector_schema` 中的巢狀成員。例如：

  - `data_schema.properties.new_field`
  - `vector_schema.my_vector_field`

## 刪除 Collection

下列範例示範如何刪除 ID 為 `COLLECTION_ID` 的現有 Collection。

### REST


使用任何請求資料之前，
請進行下列替換：

- <var translate="no">COLLECTION_ID</var>: Collection 的 ID。
- <var translate="no">LOCATION</var>: 您使用 Agent Platform 的區域。
- <var translate="no">PROJECT_ID</var>: 您的 Google Cloud [專案 ID](https://docs.cloud.google.com/resource-manager/docs/creating-managing-projects.md.txt#identifying_projects)。


HTTP 方法與 URL：

```
DELETE https://vectorsearch.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/collections/COLLECTION_ID
```

如要傳送請求，請展開下列其中一個選項：

#### curl (Linux, macOS, or Cloud Shell)

> [!NOTE]
> **注意：** 下列指令假設您已透過執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt) 以使用者帳戶登入 `gcloud` CLI，或使用會自動為您登入 `gcloud` CLI 的 [Cloud Shell](https://docs.cloud.google.com/shell/docs.md.txt)。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt) 來查看目前使用中的帳戶。


執行下列指令：

```
curl -X DELETE \
     -H "Authorization: Bearer $(gcloud auth print-access-token)" \
     "https://vectorsearch.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/collections/COLLECTION_ID"
```

#### PowerShell (Windows)

> [!NOTE]
> **注意：** 下列指令假設您已透過執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt) 以使用者帳戶登入 `gcloud` CLI。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt) 來查看目前使用中的帳戶。


執行下列指令：

```
$cred = gcloud auth print-access-token
$headers = @{ "Authorization" = "Bearer $cred" }

Invoke-WebRequest `
    -Method DELETE `
    -Headers $headers `
    -Uri "https://vectorsearch.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/collections/COLLECTION_ID" | Select-Object -Expand Content
```

您應該會收到類似下列的 JSON 回應：

```
{
  "name": "projects/PROJECT_ID/locations/LOCATION/operations/operation-1769280311389-64926ac77ed08-661d4521-c7d3036c",
  "metadata": {
    "@type": "type.googleapis.com/google.cloud.vectorsearch.v1.OperationMetadata",
    "createTime": "2026-01-24T18:45:11.402619681Z",
    "target": "projects/PROJECT_ID/locations/LOCATION/collections/COLLECTION_ID",
    "verb": "delete",
    "requestedCancellation": false,
    "apiVersion": "v1"
  },
  "done": false
}
```

<br />

### gcloud


使用下列任何指令資料之前，
請進行下列替換：

- <var translate="no">COLLECTION_ID</var>: Collection 的 ID。
- <var translate="no">LOCATION</var>: 您使用 Agent Platform 的區域。
- <var translate="no">PROJECT_ID</var>: 您的 Google Cloud [專案 ID](https://docs.cloud.google.com/resource-manager/docs/creating-managing-projects.md.txt#identifying_projects)。


執行下列

指令：

#### Linux, macOS, or Cloud Shell

```bash
gcloud vector-search collections delete COLLECTION_ID \
--location=LOCATION \
--project=PROJECT_ID
```

#### Windows (PowerShell)

```bash
gcloud vector-search collections delete COLLECTION_ID `
--location=LOCATION `
--project=PROJECT_ID
```

#### Windows (cmd.exe)

```bash
gcloud vector-search collections delete COLLECTION_ID ^
--location=LOCATION ^
--project=PROJECT_ID
```

您應該會收到類似下列的回應：

```
Deleted collection [COLLECTION_ID].
```

<br />

### Python

```python
from google.cloud import vectorsearch_v1

# Create the client
vector_search_service_client = vectorsearch_v1.VectorSearchServiceClient()

# Initialize request
request = vectorsearch_v1.DeleteCollectionRequest(
    name="projects/PROJECT_ID/locations/LOCATION/collections/COLLECTION_ID",
)

# Make the request
operation = vector_search_service_client.delete_collection(request=request)
operation.result()
```

## 後續步驟

- 瞭解如何設定 [index](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/indexes/indexes.md.txt)。

- 瞭解如何[建立 Data Objects](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/data-objects/data-objects.md.txt#creating_a_data_object)
  並加入 Collection，或[從 Cloud Storage 匯入資料](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/migration-from-vs-1_0.md.txt)。

- 查看如何[查詢](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/query-search/query.md.txt)與[搜尋](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/query-search/search.md.txt)
  Data Objects。