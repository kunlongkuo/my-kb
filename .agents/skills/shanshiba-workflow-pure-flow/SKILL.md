---
name: shanshiba-workflow-pure-flow
description: 山獅霸的多重宇宙：純雲端 Google Flow AI 短片製片技能（源自 mathruffian-dot/shanshiba-workflow-pure-flow）。全面暫停本機 ComfyUI 與本機配音/換聲，透過官方 chrome-devtools MCP 驅動 Google Flow 生成圖片（角色定妝/首尾幀/封面）、影片與原生聲音（Omni 1.2 Flash 素材模式+@語音 / 影格模式），再以純 ffmpeg 組裝成片並進行畫質/響度自審。當使用者提到「shanshiba-workflow-pure-flow」「山獅霸純 Flow」「純雲端 Flow 拍片」「用 Google Flow 做山獅霸短劇」「flow_stage.py」「assemble_flow.py」時請觸發此技能。
---

# 山獅霸純雲端 Google Flow AI 短片工作流 (`shanshiba-workflow-pure-flow`)

> 本技能對應本機已部署之 [skills/shanshiba-workflow-pure-flow/](file:///i:/Mark/my-kb/skills/shanshiba-workflow-pure-flow/)（來源：`https://github.com/mathruffian-dot/shanshiba-workflow-pure-flow.git`）。
> **核心模式鎖定**：所有圖片（定妝／首尾幀／封面）、影片與原生聲音（對白／旁白／音效）**全部由雲端 Google Flow (`https://flow.google.com/`) 生成**；全面暫停本機 ComfyUI、Ming-3.0-TTS、cosy_vc、MiniMax H3 等本機生成工具。

---

## 觸發與分工邊界

- **本技能適用**：山獅霸 AI 短片（1–3 分鐘、24fps、16:9 或 9:16）採用 **純雲端 Google Flow + 官方 `chrome-devtools` MCP + 純 `ffmpeg` 組裝** 製作。
- **不要混用**：
  - 若使用者明確指定 Colab G4 跑 MiniMax H3 → 改用 `shanshiba-workflow-colab`。
  - 若只要寫劇本／拆鏡／試映讀本 → 可搭配 `shanshiba-drama`（或本 repo 內建的 `agent/skills/shanshiba-drama/`）。
  - 若是一般實拍／解說素材剪輯 → 改用 `video-production-workflow`、`video-autopilot` 或 `video-use-editor`。

---

## 本機倉庫核心檔案指引

動工前請依任務階段讀取 `skills/shanshiba-workflow-pure-flow/` 下的對應規範：

1. **安裝與硬體**：`AGENT_SETUP.md`、`docs/06_安裝.md`、`docs/hardware.md`
2. **Flow 操作與避坑**：`flow/README.md`、`agent/skills/flow-video/SKILL.md`
3. **製作規範與驗收**：`docs/02_端到端流程.md`、`docs/03_規則與踩坑.md`、`docs/04_自審清單.md`
4. **模板與後製**：`pipeline/template_flow/README.md`、`pipeline/template_flow/shots_example.json`、`pipeline/template_flow/assemble_flow.py`
5. **內附工具與素材**：
   - `flow/flow_stage.py`（`stage` / `clean` / `collect` / `check-lines` / `dub`）
   - `tools/preflight.cmd`（`preflight.py`）、`framecheck.py`、`stutter.py`、`blurcheck.py`、`split_frame_check.py`
   - `sfx/`（58 個 Freesound CC0 音效，授權清冊見 `sfx/manifest.json`）
   - `templates/ending/`（片尾生成腳本）
   - `agent/skills/upload-pack/`（Flow 生封面與 YouTube 上架包）

---

## 不可略過的安全與點數紅線

1. **未獲使用者明確授權扣點前，絕不點擊 Flow 的「核准」或「一律核准」**；送件前先回報介面即時預估點數。
2. **遇 reCAPTCHA / 登入驗證 / `PUBLIC_ERROR_UNUSUAL_ACTIVITY` 立即停手**：交由使用者在專用 Chrome 視窗親自完成，嚴禁嘗試任何繞過動作。
3. **強制鎖定 `x 1` 與循序低併發**：圖像與影片模式都必須確認生成結果數量為 **`x 1`**；一次只送 1 張圖或 1 鏡影片，完成下載歸檔後再送下一項。
4. **圖片必須經系統暫存目錄中轉上傳**：`chrome-devtools` 預設不允許直接讀取專案路徑，上傳本地圖片前務必先執行：
   ```powershell
   python skills/shanshiba-workflow-pure-flow/flow/flow_stage.py stage <本地圖片路徑>
   ```
   整輪完成後清理：
   ```powershell
   python skills/shanshiba-workflow-pure-flow/flow/flow_stage.py clean
   ```
   > 若 Flow 專案媒體庫已有舊圖，新圖上傳至 100% 後務必在素材清單顯式點擊新檔名切換焦點，再按「新增至提示詞」。

---

## 雙分鏡策略（素材模式 vs. 影格模式）與拆鏡規則

1. **策略 A — 人物開口講話或固定畫外旁白 → 預設使用 `Omni 1.2 Flash`「影片 → 素材」模式（Ingredients）**：
   - Flow 官方僅支援於 `Omni 1.2 Flash`「素材」模式掛載 `@語音`（`Veo 3.1 - Lite` 素材模式僅支援 8 秒且未列 `@Voice`）。
   - 手動將片長設為 **4 秒**、數量 **`x 1`**，點左下 `+ 新增素材` 同時掛載 **`@角色`**（或背景／物件參考圖）＋ **`@語音`**（角色綁定或全片同一支固定語音）。
   - **開拍前檢查 4 秒鏡台詞字數（建議 ≤ 12 字）**：
     ```powershell
     python skills/shanshiba-workflow-pure-flow/flow/flow_stage.py check-lines <shots.json>
     ```
   - 提示詞指定台灣口音國語台詞、說完閉嘴微停，並加上 `no new people appear, no extra text, no cuts`。

2. **策略 B — 精準控制構圖／首尾幀轉場 → 預設使用「影片 → 影格」模式（Frames）**：
   - 適用於無對話空景、表情反應、動作細節或雙幀轉場（放入圖像模式審過的 `開始` / `開始+結束` 影格）。
   - **此模式不可掛 `@語音`**，提示詞寫明環境音與 `nobody speaks, no spoken dialogue`。

3. **拆鏡規則**：同一場若既要精準鎖死首尾幀構圖、又要角色固定音色開口說話，**拆成兩鏡**（前一鏡「影格」拍無對話畫面／轉場，後一鏡「素材」掛 `@角色`＋`@Voice` 講台詞）。

---

## 標準端到端製作指令（PowerShell）

1. **前置環境與硬體確認**：
   - 確認 `chrome-devtools` MCP 已連線（`list_pages`），專用 Chrome 已開啟 `chrome://inspect/#remote-debugging` 並登入 `https://flow.google.com/`。
   - 若要標示純 Flow 模式環境變數（`cmd.exe` 可用 `configs\profile.cmd`）：
     ```powershell
     $env:VIDEO_BACKEND = "flow"; $env:IMAGE_BACKEND = "flow"; $env:AUDIO_BACKEND = "flow"; $env:LOCAL_COMFYUI = "paused"
     ```

2. **生成與驗證歸檔（逐鏡串行下載）**：
   - `Omni 1.2 Flash`（Plus/Pro/Ultra）選 **`1080p 已提升畫質`**（免費版最高 720p）；`Veo 3.1 - Lite` 下載原生 **`720p`**。
   - 使用 `collect` 驗證視訊並搬移歸檔（注意：`collect` 會回報 `audio_streams`，零音軌也會歸檔；有聲鏡務必確認 `audio_streams >= 1` 並人工聽審）：
     ```powershell
     python skills/shanshiba-workflow-pure-flow/flow/flow_stage.py collect --file "$env:USERPROFILE\Downloads\<下載檔名>.mp4" --out <work_dir>/<shot_id>/flow_raw.mp4
     ```

3. **純 `ffmpeg` 組裝與成片自審**：
   - 注意：`assemble_flow.py` 目前固定輸出橫式 **1920×1080 @ 24fps**、−16 LUFS、燒錄字幕與 `review_1fps.jpg`（若做 9:16 直式請另行調整組裝腳本）：
     ```powershell
     python skills/shanshiba-workflow-pure-flow/pipeline/template_flow/assemble_flow.py <shots.json> --work-dir <work_dir> --out-dir <out_dir>
     skills\shanshiba-workflow-pure-flow\tools\preflight.cmd check <out_dir>\<片名>_1080p.mp4
     ```
   - 依 `docs/04_自審清單.md` 逐格檢視 `review_1fps.jpg` 與實播確認後以 `preflight.cmd sign` 簽核；不合格鏡頭於 Google Flow 重抽，不用本機配音或換聲修補。

---

## 授權與出處

- 上游程式碼採 **MIT**，文件與範例圖採 **CC BY-NC 4.0**，`sfx/` 音效採 **CC0 1.0**（詳見 `THIRD_PARTY_NOTICES.md`）。
- 公開發布 AI 生成影片時，請依 YouTube / Facebook 等平台規定標示為 AI 生成內容。
