---
title: "以 Base64 編碼圖片"
original_title: "Base64 encode images"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/tutorials/base64-encode"
lastmod: "2026-11-20T00:25:24+00:00"
---

## 以 Base64 編碼圖片

如要提出圖片生成請求，你必須以
[Base64 編碼](https://en.wikipedia.org/wiki/Base64)文字的形式傳送圖片資料。

## 使用命令列

在 gRPC 請求中，你可以直接寫入二進位資料；
不過，提出 REST 請求時使用的是 JSON。JSON
是一種文字格式，不直接支援二進位資料，因此你需要使用
[Base64](https://en.wikipedia.org/wiki/Base64) 編碼，將這類二進位資料轉換為文字。

大多數開發環境都內建原生的 `base64` 工具程式，
可將二進位資料編碼為 ASCII 文字資料。如要編碼檔案：

### Linux

使用 `base64` 命令列工具編碼檔案，並務必
使用 `-w 0` 旗標避免自動換行：

```
base64 INPUT_FILE -w 0 > OUTPUT_FILE
```

### macOS

使用 `base64` 命令列工具編碼檔案：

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

建立 JSON 請求檔案，並將 base64 編碼後的資料內嵌其中：

### JSON


```json
{
  "instances": [
    {
      "prompt": "TEXT_PROMPT",
      "image": {
        "bytes_base64_encoded": "B64_BASE_IMAGE"
      }
    }
  ]
}
```

<br />

## 使用用戶端程式庫

透過文字編輯器將二進位資料嵌入請求，既不理想也不切實際。實務上，你會在用戶端程式碼中嵌入 base64 編碼後的檔案。所有支援的程式語言都有內建的 base64 編碼機制。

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

## 以 Base64 解碼圖片

API 請求會以 base64 編碼字串的形式傳回生成或編輯後的圖片。你可以使用下列用戶端程式庫範例解碼這些資料，並在本機儲存為圖片檔案。

### Python

```python
# Import the base64 encoding library.
import base64

# Pass the base64 encoded image data to a decoding function and save image file.
def decode_image(b64_encoded_string):
   with open("b64DecodedImage.png", "wb") as fh:
     fh.write(base64.decodebytes(b64_encoded_string))
```

### Node.js

```javascript
var fs = require('fs');

// Create buffer object, specifying base64 as encoding
var buf = Buffer.from(base64str,'base64');

// Write buffer content to a file
fs.writeFile("b64DecodedImage.png", buf, function(error){
  if(error){
    throw error;
  }else{
    console.log('File created from base64 string');
    return true;
  }
});
```

### Java

```java
// Import libraries
import org.apache.commons.codec.binary.Base64;
import org.apache.commons.io.FileUtils;

// Create new file
File file = new File("./b64DecodedImage.png");
// Convert base64 encoded string to byte array
byte[] bytes = Base64.decodeBase64("base64");
// Write out file
FileUtils.writeByteArrayToFile(file, bytes);
```

### Go

    // Import packages
    import (
       "encoding/base64"
       "io"
       "os"
    )

    // Add encoded file string
    var b64 = `TWFuIGlz...Vhc3VyZS4=`

    // Decode base64-encoded string
    dec, err := base64.StdEncoding.DecodeString(b64)
    if err != nil {
        panic(err)
    }

    // Create output file
    f, err := os.Create("b64DecodedImage.png")
    if err != nil {
        panic(err)
    }
    defer f.Close()

    if _, err := f.Write(dec); err != nil {
        panic(err)
    }
    if err := f.Sync(); err != nil {
        panic(err)
    }
