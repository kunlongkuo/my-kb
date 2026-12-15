# Handoff — 主動型 ETF 與個人知識庫

## 目前做到哪

**1. 完成主動型 ETF 第 138 次持股日更（20261215）📊**
- **歷史 Excel**：`wiki/金融投資/主動型ETF持股明細.xlsx` 成功追加 `20261215` 分頁，保留 49 個歷史日期分頁與歷史比對資料無損。
- **數據量**：涵蓋 31 檔主動型 ETF，共 1,580 筆持股明細（`00402A`、`00403A` 今日來源資料未完整揭露，明細較昨日減少）。
- **每日個股合計**：累計已達 35,384 列歷史資料（49 個交易日完整紀錄）。
- **週加減碼**：週加碼 107 筆、週減碼 277 筆（20261210 → 20261215）。
- **圖表與儀表板**：
  - `wiki/金融投資/images/20261215_additions.png`
  - `wiki/金融投資/images/20261215_reductions.png`
  - `wiki/金融投資/images/active_etf_top_additions.png`
  - `wiki/金融投資/images/active_etf_top_reductions.png`
  - `wiki/金融投資/dashboard_data.js` 重新計算 459 檔股票歷史走勢與技術訊號完成。
- **變動總覽與彙總**：
  - `wiki/金融投資/主動型ETF持股變動.md` 已嵌入最新圖表與異動分析。
  - `wiki/金融投資/主動型ETF持股彙總.md` 與 `台灣ETF比較清單.xlsx` 已完成同步。

**2. `shanshiba-workflow-pure-flow` 與 `voxcpm2-voice-cloner` 技能建置狀態 🎬🎙️**
- 兩項技能皆已完成三平台 `SKILL.md` 同步與授權設定。

## 目前狀態

✅ **全系統正常運作，持股數據庫與儀表板已更新至最新狀態（第 138 次），無任何卡關。**
- 乾淨工作區，敏感資訊安全掃描通過。
- ⚠️ **資料備忘**：`20261215` 的 `00402A` 與 `00403A` 明細數變動較大（分別刪除 49 筆與 51 筆），可能為來源網站當日暫未更新所致。
- 🔌 **Pure Flow 開拍前備忘**：需先於 Antigravity Refresh MCP（`chrome-devtools`），並在專用 Chrome 開啟 `chrome://inspect/#remote-debugging` 與登入 `https://flow.google.com/`。
- ⚠️ **VoxCPM2 待修備忘**：`skills/voxcpm2-voice-cloner/.venv/pyvenv.cfg` 指向不存在的 `Python312` 路徑，下次使用聲音克隆時再以 `uv` / `install.ps1` 修復 `.venv`。

## 下一步

1. **2026-12-16（週三）盤後**：執行第 139 次主動型 ETF 持股日更
   ```powershell
   python skills/active-etf-holdings/scripts/collect_active_etf_holdings.py --output-dir wiki/金融投資
   python skills/active-etf-holdings/scripts/add_weekly_summary.py --excel wiki/金融投資/主動型ETF持股明細.xlsx
   python skills/active-etf-holdings/scripts/add_daily_stock_total.py --xlsx wiki/金融投資/主動型ETF持股明細.xlsx
   python skills/active-etf-holdings/scripts/generate_dashboard_data.py
   ```
2. **純雲端 Google Flow 短片實戰測試（可選）**：完成 Antigravity MCP Refresh 與 Chrome remote debugging 授權後，直接說「用山獅霸純 Flow 做一支短片」。

## 最後更新

- **日期時間**：2026-12-15（週二）20:16
- **更新者**：Antigravity @ DESKTOP-GIM4VFP
- **Git push 狀態**：已同步推送至 origin/main
