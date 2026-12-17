# 開發進度紀錄 (PROGRESS)

> 本文件記錄專案的重要里程碑與進度，供 AI Agent 交接或團隊成員快速掌握現況。

## 2026-12-17 ── 主動型 ETF 持股日更（第 140 次）

### ✅ 完成

1. **主動型 ETF 持股日更（20261217，第 140 次）**：
   - 抓取 31 檔主動型 ETF，共 1,674 筆持股明細，寫入工作表 `20261217`，並與 `20261216` 進行增量差異比對完成。
   - 每日個股合計：累計 36,770 列歷史數據（51 個交易日完整紀錄）。
   - 週加減碼統計（20261210 → 20261217）：週加碼 215 筆、週減碼 227 筆。
2. **圖表與儀表板同步更新**：
   - 生成買進圖表：`20261217_additions.png` & `active_etf_top_additions.png`。
   - 生成賣出圖表：`20261217_reductions.png` & `active_etf_top_reductions.png`。
   - `dashboard_data.js` 重新計算 462 檔個股歷史趨勢、買賣訊號與最新收盤價完成。
   - 同步更新 `主動型ETF持股彙總.md`、`主動型ETF持股變動.md` 與 `台灣ETF比較清單.xlsx`。

### 📁 更新檔案
- `wiki/金融投資/主動型ETF持股明細.xlsx`
- `wiki/金融投資/主動型ETF持股彙總.md`
- `wiki/金融投資/主動型ETF持股變動.md`
- `wiki/金融投資/台灣ETF比較清單.xlsx`
- `wiki/金融投資/images/20261217_additions.png`
- `wiki/金融投資/images/20261217_reductions.png`
- `wiki/金融投資/images/active_etf_top_additions.png`
- `wiki/金融投資/images/active_etf_top_reductions.png`
- `wiki/金融投資/dashboard_data.js`
- `每日筆記/2026-12-17.md`

---

## 2026-12-16 ── 主動型 ETF 持股日更（第 139 次）

### ✅ 完成

1. **主動型 ETF 持股日更（20261216，第 139 次）**：
   - 抓取 31 檔主動型 ETF，共 1,670 筆持股明細，寫入工作表 `20261216`，並與 `20261215` 進行增量差異比對完成。
   - 每日個股合計：累計 36,075 列歷史數據（50 個交易日完整紀錄）。
   - 週加減碼統計（20261210 → 20261216）：週加碼 176 筆、週減碼 218 筆。
2. **圖表與儀表板同步更新**：
   - 生成買進圖表：`20261216_additions.png` & `active_etf_top_additions.png`。
   - 生成賣出圖表：`20261216_reductions.png` & `active_etf_top_reductions.png`。
   - `dashboard_data.js` 重新計算 462 檔個股歷史趨勢、買賣訊號與最新收盤價完成。
   - 同步更新 `主動型ETF持股彙總.md`、`主動型ETF持股變動.md` 與 `台灣ETF比較清單.xlsx`。

### 📁 更新檔案
- `wiki/金融投資/主動型ETF持股明細.xlsx`
- `wiki/金融投資/主動型ETF持股彙總.md`
- `wiki/金融投資/主動型ETF持股變動.md`
- `wiki/金融投資/台灣ETF比較清單.xlsx`
- `wiki/金融投資/images/20261216_additions.png`
- `wiki/金融投資/images/20261216_reductions.png`
- `wiki/金融投資/images/active_etf_top_additions.png`
- `wiki/金融投資/images/active_etf_top_reductions.png`
- `wiki/金融投資/dashboard_data.js`
- `每日筆記/2026-12-16.md`

---

## 2026-12-15 ── 主動型 ETF 持股日更（第 138 次）與建置 Creator Transcribe 技能

### ✅ 完成

1. **建置 `creator-transcribe`（v2.4.0）技能**：
   - 依 `https://github.com/hsuliang/creator-transcribe-skill` 安裝至 `skills/creator-transcribe/`，並同步 `SKILL.md` 至 `.agents/skills/creator-transcribe/` 與 `.opencode/skills/creator-transcribe/`。
   - 建立 `.venv`（`Python 3.14.7`），安裝 `faster-whisper 1.2.1`、`opencc`、`yt-dlp`、`imageio-ffmpeg`、`Pillow` 等相依套件，初始化 `config.json`，並通過 `examples/sample.srt` 煙霧測試與 6 項 SRT 健檢。
   - 更新 `.gitignore` 排除 `.venv/`、`config.json`、`output/`、`inbox/`、`work/` 與 `.blogger_auth.json`，並同步更新 `AGENTS.md` 與 `README.md`。
2. **主動型 ETF 持股日更（20261215，第 138 次）**：
   - 抓取 31 檔主動型 ETF，共 1,580 筆持股明細，寫入工作表 `20261215`，並與 `20261214` 進行增量差異比對完成（註：`00402A`、`00403A` 當日來源資料未完整揭露）。
   - 每日個股合計：累計 35,384 列歷史數據（49 個交易日完整紀錄）。
   - 週加減碼統計（20261210 → 20261215）：週加碼 107 筆、週減碼 277 筆。
2. **圖表與儀表板同步更新**：
   - 生成買進圖表：`20261215_additions.png` & `active_etf_top_additions.png`。
   - 生成賣出圖表：`20261215_reductions.png` & `active_etf_top_reductions.png`。
   - `dashboard_data.js` 重新計算 459 檔個股歷史趨勢、買賣訊號與最新收盤價完成。
   - 同步更新 `主動型ETF持股彙總.md`、`主動型ETF持股變動.md` 與 `台灣ETF比較清單.xlsx`。

### 📁 更新檔案
- `wiki/金融投資/主動型ETF持股明細.xlsx`
- `wiki/金融投資/主動型ETF持股彙總.md`
- `wiki/金融投資/主動型ETF持股變動.md`
- `wiki/金融投資/台灣ETF比較清單.xlsx`
- `wiki/金融投資/images/20261215_additions.png`
- `wiki/金融投資/images/20261215_reductions.png`
- `wiki/金融投資/images/active_etf_top_additions.png`
- `wiki/金融投資/images/active_etf_top_reductions.png`
- `wiki/金融投資/dashboard_data.js`
- `每日筆記/2026-12-15.md`

---

## 2026-12-14 ── 主動型 ETF 持股日更（第 137 次）

### ✅ 完成

1. **主動型 ETF 持股日更（20261214，第 137 次）**：
   - 抓取 31 檔主動型 ETF，共 1,695 筆持股明細，寫入工作表 `20261214`，並與 `20261210` 進行增量差異比對完成。
   - 每日個股合計：累計 34,701 列歷史數據（48 個交易日完整紀錄）。
   - 週加減碼統計（20261210 → 20261214）：週加碼 81 筆、週減碼 88 筆。
2. **圖表與儀表板同步更新**：
   - 生成買進圖表：`20261214_additions.png` & `active_etf_top_additions.png`。
   - 生成賣出圖表：`20261214_reductions.png` & `active_etf_top_reductions.png`。
   - `dashboard_data.js` 重新計算 458 檔個股歷史趨勢、買賣訊號與最新收盤價完成。
   - 同步更新 `主動型ETF持股彙總.md`、`主動型ETF持股變動.md` 與 `台灣ETF比較清單.xlsx`。

### 📈 今日加減碼焦點
- **最大加碼**：2890 永豐金 +3,320.7 張（累計 18,449.7 張）、6147 頎邦 +2,040 張（累計 2,622 張）、2618 長榮航 +2,000 張（累計 29,331 張）、2313 華通 +1,218 張（累計 9,018.3 張）、2316 楠梓電 +1,200 張（累計 3,407 張）、5347 世界 +1,123 張、3036 文曄 +603 張（突破 1 萬張達 10,442 張）、5536 聖暉* +462 張、2886 兆豐金 +428 張、3711 日月光投控 +416 張（累計 64,673 張）
- **最大減碼**：1605 華新 -7,160 張（降至 8,295 張）、2891 中信金 -4,897 張（降至 21,993 張）、4958 臻鼎-KY -2,703 張（降至 7,633 張）、8046 南電 -2,659 張（降至 7,506 張）、1303 南亞 -2,381 張（降至 68,949 張）、2609 陽明 -2,259 張、2368 金像電 -1,903 張、3231 緯創 -1,793 張、1216 統一 -1,418 張、2408 南亞科 -1,296 張；2330 台積電 +21 張（累計 52,106.5 張，24 檔 ETF）
- **總持股張數排行**：2303 聯電 101,055 張、1303 南亞 68,949 張、3711 日月光投控 64,673 張、2330 台積電 52,106.5 張、3037 欣興 45,950.6 張

### 📁 更新檔案
- `wiki/金融投資/主動型ETF持股明細.xlsx`
- `wiki/金融投資/主動型ETF持股彙總.md`
- `wiki/金融投資/主動型ETF持股變動.md`
- `wiki/金融投資/台灣ETF比較清單.xlsx`
- `wiki/金融投資/images/20261214_additions.png`
- `wiki/金融投資/images/20261214_reductions.png`
- `wiki/金融投資/images/active_etf_top_additions.png`
- `wiki/金融投資/images/active_etf_top_reductions.png`
- `wiki/金融投資/dashboard_data.js`
- `每日筆記/2026-12-14.md`

---

## 2026-12-10 ── 主動型 ETF 持股日更（第 136 次）

### ✅ 完成

1. **主動型 ETF 持股日更（20261210，第 136 次）**：
   - 抓取 31 檔主動型 ETF，共 1,719 筆持股明細，寫入工作表 `20261210`，並與 `20261209` 進行增量差異比對完成。
   - 每日個股合計：累計 34,003 列歷史數據（47 個交易日完整紀錄）。
   - 週加減碼統計（20261204 → 20261210）：週加碼 181 筆、週減碼 140 筆。
2. **圖表與儀表板同步更新**：
   - 生成買進圖表：`20261210_additions.png` & `active_etf_top_additions.png`。
   - 生成賣出圖表：`20261210_reductions.png` & `active_etf_top_reductions.png`。
   - `dashboard_data.js` 重新計算 458 檔個股歷史趨勢、買賣訊號與最新收盤價完成。
   - 同步更新 `主動型ETF持股彙總.md`、`主動型ETF持股變動.md` 與 `台灣ETF比較清單.xlsx`。

### 📈 今日加減碼焦點
- **最大加碼**：3702 大聯大 +5,076 張（累計 14,669 張）、1802 台玻 +4,142 張（累計 6,622 張）、1326 台化 +4,000 張（累計 26,416 張）、3711 日月光投控 +1,835 張（累計 64,257 張）、3036 文曄 +1,612 張（累計 9,839 張）、2316 楠梓電 +1,175 張、5347 世界 +1,161 張、1815 富喬 +1,102 張、2618 長榮航 +1,095 張、1303 南亞 +1,000 張（累計 71,330 張）
- **最大減碼**：3037 欣興 -2,535 張（降至 45,950.6 張）、1504 東元 -2,177 張（全數出清）、2303 聯電 -1,727 張（降至 101,063 張）、2609 陽明 -1,534 張、6770 力積電 -1,523 張、6531 愛普* -1,317 張、2882 國泰金 -1,150 張、2890 永豐金 -977 張、6415 矽力*-KY -700 張、6278 台表科 -700 張；2330 台積電 -502 張（降至 52,085.5 張，24 檔 ETF）
- **總持股張數排行**：2303 聯電 101,063 張、1303 南亞 71,330 張、3711 日月光投控 64,257 張、2330 台積電 52,085.5 張、3037 欣興 45,950.6 張

### 📁 更新檔案
- `wiki/金融投資/主動型ETF持股明細.xlsx`
- `wiki/金融投資/主動型ETF持股彙總.md`
- `wiki/金融投資/主動型ETF持股變動.md`
- `wiki/金融投資/台灣ETF比較清單.xlsx`
- `wiki/金融投資/images/20261210_additions.png`
- `wiki/金融投資/images/20261210_reductions.png`
- `wiki/金融投資/images/active_etf_top_additions.png`
- `wiki/金融投資/images/active_etf_top_reductions.png`
- `wiki/金融投資/dashboard_data.js`
- `每日筆記/2026-12-10.md`

---

## 2026-12-09 ── 主動型 ETF 持股日更（第 135 次）

### ✅ 完成

1. **主動型 ETF 持股日更（20261209，第 135 次）**：
   - 抓取 31 檔主動型 ETF，共 1,717 筆持股明細，寫入工作表 `20261209`，並與 `20261208` 進行增量差異比對完成。
   - 每日個股合計：累計 33,299 列歷史數據（46 個交易日完整紀錄）。
   - 週加減碼統計（20261204 → 20261209）：週加碼 111 筆、週減碼 96 筆。
2. **圖表與儀表板同步更新**：
   - 生成買進圖表：`20261209_additions.png` & `active_etf_top_additions.png`。
   - 生成賣出圖表：`20261209_reductions.png` & `active_etf_top_reductions.png`。
   - `dashboard_data.js` 重新計算 457 檔個股歷史趨勢、買賣訊號與最新收盤價完成。
   - 同步更新 `主動型ETF持股彙總.md`、`主動型ETF持股變動.md` 與 `台灣ETF比較清單.xlsx`。

### 📈 今日加減碼焦點
- **最大加碼**：2345 智邦 +644 張（累計 18,122.5 張）、2884 玉山金 +304 張（累計突破 30,295.6 張）、6271 同欣電 +193 張、2891 中信金 +190 張、ARR.US +120 單位、5904 寶雅* +112 張、6285 啟碁 +97 張、3443 創意 +72 張、REM.US +70 單位、2383 台光電 +50 張
- **最大減碼**：2454 聯發科 -564 張（降至 16,681.3 張）、2449 京元電子 -350 張、2408 南亞科 -349 張、2882 國泰金 -300 張、3026 禾伸堂 -280 張、2308 台達電 -200 張、3665 貿聯-KY -200 張、3036 文曄 -143 張、8299 群聯 -69 張、6715 嘉基 -45 張
- **總持股張數排行**（前五大今日均持平）：2303 聯電 102,790 張、1303 南亞 70,330 張、3711 日月光投控 62,422 張、2330 台積電 52,587.5 張（25 檔 ETF）、3037 欣興 48,485.6 張

### 📁 更新檔案
- `wiki/金融投資/主動型ETF持股明細.xlsx`
- `wiki/金融投資/主動型ETF持股彙總.md`
- `wiki/金融投資/主動型ETF持股變動.md`
- `wiki/金融投資/台灣ETF比較清單.xlsx`
- `wiki/金融投資/images/20261209_additions.png`
- `wiki/金融投資/images/20261209_reductions.png`
- `wiki/金融投資/images/active_etf_top_additions.png`
- `wiki/金融投資/images/active_etf_top_reductions.png`
- `wiki/金融投資/dashboard_data.js`
- `每日筆記/2026-12-09.md`

---

## 2026-12-08 ── 主動型 ETF 持股日更（第 134 次）

### ✅ 完成

1. **主動型 ETF 持股日更（20261208，第 134 次）**：
   - 抓取 31 檔主動型 ETF，共 1,717 筆持股明細，寫入工作表 `20261208`，並與 `20261207` 進行增量差異比對完成。
   - 每日個股合計：累計 32,592 列歷史數據（45 個交易日完整紀錄）。
   - 週加減碼統計（20261204 → 20261208）：週加碼 87 筆、週減碼 84 筆。
2. **圖表與儀表板同步更新**：
   - 生成買進圖表：`20261208_additions.png` & `active_etf_top_additions.png`。
   - 生成賣出圖表：`20261208_reductions.png` & `active_etf_top_reductions.png`。
   - `dashboard_data.js` 重新計算 457 檔個股歷史趨勢、買賣訊號與最新收盤價完成。
   - 同步更新 `主動型ETF持股彙總.md`、`主動型ETF持股變動.md` 與 `台灣ETF比較清單.xlsx`。

### 📈 今日加減碼焦點
- **最大加碼**：1815 富喬 +2,200 張（累計 26,536.9 張）、3711 日月光投控 +1,008 張（累計 62,422 張）、6285 啟碁 +604 張、8358 金居 +600 張、3529 力旺 +466 張、1727 中華化 +450 張、6531 愛普* +297 張、2395 研華 +293 張、1477 聚陽 +234 張、ARR.US +170 單位
- **最大減碼**：3037 欣興 -1,700 張（跌破 5 萬張降至 48,485.6 張）、2308 台達電 -1,350 張（降至 15,851.2 張）、3665 貿聯-KY -925 張、3189 景碩 -878 張、8046 南電 -757 張、1303 南亞 -612 張（降至 70,330 張）、4958 臻鼎-KY -533 張、5904 寶雅* -389 張、1560 中砂 -349 張、6274 台燿 -343 張；2330 台積電 -96 張（降至 52,587.5 張維持 25 檔 ETF 持有首位）
- **總持股張數排行**：2303 聯電 102,790 張、1303 南亞 70,330 張、3711 日月光投控 62,422 張、2330 台積電 52,587.5 張、3037 欣興 48,485.6 張

### 📁 更新檔案
- `wiki/金融投資/主動型ETF持股明細.xlsx`
- `wiki/金融投資/主動型ETF持股彙總.md`
- `wiki/金融投資/主動型ETF持股變動.md`
- `wiki/金融投資/台灣ETF比較清單.xlsx`
- `wiki/金融投資/images/20261208_additions.png`
- `wiki/金融投資/images/20261208_reductions.png`
- `wiki/金融投資/images/active_etf_top_additions.png`
- `wiki/金融投資/images/active_etf_top_reductions.png`
- `wiki/金融投資/dashboard_data.js`
- `每日筆記/2026-12-08.md`

---

## 2026-12-07 ── 主動型 ETF 持股日更（第 133 次）

### ✅ 完成

1. **主動型 ETF 持股日更（20261207，第 133 次）**：
   - 抓取 31 檔主動型 ETF，共 1,709 筆持股明細，寫入工作表 `20261207`，並與 `20261204` 進行增量差異比對完成。
   - 每日個股合計：累計 31,887 列歷史數據（44 個交易日完整紀錄）。
   - 週加減碼統計（20261204 → 20261207 本週起計）：週加碼 37 筆、週減碼 58 筆。
2. **圖表與儀表板同步更新**：
   - 生成買進圖表：`20261207_additions.png` & `active_etf_top_additions.png`。
   - 生成賣出圖表：`20261207_reductions.png` & `active_etf_top_reductions.png`。
   - `dashboard_data.js` 重新計算 454 檔個股歷史趨勢、買賣訊號與最新收盤價完成。
   - 同步更新 `主動型ETF持股彙總.md`、`主動型ETF持股變動.md` 與 `台灣ETF比較清單.xlsx`。

### 📈 今日加減碼焦點
- **最大加碼**：8099 大世科 +449 張（全新建倉）、3189 景碩 +285 張（累計 19,707 張）、6488 環球晶 +279 張（累計 2,020 張）、8046 南電 +224 張（終止連日賣超轉為回補，累計 11,422 張）、8996 高力 +213 張（累計 7,421 張）、3081 聯亞 +191 張、REM.US +130 單位、2383 台光電 +122 張、ANT.US Anthropic +87 單位、6442 光聖 +73 張
- **最大減碼**：1303 南亞 -4,381 張（降至 70,942 張）、4958 臻鼎-KY -993 張（降至 10,869 張）、3605 宏致 -554 張（全數出清）、3037 欣興 -480 張（降至 50,185.6 張）、3665 貿聯-KY -415 張、6669 緯穎 -315 張、2330 台積電 -289 張（降至 52,683.5 張維持 25 檔 ETF 持有首位）、3105 穩懋 -285 張、U.US Unity -257.2 單位、3231 緯創 -200 張
- **總持股張數排行**：2303 聯電 102,790 張、1303 南亞 70,942 張、3711 日月光投控 61,414 張、2330 台積電 52,683.5 張、3037 欣興 50,185.6 張

### 📁 更新檔案
- `wiki/金融投資/主動型ETF持股明細.xlsx`
- `wiki/金融投資/主動型ETF持股彙總.md`
- `wiki/金融投資/主動型ETF持股變動.md`
- `wiki/金融投資/台灣ETF比較清單.xlsx`
- `wiki/金融投資/images/20261207_additions.png`
- `wiki/金融投資/images/20261207_reductions.png`
- `wiki/金融投資/images/active_etf_top_additions.png`
- `wiki/金融投資/images/active_etf_top_reductions.png`
- `wiki/金融投資/dashboard_data.js`
- `每日筆記/2026-12-07.md`

---

## 2026-12-06 ── `shanshiba-workflow-pure-flow` 技能與環境建置、`voxcpm2-voice-cloner` 同步與烘焙食譜歸檔

### ✅ 完成

1. **建置並註冊 `shanshiba-workflow-pure-flow` 技能與執行環境**：
   - 複製 `https://github.com/mathruffian-dot/shanshiba-workflow-pure-flow.git` 至 `skills/shanshiba-workflow-pure-flow/`（並加入 `.gitignore`）。
   - 執行 `tools/hardware_check.py` 確認 Windows 11 / Python 3.14.7 / Node v24.21.0 / ffmpeg 9.0.2 / Chrome 158，無 NVIDIA CUDA GPU，採純雲端 Google Flow 路線；安裝 `opencv-python`（`cv2 5.1.0`）並通過 `tools/preflight.py selftest` 與 `flow/flow_stage.py check-lines`。
   - 執行 `setup/install_chrome_devtools_mcp.py`，將 `chrome-devtools-mcp@1.15.0 --autoConnect` 寫入 `C:\Users\Mark\.gemini\config\mcp_config.json`（保留既有 `editkin`）。
   - 建立標準 `SKILL.md` 並三重同步至 `skills/shanshiba-workflow-pure-flow/`、`.agents/skills/shanshiba-workflow-pure-flow/` 與 `.opencode/skills/shanshiba-workflow-pure-flow/`（SHA-256 驗證一致），更新 `opencode.json`、`AGENTS.md`、`README.md`、`docs/AGENT_SHARED_SKILLS.md` 與 `log.md`。
2. **確認並標準化註冊 `voxcpm2-voice-cloner` 技能**（已於前次提交）：
   - 驗證 `skills/voxcpm2-voice-cloner/` 對應 `mathruffian-dot/voxcpm2-voice-cloner` 倉庫，本機已有 `Mark`、`嚴心` 聲線樣本。
   - 建立標準 `SKILL.md` 並三重同步至 `skills/voxcpm2-voice-cloner/`、`.agents/skills/voxcpm2-voice-cloner/` 與 `.opencode/skills/voxcpm2-voice-cloner/`（SHA-256 驗證一致）。
   - 更新 `opencode.json`（新增技能授權）、`AGENTS.md`、`README.md` 與 `docs/AGENT_SHARED_SKILLS.md`。
2. **整理並歸檔烘焙食譜新檔**：
   - 為 `wiki/烘培食譜/天使蛋糕食譜.md`（6 吋雙份乳化版，保留與丙級配方 `香草天使蛋糕.md` 之區隔並建立互連）與 `wiki/烘培食譜/蘭姆葡萄夾心餅食譜.md` 補齊 YAML frontmatter，嵌入對應圖表 `天使蛋糕烘焙指南.png` 與 `蘭姆葡萄夾心餅製作全攻略.png`。
   - 同步更新全域索引 `index.md` 與操作日誌 `log.md`。

### ⚠️ 重要發現（決策與接手須知）
- 實測 `skills/voxcpm2-voice-cloner/.venv/Scripts/python.exe` 發現 `pyvenv.cfg` 指向不存在的 `Python312` 路徑（本機目前為 Python 3.14，`uv` 快取有 `cpython-3.12.14`）；保留原樣未強行覆蓋，待實際需要執行聲音克隆時再重整 `.venv`。

### 📁 更新檔案
- `skills/voxcpm2-voice-cloner/SKILL.md`（本機忽略目錄）
- `.agents/skills/voxcpm2-voice-cloner/SKILL.md`
- `.opencode/skills/voxcpm2-voice-cloner/SKILL.md`
- `opencode.json`、`AGENTS.md`、`README.md`、`docs/AGENT_SHARED_SKILLS.md`
- `wiki/烘培食譜/天使蛋糕食譜.md`、`wiki/烘培食譜/天使蛋糕烘焙指南.png`
- `wiki/烘培食譜/蘭姆葡萄夾心餅食譜.md`、`wiki/烘培食譜/蘭姆葡萄夾心餅製作全攻略.png`
- `index.md`、`log.md`、`每日筆記/2026-12-06.md`

---

## 2026-12-04 ── 主動型 ETF 持股日更與本週完整結算（第 132 次）

### ✅ 完成

1. **主動型 ETF 持股日更與週結算（20261204，第 132 次）**：
   - 抓取 31 檔主動型 ETF，共 1,713 筆持股明細，寫入工作表 `20261204`，並與 `20261203` 進行增量差異比對完成。
   - 每日個股合計：累計 31,184 列歷史數據（43 個交易日完整紀錄）。
   - 週加減碼統計（20261127 → 20261204 完整週結算）：本週加碼 347 筆、本週減碼 223 筆。
2. **圖表與儀表板同步更新**：
   - 生成買進圖表：`20261204_additions.png` & `active_etf_top_additions.png`。
   - 生成賣出圖表：`20261204_reductions.png` & `active_etf_top_reductions.png`。
   - `dashboard_data.js` 重新計算 451 檔個股歷史趨勢、買賣訊號與週五收盤價完成。
   - 同步更新 `主動型ETF持股彙總.md`、`主動型ETF持股變動.md` 與 `台灣ETF比較清單.xlsx`。

### 📈 今日暨本週加減碼焦點
- **今日最大加碼**：3711 日月光投控 +2,096 張（累計突破 61,407 張，21 檔 ETF）、3105 穩懋 +2,000 張（累計 13,656 張）、1303 南亞 +1,000 張（累計 75,323 張）、2637 慧洋-KY +594 張、2301 光寶科 +592 張、8415 大國鋼 +339 張、2360 致茂 +261 張、ANT.US Anthropic +234.3 單位、6805 富世達 +225 張、2449 京元電子 +200 張
- **今日最大減碼**：3037 欣興 -2,500 張（降至 50,665.6 張，退居第五）、8046 南電 -920 張（降至 11,198 張）、6274 台燿 -852 張、6669 緯穎 -746 張、2610 華航 -390 張、3034 聯詠 -280 張、3189 景碩 -180 張、4991 環宇-KY -162 張（全數出清）、6213 聯茂 -126 張
- **本週（11/27 → 12/04）強弱焦點**：週買超前三為 2610 華航 (+13,562 張)、3711 日月光投控 (+10,149 張)、1101 台泥 (+8,703 張)；週賣超前三為 8046 南電 (-9,617 張)、2885 元大金 (-9,127 張)、6147 頎邦 (-7,185 張)
- **總持股張數排行**：2303 聯電 102,790 張、1303 南亞 75,323 張、3711 日月光投控 61,407 張、2330 台積電 52,972.5 張（重返第四，25 檔 ETF）、3037 欣興 50,665.6 張

### 📁 更新檔案
- `wiki/金融投資/主動型ETF持股明細.xlsx`
- `wiki/金融投資/主動型ETF持股彙總.md`
- `wiki/金融投資/主動型ETF持股變動.md`
- `wiki/金融投資/台灣ETF比較清單.xlsx`
- `wiki/金融投資/images/20261204_additions.png`
- `wiki/金融投資/images/20261204_reductions.png`
- `wiki/金融投資/images/active_etf_top_additions.png`
- `wiki/金融投資/images/active_etf_top_reductions.png`
- `wiki/金融投資/dashboard_data.js`
- `每日筆記/2026-12-04.md`

---

## 2026-12-03 ── 主動型 ETF 持股日更（第 131 次）

### ✅ 完成

1. **主動型 ETF 持股日更（20261203，第 131 次）**：
   - 抓取 31 檔主動型 ETF，共 1,711 筆持股明細，寫入工作表 `20261203`，並與 `20261202` 進行增量差異比對完成。
   - 每日個股合計：累計 30,484 列歷史數據（42 個交易日完整紀錄）。
   - 週加減碼統計（20261127 → 20261203）：週加碼 330 筆、週減碼 208 筆。
2. **圖表與儀表板同步更新**：
   - 生成買進圖表：`20261203_additions.png` & `active_etf_top_additions.png`。
   - 生成賣出圖表：`20261203_reductions.png` & `active_etf_top_reductions.png`。
   - `dashboard_data.js` 重新計算 451 檔個股歷史趨勢、買賣訊號與最新收盤價完成。
   - 同步更新 `主動型ETF持股彙總.md`、`主動型ETF持股變動.md` 與 `台灣ETF比較清單.xlsx`。

### 📈 今日加減碼焦點
- **最大加碼**：1815 富喬 +2,216 張（累計 24,336.9 張）、3264 欣銓 +2,138 張（連兩日大買，累計 15,008 張）、3711 日月光投控 +1,086 張（累計逼近 6 萬張達 59,311 張）、8415 大國鋼 +907 張、2313 華通 +700 張、6278 台表科 +681 張、1519 華城 +532 張、3189 景碩 +383 張、2383 台光電 +347 張、3702 大聯大 +332 張
- **最大減碼**：8046 南電 -2,021 張（降至 12,118 張）、2885 元大金 -1,923 張（降至 23,836.6 張）、3231 緯創 -1,588 張、3037 欣興 -1,382 張（降至 53,165.6 張）、6274 台燿 -965 張、5904 寶雅* -598 張、4958 臻鼎-KY -493 張、2408 南亞科 -397 張、5439 高技 -364 張（全數出清）、3450 聯鈞 -299 張；2330 台積電 -217 張（降至 52,972.5 張維持 25 檔 ETF 持有首位）
- **總持股張數排行**：2303 聯電 102,790 張、1303 南亞 74,323 張、3711 日月光投控 59,311 張、3037 欣興 53,165.6 張、2330 台積電 52,972.5 張

### 📁 更新檔案
- `wiki/金融投資/主動型ETF持股明細.xlsx`
- `wiki/金融投資/主動型ETF持股彙總.md`
- `wiki/金融投資/主動型ETF持股變動.md`
- `wiki/金融投資/台灣ETF比較清單.xlsx`
- `wiki/金融投資/images/20261203_additions.png`
- `wiki/金融投資/images/20261203_reductions.png`
- `wiki/金融投資/images/active_etf_top_additions.png`
- `wiki/金融投資/images/active_etf_top_reductions.png`
- `wiki/金融投資/dashboard_data.js`
- `每日筆記/2026-12-03.md`

---

## 2026-12-02 ── 主動型 ETF 持股日更（第 130 次）

### ✅ 完成

