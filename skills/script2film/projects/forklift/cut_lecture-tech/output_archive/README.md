# 堆高機運作原理影片封存包

此資料包保存 `cut_lecture-tech/output.mp4` 的影片資訊、旁白稿、逐拍時間、字幕、剪輯計畫、檢查結果與聯絡表。原影片的 SHA-256 與檔案資訊記錄在 `video-info.json`。

## 內容

- `video-info.json`：影片技術資訊、內容摘要、逐拍旁白與時間、QA 摘要、原始檔 SHA-256。
- `doc.json`、`beats.json`：原始腳本與逐字時間／分拍資料。
- `subtitles_zh.srt`：繁體中文字幕。
- `plan.json`：剪輯媒體與時間軸計畫。
- `output.check.json`：原始 MP4 的自動檢查結果。
- `source-video-contact-1.png`、`source-video-contact-2.png`：依影片時間點抽取的畫面聯絡表。

原 MP4 的自動檢查為 PASS：音畫長度皆 42.4 秒、無片中黑格、Integrated loudness −14.0 LUFS、true peak −2.4 dBTP。`first30` 30 秒為報告提示項，不是阻擋項。

封存包驗證完成後，已依使用者指示刪除原始 `cut_lecture-tech/output.mp4`；其 SHA-256 與大小保存在 `video-info.json`。
