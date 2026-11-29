---
title: "Base64"
original_title: "Base64"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/base64"
lastmod: "2026-11-20T00:25:24+00:00"
---

您可以將圖片資料以 Base64 編碼文字的形式傳送給 Agent Platform API，藉此為預測提供圖片資料。

## 使用指令列

在 gRPC 請求中，您可以直接寫入二進位資料；不過，發出 REST 請求時使用的是 JSON。JSON 是一種文字格式，不直接支援二進位資料，因此您需要使用 [Base64](https://en.wikipedia.org/wiki/Base64) 編碼，將這類二進位資料轉換為文字。

大多數開發環境都含有原生的 `base64` 公用程式，可將二進位資料編碼為 ASCII 文字資料。如要編碼檔案：

### Linux

使用 `base64` 指令列工具編碼檔案，並務必使用 `-w 0` 旗標避免換行：

```
base64 INPUT_FILE -w 0 > OUTPUT_FILE
```

### macOS

使用 `base64` 指令列工具編碼檔案：

```
base64 -i INPUT_FILE -o OUTPUT_FILE
```

### Windows

使用 `Base64.exe` 工具編碼檔案：

```
Base64.exe -e INPUT_FILE > OUTPUT_FILE
```

### PowerShell

使用 `Convert.ToBase64String` 方法編碼檔案：

```
[Convert]::ToBase64String([IO.File]::ReadAllBytes("./INPUT_FILE")) > OUTPUT_FILE
```

建立 JSON 請求檔案，並將 base64 編碼資料內嵌其中：

### JSON


```json
{
  "instances": [
    {
      "content": "BASE64_ENCODED_DATA"
    }
  ],
  "parameters": {
    "confidenceThreshold": DECIMAL,
    "maxPredictions": INTEGER
  }
}
```

<br />

## 使用用戶端程式庫

透過文字編輯器將二進位資料嵌入請求中，既不理想也不切實際。實務上，您會在用戶端程式碼中嵌入 base64 編碼檔案。所有支援的程式語言都有內建機制可對內容進行 base64 編碼。

### Python

```python
# Import the base64 encoding library.
import base64

# Pass the image data to an encoding function.
def encode_image(image):
    with open(image, "rb") as image_file:
        encoded_string = base64.b64encode(image_file.read())
    return encoded_string
```

### Node.js

```javascript
// Read the file into memory.
var fs = require('fs');
var imageFile = fs.readFileSync('/path/to/file');

// Convert the image data to a Buffer and base64 encode it.
var encoded = Buffer.from(imageFile).toString('base64');
```

### Java

```java
// Import the Base64 encoding library.
import org.apache.commons.codec.binary.Base64;

// Encode the image.
String encodedString = Base64.getEncoder().encodeToString(imageFile.getBytes());
```

### Go

```go
import (
    "bufio"
    "encoding/base64"
    "io"
    "os"
)

// Open image file.
f, _ := os.Open("image.jpg")

// Read entire image into byte slice.
reader := bufio.NewReader(f)
content, _ := io.ReadAll(reader)

// Encode image as base64.
base64.StdEncoding.EncodeToString(content)
```
