# Handoff — 主動型 ETF 與個人知識庫

## 目前做到哪

**1. 建置並註冊 `shanshiba-workflow-pure-flow` 技能與環境 🎬☁️**
- **本機倉庫**：已複製 `https://github.com/mathruffian-dot/shanshiba-workflow-pure-flow.git` 至 `skills/shanshiba-workflow-pure-flow/`（已加入 `.gitignore`，含 `flow_stage.py`、`assemble_flow.py`、58 個 CC0 `sfx/` 與 `tools/preflight.cmd`）。
- **環境建置與驗收**：
  - `hardware_check.py` 確認無 NVIDIA CUDA GPU（Python 3.14.7 / Node v24.21.0 / ffmpeg 9.0.2 / Chrome 158），走純雲端 Google Flow 路線。
  - 已安裝 `opencv-python`（`cv2 5.1.0`），並通過 `tools/preflight.py selftest` 全項檢查與 `flow_stage.py check-lines` 測試。
  - 已執行 `setup/install_chrome_devtools_mcp.py`，將 `chrome-devtools`（`npx.cmd -y chrome-devtools-mcp@1.15.0 --autoConnect`）安全寫入 `C:\Users\Mark\.gemini\config\mcp_config.json`（保留 `editkin`）。
- **技能標準化與三平台鏡像**：建立標準 `SKILL.md` 並同步至 `skills/shanshiba-workflow-pure-flow/`、`.agents/skills/shanshiba-workflow-pure-flow/` 與 `.opencode/skills/shanshiba-workflow-pure-flow/`（SHA-256 一致），同步更新 `opencode.json`、`AGENTS.md`、`README.md`、`docs/AGENT_SHARED_SKILLS.md` 與 `log.md`。

**2. 補齊並三平台同步 `voxcpm2-voice-cloner` 技能 + 烘焙食譜歸檔 🧩🥐**
- 確認並三平台註冊 `voxcpm2-voice-cloner`（已收錄 `Mark`、`嚴心` 聲線）；整理 `天使蛋糕食譜.md`、`蘭姆葡萄夾心餅食譜.md` 並嵌入製作指南圖與完成 `index.md` / `log.md` 歸檔（已於前次 commit `9a73c77` 推送）。

**3. 主動型 ETF 資料庫最新狀態（第 132 次，20261204）📊**
- `wiki/金融投資/主動型ETF持股明細.xlsx` 已更新至 `20261204`（43 個交易日、31,184 列每日個股合計、451 檔標的 `dashboard_data.js`）。

## 目前狀態

✅ **全知識庫、Pure Flow 技能與本機後製審查環境皆已建置完成，敏感資訊安全掃描通過。**
- 🔌 **開拍 Google Flow 前待使用者手動確認 2 步**：
  1. 在 Antigravity **Settings → Customizations → Installed MCP Servers → Refresh** 啟用 `chrome-devtools`。
  2. 開啟專用 Chrome 設定檔，前往 `chrome://inspect/#remote-debugging` 勾選 **`Allow remote debugging for this browser instance`**，並登入 `https://flow.google.com/`。
- ⚠️ **VoxCPM2 待修備忘**：`skills/voxcpm2-voice-cloner/.venv/pyvenv.cfg` 指向不存在的 `Python312` 路徑，下次使用聲音克隆時再以 `uv` / `install.ps1` 修復 `.venv`。

## 下一步

1. **2026-12-07（週一）盤後**：執行第 133 次主動型 ETF 持股日更
   ```powershell
   python skills/active-etf-holdings/scripts/collect_active_etf_holdings.py --output-dir wiki/金融投資
   python skills/active-etf-holdings/scripts/add_weekly_summary.py --excel wiki/金融投資/主動型ETF持股明細.xlsx
   python skills/active-etf-holdings/scripts/add_daily_stock_total.py --xlsx wiki/金融投資/主動型ETF持股明細.xlsx
   python skills/active-etf-holdings/scripts/generate_dashboard_data.py
   ```
2. **純雲端 Google Flow 短片實戰測試（可選）**：完成 Antigravity MCP Refresh 與 Chrome remote debugging 授權後，直接說「用山獅霸純 Flow 做一支短片」測試 `chrome-devtools` 連線 Flow。
3. **修復 `voxcpm2-voice-cloner/.venv`（要使用聲音克隆時）**：利用 `uv`（已快取 Python 3.12.14）或 `install.ps1` 重建環境。

## 最後更新

- **日期時間**：2026-12-06（週日）22:42
- **更新者**：Antigravity @ DESKTOP-GIM4VFP
- **Git push 狀態**：已同步推送至 origin/main
