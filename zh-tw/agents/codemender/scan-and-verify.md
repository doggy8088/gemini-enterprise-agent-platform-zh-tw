---
title: "掃描與驗證"
original_title: "Scan and Verify"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/agents/codemender/scan-and-verify"
lastmod: "2026-11-20T00:25:24+00:00"
---

> [!WARNING]
> **Preview**
>
>
> This product or feature is subject to the "Pre-GA Offerings Terms" in the
> General Service Terms section of the
> [Service Specific Terms](https://cloud.google.com/terms/service-terms#1),
> and the
> [Additional Terms for Generative AI Preview Products](https://cloud.google.com/trustedtester/aitos).
> Pre-GA products and features are available "as is" and might have limited
> support. For more information, see the
> [launch stage descriptions](https://cloud.google.com/products/#product-launch-stages).
>
>
> Pre-GA products are in various stages of internal testing and review. As such,
> customers should closely supervise the use of CodeMender, and not use CodeMender
> in situations where serious errors cannot be corrected. This product is made
> available to Customers solely for limited testing and evaluation, and may not be
> used for commercial or production purposes.
>
>
> You may only use CodeMender to analyze (i) source code that you own or are authorized to use or (ii) open source code distributed under an OSI-approved license. You must use this offering solely for legitimate security defense purposes (and not for unauthorized testing, exploitation, or cyberattacks) in compliance with the
> [Google Cloud Acceptable Use Policy](https://cloud.google.com/terms/aup?e=48754805)
> and the [Generative AI Prohibited Use Policy](https://policies.google.com/terms/generative-ai/use-policy). When using CodeMender built with a
> Google Cyber Model or Google Frontier Cyber Model, or a Google Frontier Model,
> your access to and use of those models is also governed by Sections 31 and 34 of
> the
> [Service Specific Terms](https://cloud.google.com/terms/service-terms#1),
> respectively.
>
>
> When disabling human confirmation of write and tool execution actions (as
> described in the
> [configuration file parameters](https://docs.cloud.google.com/gemini-enterprise-agent-platform/agents/codemender/set-up-environment.md.txt#configuration-file)), Customer is responsible for such
> modification under Section 20(j) ("Modifying, Disregarding, or Disabling Safety
> Filters") of the Service Specific Terms. The customer agrees not to
> automatically bypass or circumvent other responses requiring human
> confirmation.

<br />

CodeMender 可讓您主動掃描程式碼集中的軟體弱點，並在本機沙箱中執行概念驗證（PoC）攻擊程式，確認弱點是否可被利用，進而減少誤報。

## 掃描弱點

如要掃描程式碼集中的弱點，請執行 `cm find`。根據預設，`cm find`
會對目標路徑執行並行的逐檔深度掃描。如需更快速的單一工作階段掃描，請傳入 `--quick` 旗標。

掃描特定子目錄：

```bash
cm find ./src/auth/
```

對子目錄執行更快速的單一工作階段快速掃描：

```bash
cm find ./src/auth/ --quick
```

只掃描子目錄中已修改的檔案：

```bash
cm find --diff ./src/auth/
```

掃描單一檔案：

```bash
cm find ./src/auth/session_manager.py
```

在掃描期間略過互動式核准提示：

```bash
cm find ./src/auth/ -y
```

如需預設深度掃描、使用 `--diff` 掃描提取要求，或使用 `--quick` 執行單一工作階段掃描的詳細資訊，請參閱 [CodeMender 尋找模式](https://docs.cloud.google.com/gemini-enterprise-agent-platform/agents/codemender/find-modes) 與 [與 CI/CD 整合](https://docs.cloud.google.com/gemini-enterprise-agent-platform/agents/codemender/integrate-with-cicd)。

## 驗證弱點

> [!WARNING]
> **Warning:** CodeMender executes commands and may modify files directly on your host system. By default, these commands run inside a local process-level sandbox and are restricted to your workspace directory and command policy. If you disable the sandbox (in `config.yaml` or using the `--sandbox=false` flag) or bypass path or command boundaries (using the `--allow-all-paths` or `--allow-all-commands` flags), run the CLI in an isolated VM or container to protect your host system.

CodeMender 找出潛在弱點後，您可以要求它驗證弱點是否可被利用。驗證期間，CodeMender 會產生並執行概念驗證（PoC）攻擊程式（在預設的[沙箱](https://docs.cloud.google.com/gemini-enterprise-agent-platform/agents/codemender/set-up-environment.md.txt#execution-sandboxing)內），確認問題是否確實可被利用。

從 `cm report` 或 `cm find` 的輸出中找到 `finding-id`，然後執行：

```bash
cm verify FINDING_ID
```

### 驗證旗標

下列旗標可設定 `cm verify`：

| 旗標 | 預設值 | 說明 |
|---|---|---|
| `-c, --context TEXT` | `""` | 傳入引導指示或應用程式領域脈絡，引導代理程式（例如 `cm verify FINDING_ID -c "Focus analysis on the multi-tenant session validation path"`）。 |
| `--skip-exploit-verification` | `false` | 在驗證代理程式完成後，不重新執行 PoC 攻擊程式指令碼，即將高可信度的發現結果標示為已驗證。代理程式在驗證期間仍會產生並執行 PoC 攻擊程式。 |
| `--sandbox` | `true` | 明確啟用或停用本次執行的 OS 層級沙箱（例如使用 `--sandbox=false` 停用）。 |
| `--allow-all-paths` | `false` | 停用工作區路徑邊界檢查，讓代理程式工具可以存取專案根目錄與已設定的 `project_paths` 之外的路徑（與 `--sandbox=false` 併用，可存取未掛載至沙箱內的主機路徑）。 |
| `--allow-all-commands` | `false` | 停用本次執行的 `command_policy.yaml` 封鎖清單強制執行。 |
| `-y, --yes` | `false` | 略過工具動作與 PoC 攻擊程式執行的互動式確認提示（`[Y/n]`）。除非您也傳入 `--sandbox=false`，否則指令仍會限制在 OS 層級沙箱容器（`exebox`）內。 |
| `--bypass-warning` | `false` | 略過在未使用 OS 層級沙箱或互動式確認提示的情況下於主機上執行指令時顯示的警告提示。 |
| `--duration DURATION`（或 `--timeout DURATION`） | `0s`（無限制） | 設定驗證的最長實際執行時間（例如 `15m` 或 `30m`）。您也可以設定 `CM_DURATION` 環境變數，或在 `config.yaml` 中設定 `execution.duration`。如果工作階段在確認弱點可利用性之前就達到預算上限，發現結果會維持 `OPEN` 狀態（不會標示為 `DISMISSED`），且 `cm verify` 會以狀態 `50` 結束。 |