1. **主動型 ETF 持股日更（20261202，第 130 次）**：
   - 抓取 31 檔主動型 ETF，共 1,710 筆持股明細，寫入工作表 `20261202`，並與 `20261201` 進行增量差異比對完成。
   - 每日個股合計：累計 29,782 列歷史數據（41 個交易日完整紀錄）。
   - 週加減碼統計（20261127 → 20261202）：週加碼 275 筆、週減碼 181 筆。
2. **圖表與儀表板同步更新**：
   - 生成買進圖表：`20261202_additions.png` & `active_etf_top_additions.png`。
   - 生成賣出圖表：`20261202_reductions.png` & `active_etf_top_reductions.png`。
   - `dashboard_data.js` 重新計算 449 檔個股歷史趨勢、買賣訊號與最新收盤價完成。
   - 同步更新 `主動型ETF持股彙總.md`、`主動型ETF持股變動.md` 與 `台灣ETF比較清單.xlsx`。

### 📈 今日加減碼焦點
- **最大加碼**：2610 華航 +13,952 張（暴增至 15,854 張）、2609 陽明 +5,976 張（累計 8,292 張）、3264 欣銓 +4,000 張（累計 12,870 張）、1101 台泥 +3,682 張（累計 8,879 張）、1802 台玻 +2,242 張、2603 長榮 +1,324 張、3711 日月光投控 +1,087 張（累計 58,225 張）、2355 敬鵬 +1,055 張（全新建倉）、8415 大國鋼 +898 張、3149 正達 +857 張
- **最大減碼**：8046 南電 -3,552 張（降至 14,139 張）、2885 元大金 -2,405 張、2408 南亞科 -2,154 張、2891 中信金 -2,065 張、3037 欣興 -1,505 張（降至 54,547.6 張）、2882 國泰金 -1,491 張、2344 華邦電 -1,428 張、3189 景碩 -1,173 張、6285 啟碁 -1,081 張、2881 富邦金 -1,078 張；2330 台積電 -296 張（降至 53,189.5 張維持 25 檔 ETF 持有首位）
- **總持股張數排行**：2303 聯電 102,748 張、1303 南亞 74,160 張、3711 日月光投控 58,225 張、3037 欣興 54,547.6 張、2330 台積電 53,189.5 張

### 📁 更新檔案
- `wiki/金融投資/主動型ETF持股明細.xlsx`
- `wiki/金融投資/主動型ETF持股彙總.md`
- `wiki/金融投資/主動型ETF持股變動.md`
- `wiki/金融投資/台灣ETF比較清單.xlsx`
- `wiki/金融投資/images/20261202_additions.png`
- `wiki/金融投資/images/20261202_reductions.png`
- `wiki/金融投資/images/active_etf_top_additions.png`
- `wiki/金融投資/images/active_etf_top_reductions.png`
- `wiki/金融投資/dashboard_data.js`
- `每日筆記/2026-12-02.md`

---

## 2026-12-01 ── 主動型 ETF 持股日更（第 129 次）

### ✅ 完成

1. **主動型 ETF 持股日更（20261201，第 129 次）**：
   - 抓取 31 檔主動型 ETF，共 1,701 筆持股明細，寫入工作表 `20261201`，並與 `20261130` 進行增量差異比對完成。
   - 每日個股合計：累計 29,081 列歷史數據（40 個交易日完整紀錄）。
   - 週加減碼統計（20261127 → 20261201）：週加碼 225 筆、週減碼 141 筆。
2. **圖表與儀表板同步更新**：
   - 生成買進圖表：`20261201_additions.png` & `active_etf_top_additions.png`。
   - 生成賣出圖表：`20261201_reductions.png` & `active_etf_top_reductions.png`。
   - `dashboard_data.js` 重新計算 448 檔個股歷史趨勢、買賣訊號與最新收盤價完成。
   - 同步更新 `主動型ETF持股彙總.md`、`主動型ETF持股變動.md` 與 `台灣ETF比較清單.xlsx`。

### 📈 今日加減碼焦點
- **最大加碼**：2303 聯電 +7,081 張（累計突破 **102,748 張**，14 檔 ETF）、3189 景碩 +3,949 張（累計 20,392 張）、2618 長榮航 +3,746 張（累計 25,950 張）、1409 新纖 +3,308 張（全新建倉）、2609 陽明 +2,237 張、3711 日月光投控 +2,129 張（累計 57,138 張，躍居總持股第三）、3702 大聯大 +1,958 張、2344 華邦電 +1,825 張、9933 中鼎 +1,515 張、3264 欣銓 +1,493 張、1303 南亞 +1,210 張；2330 台積電 +69 張（累計 53,485.5 張，維持 25 檔 ETF 持有首位）
- **最大減碼**：2887 台新新光金 -3,384 張（降至 37,331.5 張）、6147 頎邦 -3,185 張（剩 265 張）、2449 京元電子 -2,470 張、1605 華新 -2,433 張、2883 凱基金 -2,164 張、2801 彰銀 -2,150 張（全數出清）、2890 永豐金 -1,436 張、2027 大成鋼 -1,399 張、3231 緯創 -1,346 張、2615 萬海 -1,294 張
- **總持股張數排行**：2303 聯電 102,748 張、1303 南亞 73,428 張、3711 日月光投控 57,138 張、3037 欣興 56,052.6 張、2330 台積電 53,485.5 張

### 📁 更新檔案
- `wiki/金融投資/主動型ETF持股明細.xlsx`
- `wiki/金融投資/主動型ETF持股彙總.md`
- `wiki/金融投資/主動型ETF持股變動.md`
- `wiki/金融投資/台灣ETF比較清單.xlsx`
- `wiki/金融投資/images/20261201_additions.png`
- `wiki/金融投資/images/20261201_reductions.png`
- `wiki/金融投資/images/active_etf_top_additions.png`
- `wiki/金融投資/images/active_etf_top_reductions.png`
- `wiki/金融投資/dashboard_data.js`
- `每日筆記/2026-12-01.md`

---

## 2026-11-30 ── 主動型 ETF 持股日更（第 128 次）

### ✅ 完成

1. **主動型 ETF 持股日更（20261130，第 128 次）**：
   - 抓取 31 檔主動型 ETF，共 1,699 筆持股明細，寫入工作表 `20261130`，並與 `20261127` 進行增量差異比對完成。
   - 每日個股合計：累計 28,380 列歷史數據（39 個交易日完整紀錄）。
   - 週加減碼統計（20261127 → 20261130）：本週初起計週加碼 93 筆、週減碼 58 筆。
2. **圖表與儀表板同步更新**：
   - 生成買進圖表：`20261130_additions.png` & `active_etf_top_additions.png`。
   - 生成賣出圖表：`20261130_reductions.png` & `active_etf_top_reductions.png`。
   - `dashboard_data.js` 重新計算 440 檔個股歷史趨勢、買賣訊號與最新收盤價完成。
   - 同步更新 `主動型ETF持股彙總.md`、`主動型ETF持股變動.md` 與 `台灣ETF比較清單.xlsx`。

### 📈 今日加減碼焦點
- **最大加碼**：1101 台泥 +5,021 張（激增至 5,197 張）、3711 日月光投控 +3,751 張（累計達 55,009 張，超越台積電躍居總持股第四）、2618 長榮航 +2,424 張（累計 22,204 張）、6285 啟碁 +2,184 張（累計 8,710 張）、1303 南亞 +2,085 張（累計 72,218 張）、6278 台表科 +1,603 張、2301 光寶科 +1,335 張、2313 華通 +1,000 張、3105 穩懋 +848 張、2449 京元電子 +714 張
- **最大減碼**：2885 元大金 -4,600 張（降至 28,363.5 張）、2891 中信金 -4,200 張（降至 27,862 張）、6147 頎邦 -4,000 張（降至 3,450 張）、2882 國泰金 -2,800 張、2344 華邦電 -2,431 張、8046 南電 -2,138 張、2603 長榮 -2,100 張、2881 富邦金 -2,050 張、8150 南茂 -2,032 張、2408 南亞科 -1,577 張；2330 台積電調節 -300 張（降至 53,416.5 張維持 25 檔 ETF 持有首位）
- **總持股張數排行**：2303 聯電 95,667 張、1303 南亞 72,218 張、3037 欣興 56,959.6 張、3711 日月光投控 55,009 張、2330 台積電 53,416.5 張

### 📁 更新檔案
- `wiki/金融投資/主動型ETF持股明細.xlsx`
- `wiki/金融投資/主動型ETF持股彙總.md`
- `wiki/金融投資/主動型ETF持股變動.md`
- `wiki/金融投資/台灣ETF比較清單.xlsx`
- `wiki/金融投資/images/20261130_additions.png`
- `wiki/金融投資/images/20261130_reductions.png`
- `wiki/金融投資/images/active_etf_top_additions.png`
- `wiki/金融投資/images/active_etf_top_reductions.png`
- `wiki/金融投資/dashboard_data.js`
- `每日筆記/2026-11-30.md`

---

## 2026-11-27 ── 主動型 ETF 持股日更與本週完整結算（第 127 次）

### ✅ 完成

1. **主動型 ETF 持股日更與週結算（20261127，第 127 次）**：
   - 抓取 31 檔主動型 ETF，共 1,698 筆持股明細，寫入工作表 `20261127`，並與 `20261126` 進行增量差異比對完成。
   - 每日個股合計：累計 27,678 列歷史數據（38 個交易日完整紀錄）。
   - 週加減碼統計（20261120 → 20261127 完整週結算）：本週加碼 410 筆、本週減碼 164 筆。
2. **圖表與儀表板同步更新**：
   - 生成買進圖表：`20261127_additions.png` & `active_etf_top_additions.png`。
   - 生成賣出圖表：`20261127_reductions.png` & `active_etf_top_reductions.png`。
   - `dashboard_data.js` 重新計算 437 檔個股歷史趨勢、買賣訊號與週五收盤價完成。
   - 同步更新 `主動型ETF持股彙總.md`、`主動型ETF持股變動.md` 與 `台灣ETF比較清單.xlsx`。

### 📈 今日加減碼焦點
- **最大加碼**：2618 長榮航 +3,000 張（累計 19,780 張）、2344 華邦電 +2,935 張（累計 9,440 張）、3036 文曄 +1,095 張（累計 8,256 張）、2408 南亞科 +1,090 張（累計 11,171 張）、2316 楠梓電 +1,032 張（全新建倉）、6285 啟碁 +830 張、2606 裕民 +784 張、1560 中砂 +620 張、2881 富邦金 +620 張、3711 日月光投控 +556 張（累計突破 51,258 張）、2330 台積電 +106 張（累計 53,716.5 張，25 檔 ETF 重押）
- **最大減碼**：8046 南電 -2,511 張（降至 20,815 張）、3026 禾伸堂 -500 張、4958 臻鼎-KY -359 張、2327 國巨* -300 張、3450 聯鈞 -300 張、3653 健策 -163 張
- **總持股張數排行**：2303 聯電 95,668 張、1303 南亞 70,133 張（突破 7 萬張！）、3037 欣興 57,007.6 張、2330 台積電 53,716.5 張、3711 日月光投控 51,258 張

### 📁 更新檔案
- `wiki/金融投資/主動型ETF持股明細.xlsx`
- `wiki/金融投資/主動型ETF持股彙總.md`
- `wiki/金融投資/主動型ETF持股變動.md`
- `wiki/金融投資/台灣ETF比較清單.xlsx`
- `wiki/金融投資/images/20261127_additions.png`
- `wiki/金融投資/images/20261127_reductions.png`
- `wiki/金融投資/images/active_etf_top_additions.png`
- `wiki/金融投資/images/active_etf_top_reductions.png`
- `wiki/金融投資/dashboard_data.js`
- `每日筆記/2026-11-27.md`

---

## 2026-11-26 ── 主動型 ETF 持股日更（第 126 次）

### ✅ 完成

1. **主動型 ETF 持股日更（20261126，第 126 次）**：
   - 抓取 31 檔主動型 ETF，共 1,695 筆持股明細，寫入工作表 `20261126`，並與 `20261125` 進行增量差異比對完成。
   - 每日個股合計：累計 26,976 列歷史數據（37 個交易日）。
   - 週加減碼統計（20261120 → 20261126）：週加碼 391 筆、週減碼 153 筆。
2. **圖表與儀表板同步更新**：
   - 生成買進圖表：`20261126_additions.png` & `active_etf_top_additions.png`。
   - 生成賣出圖表：`20261126_reductions.png` & `active_etf_top_reductions.png`。
   - `dashboard_data.js` 重新計算 436 檔個股歷史趨勢、買賣訊號與最新收盤價完成。
   - 同步更新 `主動型ETF持股彙總.md` 與 `主動型ETF持股變動.md`。

### 📈 今日加減碼焦點
- **最大加碼**：4938 和碩 +3,806 張（累計 13,936 張）、3711 日月光投控 +3,690 張（累計突破 50,702 張）、1605 華新 +3,550 張（累計 17,888 張）、3231 緯創 +2,313 張（累計 39,063 張）、1303 南亞 +1,453 張（累計 69,923 張）、2891 中信金 +1,375 張（累計 32,062 張）、2368 金像電 +1,313 張（累計 23,313 張）、2408 南亞科 +935 張、8150 南茂 +795 張、3036 文曄 +791 張
- **最大減碼**：2027 大成鋼 -7,143 張（砍半至 6,170 張）、2481 強茂 -1,410 張（近乎出清剩 6 張）、2486 一詮 -1,139 張（全數出清歸零）、2301 光寶科 -693 張、3037 欣興 -619 張、6531 愛普* -430 張、4551 智伸科 -243 張、4958 臻鼎-KY -235 張、3450 聯鈞 -205 張
- **總持股張數排行**：2303 聯電 95,668 張、1303 南亞 69,923 張、3037 欣興 56,967 張、2330 台積電 53,610 張、3711 日月光投控 50,702 張

### 📁 更新檔案
- `wiki/金融投資/主動型ETF持股明細.xlsx`
- `wiki/金融投資/主動型ETF持股彙總.md`
- `wiki/金融投資/主動型ETF持股變動.md`
- `wiki/金融投資/台灣ETF比較清單.xlsx`
- `wiki/金融投資/images/20261126_additions.png`
- `wiki/金融投資/images/20261126_reductions.png`
- `wiki/金融投資/images/active_etf_top_additions.png`
- `wiki/金融投資/images/active_etf_top_reductions.png`
- `wiki/金融投資/dashboard_data.js`
- `每日筆記/2026-11-26.md`

---

## 2026-11-25 ── 主動型 ETF 持股日更（第 125 次）

### ✅ 完成

1. **主動型 ETF 持股日更（20261125，第 125 次）**：
   - 抓取 31 檔主動型 ETF，共 1,699 筆持股明細，寫入工作表 `20261125`，並與 `20261124` 進行增量差異比對完成。
   - 每日個股合計：累計 26,274 列歷史數據（36 個交易日）。
   - 週加減碼統計（20261120 → 20261125）：週加碼 306 筆、週減碼 131 筆。
2. **圖表與儀表板同步更新**：
   - 生成買進圖表：`20261125_additions.png` & `active_etf_top_additions.png`。
   - 生成賣出圖表：`20261125_reductions.png` & `active_etf_top_reductions.png`。
   - `dashboard_data.js` 重新計算 435 檔個股歷史趨勢與買賣訊號完成。
   - 同步更新 `主動型ETF持股彙總.md` 與 `主動型ETF持股變動.md`。

### 📈 今日加減碼焦點
- **最大加碼**：2891 中信金 +8,091 張（累計 30,687 張）、2885 元大金 +7,007 張（累計 32,440 張）、2886 兆豐金 +6,778 張（累計 29,940 張）、2887 台新新光金 +6,000 張（累計 40,666 張）、3711 日月光投控 +5,186 張（累計 47,012 張）、2882 國泰金 +4,291 張、1303 南亞 +4,192 張、2303 聯電 +3,944 張、2881 富邦金 +3,149 張、2330 台積電 +2,735 張（突破 53,492 張）
- **最大減碼**：8046 南電 -1,115 張、8021 尖點 -985 張、5904 寶雅* -512 張、2317 鴻海 -349 張、2382 廣達 -258 張

### 📁 更新檔案
- `wiki/金融投資/主動型ETF持股明細.xlsx`
- `wiki/金融投資/主動型ETF持股彙總.md`
- `wiki/金融投資/主動型ETF持股變動.md`
- `wiki/金融投資/images/20261125_additions.png`
- `wiki/金融投資/images/20261125_reductions.png`
- `wiki/金融投資/images/active_etf_top_additions.png`
- `wiki/金融投資/images/active_etf_top_reductions.png`
- `wiki/金融投資/dashboard_data.js`
- `每日筆記/2026-11-25.md`

---

## 2026-11-24 ── 主動型 ETF 持股日更（第 124 次）

### ✅ 完成

1. **主動型 ETF 持股日更（20261124，第 124 次）**：
   - 抓取 31 檔主動型 ETF，共 1,681 筆持股明細，寫入工作表 `20261124`，並與 `20261123` 進行增量差異比對完成。
   - 每日個股合計：累計 25,568 列歷史數據（35 個交易日）。
   - 週加減碼統計（20261120 → 20261124）：週加碼 198 筆、週減碼 101 筆。
2. **圖表與儀表板同步更新**：
   - 生成買進圖表：`20261124_additions.png` & `active_etf_top_additions.png`。
   - 生成賣出圖表：`20261124_reductions.png` & `active_etf_top_reductions.png`。
   - `dashboard_data.js` 重新計算 434 檔個股歷史趨勢與買賣訊號完成。
   - 同步更新 `主動型ETF持股彙總.md` 與 `主動型ETF持股變動.md`。

### 📈 今日加減碼焦點
- **最大加碼**：2618 長榮航 +9,765 張（持股翻倍至 16,780 張）、2882 國泰金 +8,361 張（累計 27,068 張）、2382 廣達 +3,771 張（累計 6,208 張）、2603 長榮 +2,658 張（累計 5,107 張）、2884 玉山金 +1,525 張、2330 台積電 +694 張（突破 50,757 張，涵蓋 25 檔 ETF）
- **最大減碼**：1301 台塑 -1,302 張、3037 欣興 -1,260 張、2377 微星 -581 張、3036 文曄 -383 張、2368 金像電 -332 張

### 📁 更新檔案
- `wiki/金融投資/主動型ETF持股明細.xlsx`
- `wiki/金融投資/主動型ETF持股彙總.md`
- `wiki/金融投資/主動型ETF持股變動.md`
- `wiki/金融投資/images/20261124_additions.png`
- `wiki/金融投資/images/20261124_reductions.png`
- `wiki/金融投資/images/active_etf_top_additions.png`
- `wiki/金融投資/images/active_etf_top_reductions.png`
- `wiki/金融投資/dashboard_data.js`
- `每日筆記/2026-11-24.md`

---

## 2026-11-23 ── 主動型 ETF 持股日更（第 123 次）

### ✅ 完成

1. **主動型 ETF 持股日更（20261123，第 123 次）**：
   - 抓取 31 檔主動型 ETF，共 1,674 筆持股明細，寫入工作表 `20261123`，並與 `20261120` 進行增量差異比對完成。
   - 每日個股合計：累計 24,865 列歷史數據。
   - 週加減碼統計（20261120 → 20261123）：週加碼 146 筆、週減碼 82 筆。
2. **圖表與儀表板同步更新**：
   - 生成買進圖表：`20261123_additions.png` & `active_etf_top_additions.png`。
   - 生成賣出圖表：`20261123_reductions.png` & `active_etf_top_reductions.png`。
   - `dashboard_data.js` 重新計算 432 檔個股歷史趨勢與買賣訊號完成。
   - 同步更新 `主動型ETF持股彙總.md` 與 `主動型ETF持股變動.md`。

### 📈 今日加減碼焦點
- **最大加碼**：2303 聯電 +1,554 張（跨 13 檔 ETF 大幅回補，累計 91,677 張）、2344 華邦電 +485 張、3231 緯創 +301 張、3105 穩懋 +297 張、3653 健策 +278 張（跨 20 檔 ETF）
- **最大減碼**：2603 長榮 -2,925 張（00400A 大砍 2,936 張刪除持股）、2327 國巨* -2,493 張、2481 強茂 -2,400 張、3264 欣銓 -2,356 張、3265 台星科 -2,241 張

### 📁 更新檔案
- `wiki/金融投資/主動型ETF持股明細.xlsx`
- `wiki/金融投資/主動型ETF持股彙總.md`
- `wiki/金融投資/主動型ETF持股變動.md`
- `wiki/金融投資/images/20261123_additions.png`
- `wiki/金融投資/images/20261123_reductions.png`
- `wiki/金融投資/images/active_etf_top_additions.png`
- `wiki/金融投資/images/active_etf_top_reductions.png`
- `wiki/金融投資/dashboard_data.js`
- `每日筆記/2026-11-23.md`

---

## 2026-11-21 ── 安裝 Script2Film 影片製作技能 & 完成《堆高機的運作原理》成片與排版優化

### ✅ 完成

1. **安裝 `script2film` 完整技能與工具庫**：
   - 來源倉庫：`https://github.com/notoriouslab/script2film.git`
   - 安裝位置：`skills/script2film/`
   - 包含主技能 `script2film`、分鏡導演 `ve-director`、生成擴充 `google-flow`。
2. **依賴環境配置與驗證**：
   - 安裝 Python 核心套件：`pytest`, `opencc-python-reimplemented`, `soundfile`, `edge-tts`。
   - 安裝 Node 依賴：HyperFrames v0.7.111, GSAP 3.12.2。
   - 下載 HyperFrames 渲染瀏覽器核心 Chrome Headless Shell。
   - 下載 Google Noto 思源黑體與宋體可變字型（`NotoSansTC-Variable.ttf`、`NotoSerifTC-Variable.ttf`）。
   - 修訂 `tools/doctor/doctor.py` 支援 Windows 系統路徑與 chrome-headless-shell.exe 偵測。
   - 通過 `doctor.py --skip voice` 與 `doc_lint.py` 驗證。
3. **首支 VOX 科普短影音《堆高機的運作原理》全流程實作並輸出成片**：
   - 企劃與文稿：`skills/script2film/projects/forklift/doc.json`，色版 `lecture-tech`。
   - 旁白語音合成：開發並執行 `tools/tts/edge_pipeline.py`，使用 `zh-TW-YunJheNeural` 產出 41.5 秒高品質旁白。
   - 逐字對時：開發 `tools/tts/make_words_json.py`，產出 `audio.words.json`，`doc_align.py` 成功對齊時間軸（worst match 1.00）並生成繁中字幕。
   - 程式場景渲染：`doc_code.py` 成功渲染 5 大動態場景（直覺對照、力矩平衡公式、穩定性三角形、側翻誘因、力量拆解）。
   - 剪輯合成與質檢：`doc_cut.py` 成功渲染出最終成片 `projects/forklift/cut_lecture-tech/output.mp4`（42.40 秒），通過 `check.py` 檢驗（-14.0 LUFS、0 黑格、音畫誤差 0.000s）。
4. **字卡佈局引擎優化（解決結尾字卡互相疊到問題）**：
   - 修改 `skills/ve-director/doc/scenes/breakdown.js`：加入自適應防重疊推開演算（保持上下卡片 $\ge 40\text{ px}$ 安全間距）、調適 Y 軸座標與字級大小。
   - 優化 `projects/forklift/doc.json` B5 文案：精煉為「搬運物理系統」、「槓桿力矩平衡」、「帕斯卡液壓倍增」，徹底杜絕折行遮擋。
   - 通過 `test_breakdown.py` 18 項測試，重新渲染成片並通過 `check.py`。
5. **Windows 平台相容性全域加固**：
   - `doc_common.py`：`sh()` 自動相容 Windows Python 解譯器調用。
   - `doc_cut.py`：Windows symlink 權限不足時自動 fallback 至 `shutil.copy2`。
   - `plan2concat_mcp.py`：`loudnorm` 加入 Windows 檔案鎖定重試與複製機制，徹底解決 WinError 5。

---

## 2026-11-20 ── 主動型 ETF 持股日更（第 122 次）

### ✅ 完成

1. **主動型 ETF 持股日更（20261120，第 122 次）**：
   - 抓取 31 檔主動型 ETF，共 1,693 筆持股明細，寫入工作表 `20261120`，與 `20261119` 比對完成。
   - 每日個股合計：累計 24,166 列。
   - 新增個股 10 筆、刪除個股 16 筆。
2. **週加減碼統計（20261113 → 20261120）**：週加碼 318 筆、週減碼 198 筆。
3. **每日個股合計與視覺化**：圖表（`20261120_additions.png`、`20261120_reductions.png`）已生成。
4. **Dashboard 更新**：`dashboard_data.js` 更新完成。

### 📈 今日加減碼亮點
- **最大加碼**：3037 欣興 +2,000 張、7788 松川精密 +1,752 張、2303 聯電 +1,554 張
- **最大減碼**：2303 聯電 -8,236 張（跨 ETF 淨減碼逾 6,600 張）、2027 大成鋼 -6,861 張、2610 華航 -4,139 張
- **換股亮點**：00982A 群益台灣強棒持續劇烈換股（刪除光寶科、環球晶、聯電、中美晶等 11 檔）；00400A 買進聚陽、欣銓、緯穎、啟碁、研華

### 📁 更新檔案
- `wiki/金融投資/主動型ETF持股明細.xlsx`
- `wiki/金融投資/主動型ETF持股彙總.md`
- `wiki/金融投資/主動型ETF持股變動.md`
- `wiki/金融投資/images/20261120_additions.png`
- `wiki/金融投資/images/20261120_reductions.png`
- `wiki/金融投資/images/active_etf_top_additions.png`
- `wiki/金融投資/images/active_etf_top_reductions.png`
- `wiki/金融投資/dashboard_data.js`
- `每日筆記/2026-11-20.md`

---

## 2026-11-19 ── 主動型 ETF 持股日更（第 121 次）

### ✅ 完成

1. **主動型 ETF 持股日更（20261119，第 121 次）**：
   - 抓取 31 檔主動型 ETF，共 1,700 筆持股明細，寫入工作表 `20261119`，與 `20261118` 比對完成。
   - 每日個股合計：累計 23,465 列。
   - 新增個股 4 筆、刪除個股 15 筆。
2. **週加減碼統計（20261113 → 20261119）**：週加碼 292 筆、週減碼 180 筆。
3. **每日個股合計與視覺化**：圖表（`20261119_additions.png`、`20261119_reductions.png`）已生成。
4. **Dashboard 更新**：`dashboard_data.js` 更新完成。

### 📈 今日加減碼亮點
- **最大加碼**：3028 增你強 +3,072 張（連續兩日大加碼）、3702 大聯大 +1,965 張、2441 超豐 +1,645 張
- **最大減碼**：2327 國巨* -2,600 張、2408 南亞科 -2,344 張、8070 長華* -2,271 張
- **換股亮點**：00408A 第一金優股息大幅換股（刪除緯穎、南亞科、國巨*）

### 📁 更新檔案
- `wiki/金融投資/主動型ETF持股明細.xlsx`
- `wiki/金融投資/主動型ETF持股彙總.md`
- `wiki/金融投資/主動型ETF持股變動.md`
- `wiki/金融投資/images/20261119_additions.png`
- `wiki/金融投資/images/20261119_reductions.png`
- `wiki/金融投資/images/active_etf_top_additions.png`
- `wiki/金融投資/images/active_etf_top_reductions.png`
- `wiki/金融投資/dashboard_data.js`
- `每日筆記/2026-11-19.md`

---

## 2026-11-18 ── 主動型 ETF 持股日更（第 120 次 🎉整數里程碑）

### ✅ 完成

1. **主動型 ETF 持股日更（20261118，第 120 次）**：
   - 抓取 31 檔主動型 ETF，共 1,712 筆持股明細，寫入工作表 `20261118`，與 `20261117` 比對完成。
   - 每日個股合計：累計 22,761 列。
   - 新增個股 26 筆、刪除個股 22 筆。
2. **週加減碼統計（20261113 → 20261118）**：週加碼 262 筆、週減碼 156 筆，寫入「週加碼」「週減碼」分頁。
3. **每日個股合計與視覺化**：`add_daily_stock_total.py` 完成，圖表（`20261118_additions.png`、`20261118_reductions.png`）已生成。
4. **Dashboard 更新**：`generate_dashboard_data.py` 成功輸出 `wiki/金融投資/dashboard_data.js`（429 檔股票價格資料）。

### 📈 今日加減碼亮點
- **最大加碼**：1326 台化 +5,000 張、3231 緯創 +3,000 張、4938 和碩 +3,000 張
- **最大減碼**：2609 陽明 -2,296 張、8070 長華* -2,271 張、5425 台半 -1,985 張
- **換股亮點**：00982A 群益台灣強棒大幅重組，新增 15+ 個持股（瑞昱、金像電、啟碁、超豐等）

### 📁 更新檔案
- `wiki/金融投資/主動型ETF持股明細.xlsx`（主要資料來源）
- `wiki/金融投資/主動型ETF持股彙總.md`
- `wiki/金融投資/主動型ETF持股變動.md`
- `wiki/金融投資/images/20261118_additions.png`
- `wiki/金融投資/images/20261118_reductions.png`
- `wiki/金融投資/images/active_etf_top_additions.png`
- `wiki/金融投資/images/active_etf_top_reductions.png`
- `wiki/金融投資/dashboard_data.js`
- `每日筆記/2026-11-18.md`

---

## 2026-11-17 ── 主動型 ETF 持股日更（第 119 次）

### ✅ 完成

1. **主動型 ETF 持股日更（20261117，第 119 次）**：
   - 抓取 31 檔主動型 ETF，共 1,712 筆持股明細，寫入工作表 `20261117`，與 `20261116` 比對完成。
   - `add_weekly_summary.py`：週加碼 131 筆、週減碼 84 筆。
   - `add_daily_stock_total.py`：每日個股合計更新至 22,055 列，自動產生 Top 10 圖表（`20261117_additions.png`、`20261117_reductions.png`）。
   - `generate_dashboard_data.py`：30 個日期分頁解析完成，`dashboard_data.js` 重新生成。
