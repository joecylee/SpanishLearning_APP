# 西班牙文學習 PWA（spanish-app）專案開發規格書（SPEC）

* **文件版本**：v1.1
* **最後更新**：2026-12-30
* **目標語言**：西班牙本土西語（歐西，`es-ES`）
* **介面語言**：台灣繁體中文（`zh-TW`）

---

## 1. 專案總覽與核心定位

本專案旨在打造一套**類似多鄰國（Duolingo）互動體驗的個人專屬西班牙文學習 APP**，從零基礎（Pre-A1 / A1）出發，整合教材進度、互動刷題、雙速母語級語音與每日連勝提醒。

### 核心設計原則
1. **語言變體嚴格鎖定 `es-ES`（西班牙本土西語）**：
   * 完整保留歐西第二人稱複數（`vosotros`）與本土詞彙（如 `ordenador` 電腦、`piso` 公寓、`zumo` 果汁、`coche` 汽車、`¿Dígame?` 接電話）。
   * 發音引擎強制指定 `es-ES`，確保 `c`（+ `e/i`）與 `z` 的咬舌音 `/θ/` 準確呈現。
2. **台灣繁體中文在地化**：
   * 所有中文翻譯、文法提示與介面文案一律使用台灣習慣用語，排除簡轉繁殘留或大陸用語（例如將「圓珠筆／服務員／早飯／麪包／複印件」統一改為「原子筆／服務生／早餐／麵包／影印本」）。
3. **不上架、任何 iPhone 皆可安裝**：
   * 採**純靜態 Web PWA**架構部署於公開 HTTPS 空間（GitHub Pages 或 Cloudflare Pages），任何 iPhone 皆可透過 Safari「加入主畫面」安裝，**完全免費、永不過期、免蘋果開發者帳號**，並支援離線快取。

---

## 2. 技術架構與已拍板決策

### 2.1 技術選型決策

| 項目 | 定案方案 | 排除方案與原因 |
| :--- | :--- | :--- |
| **前端介面** | **純靜態 Web PWA**（HTML / CSS / JS + `manifest.json` + Service Worker） | 排除 **Flet**（載入慢 3–8 秒、Canvas 輸入法卡頓、iOS 易清記憶體）與 **SwiftUI**（免付費憑證 7 天過期，TestFlight 需年費 99 美元）。 |
| **資料與音檔管線** | **Python 3 + `edge-tts`** 批次預產靜態 MP3 | 避免每次播放呼叫付費 API；比純前端 Web Speech API 音質更穩定。 |
| **託管與部署** | **GitHub Pages**（或 Cloudflare Pages） | 提供免費 HTTPS，符合 iPhone Safari 安裝 PWA 的必要條件。 |
| **每日提醒（情勒）** | **GitHub Actions + Python + LINE Messaging API** | 免架設 Web Push 推播伺服器；每月 200 則免費額度足夠個人每日使用（不用已停用的 LINE Notify）。 |

### 2.2 專案目錄結構

```text
spanish-app/
├── SPEC.md                    # 本專案開發規格書
├── index.html                 # PWA 前端主程式（學習路徑、題型引擎、發音庫、情勒模擬）
├── manifest.json              # iPhone PWA 設定檔（全螢幕模式、桌面圖示、主題色）
├── sw.js                      # Service Worker（離線快取 HTML / JSON / MP3）
├── generate_audio.py          # Python 歐西音檔批次產生腳本（自動掃描 data/lesson*.json）
├── data/
│   ├── lesson1.json           # 第 1 課題庫：打招呼與自我介紹（3 微關卡，15 題）
│   └── lesson2.json           # 第 2 課題庫：我的世界（4 微關卡，20 題）
├── docs/
│   ├── lesson01_es_ES.md      # 第 1 課課程設計說明
│   └── lesson2-curriculum.md  # 第 2 課課程設計說明
└── audio/                     # generate_audio.py 產出之靜態 MP3
    ├── l01_u01_01.mp3
    ├── l01_u01_01_slow.mp3
    └── ...
```

---

## 3. 題庫資料結構規範（JSON Schema）

所有課程題庫統一存放於 `data/lesson{N}.json`，結構需相容音檔產生腳本與前端題型引擎：

```json
{
  "lesson_id": "L02",
  "title": "第 2 課：我的世界——住宅、作息、教室與人物 (Mi mundo)",
  "accent": "es-ES",
  "units": [
    {
      "unit_id": "L02_U01",
      "title": "描述住宅與房間",
      "dialogues": [
        {
          "id": "l02_u01_01",
          "speaker": "male",
          "es": "¿Dónde vives? Vivo en un piso pequeño en el centro de la ciudad.",
          "zh": "你住在哪裡？我住在市中心一間小公寓裡。",
          "accepted": [
            "¿Dónde vives? Yo vivo en un piso pequeño en el centro de la ciudad."
          ],
          "distractors": ["estoy", "casa", "grande"],
          "note": "西班牙本土常用 piso 指「公寓」；表達位於某處用「en + 地點」。"
        }
      ]
    }
  ]
}
```

