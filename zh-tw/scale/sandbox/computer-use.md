---
title: "Computer Use 沙箱"
original_title: "Computer Use"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/sandbox/computer-use"
lastmod: "2026-11-20T00:25:24+00:00"
---

Agent Platform Computer Use 沙箱提供安全、隔離的瀏覽器環境，讓您的代理程式能與之互動。這些沙箱可讓代理程式自動執行模擬人類互動的工作，例如點擊、瀏覽網站與擷取螢幕截圖。

## 運作方式

建立 Computer Use 沙箱時，Gemini Enterprise Agent Platform 會佈建一個容器化環境，執行網頁瀏覽器代理程式。您可以透過兩種方式控制瀏覽器：

- **API 請求**：將指令傳送至沙箱，執行導覽至某個 URL、點擊元素或輸入文字等動作。
- **瀏覽器控制**：使用標準的 Chrome DevTools Protocol (CDP) 連線連接瀏覽器，讓您能使用瀏覽器自動化工具（例如 Playwright）自動操作瀏覽器。

### 使用 API 控制瀏覽器

您可以將 API 請求傳送至沙箱，執行常見的瀏覽器動作。沙箱會在其隔離環境中處理這些動作的執行。

支援的動作包括：

- 導覽至某個 URL。
- 在特定座標處點擊。
- 在欄位中輸入文字。
- 擷取螢幕截圖。

如需傳送指令的範例，請參閱 [Computer Use 快速入門](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/sandbox/computer-use-quickstart.md.txt)。

### 使用 CDP 連線控制瀏覽器

如需更進階的自動化，您可以透過 Chrome DevTools Protocol (CDP) 連線連接沙箱瀏覽器。這個方法可讓您使用標準的瀏覽器自動化工具（例如 Playwright）與網頁互動。

如要將 Playwright 連接至沙箱：

1. 使用 Python SDK 的 `generate_browser_ws_headers` 方法，為您的沙箱產生 WebSocket URL 與所需的標頭。

   ```python
     service_account_email = "SERVICE_ACCOUNT_EMAIL"
     ws_url, ws_headers = client.agent_engines.sandboxes.generate_browser_ws_headers(
         sandbox_environment=sandbox,
         service_account_email=service_account_email,
     )
   ```
2. 使用 Playwright 的 `connect_over_cdp` 方法建立連線。

   使用產生的 WebSocket URL 與標頭，透過 CDP 以 Playwright 連線：

   ```python
     import asyncio
     from playwright.async_api import async_playwright
     import nest_asyncio
     nest_asyncio.apply()

     async def connect_over_cdp(ws_url, ws_headers):
         async with async_playwright() as p:
             try:
                 browser = await p.chromium.connect_over_cdp(
                     endpoint_url=ws_url,
                     headers=ws_headers
                 )
                 print("Successfully connected to browser over CDP.")

                 # You can now interact with the browser
                 page = browser.contexts[0].pages[0]
                 await page.goto("https://www.example.com")
                 print(f"Page title: {await page.title()}")

                 await browser.close()
                 print("Browser connection closed.")
             except Exception as e:
                 print(f"An error occurred: {e}")

     # Run CDP connection
     asyncio.run(connect_over_cdp(ws_url, ws_headers))
   ```

## 即時串流檢視

Computer Use 沙箱支援即時串流檢視 (VNC)，讓您能即時以視覺方式監看代理程式的動作。您可以偵錯並觀察代理程式的行為。

舉例來說，您可以使用 noVNC 透過 WebSocket 連接至沙箱。

## 後續步驟

- [Computer Use 快速入門](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/sandbox/computer-use-quickstart.md.txt)
- [設定 VPC Service Controls](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/sandbox/configure-vpc-sc.md.txt)
- [設定客戶自行管理加密金鑰 (CMEK)](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/sandbox/configure-cmek.md.txt)
