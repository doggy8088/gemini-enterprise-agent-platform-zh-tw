---
title: "關閉 Agent Platform Workbench 執行個體"
original_title: "Shut down a Agent Platform Workbench instance"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/instances/shut-down"
lastmod: "2026-11-20T00:25:09+00:00"
---

# 關閉 Agent Platform Workbench 執行個體

如要停止 Agent Platform Workbench 執行個體的任何處理程序，
您可以關閉該執行個體。

執行執行個體除了可能產生其他費用之外，還會產生執行個體的執行費用
（請參閱[定價](https://cloud.google.com/products/gemini-enterprise-agent-platform/pricing#notebooks)）。
如要停止支付執行個體的
執行費用，請關閉執行個體。其他潛在費用仍會繼續產生。

如要關閉 Agent Platform Workbench 執行個體，
請完成下列步驟：

1. 在 Google Cloud 控制台中，前往「**Instances**」頁面。

   [前往 Instances](https://console.cloud.google.com/agent-platform/workbench/instances?project)
2. 選取您要開啟的執行個體。

3. 按一下「**開啟 JupyterLab**」。

   務必先停止所有執行中的處理程序，以防有些作業需要在您關閉
   Agent Platform Workbench 執行個體之前完成，例如
   正在寫入磁碟的 I/O 處理程序。

   如要停止所有執行中的處理程序：
   1. 如要顯示所有執行中的處理程序，請選取
      ![](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/notebooks/workbench/images/icon-running-terminals.png)「**執行中的終端機和核心**」分頁。

   2. 在每個執行中的處理程序旁邊，按一下「**全部關閉**」。

4. 關閉 Agent Platform Workbench 執行個體的瀏覽器分頁或視窗。

5. 在 Google Cloud 控制台中，回到「**Instances**」頁面。

   [前往 Instances](https://console.cloud.google.com/agent-platform/workbench/instances?project)
6. 選取您要關閉的執行個體，然後
   按一下「**停止**」。
