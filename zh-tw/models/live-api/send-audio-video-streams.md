---
title: "傳送音訊與視訊串流"
original_title: "Send audio video streams"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/live-api/send-audio-video-streams"
lastmod: "2026-11-20T00:25:38+00:00"
---

本文件說明如何將音訊與視訊串流傳送至 Gemini Live API，與 Gemini 模型進行即時雙向通訊。瞭解如何設定並傳輸音訊與視訊資料，打造動態且具互動性的應用程式。

## 傳送音訊串流

實作即時音訊必須嚴格遵守取樣率規格，並謹慎管理緩衝區，才能確保低延遲與自然的中斷體驗。

Gemini Live API 支援下列音訊格式：

- **輸入音訊**：原始 16 位元 PCM 音訊，16 kHz，小端序（little-endian）
- **輸出音訊**：原始 16 位元 PCM 音訊，24 kHz，小端序（little-endian）

下列程式碼範例示範如何傳送串流音訊資料：

```python
import asyncio
# Assumes session is an active Live API session
# and chunk_data contains bytes of raw 16-bit PCM audio at 16 kHz.
from google.genai import types
# Send audio input data in chunks
await session.send_realtime_input(
    audio=types.Blob(data=chunk_data, mime_type="audio/pcm;rate=16000")
)
```

用戶端必須維護播放緩衝區。伺服器會在 `server_content` 訊息中以區塊形式串流音訊。用戶端負責解碼、緩衝並播放這些資料。

下列程式碼範例示範如何處理串流音訊資料：

```python
import asyncio
# Assumes session is an active Live API session
# and audio_queue is an asyncio.Queue for buffering audio for playback.
import numpy as np

async for msg in session.receive():
    server_content = msg.server_content
    if server_content:
        # 1. Handle Interruption
        if server_content.interrupted:
            print("\n[Interrupted] Flushing buffer...")
            # Clear the Python queue
            while not audio_queue.empty():
                try: audio_queue.get_nowait()
                except asyncio.QueueEmpty: break
            # Send signal to worker to reset hardware buffers if needed
            await audio_queue.put(None)
            continue

        # 2. Process Audio chunks
        if server_content.model_turn:
            for part in server_content.model_turn.parts:
                if part.inline_data:
                    # Add PCM data to playback queue
                    await audio_queue.put(np.frombuffer(part.inline_data.data, dtype='int16'))
```

## 傳送視訊串流

視訊串流可提供視覺上下文。Gemini Live API 預期輸入的是連續的獨立圖像影格，支援以 1 FPS 輸入視訊影格。為獲得最佳效果，請使用 768x768 解析度與 1 FPS。

下列程式碼範例示範如何傳送串流視訊資料：

```python
import asyncio
# Assumes session is an active Live API session
# and chunk_data contains bytes of a JPEG image.
from google.genai import types
# Send video input data in chunks
await session.send_realtime_input(
    media=types.Blob(data=chunk_data, mime_type="image/jpeg")
)
```

用戶端實作會從視訊來源擷取影格、將其編碼為 JPEG blob，並使用 `realtime_input` 訊息結構傳輸。

```python
import cv2
import asyncio
from google.genai import types

async def send_video_stream(session):
    # Open webcam
    cap = cv2.VideoCapture(0)

    while True:
        ret, frame = cap.read()
        if not ret: break

        # 1. Resize to optimal resolution (768x768 max)
        frame = cv2.resize(frame, (768, 768))

        # 2. Encode as JPEG
        _, buffer = cv2.imencode('.jpg', frame,)

        # 3. Send as realtime input
        await session.send_realtime_input(
            media=types.Blob(data=buffer.tobytes(), mime_type="image/jpeg")
        )

        # 4. Wait 1 second (1 FPS)
        await asyncio.sleep(1.0)

    cap.release()
```

## 設定媒體解析度

您可以在工作階段設定中設定 `media_resolution` 欄位，指定輸入媒體的解析度。解析度越低，token 用量與延遲越低；解析度越高，細節辨識效果越好。支援的值包括 `low`、`medium` 與 `high`。

```python
config = {
    "response_modalities": ["audio"],
    "media_resolution": "low",
}
```

## 後續步驟

- [開始與管理即時工作階段](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/live-api/start-manage-session.md.txt)
- [設定 Gemini 功能](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/live-api/configure-gemini-capabilities.md.txt)
- [Gemini Live API 最佳做法](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/live-api/best-practices.md.txt)
