---
title: "修復與修補"
original_title: "Fix and Patch"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/agents/codemender/fix-and-patch"
lastmod: "2026-11-20T00:25:38+00:00"
---

> [!WARNING]
>
> **Preview**
>
>
> This product or feature is
>
> subject to the "Pre-GA Offerings Terms" in the General Service Terms section
> of the [Service Specific
> Terms](https://docs.cloud.google.com/terms/service-terms#1).
>
> Pre-GA products and features are available "as is" and might have limited support.
>
> For more information, see the
> [launch stage descriptions](https://cloud.google.com/products/#product-launch-stages).

CodeMender 可以自動為已驗證的弱點產生、驗證並套用原始碼修補程式，並在您的本機沙箱中進行測試，以協助減少迴歸問題。

## 產生弱點修復程式

使用 `cm fix` 為已驗證的發現結果產生經驗證的安全性修補程式：

```bash
cm fix FINDING_ID
```

當您執行 `cm fix` 時，CodeMender 會執行下列驗證步驟：

1. **產生修補候選程式**，使用雲端託管的推理引擎。
2. **套用修補程式**到本機沙箱內的原始碼副本。
3. **編譯並測試**程式碼集，執行您設定的 `build.command`，確保專案可以建置且單元測試通過。
4. **重新執行已驗證的 PoC 攻擊程式**，確認弱點已無法再被利用。

根據預設，CodeMender 會在將每個檔案修改寫入您工作區的磁碟之前，提示您確認。一旦所有檢查都通過，CodeMender 會將經驗證的修補程式套用到您的工作區。接著您可以將變更加入暫存區。

### 修復旗標

- **提供修復情境（`-c` / `--context`）**：提供架構限制或程式碼撰寫準則：

  ```bash
  cm fix FINDING_ID -c "Use the safe parameterized database helper in src/db/query.go"
  ```
- **自動核准提示（`-y` / `--yes`）**：在修復過程中自動核准所有檔案寫入與指令確認提示：

  ```bash
  cm fix FINDING_ID -y
  ```
  **注意：**您也可以在 `config.yaml` 中將 `tools.confirm_writes: false` 與 `tools.confirm_commands: false` 設定好，以停用互動式確認提示。停用確認提示時，請在將變更加入暫存區或提交變更之前，先檢查測試結果。
- **控制沙箱功能（`--sandbox`）**：明確啟用或停用本次執行的 OS 層級沙箱（例如，使用 `--sandbox=false` 停用）：

  ```bash
  cm fix FINDING_ID --sandbox=false
  ```
- **略過路徑邊界（`--allow-all-paths`）**：停用本次執行的工作區路徑邊界檢查，讓代理程式工具可以存取專案根目錄與已設定 `project_paths` 以外的路徑（可與 `--sandbox=false` 搭配使用，以存取未掛載到沙箱內的主機路徑）：

  ```bash
  cm fix FINDING_ID --allow-all-paths
  ```
- **略過指令政策（`--allow-all-commands`）**：停用本次執行的 `command_policy.yaml` 封鎖清單強制執行：

  ```bash
  cm fix FINDING_ID --allow-all-commands
  ```
- **略過快取（`--no-cache`）**：強制 CodeMender 產生新的修補程式：

  ```bash
  cm fix FINDING_ID --no-cache
  ```
- **設定執行時間預算（`--duration` / `--timeout`）**：限制修補程式產生與驗證的實際執行時間上限（例如 `15m` 或 `30m`），或在 `config.yaml` 中設定 `CM_DURATION` 或 `execution.duration`：

  ```bash
  cm fix FINDING_ID --duration 20m
  ```
  當達到時間上限時，CodeMender 會給代理程式一個短暫的寬限回合來完成修補。如果代理程式在寬限回合內完成，`cm fix` 會執行您的建置驗證（套用修補程式，並在建置通過時將發現結果標記為 `FIXED`；如果建置失敗，則儲存 `pending` 修補程式並保留編輯內容），且仍以狀態 `50` 結束。如果工作階段在完成前達到硬性截止時間，CodeMender 會還原未經驗證的工作樹編輯，將進行中的差異儲存為 `partial` 修補程式（您可以使用 `cm report --patches` 查看），並以狀態 `50` 結束。

## 檢查與管理本機 VCS 差異

CodeMender 包含內建的 VCS 指令，協助您在提交修補程式帶來的程式碼變更之前，檢查、加入暫存區並管理這些變更：

- **查看存放庫狀態**：檢查 CodeMender 在您的本機工作區中修改或建立了哪些檔案。

  ```bash
  cm vcs status
  ```

  <br />

- **檢查差異**：逐行查看代理程式產生的所有未提交程式碼修改的統一差異格式。

  ```bash
  cm vcs diff
  ```

  <br />

- **將變更加入暫存區**：將經驗證的修補修改加入您的本機暫存環境，以便您測試並提交這些變更。

  ```bash
  cm vcs stage
  ```

  <br />

- **還原工作階段修改**：捨棄 CodeMender 在目前工作階段產生的所有本機檔案修改，並將您的存放庫還原到基準狀態。

  ```bash
  cm vcs reset
  ```

  <br />
