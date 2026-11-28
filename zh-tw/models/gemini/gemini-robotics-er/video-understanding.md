---
title: "影片理解"
original_title: "Video Understanding"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/gemini-robotics-er/video-understanding"
lastmod: "2026-11-20T00:25:24+00:00"
---

> [!NOTE]
> **注意：** 本頁是 [Gemini Robotics ER 2](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/gemini-robotics-er.md.txt) 文件的一部分。執行這些範例之前，請先完成[開始使用前](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/gemini-robotics-er.md.txt#before-you-begin)的設定。

> [!NOTE]
> **注意：** 影片理解需要 Gemini Robotics ER 2（`gemini-robotics-er-2-preview`）。

Gemini Robotics ER 2 能利用兩項功能，從連續影片串流追蹤任務進度：

- 時刻尋找：找出關鍵事件發生的精確時間戳記。
- 進度分類：將每段影片指派至五個完成度區間之一（0--20%、20--40%、40--60%、60--80%、80--100%）。

## 時刻尋找

時刻尋找能找出關鍵事件發生的確切影片影格——例如杯子裝滿或繩結打好的時刻。機器人利用這項功能驗證是否成功、安排步驟順序並觸發修正。

下列範例提示詞要求模型在影片中找出指定任務的完成時刻：

### Python

```python
from google import genai
from google.genai import types

client = genai.Client(
    enterprise=True,
    project="your-project-id",
    location="global",
)

with open("task_video.mp4", "rb") as f:
    video_bytes = f.read()

prompt = """
At what timestamp (in seconds) does the task reach successful completion?
Return a JSON object: {"completion_time_seconds": <float>}.
If the task is not completed, return {"completion_time_seconds": null}.
"""

response = client.models.generate_content(
    model="gemini-robotics-er-2-preview",
    contents=[
        types.Part.from_bytes(data=video_bytes, mime_type="video/mp4"),
        prompt,
    ],
)

print(response.text)
```

下圖顯示時刻尋找影片的範例影格，模型找出了任務完成的時間戳記：

![顯示時刻尋找輸出與時間戳記疊加層的範例影片影格](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/models/gemini/gemini-robotics-er/images/video-moment-finding.png)

## 進度分類

進度分類將影片指派至五個完成度區間之一：0--20%、20--40%、40--60%、60--80% 或 80--100%。這讓機器人即時掌握狀況，能調整動作或重試失敗的步驟，而不必重新啟動整個工作流程。

下列範例提示詞要求模型根據影片分類目前的進度等級：

### Python

```python
from google import genai
from google.genai import types

client = genai.Client(
    enterprise=True,
    project="your-project-id",
    location="global",
)

with open("task_video.mp4", "rb") as f:
    video_bytes = f.read()

prompt = """
Watch this video and classify the task progress level at the final frame.
Return a JSON object with the progress bracket:
{"progress_level": "0-20" | "20-40" | "40-60" | "60-80" | "80-100"}.
"""

response = client.models.generate_content(
    model="gemini-robotics-er-2-preview",
    contents=[
        types.Part.from_bytes(data=video_bytes, mime_type="video/mp4"),
        prompt,
    ],
)

print(response.text)
```

下圖顯示進度分類影片的範例影格，模型指派了進度區間：

![顯示進度分類輸出與進度區間標籤的範例影片影格](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/models/gemini/gemini-robotics-er/images/video-progress-classification.png)

## 完整範例

如需包含多步驟任務追蹤的完整可執行範例，請參閱
[Robotics cookbook](https://github.com/google-gemini/robotics-samples/blob/main/Getting%20Started/gemini_robotics_er.ipynb)。

## 後續步驟

如需進一步瞭解 Gemini Robotics ER 2，請參閱下列資源：

- [任務編排](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/gemini-robotics-er/orchestration.md.txt)：結合空間推理的長程任務。
- [空間推理](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/gemini-robotics-er/spatial.md.txt)：指向、追蹤與邊界框範例。
- [Gemini Robotics ER 2 總覽](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/gemini-robotics-er.md.txt)：功能與快速入門。
- [Gemini Robotics ER 2 模型資訊](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/robotics-er-2.md.txt)：技術規格、token 限制與支援的功能。
