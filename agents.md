# ANTIGRAVITY SOP
- 以繁體中文回答
- **核心安全守則**：除非用戶明講，不可以刪除原本已建立的任何檔案、不可以做破壞性操作（為執行任務所產生的暫存檔除外，待任務完成，就應該刪除）。

## 🟢 開工 / 我來了
- 確認當前目錄是否在 Git 倉庫
- 優先檢查並讀取根目錄的 `handoff.md`（包含：上次做到哪、目前狀態、下一步與注意事項）
- 比對 `handoff.md` 中的最後更新電腦/更新者與當前系統環境（當前電腦名稱，PowerShell 中可使用 `$env:COMPUTERNAME`）。若更新電腦與當前電腦不同，提示使用者：「⚠️ 上次在另一台電腦 [電腦名稱] 收工，請確認 Google Drive / Git 已完成同步後再繼續工作」。
- 讀取 Obsidian `每日筆記/` 中的「上次做到哪」與「下一步計畫」作為輔助背景脈絡。
- 執行 `git status` 與 `git fetch origin`，檢查本地與遠端分支同步狀況。若有落後（behind），提示使用者手動執行 `git pull`（不主動執行 pull 以免覆蓋本地修改）。
- 給出今日第一步行動建議，並詢問使用者從哪裡開始。

## 🔴 收工 / 下班了
- 執行專案敏感檔案安全掃描（防止 API Key 外洩）
- 彙整今日進度，全新寫入（覆蓋）根目錄的 `handoff.md`：
  - **目前做到哪**：本次完成的具體進度。
  - **目前狀態**：是否可運行？哪些做一半？有無卡關？
  - **下一步**：下次接手最優先執行的 1-3 項。
  - **最後更新**：日期時間、更新者（例如 `Antigravity @ COMPUTERNAME`，使用當前電腦名）、Git push 狀態。
- 更新 `README.md`，寫清楚：專案用途、目前功能、啟動方式、部署方式、環境變數、已知問題、下一步。
- 更新 `docs/PROGRESS.md`，以日期記錄：今天完成什麼、改了哪些重要檔案、做了哪些決策、目前卡在哪裡、下次接手要先看什麼。
- 更新 Obsidian 每日筆記的「已完成工作」與「待辦事項」。
- 執行 `git add` 所有更新、`git commit` 與 `git push`。commit message 必須清楚描述本次改動內容與細節，拒絕簡短無語意的 "update"，且應附上 handoff 的簡短摘要。

## 🔵 初始化專案
- 在根目錄生成 `agents.md`、`ANTIGRAVITY.md`、`handoff.md`（初始交接範本）、`.gitignore` 與首頁說明檔案
- 執行 `git init`，加入所有檔案並完成 initial commit
- 使用 `gh repo create` 建立遠端 GitHub 倉庫並推上去
- 在 Obsidian 第二大腦中建立對應的專案工作區資料夾

> 以上三個關鍵字（「開工」「收工」「初始化專案」）在對話中說出時，AI 助理會自動觸發相應工作流。

## ⚠️ 主動型 ETF 更新安全規範
- **核心資產保護**：`wiki/金融投資/主動型ETF持股明細.xlsx` 存有歷次更新的完整日期分頁與歷史比對資料。
- **嚴禁行為**：
  1. **禁止**直接複製/覆蓋 `wiki/金融投資/` 下的檔案。
  2. **禁止**在 `skills/active-etf-holdings` 本地執行不帶參數的腳本，這樣會生成一個全新、無歷史分頁的空 XLSX 檔並把歷史覆蓋。
- **標準執行流程**：
  - 務必在**知識庫根目錄**執行，且指定 `--output-dir wiki/金融投資` 參數（現行腳本已改寫為優先自動尋找此路徑）。
  - 這會使腳本讀取現有歷史 Excel，在保留所有舊日期分頁的前提下，無縫追加今日分頁並完成增量歷史比對（新增、刪除、加碼、減碼四大歷史異動分頁自動累加）。