2. **今日加減碼與換股重大亮點**：
   - **加碼 Top 10**：台積電大爆買 (+28,916 張)、台新新光金 (+16,760 張)、大成鋼 (+16,575 張)、南亞 (+14,600 張)、兆豐金 (+13,322 張)、台化 (+10,900 張)、聯發科 (+10,065 張)、富喬 (+7,000 張)、國泰金 (+6,000 張)、南電 (+4,746 張)。
   - **減碼部分**：南電 (-8,987 張)、南亞 (-4,915 張)、華邦電 (-1,078 張)、順達 (-1,030 張)、台塑化 (-860 張)、南亞科 (-765 張)、辛耘 (-763 張)、台燿 (-750 張)、欣興 (-714 張)、聯茂 (-439 張)。
   - **重大換股**：
     - 00993A（安聯台灣）大規模換血：新進 10 檔（貿聯-KY、尖點、群聯、元大金、凱基金、世芯-KY、富邦金、大聯大、光寶科、新代），出清 10 檔（聯電、緯創、緯穎、聯強、大成鋼、帆宣、致茂、裕民、穎崴、智邦）。
     - 00407A 新進長榮航 (+1,450 張)、儒鴻 (+200 張)，出清弘塑與亞德客-KY；00403A 新進世芯-KY (+50 張)；00982A 新進 LINEPAY (+58 張)；00400A 出清京元電子 (999 張)。

### 📁 重要異動檔案

- `wiki/金融投資/主動型ETF持股明細.xlsx`（+1 日期分頁 `20261117`，共 30 日）
- `wiki/金融投資/dashboard_data.js`
- `wiki/金融投資/images/20261117_additions.png`
- `wiki/金融投資/images/20261117_reductions.png`
- `wiki/金融投資/images/active_etf_top_additions.png`
- `wiki/金融投資/images/active_etf_top_reductions.png`
- `wiki/金融投資/主動型ETF持股變動.md`
- `wiki/金融投資/主動型ETF持股彙總.md`
- `wiki/金融投資/台灣ETF比較清單.xlsx`
- `每日筆記/2026-11-17.md`

---

## 2026-11-16 ── 主動型 ETF 持股日更（第 118 次）

### ✅ 完成

1. **主動型 ETF 持股日更（20261116，第 118 次）**：
   - 抓取 31 檔主動型 ETF，共 1,722 筆持股明細，寫入工作表 `20261116`，與 `20261113` 比對完成。
   - `add_weekly_summary.py`：週加碼 69 筆、週減碼 35 筆。
   - `add_daily_stock_total.py`：每日個股合計更新至 21,342 列，自動產生 Top 10 圖表（`20261116_additions.png`、`20261116_reductions.png`）。
   - `generate_dashboard_data.py`：29 個日期分頁解析完成，`dashboard_data.js` 重新生成。
2. **今日加減碼亮點**：
   - 加碼 Top 10：南亞 (+17,057 張)、大成鋼 (+16,531 張)、元大金 (+14,521 張)、玉山金 (+9,000 張)、日月光投控 (+7,679 張)、長華* (+7,554 張)、台半 (+6,605 張)、聯電 (+5,553 張回補)、國泰金 (+5,000 張)、亞翔 (+4,002 張)。
   - 減碼部分：台玻 (-9,679 張)、陽明 (-5,701 張)、技嘉 (-2,100 張)、順達 (-1,340 張)、長榮 (-1,309 張)、國泰金 (-1,062 張)、台燿 (-900 張)、光寶科 (-300 張)、日月光投控 (-236 張)、志聖 (-221 張)。
   - 換股亮點：00406A 新進上品 (+270 張)；00990A 新進 Palo Alto Networks (PANW) 與 Celestica (CLS)，出清 SpaceX 與 Semtech；00408A 出清中砂與華邦電；00992A 出清南俊國際；00994A 出清國巨*；00997A 出清 Okta。

### 📁 重要異動檔案

- `wiki/金融投資/主動型ETF持股明細.xlsx`（+1 日期分頁 `20261116`，共 29 日）
- `wiki/金融投資/dashboard_data.js`
- `wiki/金融投資/images/20261116_additions.png`
- `wiki/金融投資/images/20261116_reductions.png`
- `wiki/金融投資/images/active_etf_top_additions.png`
- `wiki/金融投資/images/active_etf_top_reductions.png`
- `wiki/金融投資/主動型ETF持股變動.md`
- `wiki/金融投資/主動型ETF持股彙總.md`
- `wiki/金融投資/台灣ETF比較清單.xlsx`
- `每日筆記/2026-11-16.md`

---

## 2026-11-14 ── 建立 AI-Vlog 旅遊照片影片自動剪輯技能

### ✅ 完成

1. **AI-Vlog 專用技能建置 (`skills/ai-vlog`)**：
   - 參考實測驗證之「AI 自動剪旅遊 Vlog 懶人包」（Notion 頁面：照片丟進去，用講的，AI 幫你剪成旅遊 Vlog）。
   - 訂定直式 9:16（1080×1920 30fps）、中心滿版裁切、細字排版、黑色陰影、安全邊界檢查、手機寬度 400px 自檢機制等 9 大核心剪輯規則。
   - 建立輔助腳本庫：
     - `check_env.py`：環境與工具相依性檢查（FFmpeg、中文字體、Python 套件）。
     - `heic_hdr_converter.py`：iPhone HEIC 批次轉 JPG，HDR（Dolby Vision / HLG）影片色域映射至 BT.709 SDR，防止畫面變灰。
     - `vlog_builder.py`：依據分鏡與字幕設定檔，產生各場景預覽圖、拼合 Contact Sheet、手機 400px 自檢圖，並以 FFmpeg 自動組合成成片與混音（`我的Vlog.mp4`）。
   - 建立提示詞與口述指南：`references/prompt_template.md`、`references/voice_story_guide.md`、`references/ffmpeg_recipes.md`。
2. **多代理跨平台鏡像同步**：
   - 鏡像同步至 `.agents/skills/ai-vlog/`、`.opencode/skills/ai-vlog/` 與 `C:\Users\Mark\.codex\skills\ai-vlog/`。
   - 更新 `opencode.json`，授權 `"ai-vlog": "allow"`。
   - 更新 `AGENTS.md`、`README.md`、`.agents/README.md`、`docs/AGENT_SHARED_SKILLS.md`。
3. **主動型 ETF 日更補更**：
   - 完成 2026-11-13（週五）第 117 次日更補更，31 檔 1,727 筆明細，新增 `20261113` 工作表與週加減碼結算，更新圖表與儀表板資料。

### 📁 重要異動檔案

- `skills/ai-vlog/`（全新專用技能目錄）
- `.agents/skills/ai-vlog/`
- `.opencode/skills/ai-vlog/`
- `C:\Users\Mark\.codex\skills\ai-vlog/`
- `opencode.json`
- `AGENTS.md`
- `README.md`
- `.agents/README.md`
- `docs/AGENT_SHARED_SKILLS.md`
- `handoff.md`
- `每日筆記/2026-11-14.md`

---

## 2026-11-13 ── 主動型 ETF 持股日更（第 117 次，2026-11-14 補更）

### ✅ 完成

1. **主動型 ETF 持股日更（20261113，第 117 次）**：
   - 抓取週五 31 檔主動型 ETF，共 1,727 筆，寫入 `20261113` 工作表，與 `20261112` 比對完成。
   - `add_weekly_summary.py`：週加碼 444 筆、週減碼 209 筆（20261106→20261113，完整週結算）。
   - `add_daily_stock_total.py`：每日個股合計更新至 20,628 列，自動產生 Top 10 圖表（`20261113_additions.png`、`20261113_reductions.png`）。
   - `generate_dashboard_data.py`：28 個日期分頁解析完成，`dashboard_data.js` 重新生成。
2. **週五加減碼亮點**：
   - 加碼 Top 10：中信金 (+3,900 張)、長華* (+1,000 張)、華航 (+848 張)、台積電 (+592 張)、鉅祥 (+552 張)、健鼎 (+520 張)、日月光投控 (+348 張)、金像電 (+256 張)、藥華藥 (+223 張)、貿聯-KY (+209 張)。
   - 減碼部分：聯電持續大減 (-6,065 張)、南亞科 (-2,300 張)、鴻海 (-2,173 張)、台燿 (-1,021 張)、台塑化 (-723 張)、致茂 (-604 張)、慧洋-KY (-600 張)。
   - 換股亮點：00400A 出清鴻海 (2,173 張) 與台塑化；00408A、00994A 同步新進大量並出清旺矽；00988A 出清 NVIDIA (200 張)；00990A 出清 Tesla (32.48 張)；00404A/00981A/00993A 執行台指期貨轉倉至 12 月。

### 📁 重要異動檔案

- `wiki/金融投資/主動型ETF持股明細.xlsx`（+1 日期分頁 `20261113`，共 28 日）
- `wiki/金融投資/dashboard_data.js`
- `wiki/金融投資/images/20261113_additions.png`
- `wiki/金融投資/images/20261113_reductions.png`
- `wiki/金融投資/images/active_etf_top_additions.png`
- `wiki/金融投資/images/active_etf_top_reductions.png`
- `wiki/金融投資/主動型ETF持股變動.md`
- `wiki/金融投資/主動型ETF持股彙總.md`
- `每日筆記/2026-11-13.md`

---

## 2026-11-12 ── 主動型 ETF 持股日更（第 116 次）

### ✅ 完成

1. **主動型 ETF 持股日更（20261112，第 116 次）**：
   - `collect_active_etf_holdings.py` 抓取 31 檔主動型 ETF，共 1,731 筆，寫入 `20261112` 工作表，與 `20261111` 比對完成。
   - `add_weekly_summary.py`：週加碼 436 筆、週減碼 197 筆（20261106→20261112）。
   - `add_daily_stock_total.py`：每日個股合計更新至 19,912 列，自動產生 Top 10 圖表（`20261112_additions.png`、`20261112_reductions.png`）。
   - `generate_dashboard_data.py`：27 個日期分頁解析完成，`dashboard_data.js` 重新生成。
2. **今日加減碼亮點**：
   - 加碼 Top 10：元大金 (+3,551 張)、統一 (+3,040 張)、大成鋼 (+2,759 張)、南亞科 (+1,668 張)、南亞 (+1,624 張)、遠傳 (+1,326 張)、力成 (+1,200 張)、華新 (+907 張)、勤誠 (+636 張)、日月光投控 (+493 張)。
   - 減碼部分：聯電大幅減碼 (-7,515 張)、陽明 (-2,553 張)、台表科 (-830 張)、長榮 (-818 張)、微星 (-800 張)、上海商銀 (-504 張)。
   - 換股亮點：00992A 大幅進場 **南亞科** (+1,296 張) 與 **勤誠** (+650 張)；00408A、00994A 同步回補智邦、穩懋、尖點；00990A 新進台達電 (171 張) 並出清 Apple (55.64 張)；00998A 新進星展集團控股並出清花旗與 ING。

### 📁 重要異動檔案

- `wiki/金融投資/主動型ETF持股明細.xlsx`（+1 日期分頁 `20261112`，共 27 日）
- `wiki/金融投資/dashboard_data.js`
- `wiki/金融投資/images/20261112_additions.png`
- `wiki/金融投資/images/20261112_reductions.png`
- `wiki/金融投資/images/active_etf_top_additions.png`
- `wiki/金融投資/images/active_etf_top_reductions.png`
- `wiki/金融投資/主動型ETF持股變動.md`
- `wiki/金融投資/主動型ETF持股彙總.md`
- `每日筆記/2026-11-12.md`

---

## 2026-11-11 ── 引進「Flow/Veo 宣傳動畫」技能與主動型 ETF 日更（第 115 次）

### ✅ 完成

