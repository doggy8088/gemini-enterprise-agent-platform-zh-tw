---
title: "空間推理"
original_title: "Spatial Reasoning"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/gemini-robotics-er/spatial"
lastmod: "2026-11-20T00:25:24+00:00"
---

> [!NOTE]
> **注意：** 本頁是 [Gemini Robotics ER 2](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/gemini-robotics-er.md.txt) 文件的一部分。執行這些範例之前，請先完成[開始使用前](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/gemini-robotics-er.md.txt#before-you-begin)的設定。

Gemini Robotics ER 2 能指向物件、在影片中追蹤物件、以邊界框偵測物件，並產生移動軌跡。本頁所有範例都使用自然語言提示詞搭配 `generate_content`。

如需完整可執行的程式碼，請參閱
[Robotics cookbook](https://github.com/google-gemini/robotics-samples/blob/main/Getting%20Started/gemini_robotics_er.ipynb)。

## 指向物件

下列範例在圖片中找出特定物件，並傳回其正規化的 `[y, x]` 座標：

### Python

```python
from google import genai
from google.genai import types

PROMPT = """
          Point to no more than 10 items in the image. The label returned
          should be an identifying name for the object detected.
          The answer should follow the json format: [{"point": <point>,
          "label": <label1>}, ...]. The points are in [y, x] format
          normalized to 0-1000.
        """
client = genai.Client(
    enterprise=True,
    project="your-project-id",
    location="global",
)

# Load your image
with open("my-image.png", 'rb') as f:
    image_bytes = f.read()

image_response = client.models.generate_content(
    model="gemini-robotics-er-2-preview",
    contents=[
        types.Part.from_bytes(
            data=image_bytes,
            mime_type='image/png',
        ),
        PROMPT
    ],
    config = types.GenerateContentConfig(
        thinking_config=types.ThinkingConfig(
            thinking_level=types.ThinkingLevel.HIGH
        )
    )
)

print(image_response.text)
```

### REST

```bash
# First, ensure you have the image file locally.
# Encode the image to base64
IMAGE_BASE64=$(base64 -w 0 my-image.png)

# Set your Google Cloud project and location.
export PROJECT_ID="your-project-id"
export LOCATION="global"
export MODEL="gemini-robotics-er-2-preview"

curl -X POST \
  "https://aiplatform.googleapis.com/v1/projects/${PROJECT_ID}/locations/${LOCATION}/publishers/google/models/${MODEL}:generateContent" \
  -H "Authorization: Bearer $(gcloud auth application-default print-access-token)" \
  -H "Content-Type: application/json" \
  -d '{
    "contents": [
      {
        "parts": [
          {
            "inlineData": {
              "mimeType": "image/png",
              "data": "'"${IMAGE_BASE64}"'"
            }
          },
          {
            "text": "Point to no more than 10 items in the image. The label returned should be an identifying name for the object detected. The answer should follow the json format: [{\"point\": [y, x], \"label\": <label1>}, ...]. The points are in [y, x] format normalized to 0-1000."
          }
        ]
      }
    ],
    "generationConfig": {
      "thinkingConfig": {
        "thinkingLevel": "HIGH"
      }
    }
  }'
```

輸出會是一個 JSON 陣列，其中包含多個物件，每個物件都有一個 `point`（正規化的 `[y, x]` 座標）與一個識別該物件的 `label`。

### JSON

```json
[
  {"point": [376, 508], "label": "small banana"},
  {"point": [287, 609], "label": "larger banana"},
  {"point": [223, 303], "label": "pink starfruit"},
  {"point": [435, 172], "label": "paper bag"},
  {"point": [270, 786], "label": "green plastic bowl"},
  {"point": [488, 775], "label": "metal measuring cup"},
  {"point": [673, 580], "label": "dark blue bowl"},
  {"point": [471, 353], "label": "light blue bowl"},
  {"point": [492, 497], "label": "bread"},
  {"point": [525, 429], "label": "lime"}
]
```

下圖是這些點的顯示方式範例：

![在圖片中顯示物件各點位置的範例](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/models/gemini/gemini-robotics-er/images/point-to-object.png)

## 在影片中追蹤物件

Gemini Robotics ER 2 也能分析影片影格，隨時間追蹤物件。

### Python

```python
from google import genai
from google.genai import types

client = genai.Client(
    enterprise=True,
    project="your-project-id",
    location="global",
)

# Load your video
with open("my-video.mp4", 'rb') as f:
    video_bytes = f.read()

prompt = """
          Point to the red ball in every frame where it appears.
          The answer should follow the json format: [{"point": [y, x],
          "label": <label>}, ...]. The points are in [y, x] format
          normalized to 0-1000. Return one entry per frame that contains
          the object.
        """

image_response = client.models.generate_content(
  model="gemini-robotics-er-2-preview",
  contents=[
    types.Part.from_bytes(
      data=video_bytes,
      mime_type='video/mp4',
    ),
    prompt
  ],
  config = types.GenerateContentConfig(
      thinking_config=types.ThinkingConfig(
          thinking_level=types.ThinkingLevel.HIGH
      )
  )
)

print(image_response.text)
```

## 物件偵測與邊界框

除了點之外，您也可以提示模型傳回 2D 邊界框，為偵測到的物件提供更詳細的空間資訊。

### Python

```python
from google import genai
from google.genai import types

client = genai.Client(
    enterprise=True,
    project="your-project-id",
    location="global",
)

with open("my-image.png", 'rb') as f:
    image_bytes = f.read()

prompt = """
          Detect all objects in this image and return bounding boxes.
          The answer should follow the JSON format:
          [{"label": <label>, "y": <y_min>, "x": <x_min>,
            "y2": <y_max>, "x2": <x_max>}, ...]
          where coordinates are normalized to 0-1000.
        """

image_response = client.models.generate_content(
  model="gemini-robotics-er-2-preview",
  contents=[
    types.Part.from_bytes(
      data=image_bytes,
      mime_type='image/png',
    ),
    prompt
  ],
  config = types.GenerateContentConfig(
      thinking_config=types.ThinkingConfig(
          thinking_level=types.ThinkingLevel.LOW
      )
  )
)

print(image_response.text)
```

## 軌跡

Gemini Robotics ER 2 能產生定義軌跡的點序列，對於引導機器人移動很有用。

本範例請求一條將紅筆移到收納盒的軌跡，包括中間途經點的估計。程式碼已精簡，僅顯示提示詞。

### Python

```python
prompt = """
          Generate a trajectory for the robotic arm to pick up the red pen
          and place it in the organizer. Return a list of waypoints as JSON:
          [{"step": <int>, "point": [y, x], "action": <description>}, ...]
          where coordinates are normalized to 0-1000.
        """
```

## 為筆記型電腦騰出空間

本範例展示 Gemini Robotics ER 2 如何推理空間。提示詞要求模型找出需要移動哪個物件，才能為另一件物品騰出空間。

### Python

```python
from google import genai
from google.genai import types

client = genai.Client(
    enterprise=True,
    project="your-project-id",
    location="global",
)

# Load your image
with open('path/to/image-with-objects.jpg', 'rb') as f:
    image_bytes = f.read()

prompt = """
          Point to the object that I need to remove to make room for my laptop
          The answer should follow the JSON format: [{"point": <point>,
          "label": <label1>}, ...]. The points are in [y, x] format normalized to 0-1000.
        """

image_response = client.models.generate_content(
  model="gemini-robotics-er-2-preview",
  contents=[
    types.Part.from_bytes(
      data=image_bytes,
      mime_type='image/jpeg',
    ),
    prompt
  ],
  config = types.GenerateContentConfig(
      thinking_config=types.ThinkingConfig(
          thinking_level=types.ThinkingLevel.HIGH
      )
  )
)

print(image_response.text)
```

回應包含能回答使用者問題之物件的 2D 座標，在本例中即為應移開以便為筆記型電腦騰出空間的物件。

```json
[
  {"point": [672, 301], "label": "The object that I need to remove to make room for my laptop"}
]
```

![顯示哪個物件需要移開以便容納另一個物件的範例](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/models/gemini/gemini-robotics-er/images/spatial-reasoning.png)

## 打包午餐

模型也能為多步驟任務提供指示，並為每個步驟指向相關物件。本範例展示模型如何規劃一系列打包午餐袋的步驟。

### Python

```python
from google import genai
from google.genai import types

client = genai.Client(
    enterprise=True,
    project="your-project-id",
    location="global",
)

# Load your image and set up your prompt
with open('path/to/image-of-lunch.jpg', 'rb') as f:
    image_bytes = f.read()

prompt = """
          Explain how to pack the lunch box and lunch bag. Point to each
          object that you refer to. Each point should be in the format:
          [{"point": [y, x], "label": }], where the coordinates are
          normalized between 0-1000.
        """

image_response = client.models.generate_content(
  model="gemini-robotics-er-2-preview",
  contents=[
    types.Part.from_bytes(
      data=image_bytes,
      mime_type='image/jpeg',
    ),
    prompt
  ],
  config = types.GenerateContentConfig(
      thinking_config=types.ThinkingConfig(
          thinking_level=types.ThinkingLevel.HIGH
      )
  )
)

print(image_response.text)
```

此提示詞的回應是一組逐步指示，說明如何根據輸入圖片打包午餐袋。

**輸入圖片**

![午餐盒與要放入其中物品的圖片](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/models/gemini/gemini-robotics-er/images/packing-lunch.png)

**模型輸出**

    Based on the image, here is a plan to pack the lunch box and lunch bag:

    1.  **Pack the fruit into the lunch box.** Place the apple, banana, red grapes, and green grapes into the blue lunch box.
    2.  **Add the spoon to the lunch box.** Put the blue spoon inside the lunch box as well.
    3.  **Close the lunch box.** Secure the lid on the blue lunch box.
    4.  **Place the lunch box inside the lunch bag.** Put the closed blue lunch box into the brown lunch bag.
    5.  **Pack the remaining items into the lunch bag.** Place the blue snack bar and the brown snack bar into the brown lunch bag.

    Here is the list of objects and their locations:
    *   [{"point": [899, 440], "label": "apple"}]
    *   [{"point": [814, 363], "label": "banana"}]
    *   [{"point": [727, 470], "label": "red grapes"}]
    *   [{"point": [675, 608], "label": "green grapes"}]
    *   [{"point": [706, 529], "label": "blue lunch box"}]
    *   [{"point": [864, 517], "label": "blue spoon"}]
    *   [{"point": [499, 401], "label": "blue snack bar"}]
    *   [{"point": [614, 705], "label": "brown snack bar"}]
    *   [{"point": [448, 501], "label": "brown lunch bag"}]

## 後續步驟

如需進一步瞭解 Gemini Robotics ER 2，請參閱下列資源：

- [代理能力](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/gemini-robotics-er/agentic.md.txt)：程式碼執行、儀器讀取與圖片標註。
- [任務編排](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/gemini-robotics-er/orchestration.md.txt)：使用自訂機器人 API 的長程任務。
- [影片理解](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/gemini-robotics-er/video-understanding.md.txt)：時刻尋找與進度分類。
- [Gemini Robotics ER 2 總覽](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/gemini-robotics-er.md.txt)：功能與快速入門。
- [Gemini Robotics ER 2 模型資訊](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/robotics-er-2.md.txt)：技術規格、token 限制與支援的功能。