### 欄位定義與寫作規範
* **`lesson_id`**：課程代碼（如 `L01`、`L02`）。
* **`accent`**：固定為 `"es-ES"`。
* **`dialogues[].id`**：唯一識別碼，格式為 `l{課別}_u{關卡}_{題號}`（例：`l02_u01_01`），直接對應音檔檔名。
* **`dialogues[].speaker`**：`"male"` 或 `"female"`，用於切換男女聲線。
* **`dialogues[].es`**：標準歐西例句。**必須保留完整西語重音符號（`á, é, í, ó, ú, ü, ñ`）與開頭倒問號／倒驚嘆號（`¿`, `¡`）**。
* **`dialogues[].zh`**：台灣繁體中文翻譯。
* **`dialogues[].accepted`**：可接受的同義變體清單（例如補上省略的主詞 `Yo`、常見同義詞替換）。應維持正確重音與標點；若要支援寬鬆容錯，應由前端比對邏輯統一處理，而非在題庫混入缺字或無重音變體。
* **`dialogues[].distractors`**：3 個高針對性誘答選項，刻意納入台灣學習者常犯錯誤（如 `ser` vs `estar` 混用、陰陽性冠詞錯配、拉美詞彙干擾）。
* **`dialogues[].note`**：一句話文法／文化重點提示。

---

## 4. 音檔產生管線規格（`generate_audio.py`）

### 4.1 執行方式與語音設定
* 套件依賴：`pip install edge-tts`（選配 `ffmpeg` 以啟用防爆音限制器後處理）
* 語音模型：
  * `male`：`es-ES-AlvaroNeural`
  * `female`：`es-ES-ElviraNeural`
* 響度與防破音規格（預設放大 50%）：
  * 合成階段預設啟用 `volume="+50%"`，並搭配 `ffmpeg` 增益與防削峰限制器（`alimiter=limit=0.91:level=false`），使平均響度提升約 `+5.5 dB`（聽感放大約 50%，平均約 `-18.5 dB`），同時將最高峰值嚴格限制於 `-0.9 dBFS` 以下，確保手機外放清晰宏亮且絕不破音。
* 雙速輸出：
  * **正常語速**：`audio/{id}.mp3`（`rate="+0%"`）
  * **烏龜慢速**：`audio/{id}_slow.mp3`（`rate="-30%"`）。*註：必須於生成階段使用 `rate` 參數降速，不可靠前端播放器硬調倍速，以免彈舌音 `rr` 與咬舌音失真。*

### 4.2 腳本實作重點
* `generate_audio.py` 已支援自動掃描 `data/lesson*.json`（自然排序），並具備「檔案已存在即略過」的冪等機制，方便後續擴充第 3 課以後的題庫時增量產檔。
* **前端音訊降級機制**：播放時優先載入 `audio/{id}.mp3`（慢速鍵載入 `audio/{id}_slow.mp3`）；若該 MP3 尚未生成或載入失敗，自動降級呼叫瀏覽器 Web Speech API（`utter.lang = 'es-ES'`，`rate` 設為 `1.0` 或 `0.65`）。
* **未來發音模組擴充**：AI TTS 不擅長唸「孤立單一音素」（如單擊顫音 `r` vs 多擊彈舌音 `rr`）。第 0 關發音訓練模組建議另行從 Wikimedia Commons 或 Lingua Libre（CC 授權西班牙母語者錄音）下載真人單音檔補齊。

---

## 5. PWA 前端互動與功能規格

1. **多鄰國式學習路徑與 4 種題型**：
   * 每個微關卡（Unit）包含 5 題生活對話，依序支援：**聽音選義**、**詞塊拼句**（正解單字塊 ＋ `distractors`）、**對話克漏字**、**配對挑戰**。
   * **愛心與錯題重練**：答錯自動扣愛心，並在該關卡結束前將錯題重新排入練習。
2. **句型發音庫（Phrasebook）**：
   * 獨立分頁列出已解鎖課程的完整對話清單，每句提供 🔊 正常速 與 🐢 慢速 獨立播放按鈕與文法解析展開。