1. **安裝與鏡像同步 `veo_promo_animation` 技能**：
   - 來源：[奕鈞老師教學網站](https://ijun-ai.com/media/veo-promo-animation/)。
   - 完整解壓縮並部署至：
     - `skills/veo_promo_animation/`（主技能庫）
     - `.agents/skills/veo_promo_animation/`（跨 Agent 鏡像區）
     - `.opencode/skills/veo_promo_animation/`（OpenCode 鏡像區）
     - `~/.codex/skills/veo_promo_animation/`（Codex 全域技能區）
     - `~/.claude/skills/veo_promo_animation/`（Claude Code 技能區）
   - 包含分鏡腳本規範（`SKILL.md`）、Codex 無字插圖生成（`scripts/storyboard_images.py`）、旁白對齊與停頓偵測（`scripts/voice_timing.py`）、影片鏡頭匹配（`scripts/identify_clips.py`）、金色光帶轉場與標題字幕渲染（`scripts/fxlib.py`、`render_overlay.py`、`render_clip.py`）、片尾捲動名單與音訊混音串接（`scripts/credits.py`、`assemble.py`）與瀏覽器操作輔助腳本（`scripts/veo_browser.js`）。
2. **跨 Agent 設定與文檔整合**：
   - 更新 `opencode.json`：開放 `"veo_promo_animation": "allow"` 權限。
   - 更新 `.agents/README.md`、`docs/AGENT_SHARED_SKILLS.md`、`AGENTS.md` 與 `README.md`，納入 Flow/Veo 成果影片流水線說明。
3. **主動型 ETF 持股日更（20261111，第 115 次）**：
   - `collect_active_etf_holdings.py` 抓取 31 檔主動型 ETF，共 1,740 筆，寫入 `20261111` 工作表，與 `20261110` 比對完成。
   - `add_weekly_summary.py`：週加碼 397 筆、週減碼 158 筆（20261106→20261111）。
   - `add_daily_stock_total.py`：每日個股合計更新至 19,196 列，自動產生 Top 10 圖表（`20261111_additions.png`、`20261111_reductions.png`）。
   - `generate_dashboard_data.py`：26 個日期分頁解析完成，`dashboard_data.js` 重新生成。
4. **今日加減碼亮點**：
   - 加碼 Top 10：南亞 (+3,145 張)、日月光投控 (+1,879 張)、台玻 (+1,200 張)、啟碁 (+1,054 張)、愛普* (+950 張)、智邦 (+848 張)、台積電 (+845 張)、華邦電 (+842 張)、健鼎 (+758 張)、友達 (+675 張)。
   - 減碼部分：台泥 (-4,074 張)、遠東新 (-3,771 張)、華航 (-3,535 張)、彰銀 (-3,514 張)、台新新光金 (-3,220 張)、凱基金 (-2,848 張)、南亞科 (-2,581 張)、永豐金 (-2,529 張)。
   - 換股亮點：00404A 大幅換股（新進東和鋼鐵、微星、長榮等；出清台達電、智邦）；00984A 換股（新進聯強、中華電、盟立等；出清中再保、統一證、中信金）；00408A 與 00994A 同步回補聯亞與世芯-KY。

### 📁 重要異動檔案

- `skills/veo_promo_animation/`
- `.agents/skills/veo_promo_animation/`
- `.opencode/skills/veo_promo_animation/`
- `wiki/金融投資/主動型ETF持股明細.xlsx`（+1 日期分頁 `20261111`，共 26 日）
- `wiki/金融投資/dashboard_data.js`
- `wiki/金融投資/images/20261111_additions.png`
- `wiki/金融投資/images/20261111_reductions.png`
- `wiki/金融投資/images/active_etf_top_additions.png`
- `wiki/金融投資/images/active_etf_top_reductions.png`
- `wiki/金融投資/主動型ETF持股變動.md`
- `wiki/金融投資/主動型ETF持股彙總.md`
- `每日筆記/2026-11-11.md`
- `opencode.json`
- `AGENTS.md`
- `README.md`
- `.agents/README.md`
- `docs/AGENT_SHARED_SKILLS.md`

---

## 2026-11-10 ── 引進「混元 3D 角色動畫」技能與主動型 ETF 日更（第 114 次）

### ✅ 完成

1. **安裝與鏡像同步 `hunyuan-browser-3d-animation` 技能**：
   - 來源：[奕鈞老師教學網站](https://ijun-ai.com/media/hunyuan-3d-skill/)。
   - 完整解壓縮並部署至：
     - `skills/hunyuan-browser-3d-animation/`（主技能庫）
     - `.agents/skills/hunyuan-browser-3d-animation/`（跨 Agent 鏡像區）
     - `.opencode/skills/hunyuan-browser-3d-animation/`（OpenCode 鏡像區）
     - `~/.codex/skills/hunyuan-browser-3d-animation/`（Codex 全域技能區）
   - 包含子代理派工契約（`references/delegation.md`）、除錯與踩坑指引（`references/pitfalls.md`）、模型驗證腳本（`scripts/inspect_glb.py`）與代理設定檔（`agents/openai.yaml`）。
2. **跨 Agent 設定與文檔整合**：
   - 更新 `opencode.json`：開放 `"hunyuan-browser-3d-animation": "allow"` 權限。
   - 更新 `.agents/README.md`、`docs/AGENT_SHARED_SKILLS.md`、`AGENTS.md` 與 `README.md`，納入 3D 角色動畫與建模流水線說明。
3. **主動型 ETF 持股日更（20261110，第 114 次）**：
   - `collect_active_etf_holdings.py` 抓取 31 檔主動型 ETF，共 1,732 筆，寫入 `20261110` 工作表，與 `20261109` 比對完成。
   - `add_weekly_summary.py`：週加碼 237 筆、週減碼 65 筆（20261106→20261110）。
   - `add_daily_stock_total.py`：每日個股合計更新至 18,475 列，自動產生 Top 10 圖表（`20261110_additions.png`、`20261110_reductions.png`）。
   - `generate_dashboard_data.py`：25 個日期分頁解析完成，`dashboard_data.js` 重新生成。
4. **今日加減碼亮點**：
   - 加碼 Top 10：聯電 (+2,046 張)、富喬 (+1,300 張)、南亞 (+1,148 張)、台積電 (+870 張)、愛普* (+858 張)、臻鼎-KY (+437 張)、緯創 (+332 張)、玉山金 (+306 張)、強茂 (+300 張)、鴻海 (+285 張)。
   - 減碼部分：台塑化 (-3,091 張)、南亞科 (-2,139 張)、南俊國際 (-363 張)、志聖 (-334 張)、國巨* (-300 張)、辛耘 (-183 張)。
   - 新增剔除部分：00992A 新進世芯-KY（130 張）；00994A 出清信驊（6.42 張）並進光寶科；00406A 新進中華化（750 張）；00991A 新進富世達（215 張）。

### 📁 重要異動檔案

- `skills/hunyuan-browser-3d-animation/`
- `.agents/skills/hunyuan-browser-3d-animation/`
- `.opencode/skills/hunyuan-browser-3d-animation/`
- `wiki/金融投資/主動型ETF持股明細.xlsx`（+1 日期分頁 `20261110`，共 25 日）
- `wiki/金融投資/dashboard_data.js`
- `wiki/金融投資/images/20261110_additions.png`
- `wiki/金融投資/images/20261110_reductions.png`
- `wiki/金融投資/images/active_etf_top_additions.png`
- `wiki/金融投資/images/active_etf_top_reductions.png`
- `wiki/金融投資/主動型ETF持股變動.md`
- `wiki/金融投資/主動型ETF持股彙總.md`
- `每日筆記/2026-11-10.md`
- `opencode.json`
- `AGENTS.md`
- `README.md`
- `.agents/README.md`
- `docs/AGENT_SHARED_SKILLS.md`

---

## 2026-11-09 ── 主動型 ETF 持股日更（第 113 次）

### ✅ 完成

1. **主動型 ETF 持股日更（20261109，第 113 次）**
   - `collect_active_etf_holdings.py` 抓取 31 檔主動型 ETF，共 1,728 筆，寫入 `20261109` 工作表，與 `20261106` 比對完成
   - `add_weekly_summary.py`：週加碼 171 筆、週減碼 51 筆（20261106→20261109）
   - `add_daily_stock_total.py`：每日個股合計更新至 17,759 列，自動產生 Top 10 圖表（`20261109_additions.png`、`20261109_reductions.png`）
   - `generate_dashboard_data.py`：24 個日期分頁解析完成，`dashboard_data.js` 重新生成
2. **今日加減碼亮點**：
   - 加碼 Top 10：緯創 (+6,156 張)、鴻海 (+5,849 張)、台灣大 (+2,907 張)、大成鋼 (+2,160 張)、陽明 (+1,772 張)、台積電 (+1,556.5 張)、聯電 (+1,206 張)、台表科 (+878 張)、南電 (+773 張)、金像電 (+770 張)。
   - 減碼部分：華航 (-9,651 張)、台泥 (-7,066 張)、遠東新 (-6,714 張)、台塑化 (-5,669 張)、統一 (-3,466 張)、精誠 (-3,400 張)、富邦金 (-3,272 張)、遠傳 (-2,724 張)。
   - 新增剔除部分：00400A 出清富邦金（3,104 張）；00982A 新建倉台灣大（2,856 張）；00408A、00994A 連鎖出清聯亞、萬潤、全新、洋基工程；00997A 剔除聯發科（25 張）並進 Unity Software。

### 📁 重要異動檔案

- `wiki/金融投資/主動型ETF持股明細.xlsx`（+1 日期分頁 `20261109`，共 24 日）
- `wiki/金融投資/dashboard_data.js`
- `wiki/金融投資/images/20261109_additions.png`
- `wiki/金融投資/images/20261109_reductions.png`
- `wiki/金融投資/images/active_etf_top_additions.png`
- `wiki/金融投資/images/active_etf_top_reductions.png`
- `wiki/金融投資/主動型ETF持股變動.md`
- `wiki/金融投資/主動型ETF持股彙總.md`
- `每日筆記/2026-11-09.md`

---

## 2026-11-06 ── 主動型 ETF 持股日更（第 112 次）

### ✅ 完成

1. **主動型 ETF 持股日更（20261106，第 112 次）**
   - `collect_active_etf_holdings.py` 抓取 31 檔主動型 ETF，共 1,744 筆，寫入 `20261106` 工作表，與 `20261104` 比對完成
   - `add_weekly_summary.py`：週加碼 304 筆、週減碼 179 筆（20261030→20261106）
   - `add_daily_stock_total.py`：每日個股合計更新至 17,044 列，自動產生 Top 10 圖表（`20261106_additions.png`、`20261106_reductions.png`）
   - `generate_dashboard_data.py`：23 個日期分頁解析完成，`dashboard_data.js` 重新生成
2. **今日加減碼亮點**：
   - 加碼 Top 10 集中於金控股與權值電子：中信金 (+5,739 張，00981A 大買 5,455 張)、兆豐金 (+4,735 張)、國泰金 (+3,021 張)、台新新光金 (+1,856 張)、緯創 (+1,712 張)、日月光投控 (+1,629 張)、元大金 (+1,511 張)、台積電 (+1,468 張)、南亞 (+1,246 張)、鴻海 (+1,241 張)。
   - 減碼部分：台塑化大幅減碼 (-7,817 張)、新日興 (-534 張)、聯亞 (-407 張)、華邦電 (-359 張)。
   - 新增剔除部分：00981A 新建倉中信金（5,455 張，0.17%）並出清勤誠；00400A 新進信邦（560 張）；00990A 調整美股部位（進 AEM、ANET、THC，出 GH、LITE、NOW、SEI 及台達電）。

### 📁 重要異動檔案

- `wiki/金融投資/主動型ETF持股明細.xlsx`（+1 日期分頁 `20261106`，共 23 日）
- `wiki/金融投資/dashboard_data.js`
- `wiki/金融投資/images/20261106_additions.png`
- `wiki/金融投資/images/20261106_reductions.png`
- `wiki/金融投資/images/active_etf_top_additions.png`
- `wiki/金融投資/images/active_etf_top_reductions.png`
- `wiki/金融投資/主動型ETF持股變動.md`
- `wiki/金融投資/主動型ETF持股彙總.md`
- `每日筆記/2026-11-06.md`

---

## 2026-11-04 ── 主動型 ETF 持股日更（第 111 次）

### ✅ 完成

1. **主動型 ETF 持股日更（20261104，第 111 次）**
   - `collect_active_etf_holdings.py` 抓取 31 檔主動型 ETF，共 1,752 筆，寫入 `20261104` 工作表，與 `20261103` 比對完成
   - `add_weekly_summary.py`：週加碼 256 筆、週減碼 151 筆（20261030→20261104）
   - `add_daily_stock_total.py`：每日個股合計更新至 16,327 列，自動產生 Top 10 圖表（`20261104_additions.png`、`20261104_reductions.png`）
   - `generate_dashboard_data.py`：22 個日期分頁解析完成，`dashboard_data.js` 重新生成
2. **今日加減碼亮點**：金融股主動加碼（2887/2890/2886/2884/2881/2882），00993A 大幅換股（新增 7 檔、剔除 7 檔），00990A 汰換美股部位

### 📁 重要異動檔案

- `wiki/金融投資/主動型ETF持股明細.xlsx`（+1 日期分頁 `20261104`）
- `wiki/金融投資/dashboard_data.js`
- `wiki/金融投資/images/20261104_additions.png`
- `wiki/金融投資/images/20261104_reductions.png`
- `wiki/金融投資/主動型ETF持股變動.md`
- `每日筆記/2026-11-04.md`

---

## 2026-11-03 ── 主動型 ETF 持股日更與儀表板同步（週二，第 110 次更新）

### ✅ 今日完成

1. **主動型 ETF 持股資料日更（20261103，第 110 次更新）**
   - 執行 `collect_active_etf_holdings.py` 成功抓取 31 檔主動型 ETF 共 1,766 筆持股，寫入 [`主動型ETF持股明細.xlsx`](file:///i:/Mark/my-kb/wiki/%E9%87%91%E8%9E%8D%E6%8A%95%E8%B3%87/%E4%B8%BB%E5%8B%95%E5%9E%8BETF%E6%8C%81%E8%82%A1%E6%98%8E%E7%B4%B0.xlsx) 之 `20261103` 工作表（歷史累計 110 個交易日分頁）。
   - 比對區間：`20261102` → `20261103`。
   - 執行 `add_weekly_summary.py` 更新週加減碼明細 `Weekly Additions`（118 筆）與 `Weekly Reductions`（65 筆）工作表。
   - 執行 `add_daily_stock_total.py` 更新「每日個股合計」工作表（累計 110 日，共 81,815 筆數據）。
   - 自動調用 `draw_holdings_charts.py` 更新今日 Top 10 加減碼視覺化圖表 (`20261103_additions.png` / `20261103_reductions.png` 及固定名稱最新圖檔) 與 [`主動型ETF持股變動.md`](file:///i:/Mark/my-kb/wiki/%E9%87%91%E8%9E%8D%E6%8A%95%E8%B3%87/%E4%B8%BB%E5%8B%95%E5%9E%8BETF%E6%8C%81%E8%82%A1%E8%AE%8A%E5%8B%95.md)。
   - 執行 `generate_dashboard_data.py` 更新 `dashboard_data.js` 儀表板資料庫至 2026-11-03（588 檔標的，`主動型ETF個股加減碼排行.html` 下拉選單同步更新至 `20261103`）。
2. **今日加減碼重點追蹤**：
   - 加碼榜首為 1802 台玻（+8,479 張，00981A 統一台股增長大舉進場）、2330 台積電（+736 張）、Eurobank SA（+400 張）、2308 台達電（+150 張）、2059 川湖（+35 張）。
   - 減碼榜首為 3376 新日興（-300 張）、國民西敏集團（-240 張）、8210 勤誠（-100 張）、BMNR.US（-2.4 張）、BLSH.US（-1.5 張）、HOOD.US（-1.1 張）。
   - 00981A 新進 1802 台玻（8,479 張，0.23%）；今日無持股全數出清之剔除標的。
3. **活頁簿歷史分頁清理與效能瘦身**：
   - 依指示刪除 `主動型ETF持股明細.xlsx` 中 10 月份以前的所有歷史分頁（`20260520` ~ `20260930` 共 89 個工作表）。
   - 保留 10 月份（19 個）及 11 月份（2 個）共 21 個交易日分頁與功能工作表。
   - 重新彙整「每日個股合計」（由 81,815 筆瘦身至 15,606 筆）及 `dashboard_data.js`，檔案大小由 16.8 MB 大幅縮減至 4.2 MB（降幅 75%），大幅提升日後讀取與計算效能。

### 📁 重要改動檔案

- `wiki/金融投資/主動型ETF持股明細.xlsx`（新增 `20261103` 工作表、Weekly Additions/Reductions、每日個股合計）
- `wiki/金融投資/主動型ETF持股變動.md`
- `wiki/金融投資/主動型ETF持股彙總.md`
- `wiki/金融投資/images/20261103_additions.png` / `20261103_reductions.png`
- `wiki/金融投資/images/active_etf_top_additions.png` / `active_etf_top_reductions.png`
- `wiki/金融投資/dashboard_data.js`
- `每日筆記/2026-11-03.md`
- `handoff.md`

---

## 2026-11-02 ── 主動型 ETF 持股日更與儀表板同步（週一，第 109 次更新）

### ✅ 今日完成

1. **主動型 ETF 持股資料日更（20261102，第 109 次更新）**
   - 執行 `collect_active_etf_holdings.py` 成功抓取 31 檔主動型 ETF 共 1,765 筆持股，寫入 [`主動型ETF持股明細.xlsx`](file:///i:/Mark/my-kb/wiki/%E9%87%91%E8%9E%8D%E6%8A%95%E8%B3%87/%E4%B8%BB%E5%8B%95%E5%9E%8BETF%E6%8C%81%E8%82%A1%E6%98%8E%E7%B4%B0.xlsx) 之 `20261102` 工作表（歷史累計 109 個交易日分頁）。
   - 比對區間：`20261030` → `20261102`。
   - 執行 `add_weekly_summary.py` 更新週加減碼明細 `Weekly Additions`（114 筆）與 `Weekly Reductions`（62 筆）工作表。
   - 執行 `add_daily_stock_total.py` 更新「每日個股合計」工作表（累計 109 日，共 81,093 筆數據）。
   - 自動調用 `draw_holdings_charts.py` 更新今日 Top 10 加減碼視覺化圖表 (`20261102_additions.png` / `20261102_reductions.png` 及固定名稱最新圖檔) 與 [`主動型ETF持股變動.md`](file:///i:/Mark/my-kb/wiki/%E9%87%91%E8%9E%8D%E6%8A%95%E8%B3%87/%E4%B8%BB%E5%8B%95%E5%9E%8BETF%E6%8C%81%E8%82%A1%E8%AE%8A%E5%8B%95.md)。
   - 執行 `generate_dashboard_data.py` 更新 `dashboard_data.js` 儀表板資料庫至 2026-11-02（588 檔標的，`主動型ETF個股加減碼排行.html` 下拉選單同步更新至 `20261102`）。
2. **今日加減碼重點追蹤**：
   - 金融族群為今日加碼焦點：2887 台新新光金（+6,917 張）、2884 玉山金（+4,316 張）、2890 永豐金（+4,289.8 張）、2801 彰銀（+4,206 張）、2882 國泰金（+3,663 張）、3711 日月光投控（+2,746 張）、5876 上海商銀（+2,371 張）、2881 富邦金（+2,292 張）、1605 華新（+1,773 張）、1326 台化（+1,755 張）。
   - 減碼榜首為 2883 凱基金（-2,291 張）、2886 兆豐金（-1,883 張）、2409 友達（-1,407 張）、3264 欣銓（-456 張）、2344 華邦電（-442 張）、2303 聯電（-440 張）、INTC.US Intel（-400 張）、3376 新日興（-395 張）、3231 緯創（-364 張）、6214 精誠（-357 張）。
   - `00984A`（安聯台灣高息成長）進行大規模換股：新進 16 檔（台塑、華新、大成鋼、微星、全新、中信金、健鼎、玉晶光、大聯大、帆宣、矽力*-KY、力積電等）；剔除 15 檔（新纖、聯電、華邦電、漢唐、盟立、晶豪科、緯創、世芯-KY、貿聯-KY、富采、精誠、旺矽、南電等）。
   - `00406A` 大量加碼金融股（台新新光金、永豐金、玉山金、國泰金、富邦金）；`00988A` 出清 INTC.US；`00990A` 新進 AAPL.US、GE.US、LLY.US、RPRX.US 並剔除 GOOGL.US。

### 📁 重要改動檔案

- `wiki/金融投資/主動型ETF持股明細.xlsx`（新增 `20261102` 工作表、Weekly Additions/Reductions、每日個股合計）
- `wiki/金融投資/主動型ETF持股變動.md`
- `wiki/金融投資/主動型ETF持股彙總.md`
- `wiki/金融投資/images/20261102_additions.png` / `20261102_reductions.png`
- `wiki/金融投資/images/active_etf_top_additions.png` / `active_etf_top_reductions.png`
- `wiki/金融投資/dashboard_data.js`
- `每日筆記/2026-11-02.md`
- `handoff.md`

---

## 2026-10-30 ── 主動型 ETF 持股日更與儀表板同步（週五，第 108 次更新）

### ✅ 今日完成

1. **主動型 ETF 持股資料日更（20261030，第 108 次更新）**
   - 執行 `collect_active_etf_holdings.py` 成功抓取 31 檔主動型 ETF 共 1,754 筆持股，寫入 [`主動型ETF持股明細.xlsx`](file:///i:/Mark/my-kb/wiki/%E9%87%91%E8%9E%8D%E6%8A%95%E8%B3%87/%E4%B8%BB%E5%8B%95%E5%9E%8BETF%E6%8C%81%E8%82%A1%E6%98%8E%E7%B4%B0.xlsx) 之 `20261030` 工作表（歷史累計 108 個交易日分頁）。
   - 比對區間：`20261029` → `20261030`。
   - 執行 `add_weekly_summary.py` 更新週加減碼明細 `Weekly Additions`（210 筆）與 `Weekly Reductions`（93 筆）工作表。
   - 執行 `add_daily_stock_total.py` 更新「每日個股合計」工作表（累計 108 日，共 80,371 筆數據）。
   - 自動調用 `draw_holdings_charts.py` 更新今日 Top 10 加減碼視覺化圖表 (`20261030_additions.png` / `20261030_reductions.png` 及固定名稱最新圖檔) 與 [`主動型ETF持股變動.md`](file:///i:/Mark/my-kb/wiki/%E9%87%91%E8%9E%8D%E6%8A%95%E8%B3%87/%E4%B8%BB%E5%8B%95%E5%9E%8BETF%E6%8C%81%E8%82%A1%E8%AE%8A%E5%8B%95.md)。
   - 執行 `generate_dashboard_data.py` 更新 `dashboard_data.js` 儀表板資料庫至 2026-10-30（586 檔標的，`主動型ETF個股加減碼排行.html` 下拉選單同步更新至 `20261030`）。
2. **今日加減碼重點追蹤**：
   - 加碼榜首為 3711 日月光投控（+2,894 張）、1326 台化（+2,100 張）、1303 南亞（+1,650 張）、1815 富喬（+1,500 張）、3105 穩懋（+863 張）、6274 台燿（+808 張）、2890 永豐金（+540 張）、2327 國巨*（+523 張）、3037 欣興（+450 張）、2330 台積電（+436 張）。
   - 減碼榜首為 2610 華航（-6,434 張）、1101 台泥（-4,711 張）、1402 遠東新（-4,476 張）、1216 統一（-1,203 張）、2412 中華電（-1,027 張）、4904 遠傳（-904 張）、2308 台達電（-451 張）、2345 智邦（-190 張）、3008 大立光（-173 張）、TEAM.US Atlassian（-92.7 張）。
   - 00406A 新進 6446 藥華藥；00986A 新進 DELL.US、SKHY.US；00998A 新進 Alpha Bank SA、安聯集團。
   - 00408A 剔除 2357 華碩、3008 大立光、6488 環球晶；00990A 剔除 2345 智邦、PANW.US、TEAM.US、ZETA.US；00994A 剔除 2345 智邦、3008 大立光；00995A 剔除 3529 力旺；00988A 剔除 LENOVO GROUP LTD。

### 📁 重要改動檔案

- `wiki/金融投資/主動型ETF持股明細.xlsx`（新增 `20261030` 工作表、Weekly Additions/Reductions、每日個股合計）
- `wiki/金融投資/主動型ETF持股變動.md`
- `wiki/金融投資/主動型ETF持股彙總.md`
- `wiki/金融投資/images/20261030_additions.png` / `20261030_reductions.png`
- `wiki/金融投資/images/active_etf_top_additions.png` / `active_etf_top_reductions.png`
- `wiki/金融投資/dashboard_data.js`
- `每日筆記/2026-10-30.md`
- `handoff.md`

---

## 2026-10-29 ── 主動型 ETF 持股日更與儀表板同步（週四，第 107 次更新）

### ✅ 今日完成

1. **主動型 ETF 持股資料日更（20261029，第 107 次更新）**
   - 執行 `collect_active_etf_holdings.py` 成功抓取 31 檔主動型 ETF 共 1,763 筆持股，寫入 [`主動型ETF持股明細.xlsx`](file:///i:/Mark/my-kb/wiki/%E9%87%91%E8%9E%8D%E6%8A%95%E8%B3%87/%E4%B8%BB%E5%8B%95%E5%9E%8BETF%E6%8C%81%E8%82%A1%E6%98%8E%E7%B4%B0.xlsx) 之 `20261029` 工作表（歷史累計 107 個交易日分頁）。
   - 比對區間：`20261028` → `20261029`。
   - 執行 `add_weekly_summary.py` 更新週加減碼明細 `Weekly Additions`（146 筆）與 `Weekly Reductions`（72 筆）工作表。
   - 執行 `add_daily_stock_total.py` 更新「每日個股合計」工作表（累計 107 日，共 79,647 筆數據）。
   - 自動調用 `draw_holdings_charts.py` 更新今日 Top 10 加減碼視覺化圖表 (`20261029_additions.png` / `20261029_reductions.png` 及固定名稱最新圖檔) 與 [`主動型ETF持股變動.md`](file:///i:/Mark/my-kb/wiki/%E9%87%91%E8%9E%8D%E6%8A%95%E8%B3%87/%E4%B8%BB%E5%8B%95%E5%9E%8BETF%E6%8C%81%E8%82%A1%E8%AE%8A%E5%8B%95.md)。
   - 執行 `generate_dashboard_data.py` 更新 `dashboard_data.js` 儀表板資料庫至 2026-10-29（586 檔標的，`主動型ETF個股加減碼排行.html` 下拉選單同步更新至 `20261029`）。
2. **今日加減碼重點追蹤**：
   - 加碼榜首為 8070 長華*（+2,000 張）、1303 南亞（+1,175 張）、2851 中再保（+937 張）、6415 矽力*-KY（+840 張）、3711 日月光投控（+800 張）、3105 穩懋（+733 張）、6147 頎邦（+600 張）、2368 金像電（+432 張）。
   - 減碼榜首為 2303 聯電（-5,001 張）、1216 統一（-1,108 張）、4904 遠傳（-952 張）、HOOD.US Robinhood Markets（-280 張）、2308 台達電（-225.5 張）、6669 緯穎（-118 張）。
   - 00405A 與 00992A 新進 6415 矽力*-KY；00407A 新進 3406 玉晶光；00990A 新進 CLS.US、SMTC.US、TSLA.US。
   - 00408A 剔除 2376 技嘉；00407A 剔除 3529 力旺；00994A 剔除 2308 台達電；00988A 剔除 HOOD.US；00990A 剔除 MRK.US、MRNA.US。
3. **知識庫維護**：
   - 依指示刪除 `每日筆記/` 資料夾下 9 月份歷史檔案（共 6 篇：2026-09-02, 2026-09-19, 2026-09-21, 2026-09-22, 2026-09-23, 2026-09-25）。

### 📁 重要改動檔案

- `wiki/金融投資/主動型ETF持股明細.xlsx`（新增 `20261029` 工作表、Weekly Additions/Reductions、每日個股合計）
- `wiki/金融投資/主動型ETF持股變動.md`
- `wiki/金融投資/主動型ETF持股彙總.md`
- `wiki/金融投資/images/20261029_additions.png` / `20261029_reductions.png`
- `wiki/金融投資/images/active_etf_top_additions.png` / `active_etf_top_reductions.png`
- `wiki/金融投資/dashboard_data.js`
- `每日筆記/2026-10-29.md`
- `handoff.md`

---

## 2026-10-28 ── 主動型 ETF 持股日更與儀表板同步（週三，第 106 次更新）

### ✅ 今日完成

1. **主動型 ETF 持股資料日更（20261028，第 106 次更新）**
   - 執行 `collect_active_etf_holdings.py` 成功抓取 31 檔主動型 ETF 共 1,765 筆持股，寫入 [`主動型ETF持股明細.xlsx`](file:///i:/Mark/my-kb/wiki/%E9%87%91%E8%9E%8D%E6%8A%95%E8%B3%87/%E4%B8%BB%E5%8B%95%E5%9E%8BETF%E6%8C%81%E8%82%A1%E6%98%8E%E7%B4%B0.xlsx) 之 `20261028` 工作表（歷史累計 106 個交易日分頁）。
   - 比對區間：`20261027` → `20261028`。
   - 執行 `add_weekly_summary.py` 更新週加減碼明細 `Weekly Additions`（117 筆）與 `Weekly Reductions`（54 筆）工作表。
   - 執行 `add_daily_stock_total.py` 更新「每日個股合計」工作表（累計 106 日，共 78,920 筆數據）。
   - 自動調用 `draw_holdings_charts.py` 更新今日 Top 10 加減碼視覺化圖表 (`20261028_additions.png` / `20261028_reductions.png` 及固定名稱最新圖檔) 與 [`主動型ETF持股變動.md`](file:///i:/Mark/my-kb/wiki/%E9%87%91%E8%9E%8D%E6%8A%95%E8%B3%87/%E4%B8%BB%E5%8B%95%E5%9E%8BETF%E6%8C%81%E8%82%A1%E8%AE%8A%E5%8B%95.md)。
   - 執行 `generate_dashboard_data.py` 更新 `dashboard_data.js` 儀表板資料庫至 2026-10-28（586 檔標的，`主動型ETF個股加減碼排行.html` 下拉選單同步更新至 `20261028`）。
2. **今日加減碼重點追蹤**：
   - 加碼榜首為 3711 日月光投控（+2,562 張）、4938 和碩（+1,000 張）、2368 金像電（+757 張）、1303 南亞（+750 張）、6239 力成（+500 張）。
   - 減碼榜首為 6505 台塑化（-2,000 張）、2308 台達電（-242 張）、3583 辛耘（-211 張）、6669 緯穎（-84 張）、8210 勤誠（-76 張）。
   - 00983A 新進 MSFT.US（微軟）；00997A 新進 CRL.US（Charles River）；00406A 換約納入臺指選擇權第一週週三到期契約。
   - 00402A 剔除 DASH.US（DoorDash）；00986A 剔除 Siemens Energy AG；00989A 剔除 ALGM.US、CBRS.US、TTMI.US；00995A 剔除 3023 信邦；00980D 剔除 PBF HOLDING 債券；00406A 結算剔除臺指選擇權第四週週三到期契約。

### 📁 重要改動檔案

- `wiki/金融投資/主動型ETF持股明細.xlsx`（新增 `20261028` 工作表、Weekly Additions/Reductions、每日個股合計）
- `wiki/金融投資/主動型ETF持股變動.md`
- `wiki/金融投資/主動型ETF持股彙總.md`
- `wiki/金融投資/images/20261028_additions.png` / `20261028_reductions.png`
- `wiki/金融投資/images/active_etf_top_additions.png` / `active_etf_top_reductions.png`
- `wiki/金融投資/dashboard_data.js`
- `每日筆記/2026-10-28.md`
- `handoff.md`

---

## 2026-10-27 ── 主動型 ETF 持股日更與儀表板同步（週二，第 105 次更新）

### ✅ 今日完成

1. **主動型 ETF 持股資料日更（20261027，第 105 次更新）**
   - 執行 `collect_active_etf_holdings.py` 成功抓取 31 檔主動型 ETF 共 1,771 筆持股，寫入 [`主動型ETF持股明細.xlsx`](file:///i:/Mark/my-kb/wiki/%E9%87%91%E8%9E%8D%E6%8A%95%E8%B3%87/%E4%B8%BB%E5%8B%95%E5%9E%8BETF%E6%8C%81%E8%82%A1%E6%98%8E%E7%B4%B0.xlsx) 之 `20261027` 工作表（歷史累計 105 個交易日分頁）。
   - 比對區間：`20261022` → `20261027`（因 2026-10-23 颱風假休市）。
   - 執行 `add_weekly_summary.py` 更新週加減碼明細 `Weekly Additions`（80 筆）與 `Weekly Reductions`（35 筆）工作表。
   - 執行 `add_daily_stock_total.py` 更新「每日個股合計」工作表（累計 105 日，共 78,190 筆數據）。
   - 自動調用 `draw_holdings_charts.py` 更新今日 Top 10 加減碼視覺化圖表 (`20261027_additions.png` / `20261027_reductions.png` 及固定名稱最新圖檔) 與 [`主動型ETF持股變動.md`](file:///i:/Mark/my-kb/wiki/%E9%87%91%E8%9E%8D%E6%8A%95%E8%B3%87/%E4%B8%BB%E5%8B%95%E5%9E%8BETF%E6%8C%81%E8%82%A1%E8%AE%8A%E5%8B%95.md)。
   - 執行 `generate_dashboard_data.py` 更新 `dashboard_data.js` 儀表板資料庫至 2026-10-27（585 檔標的，`主動型ETF個股加減碼排行.html` 下拉選單同步更新至 `20261027`）。
2. **今日加減碼重點追蹤**：
   - 加碼榜首為 1815 富喬（+3,200 張）、1303 南亞（+2,124 張）、3711 日月光投控（+2,122 張）。
   - 減碼榜首為 2303 聯電（-2,800 張）、LENOVO GROUP LTD（-694 張）、6669 緯穎（-212 張）。
   - 00406A 新進 1815 富喬、6278 台表科；00982A 新進 3037 欣興；00994A 新進 2408 南亞科；00995A 新進 3081 聯亞。

### 📁 重要改動檔案

- `wiki/金融投資/主動型ETF持股明細.xlsx`（新增 `20261027` 工作表、Weekly Additions/Reductions、每日個股合計）
- `wiki/金融投資/主動型ETF持股變動.md`
- `wiki/金融投資/主動型ETF持股彙總.md`
- `wiki/金融投資/images/20261027_additions.png` / `20261027_reductions.png`
- `wiki/金融投資/images/active_etf_top_additions.png` / `active_etf_top_reductions.png`
- `wiki/金融投資/dashboard_data.js`
- `每日筆記/2026-10-27.md`
- `handoff.md`

---

## 2026-10-23 ── 颱風假休市、短劇編劇與 Blender 預演技能擴充（週五）

### ✅ 今日完成

1. **市場與日更狀態確認**：
   - 今日因颱風假台股全日休市未開盤，主動型 ETF 持股日更暫停一日，累計歷史分頁維持 104 次更新（最新交易日仍為 `20261022`）。
2. **引進 mathruffian-dot 短劇製作技能群並完成 4 Repo 跨版本驗證升級**：
   - 跨 Repo 比對官方 4 個版本（32G+64G、16G+64G、16G+32G、Colab 雲端版），確認 4 者之 `agent/skills/` 於今日更新後達到 100% 同步一致。
   - 完整同步升級至今日最新版（2026-10-23 版）：
     - `shanshiba-drama`：升級為預設 9:16 直式 Shorts / 指定 16:9 橫式、MiniMax H3 單鏡 ≤12 秒，補齊 `drama-hooks.md`（四種落差、20 種抓馬模式、0–3 秒節奏）與 `table-read.md`（16 宮格讀本試映）。
     - `blender-previs`：Blender 3D 白模空間預演與交付包（鎖定機位、空間防漂移、布置圖檢查、運鏡契約）。
   - 完成跨 Agent 三重鏡像（`skills/`、`.agents/skills/` 與 `.opencode/skills/`，共 15 個技能檔案 100% 吻合）。
   - 在 `opencode.json` 中配置允許調用權限（`allow`），確保 OpenCode 原生支援。
3. **建立全域 Agent 技能指引（Skills Index）**：
   - 在 `core_rules.md`、`agents.md`、`claude.md`、`ANTIGRAVITY.md` 增加專用技能庫導引章節，指引 Codex、Claude Code、Cursor 等通用 Agent 在承接短劇創作、Blender 預演、原理解說動畫、短影音剪輯時，主動讀取對應技能之 `SKILL.md` 與 `references/` 規範。
   - 同步更新 `.agents/README.md` 與專案 `README.md`。
4. **交接與筆記維護**：
   - 建立 `每日筆記/2026-10-23.md`。
   - 更新 `handoff.md`。

### 📁 重要改動檔案

- `skills/shanshiba-drama/`、`skills/blender-previs/`
- `.agents/skills/shanshiba-drama/`、`.agents/skills/blender-previs/`
- `.opencode/skills/shanshiba-drama/`、`.opencode/skills/blender-previs/`
- `opencode.json`
- `core_rules.md`、`agents.md`、`claude.md`、`ANTIGRAVITY.md`
- `.agents/README.md`
- `README.md`
- `docs/PROGRESS.md`
- `每日筆記/2026-10-23.md`
- `handoff.md`

---

## 2026-10-22 ── 主動型 ETF 持股日更與儀表板同步（週四，第 104 次更新）

### ✅ 今日完成

1. **主動型 ETF 持股資料日更（20261022，第 104 次更新）**
   - 執行 `collect_active_etf_holdings.py` 成功抓取 31 檔主動型 ETF 共 1,777 筆持股，寫入 [`主動型ETF持股明細.xlsx`](file:///i:/Mark/my-kb/wiki/%E9%87%91%E8%9E%8D%E6%8A%95%E8%B3%87/%E4%B8%BB%E5%8B%95%E5%9E%8BETF%E6%8C%81%E8%82%A1%E6%98%8E%E7%B4%B0.xlsx) 之 `20261022` 工作表（歷史累計 104 個交易日分頁）。
   - 執行 `add_weekly_summary.py` 更新週加減碼明細 `Weekly Additions`（291 筆）與 `Weekly Reductions`（130 筆）工作表（比較區間：`20261016` → `20261022`）。
   - 執行 `add_daily_stock_total.py` 更新「每日個股合計」工作表（累計 104 日，共 77,454 筆數據）。
   - 自動調用 `draw_holdings_charts.py` 更新今日 Top 10 加減碼視覺化圖表 (`20261022_additions.png` / `20261022_reductions.png` 及固定名稱最新圖檔) 與 [`主動型ETF持股變動.md`](file:///i:/Mark/my-kb/wiki/%E9%87%91%E8%9E%8D%E6%8A%95%E8%B3%87/%E4%B8%BB%E5%8B%95%E5%9E%8BETF%E6%8C%81%E8%82%A1%E8%AE%8A%E5%8B%95.md)（比較區間：`20261021` → `20261022`）。
   - 執行 `generate_dashboard_data.py` 更新 `dashboard_data.js` 儀表板資料庫至 2026-10-22（585 檔標的，`主動型ETF個股加減碼排行.html` 下拉選單同步更新）。
   - **腳本健壯性升級**：為 `collect_active_etf_holdings.py`、`add_weekly_summary.py`、`add_daily_stock_total.py` 加入 Atomic Write（先寫入 `.tmp.xlsx` 再置換）機制，並修正 `add_weekly_summary.py` 移除 `data_only=True` 避免 openpyxl 重新儲存大型活頁簿時損毀 ZIP/CRC 的根本問題。

### 📁 重要改動檔案

- `wiki/金融投資/主動型ETF持股明細.xlsx`（新增 `20261022` 工作表、Weekly Additions/Reductions、每日個股合計）
- `wiki/金融投資/主動型ETF持股變動.md`
- `wiki/金融投資/主動型ETF持股彙總.md`
- `wiki/金融投資/images/20261022_additions.png` / `20261022_reductions.png`
- `wiki/金融投資/images/active_etf_top_additions.png` / `active_etf_top_reductions.png`
- `wiki/金融投資/dashboard_data.js`

---

## 2026-10-21 ── 主動型 ETF 持股日更與儀表板同步（週三，第 103 次更新）

### ✅ 今日完成

1. **主動型 ETF 持股資料日更（20261021，第 103 次更新）**
   - 執行 `collect_active_etf_holdings.py` 成功抓取 31 檔主動型 ETF 共 1,783 筆持股，寫入 [`主動型ETF持股明細.xlsx`](file:///i:/Mark/my-kb/wiki/%E9%87%91%E8%9E%8D%E6%8A%95%E8%B3%87/%E4%B8%BB%E5%8B%95%E5%9E%8BETF%E6%8C%81%E8%82%A1%E6%98%8E%E7%B4%B0.xlsx) 之 `20261021` 工作表（歷史累計 103 個交易日分頁）。
   - 執行 `add_weekly_summary.py` 更新週加減碼明細 `Weekly Additions` 與 `Weekly Reductions` 工作表（比較區間：`20261016` → `20261021`）。
   - 執行 `add_daily_stock_total.py` 更新「每日個股合計」工作表（累計 103 日，共 76,714 筆數據）。
   - 自動調用 `draw_holdings_charts.py` 更新今日 Top 10 加減碼視覺化圖表 (`20261021_additions.png` / `20261021_reductions.png` 及固定名稱最新圖檔) 與 [`主動型ETF持股變動.md`](file:///i:/Mark/my-kb/wiki/%E9%87%91%E8%9E%8D%E6%8A%95%E8%B3%87/%E4%B8%BB%E5%8B%95%E5%9E%8BETF%E6%8C%81%E8%82%A1%E8%AE%8A%E5%8B%95.md)（比較區間：`20261020` → `20261021`）。
   - 執行 `generate_dashboard_data.py` 更新 `dashboard_data.js` 儀表板資料庫至 2026-10-21（584 檔標的歷史收盤價與持倉信號，`主動型ETF個股加減碼排行.html` 下拉選單同步更新）。
2. **引進 mathruffian-dot 之 `claude-motion-explainer` 原理解說動畫技能群**
   - 引進 5 個核心技能：`motion-explainer`（基本版）、`motion-explainer-images`（圖片加強版）、`motion-explainer-video`（H3 AI 影片加強版）、`motion-design`（動畫品味規則）、`review-loop`（自我審查迴圈）。
   - 完成跨 Agent 三重鏡像（`skills/`、`.agents/skills/` 與 `.opencode/skills/`）。
   - 在 `opencode.json` 中配置允許權限，確保 OpenCode、AntiGravity 等跨 Agent 平台均能調用。
   - 同步更新 `docs/AGENT_SHARED_SKILLS.md`、`.agents/README.md`。

### 📁 重要改動檔案

- `wiki/金融投資/主動型ETF持股明細.xlsx`（新增 `20261021` 工作表、Weekly Additions/Reductions、每日個股合計）
- `wiki/金融投資/主動型ETF持股變動.md`
- `wiki/金融投資/主動型ETF持股彙總.md`
- `wiki/金融投資/images/20261021_additions.png` / `20261021_reductions.png`
- `wiki/金融投資/images/active_etf_top_additions.png` / `active_etf_top_reductions.png`
- `wiki/金融投資/dashboard_data.js`
- `skills/motion-explainer/`、`skills/motion-explainer-images/`、`skills/motion-explainer-video/`、`skills/motion-design/`、`skills/review-loop/`
- `.agents/skills/` 與 `.opencode/skills/` 同步鏡像
- `opencode.json`
- `docs/AGENT_SHARED_SKILLS.md`
- `.agents/README.md`
- `README.md`
- `每日筆記/2026-10-21.md`
- `handoff.md`

### 🔍 下次接手要先看

- 下個交易日：**20261022（週四）**，執行標準主動型 ETF 日更流程即可。
- 短影音若有剪輯需求，依類型分流調用：`video-production-workflow`（策略）➔ `video-autopilot`（Editkin v4）或 `video-use-editor`（語音精剪）。

---

## 2026-10-20 ── 主動型 ETF 持股日更與 FreeTWAI 影片技能整合（週二，第 102 次更新）

### ✅ 今日完成

1. **主動型 ETF 持股資料日更（20261020，第 102 次更新）**
   - 執行 `collect_active_etf_holdings.py` 成功抓取 31 檔主動型 ETF 共 1,783 筆持股，寫入 [`主動型ETF持股明細.xlsx`](file:///i:/Mark/my-kb/wiki/%E9%87%91%E8%9E%8D%E6%8A%95%E8%B3%87/%E4%B8%BB%E5%8B%95%E5%9E%8BETF%E6%8C%81%E8%82%A1%E6%98%8E%E7%B4%B0.xlsx) 之 `20261020` 工作表（歷史累計 102 個交易日分頁）。
   - 執行 `add_weekly_summary.py` 更新週加減碼明細 `Weekly Additions` 與 `Weekly Reductions` 工作表（比較區間：`20261016` → `20261020`）。
   - 執行 `add_daily_stock_total.py` 更新「每日個股合計」工作表（累計 102 日，共 75,972 筆數據）。
   - 自動調用 `draw_holdings_charts.py` 更新今日 Top 10 加減碼視覺化圖表 (`20261020_additions.png` / `20261020_reductions.png` 及固定名稱最新圖檔) 與 [`主動型ETF持股變動.md`](file:///i:/Mark/my-kb/wiki/%E9%87%91%E8%9E%8D%E6%8A%95%E8%B3%87/%E4%B8%BB%E5%8B%95%E5%9E%8BETF%E6%8C%81%E8%82%A1%E8%AE%8A%E5%8B%95.md)（比較區間：`20261019` → `20261020`）。
   - 執行 `generate_dashboard_data.py` 更新 `dashboard_data.js` 儀表板資料庫至 2026-10-20（584 檔標的歷史收盤價與持倉信號，`主動型ETF個股加減碼排行.html` 下拉選單同步更新）。
2. **整合自由工坊開源專案 `FreeTWAI/video-autopilot-kit`（v0.23.0 / 架構 7.0）**
   - 確立 **Editkin v4** 唯一剪輯合約，新增參考文件 `editkin-v4-contract.md`、`mechanical-gates-and-teardown.md` 與 `unified-filter-library.md`。
   - 規範三條同構生產線（教學長片、直式短影音、線上訪談）與機械閘門（Fail-Closed Gates）。
   - 將升級後的 `video-autopilot` 同步鏡像至 `skills/`、`.agents/skills/` 與 `.opencode/skills/`。
   - 同步鏡像 `video-use-editor` 至 `.opencode/skills/`，並在 `opencode.json` 中配置允許權限，使 OpenCode、AntiGravity 等跨 Agent 能調用完整的短影音技能群。
   - 同步更新 `docs/AGENT_SHARED_SKILLS.md` 與 `.agents/README.md`。

### 📁 重要改動檔案

- `wiki/金融投資/主動型ETF持股明細.xlsx`（新增 `20261020` 工作表、Weekly Additions/Reductions、每日個股合計）
- `wiki/金融投資/主動型ETF持股變動.md`
- `wiki/金融投資/主動型ETF持股彙總.md`
- `wiki/金融投資/images/20261020_additions.png` / `20261020_reductions.png`
- `wiki/金融投資/images/active_etf_top_additions.png` / `active_etf_top_reductions.png`
- `wiki/金融投資/dashboard_data.js`
- `skills/video-autopilot/SKILL.md` 及 `references/` 三份新規範文件
- `.agents/skills/video-autopilot/` 與 `.opencode/skills/video-autopilot/`
- `.opencode/skills/video-use-editor/`
- `opencode.json`
- `docs/AGENT_SHARED_SKILLS.md`
- `.agents/README.md`
- `每日筆記/2026-10-20.md`
- `handoff.md`

### 🔍 下次接手要先看

- 下個交易日：**20261021（週三）**，執行標準主動型 ETF 日更流程即可。
- 短影音若有剪輯需求，依類型分流調用：`video-production-workflow`（策略）➔ `video-autopilot`（Editkin v4）或 `video-use-editor`（語音精剪）。

---

## 2026-10-19 ── 主動型 ETF 持股日更與儀表板同步（週一，第 101 次更新）

### ✅ 今日完成

1. **主動型 ETF 持股資料日更（20261019，第 101 次更新）**
   - 執行 `collect_active_etf_holdings.py` 成功抓取 31 檔主動型 ETF 共 1,787 筆持股，寫入 [`主動型ETF持股明細.xlsx`](file:///i:/Mark/my-kb/wiki/%E9%87%91%E8%9E%8D%E6%8A%95%E8%B3%87/%E4%B8%BB%E5%8B%95%E5%9E%8BETF%E6%8C%81%E8%82%A1%E6%98%8E%E7%B4%B0.xlsx) 之 `20261019` 工作表（歷史累計 101 個交易日分頁）。
   - 執行 `add_weekly_summary.py` 更新週加減碼明細 `Weekly Additions` 與 `Weekly Reductions` 工作表（比較區間：`20261016` → `20261019`）。
   - 執行 `add_daily_stock_total.py` 更新「每日個股合計」工作表（累計 101 日，共 75,228 筆數據）。
   - 自動調用 `draw_holdings_charts.py` 更新今日 Top 10 加減碼視覺化圖表 (`20261019_additions.png` / `20261019_reductions.png` 及固定名稱最新圖檔) 與 [`主動型ETF持股變動.md`](file:///i:/Mark/my-kb/wiki/%E9%87%91%E8%9E%8D%E6%8A%95%E8%B3%87/%E4%B8%BB%E5%8B%95%E5%9E%8BETF%E6%8C%81%E8%82%A1%E8%AE%8A%E5%8B%95.md)（比較區間：`20261016` → `20261019`）。
   - 執行 `generate_dashboard_data.py` 更新 `dashboard_data.js` 儀表板資料庫至 2026-10-19（584 檔標的歷史收盤價與持倉信號）。
2. **清理歷史每日筆記**
   - 經使用者確認，刪除 8 月底以前的歷史每日筆記（`2026-06-01` ～ `2026-08-26`，共 48 篇），保留 9 月份與 10 月份共 15 篇。

### 📁 重要改動檔案

- `wiki/金融投資/主動型ETF持股明細.xlsx`（新增 `20261019` 工作表、Weekly Additions/Reductions、每日個股合計）
- `wiki/金融投資/主動型ETF持股變動.md`
- `wiki/金融投資/主動型ETF持股彙總.md`
- `wiki/金融投資/images/20261019_additions.png` / `20261019_reductions.png`
- `wiki/金融投資/images/active_etf_top_additions.png` / `active_etf_top_reductions.png`
- `wiki/金融投資/dashboard_data.js`
- `每日筆記/2026-10-19.md`
- `handoff.md`

### 🔍 下次接手要先看

- 下個交易日：**20261020（週二）**，執行標準日更流程即可。

---

## 2026-10-16 ── 主動型 ETF 持股日更與儀表板同步（週五，第 100 次更新里程碑）

### ✅ 今日完成

1. **主動型 ETF 持股資料日更（20261016，第 100 次更新，達成百日里程碑！）**
   - 執行 `collect_active_etf_holdings.py` 成功抓取 31 檔主動型 ETF 共 1,786 筆持股，寫入 [`主動型ETF持股明細.xlsx`](file:///i:/Mark/my-kb/wiki/%E9%87%91%E8%9E%8D%E6%8A%95%E8%B3%87/%E4%B8%BB%E5%8B%95%E5%9E%8BETF%E6%8C%81%E8%82%A1%E6%98%8E%E7%B4%B0.xlsx) 之 `20261016` 工作表（歷史累計 100 個交易日分頁）。
   - 執行 `add_weekly_summary.py` 更新週加減碼明細 `Weekly Additions` 與 `Weekly Reductions` 工作表（比較區間：`20261008` → `20261016`）。
   - 執行 `add_daily_stock_total.py` 更新「每日個股合計」工作表（累計 100 日，共 74,479 筆數據）。
   - 自動調用 `draw_holdings_charts.py` 更新今日 Top 10 加減碼視覺化圖表 (`20261016_additions.png` / `20261016_reductions.png` 及固定名稱最新圖檔) 與 [`主動型ETF持股變動.md`](file:///i:/Mark/my-kb/wiki/%E9%87%91%E8%9E%8D%E6%8A%95%E8%B3%87/%E4%B8%BB%E5%8B%95%E5%9E%8BETF%E6%8C%81%E8%82%A1%E8%AE%8A%E5%8B%95.md)（比較區間：`20261015` → `20261016`）。
   - 執行 `generate_dashboard_data.py` 更新 `dashboard_data.js` 儀表板資料庫至 2026-10-16（581 檔標的歷史收盤價與持倉信號）。

### 📁 重要改動檔案

- `wiki/金融投資/主動型ETF持股明細.xlsx`（新增 `20261016` 工作表、Weekly Additions/Reductions、每日個股合計）
- `wiki/金融投資/主動型ETF持股變動.md`
- `wiki/金融投資/主動型ETF持股彙總.md`
- `wiki/金融投資/images/20261016_additions.png` / `20261016_reductions.png`
- `wiki/金融投資/images/active_etf_top_additions.png` / `active_etf_top_reductions.png`
- `wiki/金融投資/dashboard_data.js`
- `每日筆記/2026-10-16.md`
- `handoff.md`

### 🔍 下次接手要先看

- 下個交易日：**20261019（週一）**，執行標準日更流程即可。

---

## 2026-10-13 ── 主動型 ETF 持股日更與儀表板同步（週二）

### ✅ 今日完成

1. **主動型 ETF 持股資料日更（20261013，第 97 次更新）**
   - 執行 `collect_active_etf_holdings.py` 成功抓取 31 檔主動型 ETF 共 1,786 筆持股，寫入 [`主動型ETF持股明細.xlsx`](file:///i:/Mark/my-kb/wiki/%E9%87%91%E8%9E%8D%E6%8A%95%E8%B3%87/%E4%B8%BB%E5%8B%95%E5%9E%8BETF%E6%8C%81%E8%82%A1%E6%98%8E%E7%B4%B0.xlsx) 之 `20261013` 工作表（歷史累計 97 個交易日分頁）。
   - 執行 `add_daily_stock_total.py` 更新「每日個股合計」工作表（累計 97 日，共 72,233 筆數據）。
   - 自動調用 `draw_holdings_charts.py` 更新今日 Top 10 加減碼視覺化圖表 (`20261013_additions.png` / `20261013_reductions.png`) 與 [`主動型ETF持股變動.md`](file:///i:/Mark/my-kb/wiki/%E9%87%91%E8%9E%8D%E6%8A%95%E8%B3%87/%E4%B8%BB%E5%8B%95%E5%9E%8BETF%E6%8C%81%E8%82%A1%E8%AE%8A%E5%8B%95.md)（比較區間：`20261012` → `20261013`）。
   - 執行 `generate_dashboard_data.py` 更新 `dashboard_data.js` 儀表板資料庫至 2026-10-13（580 檔標的歷史收盤價與持倉信號）。

### 📁 重要改動檔案

- `wiki/金融投資/主動型ETF持股明細.xlsx`（新增 `20261013` 工作表、每日個股合計）
- `wiki/金融投資/主動型ETF持股變動.md`
- `wiki/金融投資/主動型ETF持股彙總.md`
- `wiki/金融投資/images/20261013_additions.png`
- `wiki/金融投資/images/20261013_reductions.png`
- `wiki/金融投資/dashboard_data.js`
- `每日筆記/2026-10-13.md`

### 🔍 下次接手要先看

- 下個交易日：**20261014（週三）**，執行標準日更流程即可。

---

## 2026-10-12 ── 主動型 ETF 持股日更與儀表板同步（週一）

### ✅ 今日完成

1. **主動型 ETF 持股資料日更（20261012，第 96 次更新）**
   - 執行 `collect_active_etf_holdings.py` 成功抓取 31 檔主動型 ETF 共 1,784 筆持股，寫入 [`主動型ETF持股明細.xlsx`](file:///i:/Mark/my-kb/wiki/%E9%87%91%E8%9E%8D%E6%8A%95%E8%B3%87/%E4%B8%BB%E5%8B%95%E5%9E%8BETF%E6%8C%81%E8%82%A1%E6%98%8E%E7%B4%B0.xlsx) 之 `20261012` 工作表（歷史累計 96 個交易日分頁）。
   - 執行 `add_weekly_summary.py`，更新週加減碼明細 `Weekly Additions` 與 `Weekly Reductions` 工作表（比較區間：`20261008` → `20261012`）。
   - 執行 `add_daily_stock_total.py` 更新「每日個股合計」工作表（累計 96 日，共 71,482 筆數據）。
   - 自動調用 `draw_holdings_charts.py` 更新今日 Top 10 加減碼視覺化圖表 (`20261012_additions.png` / `20261012_reductions.png`) 與 [`主動型ETF持股變動.md`](file:///i:/Mark/my-kb/wiki/%E9%87%91%E8%9E%8D%E6%8A%95%E8%B3%87/%E4%B8%BB%E5%8B%95%E5%9E%8BETF%E6%8C%81%E8%82%A1%E8%AE%8A%E5%8B%95.md)（比較區間：`20261008` → `20261012`）。
   - 執行 `generate_dashboard_data.py` 更新 `dashboard_data.js` 儀表板資料庫至 2026-10-12（579 檔標的歷史收盤價與持倉信號）。

### 📁 重要改動檔案

- `wiki/金融投資/主動型ETF持股明細.xlsx`（新增 `20261012` 工作表、Weekly Additions/Reductions、每日個股合計）
- `wiki/金融投資/主動型ETF持股變動.md`
- `wiki/金融投資/主動型ETF持股彙總.md`
- `wiki/金融投資/dashboard_data.js`
- `wiki/金融投資/images/20261012_additions.png` / `20261012_reductions.png`
- `wiki/金融投資/images/active_etf_top_additions.png` / `active_etf_top_reductions.png`
- `handoff.md`
- `每日筆記/2026-10-12.md`

### 📋 下次接手先看

- 繼續每日主動型 ETF 持股追蹤與日更（下個交易日：20261013，週二）

---

## 2026-10-08 ── 主動型 ETF 持股日更與儀表板同步（週四）

### ✅ 今日完成

1. **主動型 ETF 持股資料日更（20261008，第 95 次更新）**
   - 執行 `collect_active_etf_holdings.py` 成功抓取 31 檔主動型 ETF 共 1,780 筆持股，寫入 [`主動型ETF持股明細.xlsx`](file:///i:/Mark/my-kb/wiki/%E9%87%91%E8%9E%8D%E6%8A%95%E8%B3%87/%E4%B8%BB%E5%8B%95%E5%9E%8BETF%E6%8C%81%E8%82%A1%E6%98%8E%E7%B4%B0.xlsx) 之 `20261008` 工作表（歷史累計 95 個交易日分頁）。
   - 執行 `add_daily_stock_total.py` 更新「每日個股合計」工作表（累計 95 日，共 70,731 筆數據）。
   - 自動調用 `draw_holdings_charts.py` 更新今日 Top 10 加減碼視覺化圖表 (`20261008_additions.png` / `20261008_reductions.png`) 與 [`主動型ETF持股變動.md`](file:///i:/Mark/my-kb/wiki/%E9%87%91%E8%9E%8D%E6%8A%95%E8%B3%87/%E4%B8%BB%E5%8B%95%E5%9E%8BETF%E6%8C%81%E8%82%A1%E8%AE%8A%E5%8B%95.md)（比較區間：`20261007` → `20261008`）。
   - 執行 `generate_dashboard_data.py` 更新 `dashboard_data.js` 儀表板資料庫至 2026-10-08。
   - 執行 `add_weekly_summary.py` 完成週加減碼明細與比對 (`Weekly Summary` / `Weekly Additions` / `Weekly Reductions`)。

### 📁 重要改動檔案

- `wiki/金融投資/主動型ETF持股明細.xlsx`（新增 `20261008` 工作表、Weekly Additions/Reductions、每日個股合計）
- `wiki/金融投資/主動型ETF持股變動.md`
- `wiki/金融投資/主動型ETF持股彙總.md`
- `wiki/金融投資/dashboard_data.js`
- `wiki/金融投資/images/20261008_additions.png` / `20261008_reductions.png`
- `handoff.md`
- `每日筆記/2026-10-08.md`

### 📋 下次接手先看

- 繼續每日主動型 ETF 持股追蹤與日更（下個交易日：20261012，週一）

---

## 2026-10-07 ── 主動型 ETF 持股日更與儀表板同步（週三）

### ✅ 今日完成

1. **主動型 ETF 持股資料日更（20261007，第 94 次更新）**
   - 執行 `collect_active_etf_holdings.py` 成功抓取 31 檔主動型 ETF 共 1,786 筆持股，寫入 [`主動型ETF持股明細.xlsx`](file:///i:/Mark/my-kb/wiki/%E9%87%91%E8%9E%8D%E6%8A%95%E8%B3%87/%E4%B8%BB%E5%8B%95%E5%9E%8BETF%E6%8C%81%E8%82%A1%E6%98%8E%E7%B4%B0.xlsx) 之 `20261007` 工作表（歷史累計 94 個交易日分頁）。
   - 執行 `add_daily_stock_total.py` 更新「每日個股合計」工作表（累計 94 日，共 69,978 筆數據）。
   - 自動調用 `draw_holdings_charts.py` 更新今日 Top 10 加減碼視覺化圖表 (`20261007_additions.png` / `20261007_reductions.png`) 與 [`主動型ETF持股變動.md`](file:///i:/Mark/my-kb/wiki/%E9%87%91%E8%9E%8D%E6%8A%95%E8%B3%87/%E4%B8%BB%E5%8B%95%E5%9E%8BETF%E6%8C%81%E8%82%A1%E8%AE%8A%E5%8B%95.md)（比較區間：`20261006` → `20261007`）。
   - 解決 Python 3.14 環境下 `pandas` DLL 相依問題，優化 `generate_dashboard_data.py` 與 `add_weekly_summary.py`，成功更新 `dashboard_data.js` 儀表板資料庫與週加減碼工作表（比較區間：`20261002` → `20261007`）。

### 📁 重要改動檔案

- `wiki/金融投資/主動型ETF持股明細.xlsx`（新增 `20261007` 工作表、Weekly Additions/Reductions、每日個股合計）
- `wiki/金融投資/主動型ETF持股變動.md`
- `wiki/金融投資/主動型ETF持股彙總.md`
- `wiki/金融投資/dashboard_data.js`
- `wiki/金融投資/images/20261007_additions.png` / `20261007_reductions.png`
- `skills/active-etf-holdings/scripts/generate_dashboard_data.py`
- `skills/active-etf-holdings/scripts/add_weekly_summary.py`
- `handoff.md`
- `每日筆記/2026-10-07.md`

### 📋 下次接手先看

- 繼續每日主動型 ETF 持股追蹤與日更（下個交易日：20261008，週四）

---

## 2026-10-02 ── 主動型 ETF 持股日更與週統計及儀表板同步（週五）

### ✅ 今日完成

1. **主動型 ETF 持股資料日更（20261002，第 91 次更新）**
   - 執行 `collect_active_etf_holdings.py` 成功抓取 31 檔主動型 ETF 共 1,792 筆持股，寫入 [`主動型ETF持股明細.xlsx`](file:///i:/Mark/my-kb/wiki/%E9%87%91%E8%9E%8D%E6%8A%95%E8%B3%87/%E4%B8%BB%E5%8B%95%E5%9E%8BETF%E6%8C%81%E8%82%A1%E6%98%8E%E7%B4%B0.xlsx) 之 `20261002` 工作表（歷史累計 91 個交易日分頁）。
   - 執行 `add_weekly_summary.py`，更新週加減碼明細 `Weekly Additions` 與 `Weekly Reductions` 工作表（比較區間：`20260924` → `20261002`）。
   - 執行 `add_daily_stock_total.py` 更新「每日個股合計」工作表（累計 91 日，共 67,725 筆數據）。
   - 自動調用 `draw_holdings_charts.py` 更新今日 Top 10 加減碼視覺化圖表與 [`主動型ETF持股變動.md`](file:///i:/Mark/my-kb/wiki/%E9%87%91%E8%9E%8D%E6%8A%95%E8%B3%87/%E4%B8%BB%E5%8B%95%E5%9E%8BETF%E6%8C%81%E8%82%A1%E8%AE%8A%E5%8B%95.md)（比較區間：`20261001` → `20261002`）。
   - 執行 `generate_dashboard_data.py` 重新生成 `dashboard_data.js`，Web 儀表板下拉選單同步更新至 2026-10-02（574 檔個股與 yfinance 收盤價歷史數據）。

### 📁 重要改動檔案

- `wiki/金融投資/主動型ETF持股明細.xlsx`（新增 `20261002` 工作表、Weekly Additions/Reductions、每日個股合計）
- `wiki/金融投資/主動型ETF持股變動.md`
- `wiki/金融投資/主動型ETF持股彙總.md`
- `wiki/金融投資/dashboard_data.js`
- `wiki/金融投資/images/20261002_additions.png` / `20261002_reductions.png`
- `wiki/金融投資/images/active_etf_top_additions.png` / `active_etf_top_reductions.png`
- `handoff.md`
- `每日筆記/2026-10-02.md`

### 🔍 決策紀錄

- 例行週五日更流程順利完成：依序執行全量抓取、週加減碼計算、每日個股合計、排行圖表繪製及 Web Dashboard JavaScript 資料庫匯出。

### 📋 下次接手先看

- 繼續每日主動型 ETF 持股追蹤與日更（下個交易日：20261005，週一）

---

## 2026-09-25 ── GitHub 帳號確認與收工同步（週五）

### ✅ 今日完成

1. **GitHub 帳號驗證與環境狀態檢查**
   - 透過 `gh auth status` 確認當前 GitHub CLI 連接帳號為 `kunlongkuo-cloud`。
   - 確認 Git 設定使用者名稱 `Mark` 與 Email `kunlongkuo@gmail.com`。
2. **收工流程 SOP 執行**
   - 執行敏感資訊掃描通過。
   - 更新 `handoff.md`。
   - 更新 `docs/PROGRESS.md`。
   - 更新 Obsidian 今日筆記。
   - 執行 Git commit & push。

### 📁 重要異動檔案

- `handoff.md` ← 更新
- `docs/PROGRESS.md` ← 更新
- `每日筆記/2026-09-25.md` ← 更新 / 新增

### 🔍 決策紀錄

- 確認目前 GitHub 帳號權限與設定正常，可順利推送專案至 `kunlongkuo-cloud` 倉庫。

### 📋 下次接手先看

- 繼續每日主動型 ETF 持股追蹤與日更
- 定期備份專案與 Obsidian 筆記

---

## 2026-09-23 ── 主動型 ETF 第 86 次持股日更 + video-use-editor Skill 整合（週三）

### ✅ 今日完成

1. **主動型 ETF 持股資料日更（20260923，第 86 次更新）**
   - 執行 `collect_active_etf_holdings.py` 成功抓取 31 檔主動型 ETF 共 1,796 筆持股，寫入 [`主動型ETF持股明細.xlsx`](file:///i:/Mark/my-kb/wiki/%E9%87%91%E8%9E%8D%E6%8A%95%E8%B3%87/%E4%B8%BB%E5%8B%95%E5%9E%8BETF%E6%8C%81%E8%82%A1%E6%98%8E%E7%B4%B0.xlsx) 之 `20260923` 工作表（歷史累計 86 個交易日）。
   - 執行 `add_daily_stock_total.py`，「每日個股合計」工作表累計至 **63,917 筆**。自動繪製 Top 10 加碼 / 減碼圖表並嵌入 `主動型ETF持股變動.md`（比較區間：`20260922` → `20260923`）。
   - 執行 `generate_dashboard_data.py` 重新產出 `dashboard_data.js`，HTML 儀表板同步至 2026-09-23。

2. **短影音 Skill 整合：video-use-editor**
   - Clone [browser-use/video-use](https://github.com/browser-use/video-use) 至 `skills/video-use/`，安裝 Python deps（`librosa`, `PIL`, `numpy`）。
   - 新增 Skill `.agents/skills/video-use-editor/SKILL.md`（Antigravity 入口，含環境確認、快速進場流程、Helpers 速查、Hard Rules）。
   - 更新 `video-production-workflow` SKILL.md：加入路徑 F（AI 對話式精剪）分流決策說明。
   - 更新 `video-autopilot` SKILL.md：加入「路徑 F 轉介」章節。
   - 設定 ElevenLabs API Key 至 `skills/video-use/.env`（`.gitignore` 已保護）。
   - 將 `skills/video-use/SKILL.md` 改寫為繁體中文完整說明（15 章節）。

### 📁 重要異動檔案

- `.agents/skills/video-use-editor/SKILL.md` ← 新增
- `.agents/skills/video-autopilot/SKILL.md` ← 更新
- `.agents/skills/video-production-workflow/SKILL.md` ← 更新
- `skills/video-use/` ← 新增（整個 repo）
- `wiki/金融投資/主動型ETF持股明細.xlsx` ← 更新（+20260923 工作表）
- `wiki/金融投資/dashboard_data.js` ← 更新
- `wiki/金融投資/images/20260923_additions.png` ← 新增
- `wiki/金融投資/images/20260923_reductions.png` ← 新增
- `每日筆記/2026-09-23.md` ← 新增

### 🔍 決策紀錄

- `video-use-editor` 定位為「口播 / 逐字稿驅動」路徑，與 `video-autopilot`（CapCut/ffmpeg GUI）互補，不衝突。
- ElevenLabs API Key 僅存於 `skills/video-use/.env`，由 repo 的 `.gitignore` 第 2 行保護，不會被 commit。
- `skills/video-use/SKILL.md` 選擇完全中文化而非雙語，避免維護兩份說明的成本。

### 📋 下次接手先看

- 繼續每日 ETF 日更（20260924，週四）
- `video-use-editor` 已備妥，下次有口播影片素材可直接使用

---

## 2026-09-22 ── 主動型 ETF 第 85 次持股日更與儀表板同步（週二）


### ✅ 今日完成

1. **主動型 ETF 持股資料日更（20260922，第 85 次更新）**
   - 執行 `collect_active_etf_holdings.py` 成功抓取 31 檔主動型 ETF 共 1,796 筆持股，寫入 [`主動型ETF持股明細.xlsx`](file:///i:/Mark/my-kb/wiki/%E9%87%91%E8%9E%8D%E6%8A%95%E8%B3%87/%E4%B8%BB%E5%8B%95%E5%9E%8BETF%E6%8C%81%E8%82%A1%E6%98%8E%E7%B4%B0.xlsx) 之 `20260922` 工作表（歷史累計 85 個交易日）。
   - 執行 `add_daily_stock_total.py` 更新「每日個股合計」工作表（累計 85 日，1,332 支個股）。
   - 自動調用 `draw_holdings_charts.py` 更新今日 Top 10 加減碼視覺化圖表與 [`主動型ETF持股變動.md`](file:///i:/Mark/my-kb/wiki/%E9%87%91%E8%9E%8D%E6%8A%95%E8%B3%87/%E4%B8%BB%E5%8B%95%E5%9E%8BETF%E6%8C%81%E8%82%A1%E8%AE%8A%E5%8B%95.md)（比較區間：`20260921` → `20260922`）。
   - 執行 `generate_dashboard_data.py` 重新生成 `dashboard_data.js`（2.75 MB），Web 儀表板下拉選單同步更新至 2026-09-22。

### 📁 重要改動檔案
- `wiki/金融投資/主動型ETF持股明細.xlsx`
- `wiki/金融投資/主動型ETF持股變動.md`
- `wiki/金融投資/主動型ETF持股彙總.md`
- `wiki/金融投資/dashboard_data.js`
- `wiki/金融投資/images/20260922_additions.png` / `20260922_reductions.png`
- `handoff.md`

### 決策紀錄
- 完整完成開工儀式與 2026-09-22 每日持股更新流程。

### 卡關 / 待解
- 無

### 下次接手先看
- 繼續每日主動型 ETF 持股日更（下次：20260923，週三）

---

## 2026-09-19 ── 00406A 資料全系統補全與比較清單超連結同步（週六）

### ✅ 今日完成

1. **00406A（主動中信台灣收益）資料全系統補全**
   - 於 `台灣ETF比較清單.xlsx` 的 `主動型` 分頁新增 `00406A` 列，填入完整經理人、保管銀行、費率及最近除息日。
   - 於 `主動型ETF清單.md` 比較表格同步補齊 `00406A`。
   - 補全 `dashboard_data.js` 的 `etf_info`，解決 `主動型ETF個股加減碼排行.html` 與 `主動型ETF持股分析.html` 下拉選單缺漏 `00406A` 的問題。
   - 更新 `generate_dashboard_data.py`，預先由 `台灣ETF比較清單.xlsx` 載入 ETF 清單，避免未來重新產生數據時覆蓋失真。

2. **台灣 ETF 比較清單全分頁超連結維護**
   - 為 `台灣ETF比較清單.xlsx` 的 `主動型` 分頁共 31 檔 ETF 證券代號補齊 MoneyDJ 頁面超連結（單底線，顏色 `#0563C1`），保持全活頁簿風格一致。

### 📁 重要改動檔案
- `wiki/金融投資/台灣ETF比較清單.xlsx`
- `wiki/金融投資/dashboard_data.js`
- `skills/active-etf-holdings/scripts/generate_dashboard_data.py`
- `wiki/金融投資/主動型ETF清單.md`
- `handoff.md`

### 決策紀錄
- 儀表板資料產生腳本 (`generate_dashboard_data.py`) 預填 `etf_info` 增加備用來源 `台灣ETF比較清單.xlsx`，提升系統自動化穩健度。

### 卡關 / 待解
- 無

### 下次接手先看
- 繼續每日主動型 ETF 持股日更（下次：20260921，週一）

---

## 2026-09-11 ── 主動型 ETF 第 77 次日更與週統計更新（週五）

### ✅ 今日完成

1. **主動型 ETF 持股資料日更（20260911，第 77 次更新）**
   - 抓取 30 檔主動型 ETF，共 1,729 筆持股，寫入 `主動型ETF持股明細.xlsx` 的 `20260911` 分頁。
   - 比較 20260910 → 20260911 持股變動，更新 `主動型ETF持股變動.md` 與 `主動型ETF持股彙總.md`。
   - 每日個股合計累計 **57,844 筆**（78 個交易日，20260520～20260911）。
   - 週五成功執行 `add_weekly_summary.py` 比對 20260904 → 20260911，更新每週加減碼明細與週卡統計。
   - 生成今日加減碼圖表：`20260911_additions.png` / `20260911_reductions.png`，並同步覆蓋固定檔名圖表。
   - 重新產生 `dashboard_data.js`，HTML 日期下拉選單同步至 20260911（561 檔個股與 yfinance 股價數據）。

### 📁 重要改動檔案
- `wiki/金融投資/主動型ETF持股明細.xlsx`（新增 `20260911` 分頁，更新 Weekly Additions/Reductions 與每日個股合計）
- `wiki/金融投資/主動型ETF持股彙總.md`
- `wiki/金融投資/主動型ETF持股變動.md`
- `wiki/金融投資/dashboard_data.js`
- `wiki/金融投資/images/20260911_additions.png`
- `wiki/金融投資/images/20260911_reductions.png`
- `wiki/金融投資/images/active_etf_top_additions.png`
- `wiki/金融投資/images/active_etf_top_reductions.png`
- `handoff.md`

### 決策紀錄
- 例行週五更新，完整跑完日更、週加減碼統計、個股合計、排行圖表繪製及 Web Dashboard JavaScript 資料庫匯出。

### 卡關 / 待解
- 無

### 下次接手先看
- 繼續每日主動型 ETF 持股日更（下次：20260914，週一）

---

## 2026-09-01 ── 主動型 ETF 第 70 次日更與台灣 ETF 比較清單全量超連結更新（週二）

### ✅ 今日完成

1. **主動型 ETF 持股資料日更（20260901，第 70 次更新）**
   - 抓取 30 檔主動型 ETF，共 1,817 筆持股，寫入 `主動型ETF持股明細.xlsx` 的 `20260901` 分頁。
   - 比較 20260828 → 20260901 持股變動，更新 `主動型ETF持股變動.md` 與 `主動型ETF持股彙總.md`。
   - 每日個股合計累計 **51,757 筆**（70 個交易日，20260520～20260901）。
   - 生成今日加減碼圖表：`20260901_additions.png` / `20260901_reductions.png`，並同步覆蓋固定檔名圖表。
   - 重新產生 `dashboard_data.js`，HTML 日期下拉選單同步至 20260901（555 檔個股與 yfinance 股價數據）。

2. **台灣 ETF 比較清單分類校正與全量超連結建置**
   - 校正 `台灣ETF比較清單.xlsx` 分類：將誤植於市值型分頁的 `009821` 移至「海外型」分頁。
   - `市值型` 確立為 19 檔國內主流市值型 ETF，`海外型` 確立為 12 檔海外股票型 ETF (含 `009821` 與 `009826`)。
   - 全量 **93 檔 ETF 代號**（主動型 30、市值型 19、高股息 21、槓桿反向 11、海外 12）100% 綁定 MoneyDJ 全部持股頁面超連結（藍色底線樣式）。
   - 同步修正 `市值型ETF清單.md` 與 `海外型ETF清單.md`。

### 📁 重要改動檔案
- `wiki/金融投資/主動型ETF持股明細.xlsx`（新增 `20260901` 分頁，更新個股合計）
- `wiki/金融投資/台灣ETF比較清單.xlsx`（校正分類並全量加入 93 檔超連結）
- `wiki/金融投資/主動型ETF持股彙總.md`
- `wiki/金融投資/主動型ETF持股變動.md`
- `wiki/金融投資/市值型ETF清單.md`
- `wiki/金融投資/海外型ETF清單.md`
- `wiki/金融投資/dashboard_data.js`
- `wiki/金融投資/images/20260901_additions.png`
- `wiki/金融投資/images/20260901_reductions.png`
- `handoff.md`

### 決策紀錄
- **Moneydj 連結標準**：統一為 `https://www.moneydj.com/ETF/X/Basic/Basic0007B.xdjhtm?etfid={ticker}.TW`，Font 顏色指定 `#0563C1`，single underline。
- **openpyxl 寫檔效能優化**：預先實體化 Alignment 物件，並移除 `delete_rows(1, N)` 與 `max_row` 掃描，避免在 80 個分頁時卡死。

### 卡關 / 待解
- 無

### 下次接手先看
- 繼續每日主動型 ETF 持股日更（下次：20260902，週三）

---

## 2026-08-25 ── 主動型 ETF 第 66 次日更（週二）

### ✅ 今日完成

1. **主動型 ETF 持股資料日更（20260825，第 66 次更新）**
   - 抓取 30 檔主動型 ETF，共 1,752 筆持股，寫入 `主動型ETF持股明細.xlsx` 的 `20260825` 分頁。
   - 比較 20260824 → 20260825 持股變動，更新 `主動型ETF持股變動.md`。
   - 每日個股合計累計 **48,682 筆**（66 個交易日，20260520～20260825）。
   - 週彙總本日偵測為週二，自動跳過（正常行為）。
   - 生成今日加減碼圖表：`20260825_additions.png` / `20260825_reductions.png`，並同步覆蓋固定檔名圖表。
   - 更新 `dashboard_data.js`，HTML 日期下拉選單同步至 20260825（545 檔個股）。

### 📁 重要改動檔案
- `wiki/金融投資/主動型ETF持股明細.xlsx`（新增 `20260825` 分頁，更新個股合計）
- `wiki/金融投資/主動型ETF持股彙總.md`
- `wiki/金融投資/主動型ETF持股變動.md`
- `wiki/金融投資/dashboard_data.js`
- `wiki/金融投資/images/20260825_additions.png`
- `wiki/金融投資/images/20260825_reductions.png`
- `wiki/金融投資/images/active_etf_top_additions.png`
- `wiki/金融投資/images/active_etf_top_reductions.png`

### 決策紀錄
- 無特殊決策，例行日更。

### 卡關 / 待解
- 無

### 下次接手先看
- 繼續每日主動型 ETF 持股日更（下次：20260826，週三）

---

## 2026-08-24 ── 主動型 ETF 第 65 次日更（週一，補登）

### ✅ 今日完成

1. **主動型 ETF 持股資料日更（20260824，第 65 次更新）**
   - 抓取 30 檔主動型 ETF，共 1,756 筆持股，寫入 `主動型ETF持股明細.xlsx` 的 `20260824` 分頁。
   - 比較 20260821 → 20260824 持股變動，更新 `主動型ETF持股變動.md`。
   - 每日個股合計累計 **47,900+ 筆**（65 個交易日，20260520～20260824）。
   - 週彙總本日偵測為週一，自動跳過（正常行為）。
   - 生成今日加減碼圖表：`20260824_additions.png` / `20260824_reductions.png`。
   - 更新 `dashboard_data.js`，HTML 日期下拉選單同步至 20260824。

### 📁 重要改動檔案
- `wiki/金融投資/主動型ETF持股明細.xlsx`（新增 `20260824` 分頁）
- `wiki/金融投資/主動型ETF持股彙總.md`
- `wiki/金融投資/主動型ETF持股變動.md`
- `wiki/金融投資/dashboard_data.js`
- `wiki/金融投資/images/20260824_additions.png`
- `wiki/金融投資/images/20260824_reductions.png`

### 決策紀錄
- 本日更新資料已於本地執行，因未 commit 推送，於 2026-08-25 開工時補登並與今日更新一同推送。

### 卡關 / 待解
- 無

### 下次接手先看
- 繼續每日主動型 ETF 持股日更（已由 2026-08-25 更新接續）

---

## 2026-08-21 ── 主動型 ETF 第 64 次日更與週彙總（週五）

### ✅ 今日完成

1. **主動型 ETF 持股資料日更與週彙總（20260821，第 64 次更新）**
   - 抓取 30 檔主動型 ETF，共 1,753 筆持股，寫入 `主動型ETF持股明細.xlsx` 的 `20260821` 分頁。
   - 比較 20260819 → 20260821 持股變動，更新 `主動型ETF持股變動.md`。
   - 每日個股合計累計 **47,153 筆**（64 個交易日，20260520～20260821）。
   - 執行 `add_weekly_summary.py`，更新 `Weekly Additions` 與 `Weekly Reductions` 工作表（比較區間：`20260814` → `20260821`）。
   - 生成今日加減碼圖表：`20260821_additions.png` / `20260821_reductions.png`，並同步覆蓋固定檔名圖表。
   - 更新 `dashboard_data.js`，HTML 日期下拉選單同步至 20260821（545 檔個股）。

### 📁 重要改動檔案
- `wiki/金融投資/主動型ETF持股明細.xlsx`（新增 `20260821` 分頁，更新個股合計與週彙總）
- `wiki/金融投資/主動型ETF持股彙總.md`
- `wiki/金融投資/主動型ETF持股變動.md`
- `wiki/金融投資/dashboard_data.js`
- `wiki/金融投資/images/20260821_additions.png`
- `wiki/金融投資/images/20260821_reductions.png`
- `wiki/金融投資/images/active_etf_top_additions.png`
- `wiki/金融投資/images/active_etf_top_reductions.png`

### 決策紀錄
- 無特殊決策，例行日更。

### 卡關 / 待解
- 無

### 下次接手先看
- 繼續每日主動型 ETF 持股日更（下次：20260824）

---

## 2026-08-19 ── 主動型 ETF 第 63 次日更（週三）

### ✅ 今日完成

1. **主動型 ETF 持股資料日更（20260819，第 63 次更新）**
   - 抓取 30 檔主動型 ETF，共 1,758 筆持股，寫入 `主動型ETF持股明細.xlsx` 的 `20260819` 分頁。
   - 比較 20260818 → 20260819 持股變動，更新 `主動型ETF持股變動.md`。
   - 每日個股合計累計 **46,387 筆**（63 個交易日，20260520～20260819）。
   - 週彙總本日偵測為週三，自動跳過。
   - 生成今日加減碼圖表：`20260819_additions.png` / `20260819_reductions.png`，並同步覆蓋固定檔名圖表。
   - 更新 `dashboard_data.js`，HTML 日期下拉選單同步至 20260819。

### 📁 重要改動檔案
- `wiki/金融投資/主動型ETF持股明細.xlsx`（新增 `20260819` 分頁）
- `wiki/金融投資/主動型ETF持股彙總.md`
- `wiki/金融投資/主動型ETF持股變動.md`
- `wiki/金融投資/dashboard_data.js`

### 決策紀錄
- 無特殊決策，例行日更。

### 卡關 / 待解
- 無

### 下次接手先看
- 繼續每日主動型 ETF 持股日更

---

## 2026-08-18 ── 主動型 ETF 第 62 次日更（週二）

### ✅ 今日完成

1. **主動型 ETF 持股資料日更（20260818，第 62 次更新）**
   - 抓取 30 檔主動型 ETF，共 1,767 筆持股，寫入 `主動型ETF持股明細.xlsx` 的 `20260818` 分頁。
   - 比較 20260817→20260818 持股變動，更新 `主動型ETF持股變動.md`。
   - 每日個股合計累計 **45,623 筆**（62 個交易日，20260520～20260818）。
   - 週彙總（add_weekly_summary）本日偵測為週二，自動跳過（正常行為）。
   - 生成今日加減碼圖表：`20260818_additions.png` / `20260818_reductions.png`，並同步覆蓋固定檔名圖表。
   - 更新 `dashboard_data.js`，HTML 日期下拉選單同步至 20260818（541 檔個股）。

2. **今日重要持股異動（20260817 → 20260818）**
   - **00982A**：新增 16 支（本日最大加碼）
   - **00993A**：新增 16 支、刪除 17 支（換股明顯）
   - **00992A**：新增 13 支、刪除 4 支
   - **00407A**：新增 2 支、刪除 3 支
   - **00980D**：新增 2 支

### 📁 重要改動檔案
- `wiki/金融投資/主動型ETF持股明細.xlsx`（新增 20260818 分頁）
- `wiki/金融投資/主動型ETF持股彙總.md`
- `wiki/金融投資/主動型ETF持股變動.md`
- `wiki/金融投資/dashboard_data.js`
- `wiki/金融投資/images/20260818_additions.png`
- `wiki/金融投資/images/20260818_reductions.png`

### 決策紀錄
- 無特殊決策，例行日更。

### 卡關 / 待解
- 無

### 下次接手先看
- 繼續每日主動型 ETF 持股日更（下次：20260819）

---

## 2026-08-17 ── 主動型 ETF 第 61 次日更（週一）

### ✅ 今日完成

1. **主動型 ETF 持股資料日更（20260817，第 61 次更新）**
   - 抓取 30 檔主動型 ETF，共 1,751 筆持股（+2 筆），寫入 `主動型ETF持股明細.xlsx` 的 `20260817` 分頁。
   - 比較 20260814→20260817 持股變動，更新 `主動型ETF持股變動.md`。
   - 每日個股合計累計 **44,857 筆**（61 個交易日，20260520～20260817）。
   - 週彙總（add_weekly_summary）本日偵測為週一，自動跳過，保留上週五彙總（正常行為）。
   - 生成今日加減碼圖表：`20260817_additions.png` / `20260817_reductions.png`，並同步覆蓋固定檔名圖表。
   - 更新 `dashboard_data.js`，HTML 日期下拉選單同步至 20260817（536 檔個股）。

2. **今日重要持股異動（20260814 → 20260817）**
   - **00990A**：新增 8 支、刪除 6 支（本日最大異動）
   - **00407A**：新增 3 支、刪除 2 支
   - **00401A / 00408A / 00984A / 00987A / 00998A**：各新增 1、刪除 1
   - **00999A**：刪除 1 支

### 📝 重要改動檔案

- `wiki/金融投資/主動型ETF持股明細.xlsx` — 新增 20260817 分頁、更新每日個股合計
- `wiki/金融投資/主動型ETF持股彙總.md` — 更新持股彙總
- `wiki/金融投資/主動型ETF持股變動.md` — 更新加減碼變動紀錄 + 嵌入圖表
- `wiki/金融投資/images/20260817_additions.png` / `20260817_reductions.png` — 新增今日圖表
- `wiki/金融投資/dashboard_data.js` — 更新 Dashboard 資料（日期選單至 20260817）
- `docs/PROGRESS.md` — 記錄今日進度（本檔案）

### 🧠 決策紀錄

- 週一不執行週彙總：`add_weekly_summary.py` 已內建週期判斷，週一自動跳過以避免覆蓋週五的彙總分頁，此為預期行為，無需手動介入。

### 🚧 卡關 / 待解

- 無

### 🔜 下次接手先看

- 繼續每日主動型 ETF 日更（執行標準四步驟）。

---

## 2026-08-14 ── 主動型 ETF 第 60 次日更與每週彙總（週五）

### ✅ 今日完成

1. **主動型 ETF 持股資料日更與週彙總（20260814，第 60 次更新）**
   - 抓取 30 檔主動型 ETF，共 1,749 筆持股，寫入 `主動型ETF持股明細.xlsx` 的 `20260814` 分頁。
   - 比較 20260813→20260814 持股變動，更新 `主動型ETF持股變動.md`。
   - 每日個股合計累計 **44,095 筆**（60 個交易日）。
   - 週五加開週彙總：執行 `add_weekly_summary.py` 比對 20260814 與 20260807（上週最後交易日）的變化，寫入 Excel 的 `Weekly Additions` 與 `Weekly Reductions` 週彙總分頁。
   - 生成今日加減碼圖表：`20260814_additions.png` / `20260814_reductions.png`，並同步覆蓋固定檔名圖表。
   - 更新 `dashboard_data.js`，HTML 日期下拉選單同步至 20260814（534 檔個股，72 支已下市屬正常現象）。

### 📝 重要改動檔案

- `wiki/金融投資/主動型ETF持股明細.xlsx` — 新增 20260814 分頁、更新每日個股合計與每週加減碼明細
- `wiki/金融投資/主動型ETF持股彙總.md` — 更新持股彙總
- `wiki/金融投資/主動型ETF持股變動.md` — 更新加減碼變動紀錄 + 嵌入圖表
- `wiki/金融投資/images/20260814_additions.png` / `20260814_reductions.png` — 新增今日圖表
- `wiki/金融投資/dashboard_data.js` — 更新 Dashboard 資料
- `每日筆記/2026-08-14.md` — 建立當日工作進度筆記
- `docs/PROGRESS.md` — 記錄今日進度（本檔案）

### 🧠 決策紀錄

- 週五定期彙總：週五收盤後，除了例行性個股合計之外，執行 `add_weekly_summary.py` 比對本週與上週的持股變化，維持每週加減碼統計的連續性。

### 🔲 卡關 / 待解

- 無

### 📌 下次接手先看

- 繼續每日主動型 ETF 持股日更。

---

## 2026-08-13 ── 主動型 ETF 第 59 次日更（週四）

### ✅ 今日完成

1. **主動型 ETF 持股資料日更（20260813，第 59 次更新）**
   - 抓取 30 檔主動型 ETF，共 1,746 筆持股，寫入 `主動型ETF持股明細.xlsx` 的 `20260813` 分頁。
   - 比較 20260812→20260813 持股變動，更新 `主動型ETF持股變動.md`。
   - 每日個股合計累計 **43,330 筆**（59 個交易日）。
   - 生成今日加減碼圖表：`20260813_additions.png` / `20260813_reductions.png`，並同步覆蓋固定檔名圖表。
   - 更新 `dashboard_data.js`，HTML 日期下拉選單同步至 20260813（533 支個股，72 支已下市屬正常現象）。

### 📝 重要改動檔案

- `wiki/金融投資/主動型ETF持股明細.xlsx` — 新增 20260813 分頁、更新每日個股合計
- `wiki/金融投資/主動型ETF持股彙總.md` — 更新持股彙總
- `wiki/金融投資/主動型ETF持股變動.md` — 更新加減碼圖表與比對結果
- `wiki/金融投資/images/20260813_additions.png` / `20260813_reductions.png` — 新增今日圖表
- `wiki/金融投資/dashboard_data.js` — 同步更新至 2026-08-13

### 🧠 決策紀錄

- 週四不執行週彙總：維持週五（20260814）日更完成後執行 `add_weekly_summary.py` 的計畫。

### 🔲 卡關 / 待解

- 無

### 📌 下次接手先看

- 本週五（20260814）日更完成後，務必執行 `add_weekly_summary.py` 產生週彙總。

---

## 2026-08-12 ── 主動型 ETF 第 58 次日更（週三）

### ✅ 今日完成

1. **主動型 ETF 持股資料日更（20260812，第 58 次更新）**
   - 抓取 30 檔主動型 ETF，共 1,725 筆持股，寫入 `主動型ETF持股明細.xlsx` 的 `20260812` 分頁。
   - 比較 20260811→20260812 持股變動，更新 `主動型ETF持股變動.md`。
   - 每日個股合計累計 **42,566 筆**（58 個交易日）。
   - 生成今日加減碼圖表：`20260812_additions.png` / `20260812_reductions.png`，並同步覆蓋固定檔名圖表。
   - 更新 `dashboard_data.js`，HTML 日期下拉選單同步至 20260812（531 支個股，72 支已下市屬正常現象）。

### 📝 重要改動檔案

- `wiki/金融投資/主動型ETF持股明細.xlsx` — 新增 20260812 分頁、更新每日個股合計
- `wiki/金融投資/主動型ETF持股彙總.md` — 更新持股彙總
- `wiki/金融投資/主動型ETF持股變動.md` — 更新加減碼圖表與比對結果
- `wiki/金融投資/images/20260812_additions.png` / `20260812_reductions.png` — 新增今日圖表
- `wiki/金融投資/dashboard_data.js` — 同步更新至 2026-08-12

### 🧠 決策紀錄

- 週三不執行週彙總：本週五（20260814）日更後執行 `add_weekly_summary.py`。

### 🔲 卡關 / 待解

- 無

### 📌 下次接手先看

- 本週五（20260814）日更完成後務必執行 `add_weekly_summary.py`

---

## 2026-08-11 ── 主動型 ETF 第 57 次日更（週二）

### ✅ 今日完成

1. **主動型 ETF 持股資料日更（20260811，第 57 次更新）**
   - 抓取 30 檔主動型 ETF，共 1,713 筆持股，寫入 `主動型ETF持股明細.xlsx` 的 `20260811` 分頁。
   - 比較 20260810→20260811 持股變動，更新 `主動型ETF持股變動.md`。
   - 每日個股合計累計 **41,803 筆**（57 個交易日）。
   - 生成今日加減碼圖表：`20260811_additions.png` / `20260811_reductions.png`，並同步覆蓋固定檔名圖表。
   - 更新 `dashboard_data.js`，HTML 日期下拉選單同步至 20260811（530 支個股，72 支已下市屬正常現象）。

### 📝 重要改動檔案

- `wiki/金融投資/主動型ETF持股明細.xlsx` — 新增 20260811 分頁、更新每日個股合計
- `wiki/金融投資/主動型ETF持股彙總.md` — 更新持股彙總
- `wiki/金融投資/主動型ETF持股變動.md` — 更新加減碼圖表與比對結果
- `wiki/金融投資/images/20260811_additions.png` / `20260811_reductions.png` — 新增今日圖表
- `wiki/金融投資/dashboard_data.js` — 同步更新至 2026-08-11

### 🧠 決策紀錄

- 週二不執行週彙總：本週五（20260814）日更後執行 `add_weekly_summary.py`。

### 🔲 卡關 / 待解

- 無

### 📌 下次接手先看

- 本週五（20260814）日更完成後務必執行 `add_weekly_summary.py`

---

## 2026-08-10 ── 主動型 ETF 第 56 次日更（週一）

### ✅ 今日完成

1. **主動型 ETF 持股資料日更（20260810，第 56 次更新）**
   - 抓取 30 檔主動型 ETF，共 1,709 筆持股，寫入 `主動型ETF持股明細.xlsx` 的 `20260810` 分頁。
   - 比較 20260807→20260810 持股變動，更新 `主動型ETF持股變動.md`。
   - 每日個股合計累計 **41,044 筆**（56 個交易日）。
   - 週一自動跳過週彙總腳本（設計正確，保留上週五 20260807 的週彙總數據）。
   - 生成今日加減碼圖表：`20260810_additions.png` / `20260810_reductions.png`，並同步覆蓋固定檔名圖表。
   - 更新 `dashboard_data.js`，HTML 日期下拉選單同步至 20260810（528 檔個股，72 支已下市屬正常現象）。

### 📝 重要改動檔案

- `wiki/金融投資/主動型ETF持股明細.xlsx` — 新增 20260810 分頁、更新每日個股合計
- `wiki/金融投資/主動型ETF持股彙總.md` — 更新持股彙總
- `wiki/金融投資/主動型ETF持股變動.md` — 更新加減碼圖表與比對結果
- `wiki/金融投資/images/20260810_additions.png` / `20260810_reductions.png` — 新增今日圖表
- `wiki/金融投資/dashboard_data.js` — 同步更新至 2026-08-10

### 🧠 決策紀錄

- 週一不執行週彙總：`add_weekly_summary.py` 內建判斷，非週五/週六/週日自動跳過，避免覆蓋已有的上週彙總，屬正確設計。

### 🔲 卡關 / 待解

- 無

### 📌 下次接手先看

- 本週五（20260814）日更完成後，需執行 `add_weekly_summary.py` 產生本週加減碼週彙總（比較 20260814 vs 20260807）。

---

## 2026-08-07 ── 主動型 ETF 第 55 次日更與每週彙總

### ✅ 今日完成

1. **主動型 ETF 持股資料日更與週彙總（20260807，第 55 次更新）**
   - 抓取 30 檔主動型 ETF，共 1,709 筆持股，寫入 `主動型ETF持股明細.xlsx` 的 `20260807` 分頁。
   - 比較 20260806→20260807 持股變動，更新 `主動型ETF持股變動.md`。
   - 每日個股合計累計 **40,286 筆**（55 個交易日）。
   - 週五加開週彙總：執行 `add_weekly_summary.py` 比對 20260807 與 20260730（上週最後交易日）的變化，寫入 Excel 的 `Weekly Additions` 與 `Weekly Reductions` 週彙總分頁。
   - 生成今日加減碼圖表：`20260807_additions.png` / `20260807_reductions.png`，並同步覆蓋固定檔名圖表。
   - 更新 `dashboard_data.js`，HTML 日期下拉選單同步至 20260807（528 檔個股，72 支已下市屬正常現象）。

### 📝 重要改動檔案

- `wiki/金融投資/主動型ETF持股明細.xlsx` — 新增 20260807 分頁、更新每日個股合計與每週加減碼明細
- `wiki/金融投資/主動型ETF持股彙總.md` — 更新持股彙總
- `wiki/金融投資/主動型ETF持股變動.md` — 更新加減碼變動紀錄 + 嵌入圖表
- `wiki/金融投資/images/20260807_additions.png` / `20260807_reductions.png` — 新增今日圖表
- `wiki/金融投資/dashboard_data.js` — 更新 Dashboard 資料
- `每日筆記/2026-08-07.md` — 建立當日工作進度筆記

### 🔍 決策紀錄

- 週五定期彙總：週五收盤後，除了例行性個股合計之外，執行 `add_weekly_summary.py` 比對本週與上週的持股變化，維持每週加減碼統計的連續性。

### 🚧 卡關 / 待解

- 無

### 🔜 下次接手先看

- 繼續每日主動型 ETF 持股日更。

---

## 2026-08-06 ── 主動型 ETF 第 54 次日更

### ✅ 今日完成

1. **主動型 ETF 持股資料日更（20260806，第 54 次更新）**
   - 抓取 30 檔主動型 ETF，共 1,739 筆持股（比對 Excel 最新分頁筆數），寫入 `主動型ETF持股明細.xlsx` 的 `20260806` 分頁。
   - 比較 20260805→20260806 持股變動，更新 `主動型ETF持股變動.md`。
   - 生成今日加減碼圖表：`20260806_additions.png` / `20260806_reductions.png`，並同步覆蓋固定檔名圖表。
   - 更新 `dashboard_data.js`，HTML 日期下拉選單同步至 20260806。
   - 週更（`add_weekly_summary.py`）因今日週四自動跳過。

### 📝 重要改動檔案

- `wiki/金融投資/主動型ETF持股明細.xlsx` — 新增 20260806 分頁
- `wiki/金融投資/主動型ETF持股彙總.md` — 更新持股彙總
- `wiki/金融投資/主動型ETF持股變動.md` — 更新加減碼變動紀錄 + 嵌入圖表
- `wiki/金融投資/images/20260806_additions.png` / `20260806_reductions.png` — 新增今日圖表
- `wiki/金融投資/dashboard_data.js` — 更新 Dashboard 資料

### 🔍 決策紀錄

- 週加減碼分頁非週五不執行為設計行為，保留上週資料避免覆蓋。

### 🚧 卡關 / 待解

- 無

### 🔜 下次接手先看

- 繼續每日主動型 ETF 持股日更，週五記得執行 `add_weekly_summary.py`。

---

## 2026-08-05 ── 主動型 ETF 第 53 次日更

### ✅ 今日完成

1. **主動型 ETF 持股資料日更（20260805，第 53 次更新）**
   - 抓取 30 檔主動型 ETF，共 1,747 筆持股，寫入 `主動型ETF持股明細.xlsx` 的 `20260805` 分頁。
   - 比較 20260804→20260805 持股變動，更新 `主動型ETF持股變動.md`。
   - 每日個股合計累計 **38,758 筆**（53 個交易日）。
   - 生成今日加減碼圖表：`20260805_additions.png` / `20260805_reductions.png`，並同步覆蓋固定檔名圖表。
   - 更新 `dashboard_data.js`，HTML 日期下拉選單同步至 20260805（523 檔個股，71 支已下市屬正常現象）。
   - 週更（`add_weekly_summary.py`）因今日週三自動跳過。

### 📝 重要改動檔案

- `wiki/金融投資/主動型ETF持股明細.xlsx` — 新增 20260805 分頁
- `wiki/金融投資/主動型ETF持股彙總.md` — 更新持股彙總
- `wiki/金融投資/主動型ETF持股變動.md` — 更新加減碼變動紀錄 + 嵌入圖表
- `wiki/金融投資/images/20260805_additions.png` / `20260805_reductions.png` — 新增今日圖表
- `wiki/金融投資/dashboard_data.js` — 更新 Dashboard 資料（53 個日期）

### 🔍 決策紀錄

- 週加減碼分頁非週五不執行為設計行為，保留上週資料避免覆蓋。

### 🚧 卡關 / 待解

- 無

### 🔜 下次接手先看

- 繼續每日主動型 ETF 持股日更，週五記得執行 `add_weekly_summary.py`。

---

## 2026-08-04 ── 主動型 ETF 第 52 次日更

### ✅ 今日完成

1. **主動型 ETF 持股資料日更（20260804，第 52 次更新）**
   - 抓取 30 檔主動型 ETF，共 1,711 筆持股，寫入 `主動型ETF持股明細.xlsx` 的 `20260804` 分頁。
   - 比較 20260803→20260804 持股變動，更新 `主動型ETF持股變動.md`。
   - 每日個股合計累計 **37,995 筆**（52 個交易日）。
   - 生成今日加減碼圖表：`20260804_additions.png` / `20260804_reductions.png`，並同步覆蓋固定檔名圖表。
   - 更新 `dashboard_data.js`，HTML 日期下拉選單同步至 20260804（523 檔個股，71 支已下市屬正常現象）。
   - 週更（`add_weekly_summary.py`）因今日週二自動跳過，週五才執行。

### 📝 重要改動檔案

- `wiki/金融投資/主動型ETF持股明細.xlsx` — 新增 20260804 分頁
- `wiki/金融投資/主動型ETF持股彙總.md` — 更新持股彙總
- `wiki/金融投資/主動型ETF持股變動.md` — 更新加減碼變動紀錄 + 嵌入圖表
- `wiki/金融投資/images/20260804_additions.png` / `20260804_reductions.png` — 新增今日圖表
- `wiki/金融投資/dashboard_data.js` — 更新 Dashboard 資料（52 個日期）

### 🔍 決策紀錄

- 週加減碼分頁非週五不執行為設計行為，保留上週資料避免覆蓋。

### 🚧 卡關 / 待解

- 無

### 🔜 下次接手先看

- 繼續每日主動型 ETF 持股日更，週五記得執行 `add_weekly_summary.py`。

---

## 2026-08-03 ── 主動型 ETF 第 51 次日更

### ✅ 今日完成

1. **主動型 ETF 持股資料日更（20260803，第 51 次更新）**
   - 抓取 30 檔主動型 ETF，共 1,679 筆持股，寫入 `主動型ETF持股明細.xlsx` 的 `20260803` 分頁。
   - 比較 20260730→20260803 持股變動，更新 `主動型ETF持股變動.md`。
   - 每日個股合計累計 **37,235 筆**（51 個交易日）。
   - 生成今日加減碼圖表：`20260803_additions.png` / `20260803_reductions.png`，並同步覆蓋固定檔名圖表。
   - 更新 `dashboard_data.js`，HTML 日期下拉選單同步至 20260803（499 檔個股）。
   - 週更（`add_weekly_summary.py`）因今日週一自動跳過。

### 📝 重要改動檔案

- `wiki/金融投資/主動型ETF持股明細.xlsx` — 新增 20260803 分頁
- `wiki/金融投資/主動型ETF持股彙總.md` — 更新持股彙總
- `wiki/金融投資/主動型ETF持股變動.md` — 更新加減碼變動紀錄 + 嵌入圖表
- `wiki/金融投資/images/20260803_additions.png` / `20260803_reductions.png` — 新增今日圖表
- `wiki/金融投資/dashboard_data.js` — 更新 Dashboard 資料（51 個日期）

### 🔍 決策紀錄

- 週加減碼分頁週一不執行為設計行為，保留上週資料避免覆蓋。

### ⚠️ 卡關 / 待解

- 無

### 📌 下次接手先看

- 繼續每日 ETF 日更流程（`collect_active_etf_holdings.py` → `add_daily_stock_total.py` → `generate_dashboard_data.py`）

---

## 2026-09-21 ── 主動型 ETF 持股日更 (20260921) 與比較清單連結修復

### ✅ 今日完成

1. **主動型 ETF 持股資料日更 (20260921)**
   - 抓取 31 檔主動型 ETF 共 1,801 筆持股，寫入 `主動型ETF持股明細.xlsx` 的 `20260921` 工作表。
   - 完成「每日個股合計」分頁更新（累計 62,389 筆歷史統計紀錄）。
   - 自動繪製 Top 10 加減碼趨勢圖表，並嵌入 `主動型ETF持股變動.md`。
   - 重新生成 `dashboard_data.js`，HTML 儀表板選單同步至 2026-09-21。
2. **台灣ETF比較清單.xlsx 代號連結修復**
   - 修正 `collect_active_etf_holdings.py` 的 `update_comparison_xlsx` 函式，自動添加 MoneyDJ 超連結與藍色底線字型樣式。
   - 補齊 `台灣ETF比較清單.xlsx` 的「主動型」分頁全數 31 檔標的證券代號超連結。

### 📝 重要改動檔案

- `skills/active-etf-holdings/scripts/collect_active_etf_holdings.py` — 新增 `update_comparison_xlsx` 超連結樣式寫入邏輯
- `wiki/金融投資/台灣ETF比較清單.xlsx` — 恢復「主動型」分頁證券代號超連結
- `wiki/金融投資/主動型ETF持股明細.xlsx` — 新增 `20260921` 分頁與個股合計
- `wiki/金融投資/主動型ETF持股變動.md` / `主動型ETF持股彙總.md` — 更新變動紀錄與彙總
- `wiki/金融投資/dashboard_data.js` — 更新儀表板數據檔

### 🔍 決策紀錄

- `update_comparison_xlsx` 在每次重新產生「主動型」分頁時，必須對 column 1 套用 `cell.hyperlink` 與 `Font(color="0563C1", underline="single")`，防止日更重新寫入清單時清除既有樣式。

### ⚠️ 卡關 / 待解

- 無

### 📌 下次接手先看

- 繼續每日 ETF 日更流程（`collect_active_etf_holdings.py` → `add_daily_stock_total.py` → `generate_dashboard_data.py`）

---

## 2026-07-30 ── 主動型 ETF 第 50 次日更 + chezmoi 備份設定

### ✅ 今日完成

1. **主動型 ETF 持股資料日更（20260730，第 50 次更新）**
   - 抓取 30 檔主動型 ETF，共 1,667 筆持股，寫入 `主動型ETF持股明細.xlsx` 的 `20260730` 分頁。
   - 比較 20260729→20260730 持股變動，更新 `主動型ETF持股變動.md`。
   - 每日個股合計累計 **36,484 筆**（50 個交易日）。
   - 生成今日加減碼圖表：`20260730_additions.png` / `20260730_reductions.png`，並同步覆蓋固定檔名圖表。
   - 更新 `dashboard_data.js`，HTML 日期下拉選單同步至 20260730（497 檔個股）。
   - 週更（`add_weekly_summary.py`）因非週末自動跳過。

2. **chezmoi 備份設定初始化**
   - 建立 `C:\Users\Mark\.config\chezmoi\chezmoi.toml`，sourceDir 指向 `I:/Mark/my-kb/.chezmoi`。
   - 將全域 Agent 設定與技能備份至 `.chezmoi/` 目錄：
     - `AGENTS.md`、`config.json`（全域規則與設定）
     - 5 個技能：`startup`、`shutdown`、`browser-use`、`project-init`、`rdq-skill`
     - `.gitconfig`
   - 建立 `.chezmoi/.chezmoiignore` 排除技能資料夾中的 `dot_git` 物件目錄，保持備份乾淨。

### 📝 重要改動檔案

- `.chezmoi/` (新建目錄) — chezmoi 備份源
- `.chezmoi/.chezmoiignore` — 排除 dot_git 物件
- `wiki/金融投資/主動型ETF持股明細.xlsx` — 新增 20260730 分頁
- `wiki/金融投資/主動型ETF持股變動.md` — 比較 20260729→20260730
- `wiki/金融投資/dashboard_data.js` — 更新至 20260730
- `wiki/金融投資/images/20260730_additions.png` / `20260730_reductions.png` — 新增

### 🔧 決策紀錄

- chezmoi 整合至知識庫：選擇以 `my-kb/.chezmoi` 作為 sourceDir，不另開 repo，方便單一 Git 管理與多端同步。
- `.chezmoiignore` 策略：排除 `*/dot_git` 而非整個 `rdq-skill`，保留技能文件（SKILL.md 等）。

### 🚧 卡關 / 待解

- 無

### 👀 下次接手先看

- 繼續每日主動型 ETF 日更
- 若新增技能或修改 AGENTS.md，需重新執行 `chezmoi re-add` 更新備份

---

## 2026-07-29 ── 主動型 ETF 第 49 次日更

### ✅ 今日完成

1. **主動型 ETF 持股資料日更（20260729，第 49 次更新）**
   - 抓取 30 檔主動型 ETF，共 1670 筆持股，寫入 `主動型ETF持股明細.xlsx` 的 `20260729` 分頁。
   - 比較 20260728→20260729 持股變動，更新 `主動型ETF持股變動.md`。
   - 每日個股合計累計 **35,738 筆**（49 個交易日）。
   - 生成今日加減碼圖表：`20260729_additions.png` / `20260729_reductions.png`，並同步覆蓋 `active_etf_top_additions.png` / `active_etf_top_reductions.png`。
   - 更新 `dashboard_data.js`，HTML 日期下拉選單同步至 20260729（496 檔個股）。
2. **開工與收工 SOP 流程執行**
   - 執行開工檢查並建立 `每日筆記/2026-07-29.md`。
   - 執行收工流程，同步 `handoff.md` 與推送 Git。

### 📝 重要改動檔案

| 檔案 | 異動類型 | 說明 |
|------|----------|------|
| `wiki/金融投資/主動型ETF持股明細.xlsx` | **修改** | 新增 `20260729` 分頁（1670 筆），更新每日個股合計分頁 |
| `wiki/金融投資/主動型ETF持股彙總.md` | **修改** | 更新至 20260729 最新持股彙總 |
| `wiki/金融投資/主動型ETF持股變動.md` | **修改** | 更新持股變動比較（20260728→20260729）與 Top 10 圖表引用 |
| `wiki/金融投資/images/20260729_additions.png` | **新增** | 今日加碼 Top 10 圖表 |
| `wiki/金融投資/images/20260729_reductions.png` | **新增** | 今日減碼 Top 10 圖表 |
| `wiki/金融投資/dashboard_data.js` | **修改** | 同步更新數據至 20260729（496 檔個股） |
| `handoff.md` | **修改** | 更新交接記錄至第 49 次日更，準備跨電腦交接 |
| `每日筆記/2026-07-29.md` | **新增** | 建立今日工作進度筆記 |
| `docs/PROGRESS.md` | **修改** | 記錄今日進度（本檔案） |

### 🔧 決策紀錄

- 無特殊決策，例行日更流程正常執行。

### 🚧 卡關 / 待解

- 無。

### 👀 下次接手先看

- 直接執行主動型 ETF 每日例行日更流程。

---

## 2026-07-28 ── 主動型 ETF 第 48 次日更

### ✅ 今日完成

1. **主動型 ETF 持股資料日更（20260728，第 48 次更新）**
   - 抓取 30 檔主動型 ETF，共 1674 筆持股，寫入 `主動型ETF持股明細.xlsx` 的 `20260728` 分頁。
   - 比較 20260727→20260728 持股變動，更新 `主動型ETF持股變動.md`。
   - 每日個股合計累計 **34,991 筆**（48 個交易日）。
   - 生成今日加減碼圖表：`20260728_additions.png` / `20260728_reductions.png`，並同步覆蓋 `active_etf_top_additions.png` / `active_etf_top_reductions.png`。
   - 更新 `dashboard_data.js`，HTML 日期下拉選單同步至 20260728（495 檔個股）。
2. **開工與收工 SOP 流程執行**
   - 執行開工檢查並建立 `每日筆記/2026-07-28.md`。
   - 執行收工流程，同步 `handoff.md` 與推送 Git。

### 📝 重要改動檔案

| 檔案 | 異動類型 | 說明 |
|------|----------|------|
| `wiki/金融投資/主動型ETF持股明細.xlsx` | **修改** | 新增 `20260728` 分頁（1674 筆），更新每日個股合計分頁 |
| `wiki/金融投資/主動型ETF持股彙總.md` | **修改** | 更新至 20260728 最新持股彙總 |
| `wiki/金融投資/主動型ETF持股變動.md` | **修改** | 更新持股變動比較（20260727→20260728）與 Top 10 圖表引用 |
| `wiki/金融投資/images/20260728_additions.png` | **新增** | 今日加碼 Top 10 圖表 |
| `wiki/金融投資/images/20260728_reductions.png` | **新增** | 今日減碼 Top 10 圖表 |
| `wiki/金融投資/dashboard_data.js` | **修改** | 同步更新數據至 20260728（495 檔個股） |
| `handoff.md` | **修改** | 更新交接記錄至第 48 次日更，準備跨電腦交接 |
| `每日筆記/2026-07-28.md` | **新增** | 建立今日工作進度筆記 |
| `docs/PROGRESS.md` | **修改** | 記錄今日進度（本檔案） |

### 🔧 決策紀錄

- 無特殊決策，例行日更流程正常執行。

### 🚧 卡關 / 待解

- 無。

### 👀 下次接手先看

- 直接執行主動型 ETF 每日例行日更流程。

---

## 2026-07-27 ── 主動型 ETF 第 47 次日更

### ✅ 今日完成

1. **主動型 ETF 持股資料日更（20260727，第 47 次更新）**
   - 抓取 30 檔主動型 ETF，共 1681 筆持股，寫入 `主動型ETF持股明細.xlsx` 的 `20260727` 分頁。
   - 比較 20260724→20260727 持股變動，更新 `主動型ETF持股變動.md`。
   - 每日個股合計累計 **34,245 筆**（47 個交易日）。
   - 生成今日加減碼圖表：`20260727_additions.png` / `20260727_reductions.png`，並同步覆蓋 `active_etf_top_additions.png` / `active_etf_top_reductions.png`。
   - 更新 `dashboard_data.js`，HTML 日期下拉選單同步至 20260727（495 檔個股）。
2. **日常工作記錄**
   - 建立 `每日筆記/2026-07-27.md`。

### 📝 重要改動檔案

| 檔案 | 異動類型 | 說明 |
|------|----------|------|
| `wiki/金融投資/主動型ETF持股明細.xlsx` | **修改** | 新增 `20260727` 分頁（1681 筆），更新每日個股合計分頁 |
| `wiki/金融投資/主動型ETF持股彙總.md` | **修改** | 更新至 20260727 最新持股彙總 |
| `wiki/金融投資/主動型ETF持股變動.md` | **修改** | 更新持股變動比較（20260724→20260727）與 Top 10 圖表引用 |
| `wiki/金融投資/images/20260727_additions.png` | **新增** | 今日加碼 Top 10 圖表 |
| `wiki/金融投資/images/20260727_reductions.png` | **新增** | 今日減碼 Top 10 圖表 |
| `wiki/金融投資/dashboard_data.js` | **修改** | 同步更新數據至 20260727（495 檔個股） |
| `每日筆記/2026-07-27.md` | **新增** | 建立當日工作進度筆記 |

### 🔧 決策紀錄

- 無特殊決策，例行日更流程正常執行。

### 🚧 卡關 / 待解

- 無。

### 👀 下次接手先看

- 直接執行主動型 ETF 每日例行日更流程。

---

## 2026-07-24 ── 主動型 ETF 第 46 次日更與週彙總

### ✅ 今日完成

1. **主動型 ETF 持股資料日更與週彙總（20260724，第 46 次更新）**
   - 抓取 30 檔主動型 ETF，共 1687 筆持股，寫入 `主動型ETF持股明細.xlsx` 的 `20260724` 分頁。
   - 比較 20260723→20260724 持股變動，更新 `主動型ETF持股變動.md`。
   - 每日個股合計累計 **33,496 筆**（46 個交易日）。
   - 週五加開週比對：執行 `add_weekly_summary.py` 比對 20260724 與 20260717 持股與張數變化，寫入 Excel 中的 `Weekly Additions` 與 `Weekly Reductions` 週彙總分頁。
   - 生成今日加減碼圖表：`20260724_additions.png` / `20260724_reductions.png`，並同步覆蓋 `active_etf_top_additions.png` / `active_etf_top_reductions.png`。
   - 更新 `dashboard_data.js`，HTML 日期下拉選單同步至 20260724（493 檔個股）。
2. **開工與收工 SOP 流程執行**
   - 執行開工檢查並建立 `每日筆記/2026-07-24.md`。
   - 執行收工流程，同步 `handoff.md` 與推送 Git。

### 📝 重要改動檔案

| 檔案 | 異動類型 | 說明 |
|------|----------|------|
| `wiki/金融投資/主動型ETF持股明細.xlsx` | **修改** | 新增 `20260724` 分頁（1687 筆），更新每日個股合計分頁，寫入每週加減碼明細工作表 |
| `wiki/金融投資/主動型ETF持股彙總.md` | **修改** | 更新至 20260724 最新持股彙總 |
| `wiki/金融投資/主動型ETF持股變動.md` | **修改** | 更新持股變動比較（20260723→20260724）與 Top 10 圖表引用 |
| `wiki/金融投資/images/20260724_additions.png` | **新增** | 今日加碼 Top 10 圖表 |
| `wiki/金融投資/images/20260724_reductions.png` | **新增** | 今日減碼 Top 10 圖表 |
| `wiki/金融投資/dashboard_data.js` | **修改** | 同步更新數據至 20260724（493 檔個股） |
| `handoff.md` | **修改** | 更新交接記錄至第 46 次日更，準備跨電腦交接 |
| `每日筆記/2026-07-24.md` | **新增** | 建立今日工作進度筆記 |
| `docs/PROGRESS.md` | **修改** | 記錄今日開發與日更進度（本檔案） |

### 🔧 決策紀錄

- **週五定期彙總**：週五收盤後，除了例行性個股合計之外，執行 `add_weekly_summary.py` 比對本週（週五）與上週五的持股變化，維持每週加減碼統計的連續性。

### 🚧 卡關 / 待解

- 無。

### 👀 下次接手先看

- 直接執行主動型 ETF 每日例行日更流程。
- 週五已做完週彙總，下週起繼續執行每日持股更新。

---

## 2026-07-23 ── 主動型 ETF 第 45 次日更

### ✅ 今日完成

1. **主動型 ETF 持股資料日更（20260723，第 45 次更新）**
   - 抓取 30 檔主動型 ETF，共 1693 筆持股，寫入 `主動型ETF持股明細.xlsx` 的 `20260723` 分頁。
   - 比較 20260722→20260723 持股變動，更新 `主動型ETF持股變動.md`。
   - 今日新增持股：00408A(+1)、00983A(+3)、00989A(+1)、00990A(+2)、00996A(+2)、00997A(+2)
   - 今日刪除持股：00405A(-1)、00990A(-2)、00995A(-1)
   - 每日個股合計累計 **32,748 筆**（45 個交易日）。
   - 生成今日加減碼圖表：`20260723_additions.png` / `20260723_reductions.png`。
   - 更新 `dashboard_data.js`，HTML 日期下拉選單同步至 20260723（493 檔個股）。

### 📝 重要改動檔案

| 檔案 | 異動類型 | 說明 |
|------|----------|------|
| `wiki/金融投資/主動型ETF持股明細.xlsx` | **修改** | 新增 `20260723` 分頁（1693 筆），更新每日個股合計（32,748 筆）|
| `wiki/金融投資/主動型ETF持股彙總.md` | **修改** | 更新至 20260723 最新持股彙總 |
| `wiki/金融投資/主動型ETF持股變動.md` | **修改** | 更新持股變動比較（20260722→20260723）|
| `wiki/金融投資/images/20260723_additions.png` | **新增** | 今日加碼 Top 10 圖表 |
| `wiki/金融投資/images/20260723_reductions.png` | **新增** | 今日減碼 Top 10 圖表 |
| `wiki/金融投資/dashboard_data.js` | **修改** | 同步更新至 20260723（493 檔個股）|
| `handoff.md` | **修改** | 更新交接記錄至第 45 次日更 |

### 🔧 決策紀錄

- 無特殊決策，例行日更流程正常執行。

### 🚧 卡關 / 待解

- 無。

### 👀 下次接手先看

- 直接執行主動型 ETF 日更腳本（`collect_active_etf_holdings.py` → `add_daily_stock_total.py` → `generate_dashboard_data.py`）。

---

## 2026-07-22 ── 主動型 ETF 第 44 次日更

### ✅ 今日完成

1. **主動型 ETF 持股資料日更（20260722，第 44 次更新）**
   - 抓取 30 檔主動型 ETF，共 1686 筆持股，寫入 `主動型ETF持股明細.xlsx` 的 `20260722` 分頁。
   - 比較 20260721→20260722 持股變動，更新 `主動型ETF持股變動.md`。
   - 每日個股合計累計 **31,998 筆**（44 個交易日）。
   - 生成今日加減碼圖表：`20260722_additions.png` / `20260722_reductions.png`。
   - 更新 `dashboard_data.js`，HTML 日期下拉選單同步至 20260722（491 檔個股）。

### 📝 重要改動檔案

| 檔案 | 異動類型 | 說明 |
|------|----------|------|
| `wiki/金融投資/主動型ETF持股明細.xlsx` | **修改** | 新增 `20260722` 分頁（1686 筆），更新每日個股合計（31,998 筆）|
| `wiki/金融投資/主動型ETF持股彙總.md` | **修改** | 更新至 20260722 最新持股彙總 |
| `wiki/金融投資/主動型ETF持股變動.md` | **修改** | 更新持股變動比較（20260721→20260722）|
| `wiki/金融投資/images/20260722_additions.png` | **新增** | 今日加碼 Top 10 圖表 |
| `wiki/金融投資/images/20260722_reductions.png` | **新增** | 今日減碼 Top 10 圖表 |
| `wiki/金融投資/dashboard_data.js` | **修改** | 同步更新至 20260722 |
| `handoff.md` | **修改** | 更新交接記錄至第 44 次日更 |

### 🔧 決策紀錄
- 無重大決策，依既有流程正常執行。

### 🚧 卡關 / 待解
- 無。

### 📌 下次接手先看
- 繼續每日 ETF 日更流程。
- 本週為週二，週五執行 `add_weekly_summary.py` 產生本週加減碼彙總分頁。

---

## 2026-07-20 ── 專案工作流程優化與主動型 ETF 更新

### ✅ 今日完成

1. **主動型 ETF 持股資料日更 (2026-07-20，第 42 次更新)**
   - 順利執行主動型 ETF 資料採集與增量歷史比對（更新至 `wiki/金融投資/主動型ETF持股明細.xlsx` 中的 `20260720` 分頁）。
   - 新增 7 筆持股、刪除 23 筆、比例變動 1182 筆。完成 git 提交與推送。
2. **優化跨電腦工作流程並導入 `handoff.md`**
   - 更新根目錄下 4 個核心規則檔案 (`agents.md`, `ANTIGRAVITY.md`, `claude.md`, `core_rules.md`)，整合 `handoff.md` 機制以支援跨電腦/跨 Agent 接續工作。
   - 在專案根目錄建立 `handoff.md` 交接檔，記錄目前進度、狀態、下一步與最後更新環境資訊。
   - 在開工流程中，加入跨電腦偵測警告機制：比對交接檔中最後更新的電腦名稱與當前電腦名稱，若不同則提示使用者確認同步狀態。
   - 在收工流程中，加入自動全新寫入 `handoff.md` 的機制，並在 git commit 訊息中自動摘要交接內容。

### 📝 改了哪些重要檔案

| 檔案 | 異動類型 | 說明 |
|------|----------|------|
| `agents.md` | **修改** | 優化開工、收工及初始化專案的 SOP 規則，導入 `handoff.md` 機制 |
| `ANTIGRAVITY.md` | **修改** | 同步更新 SOP 規則 |
| `claude.md` | **修改** | 同步更新 SOP 規則 |
| `core_rules.md` | **修改** | 同步更新 SOP 規則 |
| `handoff.md` | **新建** | 建立專案 L1 級別之跨電腦交接檔，記錄目前狀態與下一步 |
| `docs/PROGRESS.md` | **修改** | 記錄今日開發進度（本檔案） |

### 🧭 做了哪些決策

- **引入 `handoff.md` 獨立檔案**：相較於原本分散的 Obsidian 筆記或 README，使用一個簡單的專屬 MD 交接檔可作為開工/收工交接生命線，降低因 Obsidian 或雲端硬碟同步延遲帶來的風險，並讓任何 Agent 都能在第一時間精確掌握下一步。

### 🚧 目前卡在哪裡

- 無。

### 🔜 下次接手要先看什麼

1. 檢查根目錄 `handoff.md` 的最新資訊。
2. 目前開工流程已更新，下次對 Agent 說「開工」時，Agent 將會優先解析 `handoff.md` 並比對當前電腦環境。

---

## 2026-07-14 ── 主動型 ETF 第 38 次更新

### ✅ 今日完成

1. **主動型 ETF 持股資料日更 (2026-07-14，第 38 次更新)**
   - 執行 `collect_active_etf_holdings.py` 抓取並追加今日資料至 `wiki/金融投資/主動型ETF持股明細.xlsx` 中的 `20260714` 工作表（累計共 38 個歷史日期分頁）。
   - 共 29 支 ETF、1641 筆持股明細（較前日 -2 筆）。
   - 執行 `add_daily_stock_total.py` 更新「每日個股合計」分頁（個股合計資料累計至 27,530 筆）。
   - 自動生成今日加碼 Top 10 與減碼 Top 10 視覺化圖表，並嵌入 `主動型ETF持股變動.md`。
   - 執行 `generate_dashboard_data.py` 重新產生 `dashboard_data.js`（含 482 支股票歷史收盤價，38 個日期分頁）。
   - 同步重新生成 `主動型ETF持股彙總.md` 與 `主動型ETF持股變動.md`（比較區間：`20260713` → `20260714`）。

2. **知識庫健康檢查**
   - 審查知識庫整體狀況，發現 10 項改善建議（索引缺漏、YAML frontmatter、被動型 ETF 架構不一致、9 張 cards 未升格等）。
   - 補完 `docs/PROGRESS.md`（本次）與 `log.md`（今日補更）。

### 📝 改了哪些重要檔案

| 檔案 | 異動類型 | 說明 |
|------|----------|------|
| `wiki/金融投資/主動型ETF持股明細.xlsx` | **修改** | 新增 `20260714` 分頁，更新每日個股合計分頁（累計至 27,530 筆） |
| `wiki/金融投資/主動型ETF持股彙總.md` | **修改** | 更新至最新主動型 ETF 依加總比例排序彙總資料 |
| `wiki/金融投資/主動型ETF持股變動.md` | **修改** | 更新今日與前次 (20260713 → 20260714) 之持股異動比較與 Top 10 圖表 |
| `wiki/金融投資/dashboard_data.js` | **修改** | 重新產生 JS 全域數據供儀表板網頁讀取（482 支股票） |
| `wiki/金融投資/images/20260714_additions.png` | **新建** | 今日加碼 Top 10 橫條圖 |
| `wiki/金融投資/images/20260714_reductions.png` | **新建** | 今日減碼 Top 10 橫條圖 |
| `每日筆記/2026-07-14.md` | **新建** | 記錄今日工作細項與成果 |
| `docs/PROGRESS.md` | **修改** | 記錄今日開發進度（本檔案） |

### 🧭 做了哪些決策

- 本日為週一，自動跳過 `add_weekly_summary.py`，避免覆蓋上週五的歷史數據。

### 🚧 目前卡在哪裡

- 無。

### 🔜 下次接手要先看什麼

1. 查看 [主動型ETF持股變動.md](file:///i:/Mark/my-kb/wiki/金融投資/主動型ETF持股變動.md) 了解最新持股動向。
2. 重點追蹤：00405A 南電（8046）本次暴力加碼 +2.34%（2.83% → 5.17%），後續走勢值得觀察。
3. 環球晶（6488）連續多 ETF 同步加碼，可持續關注。
4. 待辦：補齊 `index.md` 金融投資區塊（持股彙總/變動頁面）、將 9 張 cards 升格為 wiki 頁面。

---

## 2026-07-13 ── 主動型 ETF 第 37 次更新

### ✅ 今日完成

1. **主動型 ETF 持股資料日更 (2026-07-13，第 37 次更新)**
   - 執行 `collect_active_etf_holdings.py` 抓取並追加今日資料至 `wiki/金融投資/主動型ETF持股明細.xlsx` 中的 `20260713` 工作表（累計共 37 個歷史日期分頁）。
   - 共 29 支 ETF、1643 筆持股明細。
   - 執行 `add_daily_stock_total.py` 更新「每日個股合計」分頁（個股合計資料累計至 26,790 筆）。
   - 自動生成今日加碼 Top 10 與減碼 Top 10 視覺化圖表，並嵌入 `主動型ETF持股變動.md`。
   - 執行 `generate_dashboard_data.py` 重新產生 `dashboard_data.js`（含 481 支股票歷史收盤價，37 個日期分頁）。
   - 同步重新生成 `主動型ETF持股彙總.md` 與 `主動型ETF持股變動.md`（比較區間：`20260709` → `20260713`）。

### 📝 改了哪些重要檔案

| 檔案 | 異動類型 | 說明 |
|------|----------|------|
| `wiki/金融投資/主動型ETF持股明細.xlsx` | **修改** | 新增 `20260713` 分頁，更新每日個股合計分頁（累計至 26,790 筆） |
| `wiki/金融投資/主動型ETF持股彙總.md` | **修改** | 更新至最新主動型 ETF 依加總比例排序彙總資料 |
| `wiki/金融投資/主動型ETF持股變動.md` | **修改** | 更新今日與前次 (20260709 -> 20260713) 之持股異動比較與 Top 10 圖表 |
| `wiki/金融投資/dashboard_data.js` | **修改** | 重新產生 JS 全域數據供儀表板網頁讀取（481 支股票） |
| `每日筆記/2026-07-13.md` | **新建** | 記錄今日工作細項與成果 |
| `docs/PROGRESS.md` | **修改** | 記錄今日開發進度（本檔案） |

### 🧭 做了哪些決策

- 週五非今天（週一），因此自動跳過 `add_weekly_summary.py` 的每週加減碼更新，避免覆蓋上週五的歷史數據。

### 🚧 目前卡在哪裡

- 無。

### 🔜 下次接手要先看什麼

1. 查看 [主動型ETF持股變動.md](file:///i:/Mark/my-kb/wiki/金融投資/主動型ETF持股變動.md) 了解最新持股動向。
2. 觀察多檔 ETF 近期大幅加減碼的持股（如 3026 禾伸堂、8046 南電等）。

---

## 2026-07-07 ── 主動型 ETF 第 34 次更新

### ✅ 今日完成

1. **主動型 ETF 持股資料日更 (2026-07-07，第 34 次更新)**
   - 執行 `collect_active_etf_holdings.py` 抓取並追加今日資料至 `wiki/金融投資/主動型ETF持股明細.xlsx` 中的 `20260707` 工作表（累計共 34 個歷史日期分頁）。
   - 共 29 支 ETF、1640 筆持股明細。
   - 執行 `add_daily_stock_total.py` 更新「每日個股合計」分頁（累計至 24,562 筆）。
   - 自動生成今日加碼 Top 10 與減碼 Top 10 視覺化圖表，並嵌入 `主動型ETF持股變動.md`。
   - 執行 `generate_dashboard_data.py` 重新產生 `dashboard_data.js`（含 474 支股票歷史收盤價，34 個日期分頁）。
   - 同步重新生成 `主動型ETF持股彙總.md` 與 `主動型ETF持股變動.md`（比較區間：`20260706` → `20260707`）。

### 📝 改了哪些重要檔案

| 檔案 | 異動類型 | 說明 |
|------|----------|------|
| `wiki/金融投資/主動型ETF持股明細.xlsx` | **修改** | 新增 `20260707` 分頁，更新每日個股合計分頁（累計至 24,562 筆） |
| `wiki/金融投資/主動型ETF持股彙總.md` | **修改** | 更新至最新主動型 ETF 依加總比例排序彙總資料 |
| `wiki/金融投資/主動型ETF持股變動.md` | **修改** | 更新今日與前次 (20260706 -> 20260707) 之持股異動比較與 Top 10 圖表 |
| `wiki/金融投資/dashboard_data.js` | **修改** | 重新產生 JS 全域數據供儀表板網頁讀取（474 支股票） |
| `每日筆記/2026-07-07.md` | **新建** | 記錄今日工作細項與成果 |
| `docs/PROGRESS.md` | **修改** | 記錄今日開發進度（本檔案） |

### 🧭 做了哪些決策

- 無。

### 🚧 目前卡在哪裡

- 無。

### 🔜 下次接手要先看什麼

1. 查看 [主動型ETF持股變動.md](file:///i:/Mark/my-kb/wiki/金融投資/主動型ETF持股變動.md) 了解最新持股動向。
2. 持續觀察 00984A 頻繁換倉動作（今日新增 3 檔、刪除 7 檔），以及 00993A 最活躍持股調整（新增 12 檔、刪除 11 檔）。
3. 00402A 新加入 SpaceX (SPCX.US)，追蹤後續走勢。

---

## 2026-07-06 ── 主動型 ETF 第 33 次更新與臺語教材 AI Agent 安裝

### ✅ 今日完成

1. **主動型 ETF 持股資料日更 (2026-07-06，第 33 次更新)**
   - 執行 `collect_active_etf_holdings.py` 抓取並追加今日資料至 `wiki/金融投資/主動型ETF持股明細.xlsx` 中的 `20260706` 工作表（累計共 33 個歷史日期分頁）。
   - 執行 `add_daily_stock_total.py` 更新「每日個股合計」分頁。
   - 執行 `generate_dashboard_data.py` 重新產生 `dashboard_data.js` 以供儀表板網頁讀取。
   - 同步重新生成 [主動型ETF持股彙總.md](file:///i:/Mark/my-kb/wiki/金融投資/主動型ETF持股彙總.md) 與 [主動型ETF持股變動.md](file:///i:/Mark/my-kb/wiki/金融投資/主動型ETF持股變動.md)（比較區間：`20260703` → `20260706`）。
2. **臺語教材 AI Agent (taigi-teaching-agent) 的安裝與設定**
   - 參考 [GitHub 倉庫](https://github.com/mathruffian-dot/taigi-teaching-agent)，將專案 clone 至根目錄。
   - 設定 `$env:PYTHONUTF8=1` 解決 Windows 下預設 CP950 解碼 `requirements.txt` 造成的 `UnicodeDecodeError` 錯誤，並順利初始化虛擬環境及安裝所有套件。
   - 完成專案設定檔 `config.json` 初始化。
   - 執行 `python -m taigi doctor` 通過環境健檢（包含 Python、FFmpeg、環境變數與連線）。
   - 成功以黃金路徑 `.venv\Scripts\python -m taigi generate --case tests/test_materials/test_case_market_001.json --no-media` 進行教材生成測試，在 `output` 底下成功輸出教材結構、Word 講義、考卷、PPT 與離線互動網頁 HTML。
   - **優化播放按鈕體驗與外觀**：將單字卡及對話發音按鈕中原有的 Emoji 替換為精美 SVG 向量圖示，解決在部分系統或瀏覽器上顯示為損壞的「圖片圖示（即空白框框或缺字符號）」之問題；同時實作無音檔時單字卡喇叭自動灰化禁用、對話播放按鈕自動隱藏之防禦性邏輯，避免點擊時跳出 alert 警告。

### 📝 改了哪些重要檔案

| 檔案 | 異動類型 | 說明 |
|------|----------|------|
| `wiki/金融投資/主動型ETF持股明細.xlsx` | **修改** | 新增 `20260706` 分頁，更新每日個股合計分頁 |
| `wiki/金融投資/主動型ETF持股彙總.md` | **修改** | 更新至最新主動型 ETF 依加總比例排序彙總資料 |
| `wiki/金融投資/主動型ETF持股變動.md` | **修改** | 更新今日與前次 (20260703 -> 20260706) 之持股異動比較與 Top 10 圖表 |
| `wiki/金融投資/dashboard_data.js` | **修改** | 重新產生 JS 全域數據供儀表板網頁讀取 |
| `每日筆記/2026-07-06.md` | **新建** | 記錄今日工作細項與成果 |
| `docs/PROGRESS.md` | **修改** | 記錄今日開發進度與 ETF 更新進度（本檔案） |
| `.gitignore` | **修改** | 忽略外置的 `taigi-teaching-agent/` 子目錄防止 git 嵌套 |

### 🧭 做了哪些決策

- 無。

### 🚧 目前卡在哪裡

- 無。

### 👉 下次接手要先看什麼

- 每日例行性主動型 ETF 持股資料更新。
- 觀察 00984A 及 00980D 大幅增加持股後的表现。

---

## 2026-07-03 ── 主動型 ETF 第 32 次更新（週彙總比對）

### ✅ 今日完成

1. **主動型 ETF 持股資料日更 (2026-07-03，第 32 次更新)**
   - 執行 `collect_active_etf_holdings.py` 抓取並追加今日資料至 `wiki/金融投資/主動型ETF持股明細.xlsx` 中的 `20260703` 工作表（累計共 32 個日期分頁）。
   - 執行 `add_daily_stock_total.py` 更新「每日個股合計」分頁。
   - **週五加開**：執行 `add_weekly_summary.py --force` 進行週彙總比對，完成本週（20260703）與上週五（20260626）的持股與張數變化比對。
   - 執行 `generate_dashboard_data.py` 重新產生 `dashboard_data.js` 以供儀表板網頁讀取。
   - 同步重新生成 [主動型ETF持股彙總.md](file:///i:/Mark/my-kb/wiki/金融投資/主動型ETF持股彙總.md) 與 [主動型ETF持股變動.md](file:///i:/Mark/my-kb/wiki/金融投資/主動型ETF持股變動.md)（比較區間：`20260702` → `20260703`）。

### 📝 改了哪些重要檔案

| 檔案 | 異動類型 | 說明 |
|------|----------|------|
| `wiki/金融投資/主動型ETF持股明細.xlsx` | **修改** | 新增 `20260703` 分頁，更新每日個股合計與每週加減碼分頁 |
| `wiki/金融投資/主動型ETF持股彙總.md` | **修改** | 更新至最新主動型 ETF 依加總比例排序彙總資料 |
| `wiki/金融投資/主動型ETF持股變動.md` | **修改** | 更新今日與昨日 (20260702 -> 20260703) 之持股異動比較與 Top 10 圖表 |
| `wiki/金融投資/dashboard_data.js` | **修改** | 重新產生 JS 全域數據供儀表板網頁讀取 |
| `每日筆記/2026-07-03.md` | **新建** | 記錄今日工作細項與成果 |
| `docs/PROGRESS.md` | **修改** | 記錄今日開發進度與 ETF 更新進度（本檔案） |

### 🧭 做了哪些決策

- 週五強制執行週彙總比對，確保週加減碼數據定期更新。

### 🚧 目前卡在哪裡

- 無。

### 👉 下次接手要先看什麼

- 每日例行性主動型 ETF 持股資料更新。
- 觀察 00984A 及 00980D 大幅增加持股後的表現。

---

## 2026-07-02 ── 主動型 ETF 第 31 次更新

### ✅ 今日完成

1. **主動型 ETF 持股資料日更 (2026-07-02，第 31 次更新)**
   - 執行 `collect_active_etf_holdings.py` 抓取並追加資料至 `wiki/金融投資/主動型ETF持股明細.xlsx` 中的 `20260702` 工作表（累計共 31 個日期分頁）。
   - 執行 `add_daily_stock_total.py` 更新「每日個股合計」分頁。
   - 執行 `generate_dashboard_data.py` 重新產生 `dashboard_data.js` 以供儀表板網頁讀取。
   - 同步重新生成 [主動型ETF持股彙總.md](file:///i:/Mark/my-kb/wiki/金融投資/主動型ETF持股彙總.md) 與 [主動型ETF持股變動.md](file:///i:/Mark/my-kb/wiki/金融投資/主動型ETF持股變動.md)（比較區間：`20260701` → `20260702`）。

### 📝 改了哪些重要檔案

| 檔案 | 異動類型 | 說明 |
|------|----------|------|
| `wiki/金融投資/主動型ETF持股明細.xlsx` | **修改** | 新增 `20260702` 分頁，並更新每日個股合計分頁 |
| `wiki/金融投資/主動型ETF持股彙總.md` | **修改** | 更新至最新主動型 ETF 依加總比例排序彙總資料 |
| `wiki/金融投資/主動型ETF持股變動.md` | **修改** | 更新今日與昨日 (20260701 -> 20260702) 之持股異動比較與 Top 10 圖表 |
| `wiki/金融投資/dashboard_data.js` | **修改** | 重新產生 JS 全域數據供儀表板網頁讀取 |
| `每日筆記/2026-07-02.md` | **新建** | 記錄今日工作細項與成果 |

### 🧭 做了哪些決策

- 無。

### 🚧 目前卡在哪裡

- 無。

### 👉 下次接手要先看什麼

- 每日例行性主動型 ETF 持股資料更新。
- 本週五（2026-07-03）記得執行 `add_weekly_summary.py --force` 週彙總比對。

---

## 2026-07-01 ── 主動型 ETF 第 30 次更新

### ✅ 今日完成

1. **主動型 ETF 持股資料日更 (2026-07-01，第 30 次更新)**
   - 執行 `collect_active_etf_holdings.py` 抓取並追加今日資料至 `wiki/金融投資/主動型ETF持股明細.xlsx` 中的 `20260701` 工作表（累計共 30 個日期分頁）。
   - 執行 `add_daily_stock_total.py` 更新「每日個股合計」分頁。
   - 執行 `generate_dashboard_data.py` 重新產生 `dashboard_data.js` 以供儀表板網頁讀取。
   - 同步重新生成 [主動型ETF持股彙總.md](file:///i:/Mark/my-kb/wiki/金融投資/主動型ETF持股彙總.md) 與 [主動型ETF持股變動.md](file:///i:/Mark/my-kb/wiki/金融投資/主動型ETF持股變動.md)（比較區間：`20260630` → `20260701`）。

### 📝 改了哪些重要檔案

| 檔案 | 異動類型 | 說明 |
|------|----------|------|
| `wiki/金融投資/主動型ETF持股明細.xlsx` | **修改** | 新增 `20260701` 分頁，並更新每日個股合計分頁 |
| `wiki/金融投資/主動型ETF持股彙總.md` | **修改** | 更新至最新主動型 ETF 依加總比例排序彙總資料 |
| `wiki/金融投資/主動型ETF持股變動.md` | **修改** | 更新今日與昨日 (20260630 -> 20260701) 之持股異動比較 |
| `wiki/金融投資/dashboard_data.js` | **修改** | 重新產生 JS 全域數據供儀表板網頁讀取 |
| `每日筆記/2026-07-01.md` | **新建** | 記錄今日工作細項與成果 |
| `docs/PROGRESS.md` | **修改** | 記錄今日開發進度與 ETF 更新進度（本檔案） |

### 🧭 做了哪些決策

- 無。

### 🚧 目前卡在哪裡

- 無。

### 👉 下次接手要先看什麼

- 每日例行性主動型 ETF 持股資料更新。
- 本週五（2026-07-03）記得執行 `add_weekly_summary.py --force` 週彙總比對。
- 檢查與觀察 00984A 此次成分股大換股（新增 5 檔，刪除 65 檔）後的表現與持股變化。

---

## 2026-06-30 ── 主動型 ETF 第 29 次更新

### ✅ 今日完成

1. **主動型 ETF 持股資料日更 (2026-06-30，第 29 次更新)**
   - 執行 `collect_active_etf_holdings.py` 抓取並追加今日資料至 `wiki/金融投資/主動型ETF持股明細.xlsx` 中的 `20260630` 工作表（累計共 29 個日期分頁）。
   - 執行 `add_daily_stock_total.py` 更新「每日個股合計」分頁。
   - 執行 `generate_dashboard_data.py` 重新產生 `dashboard_data.js` 以供儀表板網頁讀取。
   - 同步重新生成 [主動型ETF持股彙總.md](file:///i:/Mark/my-kb/wiki/金融投資/主動型ETF持股彙總.md) 與 [主動型ETF持股變動.md](file:///i:/Mark/my-kb/wiki/金融投資/主動型ETF持股變動.md)（比較區間：`20260629` → `20260630`）。

### 📝 改了哪些重要檔案

| 檔案 | 異動類型 | 說明 |
|------|----------|------|
| `wiki/金融投資/主動型ETF持股明細.xlsx` | **修改** | 新增 `20260630` 分頁，並更新每日個股合計與每週加減碼分頁 |
| `wiki/金融投資/主動型ETF持股彙總.md` | **修改** | 更新至最新主動型 ETF 依加總比例排序彙總資料 |
| `wiki/金融投資/主動型ETF持股變動.md` | **修改** | 更新今日與昨日 (20260629 -> 20260630) 之持股異動比較 |
| `wiki/金融投資/dashboard_data.js` | **修改** | 重新產生 JS 全域數據供儀表板網頁讀取 |
| `每日筆記/2026-06-30.md` | **新建** | 記錄今日工作細項與成果 |
| `docs/PROGRESS.md` | **修改** | 記錄今日開發進度與 ETF 更新進度（本檔案） |

### 🧭 做了哪些決策

- 無。

### 🚧 目前卡在哪裡

- 無。

### 👉 下次接手要先看什麼

- 每日例行性主動型 ETF 持股資料更新。
- 本週五（2026-07-03）記得執行 `add_weekly_summary.py --force` 週彙總比對。

---

## 2026-06-29 ── 主動型 ETF 第 28 次更新與個股加減碼排行儀表板優化

### ✅ 今日完成

1. **主動型 ETF 持股資料日更 (2026-06-29，第 28 次更新)**
   - 執行 `collect_active_etf_holdings.py` 抓取並追加今日資料至 `wiki/金融投資/主動型ETF持股明細.xlsx` 中的 `20260629` 工作表（累計共 28 個日期分頁）。
   - 執行 `add_daily_stock_total.py` 更新「每日個股合計」分頁。
   - 執行 `generate_dashboard_data.py` 重新產生 `dashboard_data.js`，包含 455 支股票歷史收盤價，以供儀表板網頁讀取。
   - 同步重新生成 [主動型ETF持股彙總.md](file:///i:/Mark/my-kb/wiki/金融投資/主動型ETF持股彙總.md) 與 [主動型ETF持股變動.md](file:///i:/Mark/my-kb/wiki/金融投資/主動型ETF持股變動.md)（比較區間：`20260626` → `20260629`）。
2. **個股加減碼排行儀表板新功能（成分股排行）**
   - 修改 [主動型ETF個股加減碼排行.html](file:///i:/Mark/my-kb/wiki/金融投資/主動型ETF個股加減碼排行.html)，新增「ETF 成分股持股排行」快捷按鈕。
   - 點擊後彈出精心設計的 Modal 面板，可在此查看各個主動型 ETF 在選定日期的成分股排行，並依據投資比例由高到低（由大到小）排列。
   - 包含前三名徽章、投資比例長條視覺化及持有張數等豐富欄位。

### 📝 改了哪些重要檔案

| 檔案 | 異動類型 | 說明 |
|------|----------|------|
| `wiki/金融投資/主動型ETF持股明細.xlsx` | **修改** | 新增 `20260629` 分頁，並更新每日個股合計與每週加減碼分頁 |
| `wiki/金融投資/主動型ETF持股彙總.md` | **修改** | 更新至最新主動型 ETF 依加總比例排序彙總資料 |
| `wiki/金融投資/主動型ETF持股變動.md` | **修改** | 更新今日與昨日 (20260626 -> 20260629) 之持股異動比較 |
| `wiki/金融投資/dashboard_data.js` | **修改** | 重新產生 JS 全域數據供儀表板網頁讀取 |
| `wiki/金融投資/主動型ETF個股加減碼排行.html` | **修改** | 新增「ETF 成分股持股排行」按鈕、Modal 與表格邏輯 |
| `每日筆記/2026-06-29.md` | **新建** | 記錄今日工作細項與成果 |
| `docs/PROGRESS.md` | **修改** | 記錄今日開發進度與 ETF 更新進度（本檔案） |

### 🧭 做了哪些決策

1. **整合 Modal 交互介面**：比起跳轉新頁面，使用彈出式 Modal overlay 可保留使用者在加減碼排行網頁上的瀏覽脈絡，提升整體使用者體驗。

### 🚧 目前卡在哪裡

- 無。

### 👉 下次接手要先看什麼

- 每日例行性主動型 ETF 持股資料更新。
- 本週五（2026-07-03）記得執行 `add_weekly_summary.py --force` 週彙總比對。

---

## 2026-06-26 ── 新增 SlideMaster 簡報影片化技能與主動型 ETF 第 27 次更新

### ✅ 今日完成

1. **SlideMaster 簡報影片化技能安裝 (`skills/12-slidemaster/`)**
   - 參考 SlideMaster 三步驟概念，設計並建立自訂技能 `skills/12-slidemaster/SKILL.md`。定義了「寫講稿」、「配語音」、「合成影片」三步驟的結構化 SOP。
   - 在 `skills/12-slidemaster/scripts/` 中建立自動化影片合成 Python 腳本 `merge_video.py`，支援將投影片影像與配音檔案按自然排序批次合成為 MP4 影片，並在完成後自動清理臨時檔案。
2. **技能安裝註冊與專案文檔更新**
   - 更新全域安裝技能清單 `skills/00-install-all/SKILL.md`，將其註冊至一鍵安裝列表中。
   - 更新專案 `README.md`，將新技能的描述與目錄結構加入「🚀 目前功能」與「📂 目錄結構」中。
   - 於操作日誌 `log.md` 寫入本次更新紀錄。
3. **主動型 ETF 持股資料日更 (2026-06-26，第 27 次更新)**
   - 執行 `collect_active_etf_holdings.py` 抓取並追加今日資料至 `wiki/金融投資/主動型ETF持股明細.xlsx` 中的 `20260626` 工作表（累計共 27 個日期分頁）。
   - 執行 `add_daily_stock_total.py` 更新「每日個股合計」分頁。
   - 執行 `add_weekly_summary.py` 更新「Weekly Additions」與「Weekly Reductions」分頁（與上週五 2026-06-18 進行週比較）。
   - 執行 `generate_dashboard_data.py` 重新產生 `dashboard_data.js` 以供網頁儀表板使用。
   - 同步重新生成 [主動型ETF持股彙總.md](file:///i:/Mark/my-kb/wiki/金融投資/主動型ETF持股彙總.md) 與 [主動型ETF持股變動.md](file:///i:/Mark/my-kb/wiki/金融投資/主動型ETF持股變動.md)。

### 📝 改了哪些重要檔案

| 檔案 | 異動類型 | 說明 |
|------|----------|------|
| `skills/12-slidemaster/SKILL.md` | **新建** | SlideMaster 簡報影片化自訂技能檔案 |
| `skills/12-slidemaster/scripts/merge_video.py` | **新建** | 多影像與多音訊批次合成影片腳本 |
| `skills/00-install-all/SKILL.md` | **修改** | 將新技能加入一鍵安裝清單 |
| `README.md` | **修改** | 註冊新技能之功能描述與目錄結構 |
| `wiki/金融投資/主動型ETF持股明細.xlsx` | **修改** | 新增 `20260626` 分頁，並更新每日個股合計與每週加減碼分頁 |
| `wiki/金融投資/主動型ETF持股彙總.md` | **修改** | 更新至最新主動型 ETF 依加總比例排序彙總資料 |
| `wiki/金融投資/主動型ETF持股變動.md` | **修改** | 更新今日與昨日 (20260625 -> 20260626) 之持股異動比較 |
| `wiki/金融投資/dashboard_data.js` | **修改** | 重新產生 JS 全域數據供儀表板網頁讀取 |
| `log.md` | **修改** | 追加 SlideMaster 技能安裝與主動型 ETF 第 27 次日更日誌 |
| `docs/PROGRESS.md` | **修改** | 記錄今日開發進度與 ETF 更新進度（本檔案） |

### 🧭 做了哪些決策

1. **模組化技能編號**：依序使用編號 `12-slidemaster` 以符合目前專案的命名慣例。
2. **設計專屬輔助腳本**：為了使 SlideMaster 三步驟中的「合成影片」可落地執行，特別提供 `merge_video.py`，利用 FFmpeg 實現靜態圖片加音軌的批次轉檔與 concat 拼接，提升實用性。

### 🚧 目前卡在哪裡

- 無。所有安裝、註冊與文件同步已完成。

### 👉 下次接手要先看什麼

1. **`skills/12-slidemaster/SKILL.md`**：了解 SlideMaster 三步驟的運作邏輯與 AI 指引方針。
2. **`skills/12-slidemaster/scripts/merge_video.py`**：查看 FFmpeg 自動合成的實作細節。

---

## 2026-06-23 ── 主動型 ETF 資料日更與個股加減碼互動分析儀表板建立

### ✅ 今日完成

1. **主動型 ETF 持股資料日更 (2026-06-23)**
   - 執行 `collect_active_etf_holdings.py` 抓取並追加今日資料至 `主動型ETF持股明細.xlsx` 中的 `20260623` 分頁（共 29 檔主動型 ETF、1,693 筆持股資料）。確認昨日 MoneyDJ 缺漏無資料的 **00407A**，今日已順利抓取 50 檔持股資料。
   - 執行 `add_daily_stock_total.py` 累計「每日個股合計」工作表，已累計至 24 個日期分頁，共 17,763 行。
   - 執行 `sync_excel_to_md.py`，成功將 `台灣ETF比較清單.xlsx` 各分頁最新資料同步更新至對應的 Markdown 檔案。
2. **個股主動型 ETF 持股加減碼互動分析儀表板**
   - **建立數據處理腳本 (`generate_dashboard_data.py`)**：解析 Excel 歷史分頁，利用 `yfinance` 批量獲取台美股歷史收盤價，計算各 ETF 的持股加減碼訊號、連續天數及完全出清訊號，最終導出 JS 資料變數檔案。
   - **建立前端網頁介面 (`主動型ETF持股分析.html`)**：採用 Dark Mode 彭博社/富途質感配色。實現股票模糊搜尋、頂部統計卡、歷史趨勢圖（買賣張數柱狀圖 + 總持有量/收盤價雙折線圖）、狀態篩選按鈕（全部、首次買入、加碼、持平、減碼、出清）以及附帶排序與比率進度條的明細表格。右上角增加整合切換導覽按鈕。
   - **建立加減碼排行網頁 (`主動型ETF個股加減碼排行.html`)**：依據圖片需求設計，實現「今日所有個股加碼排行」與「所有個股減碼排行」的切換、歷史日期選單、前 15 名橫向柱狀圖 (Chart.js)、個股加減碼投信貢獻明細鑽取 (Drilldown) 與個股歷史分析頁的整合連結導航。右上角增加一鍵返回趨勢圖按鈕，並於明細列表同步顯示 ETF 代碼。
3. **儀表板手機響應式適配與快速連線分享**
   - **RWD 適配優化**：為兩個 HTML 頁面優化了 CSS Media Queries 樣式，確保在行動裝置或狹窄視窗中，選單、按鈕、圖表及表格均能自適應縮放排列。
   - **本地分享服務 (`start_mobile_server.py`)**：新建一鍵啟動區域網路伺服器的 Python 服務，自動偵測本機 IP 並打開 QR Code，方便手機掃碼直接連線測試。

### 📝 改了哪些重要檔案

| 檔案 | 異動類型 | 說明 |
|------|----------|------|
| `skills/active-etf-holdings/scripts/generate_dashboard_data.py` | **新建** | 歷史 Excel 數據解析與 yfinance 股價獲取之 JSON/JS 資料轉換腳本 |
| `scripts/start_mobile_server.py` | **新建** | 區域網路 Web 伺服器啟動與 QR Code 自動產生之手機測試分享腳本 |
| `wiki/金融投資/主動型ETF持股分析.html` | **修改** | 調整排序為數字代碼、增加導航至排行頁面的 RWD 精美按鈕與手機適配樣式 |
| `wiki/金融投資/主動型ETF個股加減碼排行.html` | **新建** | 個股加減碼日排行與 ETF 投信貢獻明細互動式 HTML 網頁儀表板，支援 RWD 手機版、新增代碼顯示與導航按鈕 |
| `wiki/金融投資/dashboard_data.js` | **修改** | 數據資料更新，由 Python 自動化重跑後產生 |
| `README.md` | **修改** | 更新目前功能列表，並新增手機存取、內網測試及 GitHub Pages 部署說明 |
| `每日筆記/2026-06-23.md` | **新建** | 建立今日開工筆記並標記完成項目 |
| `docs/PROGRESS.md` | **修改** | 記錄今日開發進度（本檔案） |


### 🧭 做了哪些決策

1. **將數據直接輸出為 JS 全域變數**：為了解決瀏覽器本地開啟 HTML 時的 CORS 跨域限制，Python 後台不直接輸出 `.json` 檔案，而是輸出一個 JavaScript 檔案並宣告 `const ETF_DASHBOARD_DATA = ...`。這使得使用者雙擊 `主動型ETF持股分析.html` 即可直接在瀏覽器中使用，不需要額外架設本地 Web 伺服器，大幅提升了 PKM 筆記系統的便攜度。
2. **yfinance 兩階段下載與 OTC 相容處理**：批量下載時台股代號預設帶 `.TW`。下載後檢查有無 NaN 或空數據，若台股 ticker 無資料，在第二波中自動將後綴改為 `.TWO` 重新獲取，確保台股上市、上櫃個股均能順利下載股價走勢。
3. **完全出清訊號手動注入**：當某一期某 ETF 的持股資料消失，後台在該期為該 ETF 注入一筆「完全出清」的記錄（持股量設為 0，張數變動設為負的昨日持股），以便前端能夠正確統計「完全出清」的 ETF 數量並在表格中過濾顯示。
4. **手機端 RWD 與區域網路 QR Code 連線模式**：為了解決手機端無法直接存取 `file://` 本地檔案的問題，提供兩種途徑：其一為在 GitHub Pages 上啟用託管；其二為利用 Python 在本機一鍵啟動內網伺服器，並藉由網頁版 QR Code 讓手機直接掃碼連線，極大簡化了開發與測試時的跨端傳輸門檻。

### 🚧 目前卡在哪裡

- 無。所有功能與日更流程皆已順利執行並通過手動數據比對驗證。

### 👉 下次接手要先看什麼

1. **`wiki/金融投資/主動型ETF持股分析.html`**：直接在瀏覽器雙擊開啟，測試搜尋與加減碼狀態切換功能。
2. **`skills/active-etf-holdings/scripts/generate_dashboard_data.py`**：了解個股 ETF 歷史持股分析與訊號計算的底層邏輯。

---

## 2026-06-22 ── 主動型 ETF 資料日更與知識庫目錄結構優化


### ✅ 今日完成

1. **主動型 ETF 持股資料日更 (2026-06-22)**
   - 執行 `collect_active_etf_holdings.py` 抓取並追加今日資料至 `主動型ETF持股明細.xlsx` 中的 `20260622` 分頁（共 29 檔主動型 ETF、1,642 筆持股資料）。
   - 執行 `add_daily_stock_total.py` 累計「每日個股合計」工作表，已累計至 23 個日期分頁，共 17,017 行。
   - 同步更新 `台灣ETF比較清單.xlsx` 的主動型分頁，並透過 `sync_excel_to_md.py` 同步到對應之 Markdown 比較清單檔中。
2. **知識庫目錄結構優化（對齊 Schema）**
   - 將根目錄孤立檔案遷移歸檔：
     - `Webwright_vs_Playwright.md` ➔ `wiki/工具軟體/Webwright_vs_Playwright.md`
     - `＜AI影音工具彙整＞.md` ➔ `wiki/AI工具/＜AI影音工具彙整＞.md`
     - `09-AntiGravity專屬懶人包.md` ➔ `wiki/System/09-AntiGravity專屬懶人包.md`
   - 更新 `index.md` 全域索引，在對應區塊中完成這三個檔案的連結註冊，打通知識結構。
3. **`log.md` 歷史編碼亂碼重建修復**
   - 執行修復腳本對 `log.md` 中 2026-05-03 與 2026-05-05 的亂碼區段進行文字還原與重建，成功回復歷史日誌的可讀性。
4. **自訂技能版控與同步優化**
   - 將原先處於 untracked 的 `skills/video-production-workflow/` 技能目錄正式納入 Git 版控。
   - 建立 `scripts/sync_rules.py` 規則同步腳本，並探測證實根目錄下之四個規則檔（`core_rules.md` 等）已被設定為 NTFS Hard Link，腳本已做例外處理支援自動偵測 Hard Link，提升 Robust 性與 DRY 維護度。
5. **更新 README.md 與 2026-06-22 每日筆記**
   - 於 README 中加入規則檔同步與影片工作流功能，並將已修復之 log 亂碼從已知問題移除；更新每日筆記的待辦事項。

### 📝 改了哪些重要檔案

| 檔案 | 異動類型 | 說明 |
|------|----------|------|
| `wiki/System/09-AntiGravity專屬懶人包.md` | **移動** | 移自根目錄，以保持根目錄清爽 |
| `wiki/AI工具/＜AI影音工具彙整＞.md` | **移動** | 移自根目錄，以符合 Zettelkasten 結構 |
| `wiki/工具軟體/Webwright_vs_Playwright.md` | **移動** | 移自根目錄，以符合 Zettelkasten 結構 |
| `index.md` | **修改** | 新增上述三檔移位檔案之全域索引與內鏈 |
| `log.md` | **修改** | 修復還原了 05-03 及 05-05 的編碼亂碼日誌 |
| `scripts/sync_rules.py` | **新建** | 支援 HardLink 自動偵測與例外處理之規則檔同步工具 |
| `skills/video-production-workflow/` | **新增暫存** | 將整個目錄下的技能檔納入 Git 追蹤 |
| `README.md` | **修改** | 更新目前功能表格，移除 log 亂碼已知問題，更新下一步規劃 |
| `每日筆記/2026-06-22.md` | **新建** | 建立今日開工筆記並標記完成項目 |
| `docs/PROGRESS.md` | **修改** | 記錄今日開發進度（本檔案） |

### 🧭 做了哪些決策

1. **使用 git mv 遷移孤立檔案**：保留 Git 的歷史修改紀錄，並確保路徑在 index.md 中完全映射。
2. **以 Python 腳本對 log.md 做字串重建**：利用已知的文字內容修補損毀的日誌段落，避免手動 replace 亂碼出錯，成功恢復檢索可能性。
3. **HardLink 例外處理與相容性設計**：在 `sync_rules.py` 中利用 Python 的 `st_ino` 來比對 Hard Link 以避免 "same file error"；當未來代碼移至不支援 Link 的環境（如部分雲端平台）時，可回退為 shutil 複製，維持最大相容性。

### 🚧 目前卡在哪裡

- 無。所有任務皆順利完成。

### 👉 下次接手要先看什麼

1. **`每日筆記/2026-06-22.md`**：查閱今日成果與待辦狀態。
2. **`scripts/sync_rules.py`**：了解四個 Hard-linked 規則檔的維護與同步方式。
3. **`skills/video-production-workflow/`**：了解新加入 Git 追蹤的影片製作技能詳情。

---

## 2026-06-19 (追加) ── 安裝四大自訂技能與更新收工規則

### ✅ 今日完成

1. **安裝四大自訂技能 (Custom Skills)**
   - `07-skill-creator` (技能製造機)：提供設計與生成自訂技能的引導。
   - `08-find-skills` (技能搜尋員)：表格化掃描並列出目前已安裝的技能與說明。
   - `09-smart-search` (智慧搜尋)：提供全文檢索與內容定位指南。
   - `10-infographic-builder` (資訊圖表生成)：指引 Mermaid、SVG、Python 與 AI 生圖設計。
2. **註冊全域安裝與更新文檔**
   - 將新技能註冊至 `skills/00-install-all/SKILL.md`。
   - 更新 `09-AntiGravity專屬懶人包.md` 版本至 v1.6，記錄更新歷史。
   - 於 `log.md` 寫入操作日誌。
3. **收工規則重構**
   - 修改並同步了四個核心規則檔 `core_rules.md`、`agents.md`、`claude.md`、`ANTIGRAVITY.md` 以及 `skills/05-workflow/SKILL.md`，將「更新 README.md」、「更新 docs/PROGRESS.md」與「使用具體且詳細的 commit message」等要求寫入「🔴 收工 / 下班了」與「初始化專案」相關規則中。
4. **更新專案 README.md**
   - 在自動化工具列表與目錄結構中補齊四項新技能的詳細描述與路徑。

### 📝 改了哪些重要檔案

| 檔案 | 異動類型 | 說明 |
|------|----------|------|
| `skills/07-skill-creator/SKILL.md` | **新建** | 技能製造機設定檔 |
| `skills/08-find-skills/SKILL.md` | **新建** | 技能搜尋員設定檔 |
| `skills/09-smart-search/SKILL.md` | **新建** | 智慧搜尋設定檔 |
| `skills/10-infographic-builder/SKILL.md` | **新建** | 資訊圖表生成設定檔 |
| `skills/00-install-all/SKILL.md` | **修改** | 新增新安裝的四個技能至清單 |
| `skills/05-workflow/SKILL.md` | **修改** | 將文件更新與具體 commit 規範寫入收工步驟 |
| `core_rules.md` / `agents.md` / `claude.md` / `ANTIGRAVITY.md` | **修改** | 將文件更新與 Git 提交規範納入「🔴 收工 / 下班了」標準 SOP |
| `09-AntiGravity專屬懶人包.md` | **修改** | 升級版本至 v1.6，更新修訂歷史記錄 |
| `README.md` | **修改** | 補齊新自訂技能介紹與目錄結構樹 |
| `log.md` | **修改** | 記錄自訂技能的安裝與懶人包同步日誌 |
| `docs/PROGRESS.md` | **修改** | 記錄本追加進度（本檔案） |

### 🧭 做了哪些決策

1. **同步修改全部規則文件**：為了保持一致，將四個核心規則檔以及 `05-workflow` 技能設定檔中的收工規範同步修改，確保無論 AI 讀取哪一個檔案，都能精確依循新的收工 SOP。
2. **模組化技能編號**：新技能按 `07`、`08`、`09`、`10` 順序進行命名與存放，符合現有專案的命名慣例。

### 🚧 目前卡在哪裡

- 無。已順利完成技能安裝、檔案更新與 SOP 設定。

### 👉 下次接手要先看什麼

1. **`README.md`**：查看四個新自動化工具的用途與目錄結構。
2. **`skills/` 目錄**：可利用新安裝的 `skills/08-find-skills` 技能來快速掃描目前可用的所有技能細節。

---

## 2026-06-19 ── 專案文件整理與版本控管強化

### ✅ 今日完成

1. **全面改寫 `README.md`**
   - 補齊專案用途、目前功能（含知識庫核心 + ETF 追蹤系統 + 自動化工具三大區塊）
   - 新增完整目錄結構說明
   - 新增啟動方式（Python 依賴、各腳本執行指令、Gemini KB App）
   - 新增部署 / 同步方式（Git 工作流、Anti-Gravity 收工自動化、MCP 伺服器設定）
   - 新增環境變數清單（`.env` 各項說明與安全提醒）
   - 新增已知問題清單（5 項）
   - 新增下一步規劃（7 項）
   - 新增 AI 交接須知（依序列出 7 份必讀檔案與關鍵安全規則）

2. **新建 `docs/PROGRESS.md`**（本文件）
   - 建立開發進度紀錄格式，供後續 AI 或人類接手參考

3. **執行 Git commit & push**
   - 安全掃描確認 `.env` 未被追蹤
   - 提交本次所有改動並推送至遠端

### 📝 改了哪些重要檔案

| 檔案 | 異動類型 | 說明 |
|------|----------|------|
| `README.md` | **改寫** | 從 51 行擴充至 ~200 行，補齊所有 GitHub 標準文件要素 |
| `docs/PROGRESS.md` | **新建** | 專案進度紀錄，記錄每次重要改動的決策與影響 |

### 🧭 做了哪些決策

1. **README 架構選擇**：採用「用途 → 功能 → 結構 → 啟動 → 部署 → 環境變數 → 已知問題 → 下一步 → AI 交接」的線性結構，兼顧人類開發者與 AI Agent 閱讀需求。
2. **PROGRESS.md 放置位置**：選擇 `docs/` 目錄而非根目錄，避免根目錄過於擁擠，同時與 GitHub 社群慣例一致。
3. **不修改 `log.md`**：`log.md` 是知識庫專屬的 append-only 操作日誌（依 `schema.md` 規範），與 `PROGRESS.md` 的定位不同——後者聚焦於「專案開發進度」而非「知識庫內容操作」。
4. **已知問題如實記錄**：包含 `log.md` 編碼損毀、YouTube 重複收錄、`__pycache__` 未排除等實際觀察到的問題，不遮掩。

### 🚧 目前卡在哪裡

- 無阻塞性問題。本次為文件整理作業，不涉及功能開發或 bug 修復。

### 👉 下次接手要先看什麼

1. **`README.md`**：了解專案全貌與啟動方式
2. **`每日筆記/` 最新一篇**：了解上次做到哪裡、下一步計畫
3. **`ANTIGRAVITY.md`**：了解 AI Agent 行為規則（特別是 ETF 更新安全規範）
4. **`log.md` 最後幾筆**：了解近期操作紀錄
5. 若要執行 ETF 持股更新，務必先閱讀 `skills/active-etf-holdings/SKILL.md`

---

<!-- 
格式參考：每次重要改動請新增一個日期區段，包含：
- ✅ 今日完成
- 📝 改了哪些重要檔案
- 🧭 做了哪些決策
- 🚧 目前卡在哪裡
- 👉 下次接手要先看什麼
-->
