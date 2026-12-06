# Handoff — 主動型 ETF 與個人知識庫

## 目前做到哪

**1. 補齊並三平台同步 `voxcpm2-voice-cloner` 技能 🧩🎙️**
- **Repo 確認**：確認本機 `skills/voxcpm2-voice-cloner/` 已完整部署 `https://github.com/mathruffian-dot/voxcpm2-voice-cloner.git`（已錄製 `Mark` 與 `嚴心` 兩組聲線，`.gpu_type` 為 `cpu`）。
- **技能標準化與鏡像**：建立標準 `SKILL.md` 並完成三方一致鏡像（`skills/voxcpm2-voice-cloner/SKILL.md`、`.agents/skills/voxcpm2-voice-cloner/SKILL.md`、`.opencode/skills/voxcpm2-voice-cloner/SKILL.md`）。
- **權限與索引**：同步更新 `opencode.json`（新增 `"voxcpm2-voice-cloner": "allow"`）、`AGENTS.md`、`README.md` 與 `docs/AGENT_SHARED_SKILLS.md`。

**2. 烘焙食譜新檔整理與索引歸檔 🥐🍰**
- **天使蛋糕食譜**：`wiki/烘培食譜/天使蛋糕食譜.md` 補齊 YAML frontmatter、保留 6 吋雙份乳化配方並連結 `[[香草天使蛋糕]]`，文末嵌入 `![[天使蛋糕烘焙指南.png]]`。
- **蘭姆葡萄夾心餅食譜**：`wiki/烘培食譜/蘭姆葡萄夾心餅食譜.md` 補齊 YAML frontmatter，文末嵌入 `![[蘭姆葡萄夾心餅製作全攻略.png]]`。
- **知識庫索引與日誌**：於 `index.md` 完成註冊並於 `log.md` 記錄操作。

**3. 前次主動型 ETF 第 132 次持股日更暨本週結算（20261204）📊**
- 歷史 Excel `wiki/金融投資/主動型ETF持股明細.xlsx` 已更新至 `20261204`（43 個交易日、31,184 列每日個股合計、451 檔標的 `dashboard_data.js`）。

## 目前狀態

✅ **知識庫、Skill 註冊與烘焙食譜皆已歸檔就緒，工作區安全掃描通過。**
- ⚠️ **已知本機環境待修項目**：`skills/voxcpm2-voice-cloner/.venv/pyvenv.cfg` 目前指向不存在的 `Python312` 路徑（本機為 Python 3.14，`uv` 快取有 `cpython-3.12.14`）；下次若要在本機實跑語音克隆，需先重整或重建 `.venv`。

## 下一步

1. **2026-12-07（週一）盤後**：執行第 133 次主動型 ETF 持股日更
   ```powershell
   python skills/active-etf-holdings/scripts/collect_active_etf_holdings.py --output-dir wiki/金融投資
   python skills/active-etf-holdings/scripts/add_weekly_summary.py --excel wiki/金融投資/主動型ETF持股明細.xlsx
   python skills/active-etf-holdings/scripts/add_daily_stock_total.py --xlsx wiki/金融投資/主動型ETF持股明細.xlsx
   python skills/active-etf-holdings/scripts/generate_dashboard_data.py
   ```
2. **修復 `voxcpm2-voice-cloner/.venv`（要使用聲音克隆時）**：利用 `uv`（已快取 Python 3.12.14）或重新執行 `install.ps1` 建立可用環境並實測 `Mark` / `嚴心` 聲線生成。

## 最後更新

- **日期時間**：2026-12-06（週日）19:40
- **更新者**：Antigravity @ DESKTOP-GIM4VFP
- **Git push 狀態**：已同步推送至 origin/main