3. **連勝（Streak）與情緒勒索系統**：
   * **App 內變臉**：記錄每日完成狀態於 `localStorage`，依偷懶天數（0–7 天）切換吉祥物 Paco 的委屈／生氣／融化表情與文案。
   * **LINE 每日定時推播（外部排程）**：透過 LINE Developers 建立免費 Messaging API 機器人，並以 GitHub Actions 每日定時執行 Python 腳本發送推播提醒（每月 200 則免費額度）。
4. **iPhone PWA 安裝支援**：
   * `manifest.json` 已設定 `display: "standalone"`、繁中名稱與 App 圖示路徑。
   * `index.html` 已補齊 `<meta name="apple-mobile-web-app-capable" content="yes">`、Apple Touch Icon 與 Service Worker 註冊碼。

---

## 6. 教材來源盤點與勘誤紀錄

### 6.1 來源採用狀態

| 來源 | 角色與用途 | 備註 |
| :--- | :--- | :--- |
| **《走遍西班牙 第一冊學生用書》** | 核心課綱骨架（Lección 1–10 技能樹順序） | 原書為掃描 PDF 且偏課堂雙人互動，需重構為單人闖關原創例句並修正印刷錯字。 |
| **`curso_inicial.pdf`** | 新手發音模組（第 0 關）與教室物品詞彙 | 含中文母語者易混淆音對比（`r/l`、`r/rr`、`p/b`、`t/d`）與 Pista 聽力原文。 |
| **DELE A1 詞彙表（`ixibanyayu.com`）** | 核心詞彙補充（約 400+ 詞，18 主題） | 僅作詞彙參考，需全面校對為台灣繁體中文。 |
| **`online.flipbuilder.com/jackcck/ycud/`** | **已排除（無效來源）** | 動態圖片翻頁介面，未擷取到任何文法內文。 |

### 6.2 已知教材勘誤與修正事項
1. **《走遍西班牙》p.44 問候語印反**：將 `Buenas noches.` 誤印為「下午好」、`Buenas tardes.` 誤印為「晚上好」。**題庫已全面修正為 `Buenas tardes.` = 下午好、`Buenas noches.` = 晚上好。**
2. **《走遍西班牙》p.44 舊版重音**：指示代詞仍印為 `éste, ésta, éstos, éstas`。**題庫已依現代西語規範改為 `este, esta, estos, estas`。**
3. **《走遍西班牙》p.44 地名漏空格**：`Avenida de la Paz, 10.` 中譯誤印為 `Lapaz`，應為 `La Paz`。
4. **《走遍西班牙》其他頁次勘誤**：p.95 否定命令式印錯、p.131 `TENER` 誤印為 `TENTR`，後續編寫第 3 課以後教材時須主動避開。
5. **`data/lesson1.json` 標點與重音清修**：已完成清理，補回初始草稿 `accepted` 欄位中遺漏的開頭倒問號、倒驚嘆號與重音符號。

---

## 7. 目前課程進度總覽

| 課別 | 主題 | 微關卡數 | 題數 | 狀態 | 核心文法涵蓋 |
| :--- | :--- | :---: | :---: | :--- | :--- |
| **L01** | 打招呼與自我介紹 *(¿Quiénes somos?)* | 3 | 15 | 已定稿（`data/lesson1.json`） | `llamarse`、`ser`（國籍）、`hablar`、`estar`（問候/位置）、指示代詞 `este/esta`、尊稱 `usted` 與接電話用語 |
| **L02** | 我的世界 *(Mi mundo)* | 4 | 20 | 已定稿（`data/lesson2.json`） | `ser` / `tener` / `hay` 描述住宅、時間表達（`Es la una` / `Son las...`）、規則動詞現在式、`estar` + 方位詞與 `del` 縮寫、`llevar`、形容詞比較級（`más/menos... que`、`tan... como`） |
| **L03+** | 我的生活 *(Mi vida)* 等後續單元 | — | — | 待開發 | 依《走遍西班牙》第 3 課以後進度逐步擴充 |

---

## 8. Antigravity 桌面版交接啟動指令範本

將本專案資料夾 `spanish-app/` 以 Antigravity 開啟後，可直接於 Agent 對話框輸入以下指令接手開發：

> 請先完整閱讀 `@SPEC.md`、`@data/lesson1.json`、`@data/lesson2.json`、`@generate_audio.py` 與 `@index.html`。
> 接下來請幫我執行以下任務：
> 1. 在終端機確認已安裝 `edge-tts`，並執行 `python generate_audio.py`，在 `audio/` 產出第 1、2 課全部 70 個歐西（`es-ES`）正常速與慢速 MP3。
> 2. 在 `icons/` 資料夾產出 iPhone PWA 所需的 `icon-192.png` 與 `icon-512.png`（可使用西班牙配色與可愛吉祥物風格）。
> 3. 啟動本地測試伺服器驗證 `@index.html` 能正確載入外部 JSON、優先播放 `audio/*.mp3` 並註冊 `@sw.js`。
> 4. 引導我將專案推送至 GitHub 並開啟 GitHub Pages，方便用 iPhone Safari「加入主畫面」安裝測試。