## 🛠️ 可用專用技能庫（Skills 指引）
任何 AI Agent（包含 Codex、Claude Code、OpenCode、Antigravity 等），當接獲相關領域任務時，**務必先主動讀取對應目錄下的 `SKILL.md` 與其 `references/` 規範**：

1. **AI 短劇創作與 3D 空間預演**：
   - `skills/shanshiba-drama/SKILL.md`：AI 短劇編劇（預設 9:16 直式 Shorts / 指定 16:9 橫式、MiniMax H3 單鏡 ≤12 秒、試映讀本、drama-hooks 20 種模式、劇本與鏡表拆解）。寫劇本、改台詞、拆鏡頭必讀。
   - `skills/shanshiba-workflow-pure-flow/SKILL.md`：山獅霸純雲端 Google Flow 製片工作流（全面暫停本機 ComfyUI 與本機配音，透過官方 `chrome-devtools` MCP 驅動 Google Flow 生圖、生片與 `@語音` 原生配音，搭配純 `ffmpeg` 組裝與畫質/響度自審；同步於 `.agents/skills/` 與 `.opencode/skills/`）。
   - `skills/blender-previs/SKILL.md`：Blender 3D 白模空間預演與交付包（鎖定機位、空間防漂移、布置圖檢查、運鏡契約）。
   - `skills/hunyuan-browser-3d-animation/SKILL.md`：混元網頁 3D 角色建模與動畫（Browser Use 操作混元官網、Mixamo 綁骨、Blender 修整、subagent 派工）。
2. **原理解說動畫與視覺動態**：
   - `skills/script2film/SKILL.md`：Script2Film 想法轉解說片完整工作流（文稿 doc.json、逐字對時、27 種程式動態場景、配音、自動剪輯合成、自動質檢；含 VideoExpress 分鏡導演 ve-director 與 Google Flow/Veo 擴充）。做解說短片、科普圖表影片、VOX 風格影片必讀。
   - `skills/motion-explainer/SKILL.md`（含 `-images`、`-video`）：HyperFrames 原理解說動畫影片、中文旁白與字幕流程。
   - `skills/motion-design/SKILL.md`：動態設計時間軸、緩動、節奏與繁中排版規範。
   - `skills/review-loop/SKILL.md`：動畫視覺自我審查與 contact sheet 檢查機制。
3. **影片剪輯自動化與對話精剪**：
   - `skills/video-production-workflow/SKILL.md`：短影音前期策略與類型分類。
   - `skills/video-autopilot/SKILL.md`：Editkin v4 剪輯合約、CapCut JSON / ffmpeg 自動化剪輯落地。
   - `skills/video-use-editor/SKILL.md`：對話式 AI 逐字稿精剪、贅詞消除與靜音切除。
   - `skills/veo_promo_animation/SKILL.md`：Flow/Veo 宣傳動畫影片工作流（貼文海報轉影片、分鏡腳本、Codex 無字插圖、Google Flow/Veo 片段、旁白對齊字幕與金色轉場）。
   - `skills/ai-vlog/SKILL.md`：旅遊照片與影片丟給 AI，用講的剪成 Vlog（直式 9:16、滿版裁切、細字排版、HEIC/HDR 色彩轉檔防灰、Contact Sheet 預覽圖與 400px 手機尺寸自檢、FFmpeg 一鍵剪輯成片）。
4. **需求探索、語音與其他技能**：
   - `skills/rdq-skill/SKILL.md`：RDQ 需求探索四象限結構化訪談法。
   - `skills/voxcpm2-voice-cloner/SKILL.md`：VoxCPM2 本地聲音克隆與語音生成（透過 `.venv` 呼叫 `clone.py` / `dialogue.py` / `app.py` 錄音 UI，已收錄 Mark、嚴心聲線；同步於 `.agents/skills/` 與 `.opencode/skills/`）。
   - `skills/creator-transcribe/SKILL.md`：Creator Transcribe v2.4.0 跨平台本機語音轉錄、全媒體創作戰情室（SRT 字幕、順稿、標題、Blog SEO/GEO、社群貼文、視覺生圖提示詞）與 Reels/簡報接棒（同步於 `.agents/skills/` 與 `.opencode/skills/`）。

