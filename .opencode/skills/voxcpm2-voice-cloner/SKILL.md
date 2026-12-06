---
name: voxcpm2-voice-cloner
description: 本地 VoxCPM2 聲音克隆與語音生成技能（源自 mathruffian-dot/voxcpm2-voice-cloner）。支援用已錄製的個人聲線（如 Mark、嚴心）進行 Ultimate Cloning 語音合成、多聲音對話生成，或引導啟動 Gradio 網頁錄音介面新增聲音。當使用者說「聲音克隆」「複製聲音」「用我的聲音念」「用 Mark 的聲音說」「用嚴心的聲音說」「VoxCPM2」「voice clone」「錄製聲音樣本」「生成對話語音」時使用此技能。
---

# VoxCPM2 Voice Cloner 聲音克隆與語音生成技能

> 本技能對應本機已部署之 [skills/voxcpm2-voice-cloner/](file:///i:/Mark/my-kb/skills/voxcpm2-voice-cloner/)（來源：`https://github.com/mathruffian-dot/voxcpm2-voice-cloner.git`）。
> 核心原則：**錄音走網頁 UI，語音生成與聲音管理交給 AI Agent。**

---

## 環境與路徑規格

- **專案目錄**：`skills/voxcpm2-voice-cloner/`
- **Python 虛擬環境**：**務必使用** `skills/voxcpm2-voice-cloner/.venv/Scripts/python.exe`（內含 `voxcpm`、`soundfile`、`gradio` 等依賴，請勿直接呼叫系統全域 `python`）。
- **裝置偵測（`.gpu_type`）**：支援 `cuda`（NVIDIA GPU）/ `xpu`（Intel Arc）/ `cpu`。目前本機 `.gpu_type` 為 `cpu`（首次載入約 4.7GB `openbmb/VoxCPM2` 權重，CPU 推論較慢約 8x RTF，可用 `--device` 覆蓋）。
- **已錄製聲音目錄**：`skills/voxcpm2-voice-cloner/voices/<聲音名稱>/`
  - 每個聲音目錄必須包含：
    - `ref_voice.wav`（16kHz 單聲道參考音）
    - `prompt.txt`（對應參考音的逐字稿）

---

## 操作指令對照

> 以下命令皆在知識庫根目錄 `i:\Mark\my-kb` 執行（或於 `skills/voxcpm2-voice-cloner/` 內執行並調整相對路徑）。

### 1. 查詢目前已錄製的聲音
```powershell
Get-ChildItem "skills/voxcpm2-voice-cloner/voices" -Directory | Select-Object Name
```
目前本機已收錄聲音：`Mark`、`嚴心`（請先執行指令確認最新清單）。

### 2. 用指定聲音生成語音（`clone.py`）
```powershell
skills/voxcpm2-voice-cloner/.venv/Scripts/python.exe skills/voxcpm2-voice-cloner/clone.py "要生成的文字" --voice Mark --output skills/voxcpm2-voice-cloner/output/cloned_voice.wav
```
- `--voice` / `-v`：聲音名稱（對應 `voices/<名稱>/`；腳本內預設值為 `三師爸`，故呼叫時**務必明確指定**本機存在的聲音名稱如 `Mark` 或 `嚴心`）。
- `--file` / `-f`：從文字檔讀取長篇腳本。
- `--output` / `-o`：輸出 WAV 路徑（未指定時預設為 `output/cloned_voice.wav`，建議明確傳入完整輸出路徑以免寫到錯誤工作目錄）。
- `--reference` / `-r` 與 `--text-file` / `-t`：可手動覆蓋參考音與逐字稿路徑。
- `--device` / `-d`：強制指定裝置（`cuda` / `xpu` / `cpu`）。

### 3. 錄製新聲音（`app.py` / `record.py`）
- **推薦網頁介面**：請使用者雙擊 `skills/voxcpm2-voice-cloner/start.bat`，或由 Agent 背景啟動：
  ```powershell
  skills/voxcpm2-voice-cloner/.venv/Scripts/python.exe skills/voxcpm2-voice-cloner/app.py
  ```
  開啟瀏覽器 `http://127.0.0.1:7860` → 輸入聲音名稱 → 朗讀畫面上提示文字 → 儲存至 `voices/<名稱>/`。
- **命令列錄音備案**：
  ```powershell
  skills/voxcpm2-voice-cloner/.venv/Scripts/python.exe skills/voxcpm2-voice-cloner/record.py --voice <新聲音名稱>
  ```

### 4. 多聲音對話生成（`dialogue.py`）
- `skills/voxcpm2-voice-cloner/dialogue.py` 會只載入一次模型、逐句切換聲線並以 0.4 秒停頓拼接成完整對話 WAV。
- **注意**：`dialogue.py` 原始範例預設使用 `device="xpu"` 與 `["三師爸", "三帥媽"]`。若要在本機用 `Mark`、`嚴心`（或 CPU）生成對話，請另建暫存腳本或複製調整聲音名稱與 `device` 後執行，勿直接覆蓋原範例檔除非使用者要求。

---

## 注意事項與交接規範

1. **禁止將 `voices/`、`output/` 與模型權重推上遠端**：`skills/voxcpm2-voice-cloner/` 本身已列入根目錄 `.gitignore`，且其內部 `.gitignore` 亦排除 `voices/*.wav`、`output/`、`.venv/`。
2. **長文本分段建議**：生成較長旁白時建議先依標點分句或透過 `--file` 輸入，生成後請回報實際輸出檔案路徑（`file:///` 連結）、長度與耗時。
3. **本機環境確認**：若執行失敗或懷疑硬體設定改變，先檢查 `skills/voxcpm2-voice-cloner/.gpu_type` 與 `.venv` 是否完整，必要時參考 `skills/voxcpm2-voice-cloner/install.ps1`。