---

## 9. 聊天框語音輸入顯示「繁體中文（台灣）」設定指南

聊天輸入框在按下「送出」前即時顯示的語音轉文字，是由**手機或電腦本身的作業系統／輸入法語音聽寫引擎**決定（AI 僅能在收到訊息後以繁體中文回覆，無法反向改寫送出前的系統輸入框）。若語音輸入時跳出簡體字，依你使用的裝置改一次以下設定即可永久顯示繁體中文：

1. **iPhone / iPad（iOS 內建鍵盤麥克風）**：
   * 前往 **「設定」→「一般」→「鍵盤」→「鍵盤」**，確認已啟用 **「繁體中文（注音／手寫／拼音）」**。
   * 前往 **「設定」→「一般」→「鍵盤」→「聽寫語言」**，只勾選 **「國語（台灣）」**（取消勾選「普通話（中國大陸）」）。
   * 點選麥克風講話前，長按鍵盤左下角地球儀 `🌐` 確認目前停留在繁體中文鍵盤。
2. **Windows 10 / 11（`Win + H` 語音輸入）**：
   * 前往 **「設定」→「時間與語言」→「語言與地區」**，確認已安裝 **「中文（繁體，台灣）」** 及其「語音（Speech）」套件。
   * 先按 `Win + 空白鍵` 切換至繁體中文輸入法（微軟注音／繁體倉頡），再按 **`Win + H`** 講話，聊天框即會直接輸出繁體中文。
3. **Mac（macOS 語音聽寫）**：
   * 前往 **「系統設定」→「鍵盤」→「聽寫」→「語言」**，勾選 **「國語（台灣）」** 並取消「普通話（中國大陸）」。
4. **Android（Gboard 鍵盤麥克風）**：
   * 打開 Gboard 設定 → **「語音輸入」→「語言」**，將預設語言設為 **「中文（繁體 - 台灣）」**（取消簡體中文）。
5. **第三方 AI 語音輸入工具（如 Whisper / Typeless / 豆包／訊飛輸入法）**：
   * Whisper 類工具（Superwhisper / MacWhisper / Whispering）：於自訂提示詞（Initial Prompt）填入 `以下是台灣繁體中文語音輸入，請一律使用繁體中文標點與字詞。`。
   * 手機第三方輸入法（如訊飛／搜狗／豆包）：於該輸入法設定內開啟 **「繁體輸出／簡轉繁模式」**。
6. **Agent 端自動容錯規則（已寫入 `GEMINI.md`）**：
   * 若因語音輸入未切換導致聊天框送出簡體字或同音字，Antigravity Agent 會自動辨識意圖，並強制維持以 **台灣繁體中文（`zh-TW`）** 回覆及撰寫所有專案程式碼與文案。

---

## 10. GitHub 版本編號、Git Tag 版本控管與退版規範

1. **小數點版號遞增規則（預設 `v4.1`、`v4.2`…）**：
   * 目前基準版號為 **`v4.0`**（對應 `sw.js` 快取 `spanish-app-v4`）。
   * 若未特別指定升級整數主版號，後續每次推送至 GitHub 一律**僅在小數點後遞增版號**（如 `v4.1` → `v4.2` → `v4.3`），且前端更新時 `sw.js` 的 `CACHE_VERSION` 同步改為對應版號（如 `'spanish-app-v4.1'`）。
2. **Annotated Git Tag 與完整註解要求**：
   * 每次推送更新時，除完整撰寫 Commit Message 外，一律建立並推送 **Annotated Git Tag**（`git tag -a v4.x -m "..." && git push origin v4.x`）。
   * **註解須盡量詳盡完整**：無論是程式碼註解、Commit 訊息或 Tag 說明，皆須清楚記錄修改檔案、具體變更數值／邏輯原因與快取版本影響，方便於 GitHub `Tags` 頁面直接檢視每版差異。
3. **快速退回前一個版號（Rollback）方式**：
   * **查詢歷史版本與完整註解**：`git tag -l -n20`
   * **退回指定舊版（例如退回 `v4.0`）**：
     可請 Agent 直接執行「退回 `v4.0`」，或執行 `git checkout v4.0 -- .` 還原該版所有檔案並推送新提交觸發 GitHub Pages 重新部署，確保 iPhone 端 PWA 快取也能無縫同步回該版狀態。
