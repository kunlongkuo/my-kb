# Handoff — 主動型 ETF 與個人知識庫

## 目前做到哪

**1. 完成 `creator-transcribe`（v2.4.0）技能建置與驗證 🎙️🎬**
- **來源與位置**：依 `https://github.com/hsuliang/creator-transcribe-skill` 安裝至 `skills/creator-transcribe/`（含 `scripts/`、`prompts/`、`examples/`、`README.md`、`用法備忘.md`），並同步 `SKILL.md` 至 `.agents/skills/creator-transcribe/` 與 `.opencode/skills/creator-transcribe/`。
- **虛擬環境與套件**：已於 `skills/creator-transcribe/.venv`（`Python 3.14.7`）安裝 `faster-whisper 1.2.1`、`opencc`、`yt-dlp`、`imageio-ffmpeg`、`Pillow` 等相依套件，系統 `ffmpeg.exe` 就緒並初始化 `config.json`。
- **煙霧測試通過**：執行 `scripts/run.py examples/sample.srt --stage 1 --no-proofread --no-titles --only-srt` 成功通過 6 項 SRT 健檢，產出 `sample.srt` 與 `sample.txt`。
- **倉庫設定**：已更新 `.gitignore` 排除 `.venv/`、`config.json`、`output/`、`inbox/`、`work/` 等私有/產出檔案，並更新 `AGENTS.md` 與 `README.md`。

**2. 完成主動型 ETF 第 138 次持股日更（20261215）📊**
- **歷史 Excel**：`wiki/金融投資/主動型ETF持股明細.xlsx` 成功追加 `20261215` 分頁，保留 49 個歷史日期分頁與歷史比對資料無損。
- **數據量**：涵蓋 31 檔主動型 ETF，共 1,580 筆持股明細（`00402A`、`00403A` 今日來源資料未完整揭露，明細較昨日減少）。
- **每日個股合計**：累計已達 35,384 列歷史資料（49 個交易日完整紀錄）。
- **週加減碼**：週加碼 107 筆、週減碼 277 筆（20261210 → 20261215）。
- **圖表與儀表板**：
  - `wiki/金融投資/images/20261215_additions.png`、`20261215_reductions.png`、`active_etf_top_additions.png`、`active_etf_top_reductions.png`
  - `wiki/金融投資/dashboard_data.js`（459 檔）、`主動型ETF持股變動.md`、`主動型ETF持股彙總.md`、`台灣ETF比較清單.xlsx` 已完成同步。

## 目前狀態

✅ **全系統正常運作，`creator-transcribe` 技能與主動型 ETF 數據庫皆已就緒，無任何卡關。**
- 乾淨工作區，敏感資訊安全掃描通過。
- 💡 **Creator Transcribe 選配提醒**：目前使用預設 `config.json`；若日後需要搭配 Reels 剪片或簡報接棒，可再連帶安裝 `reels-clipper` 與 `alta-slides`。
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
2. **Creator Transcribe 實戰測試（可選）**：丟入本機影音或 YouTube 網址產出黃金三檔，或進一步客製 `skills/creator-transcribe/config.json` 品牌設定。

## 最後更新

- **日期時間**：2026-12-15（週二）22:01
- **更新者**：Antigravity @ DESKTOP-GIM4VFP
- **Git push 狀態**：已同步推送至 origin/main
