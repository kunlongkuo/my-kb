# Handoff — 主動型 ETF 知識庫

## 目前做到哪

**1. 完成主動型 ETF 第 127 次持股日更與本週完整結算（20261127）📊**
- **歷史 Excel**：`wiki/金融投資/主動型ETF持股明細.xlsx` 成功追加 `20261127` 分頁，保留 38 個歷史日期分頁與歷史比對資料無損。
- **數據量**：涵蓋 31 檔主動型 ETF，共 1,698 筆持股明細。
- **每日個股合計**：累計已達 27,678 列歷史資料（38 個交易日完整紀錄）。
- **週加減碼**：本週週加碼 410 筆、週減碼 164 筆（20261120 → 20261127 完整結算）。
- **圖表與儀表板**：
  - `wiki/金融投資/images/20261127_additions.png`
  - `wiki/金融投資/images/20261127_reductions.png`
  - `wiki/金融投資/images/active_etf_top_additions.png`
  - `wiki/金融投資/images/active_etf_top_reductions.png`
  - `wiki/金融投資/dashboard_data.js` 重新計算 437 檔股票歷史走勢與技術訊號完成。
- **變動總覽與彙總**：
  - `wiki/金融投資/主動型ETF持股變動.md` 已嵌入最新圖表與異動分析。
  - `wiki/金融投資/主動型ETF持股彙總.md` 與 `台灣ETF比較清單.xlsx` 已完成同步。

**2. Script2Film VOX 科普短影音《堆高機的運作原理》成果 🚜🎬**
- **成片**：`skills/script2film/projects/forklift/cut_lecture-tech/output.mp4`（42.40 秒，1080p，-14.0 LUFS，已驗證合格）。
- **字幕**：`skills/script2film/projects/forklift/cut_lecture-tech/subtitles_zh.srt`。

## 目前狀態

✅ **全系統正常運作，持股數據庫與儀表板已更新至最新狀態（第 127 次週結算完成），無任何卡關。**
- 乾淨工作區，敏感資訊安全掃描通過。

## 下一步

1. **2026-11-30（週一）盤後**：執行第 128 次主動型 ETF 持股日更
   ```powershell
   python skills/active-etf-holdings/scripts/collect_active_etf_holdings.py --output-dir wiki/金融投資
   python skills/active-etf-holdings/scripts/add_weekly_summary.py --excel wiki/金融投資/主動型ETF持股明細.xlsx
   python skills/active-etf-holdings/scripts/add_daily_stock_total.py --xlsx wiki/金融投資/主動型ETF持股明細.xlsx
   python skills/active-etf-holdings/scripts/generate_dashboard_data.py
   ```
2. **短影音推播（可選）**：可視需要掛載 `subtitles_zh.srt` 上傳 YouTube / FB / IG。

## 最後更新

- **日期時間**：2026-11-27（週五）22:36
- **更新者**：Antigravity @ DESKTOP-GIM4VFP
- **Git push 狀態**：已同步推送至 origin/main
