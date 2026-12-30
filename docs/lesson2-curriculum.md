# 第 2 課課程設計與架構：我的世界（Mi mundo）

* **課程代碼**：L02
* **語言地區設定**：西班牙本土西語（`es-ES`）
* **教材依據**：《走遍西班牙第一册学生用书》（Lección 2: Mi mundo，第 47–60 頁）及 `curso_inicial.pdf`（第 68 頁教室物品詞彙）
* **對應題庫檔**：`data/lesson2.json`
* **本地化原則**：全面採用台灣繁體中文習慣用語（如：公寓、客廳、冷氣、原子筆、電腦 `ordenador` 等）。

---

## 一、課程微關卡架構（共 4 個微關卡，20 題）

| 關卡編號 | 關卡主題 | 核心文法與句型 | 核心詞彙（`es-ES`） | 教材依據 |
| :--- | :--- | :--- | :--- | :--- |
| **L02_U01** | **描述住宅與房間**<br>*(La casa)* | • `ser` + 形容詞（描述屋況）<br>• `tener` + 名詞（房間數量與設備）<br>• `hay` + 不定冠詞／複數名詞（某處有某物） | piso、habitación、dormitorio、salón、cocina、cuarto de baño、terraza、balcón、ascensor、aire acondicionado | 第 47–49、52 頁 |
| **L02_U02** | **日常作息與時間**<br>*(La rutina y la hora)* | • 詢問與回答時間：`¿Qué hora es?` / `Es la una...` / `Son las...`<br>• 時間介系詞：`a las` + 時刻、`por la mañana`<br>• 規則動詞現在式變位（`-ar` / `-er` / `-ir`） | levantarse、desayunar、estudiar、comenzar、regresar、cenar、y media、y cuarto、menos cuarto | 第 50–52 頁 |
| **L02_U03** | **教室物品與方位**<br>*(La clase y ubicación)* | • `estar` + 地點／方位副詞（`aquí`、`ahí`、`allí`）<br>• 方位介系詞片語：`encima de`、`debajo de`、`delante de`、`detrás de`、`dentro de`、`al lado de`、`enfrente de` | pizarra、mapa、mesa、silla、mochila、ordenador、bolígrafo、cuaderno、papelera | 第 54–56、60 頁；`curso_inicial` 第 68 頁 |
| **L02_U04** | **人物描述與比較級**<br>*(Describir y comparar)* | • `ser` + 外貌／性格形容詞<br>• `tener` + 年齡／髮色／眼色<br>• `llevar` + 衣物／眼鏡<br>• 形容詞比較級：`más... que`、`menos... que`、`tan... como` | alto、rubio、moreno、pelo corto、ojos verdes、gafas、simpático、inteligente、amable、barato | 第 57–58、60 頁 |

---

## 二、各關卡題目與重點解析

### L02_U01：描述住宅與房間
1. **l02_u01_01**（male）：*¿Dónde vives? Vivo en un piso pequeño en el centro de la ciudad.*
   * 中文：你住在哪裡？我住在市中心一間小公寓裡。
   * 重點：西班牙本土常用 `piso` 指「公寓」；表達位於某處用「`en` + 地點」。
2. **l02_u01_02**（female）：*¿Cómo es tu piso? Es nuevo, moderno y muy bonito.*
   * 中文：你的公寓怎麼樣？它很新、很現代又非常漂亮。
   * 重點：描述房子本質特徵（新舊、大小、漂亮與否）用 `ser` + 形容詞。
3. **l02_u01_03**（male）：*¿Cuántas habitaciones tiene? Tiene dos dormitorios, un salón, cocina y un cuarto de baño.*
   * 中文：有幾個房間？有兩間臥室、一間客廳、廚房和一間浴室。
   * 重點：`habitación` 為陰性名詞，疑問詞需配合陰性複數用 `¿Cuántas?`；詢問房子配備用 `tener`。
4. **l02_u01_04**（female）：*En el salón hay un sofá, una mesa y dos sillones.*
   * 中文：客廳裡有一張沙發、一張桌子和兩張單人扶手椅。
   * 重點：表達「某處存在某物」固定用 `hay` + 不定冠詞（`un/una`）或複數名詞，不可與定冠詞 `el/la` 連用。
5. **l02_u01_05**（male）：*No tiene terraza, pero tiene un balcón, ascensor y aire acondicionado.*
   * 中文：沒有露台，但有一個陽台、電梯和冷氣。
   * 重點：西班牙住宅常見設備：`ascensor`（電梯）、`calefacción`（暖氣）、`aire acondicionado`（冷氣）。

### L02_U02：日常作息與詢問時間
1. **l02_u02_01**（female）：*¿Qué hora es? Es la una y media de la tarde.*
   * 中文：現在幾點了？現在是下午一點半。
   * 重點：1 點鐘是單數，動詞用 `Es la una`；2 點到 12 點皆用複數 `Son las...`。
2. **l02_u02_02**（male）：*¿A qué hora te levantas? Me levanto a las ocho menos cuarto.*
   * 中文：你幾點起床？我七點四十五分起床。
   * 重點：詢問「在幾點做某事」用 `¿A qué hora...?`；「差一刻鐘到八點（7:45）」說 `las ocho menos cuarto`。
3. **l02_u02_03**（female）：*Por la mañana desayuno café con leche y una tostada.*
   * 中文：早上我吃早餐配咖啡加牛奶和一片烤吐司。
   * 重點：單獨表達「在上午／下午／晚上」用介系詞 `por`（`por la mañana`）；`desayunar` 為規則 `-ar` 動詞。
4. **l02_u02_04**（male）：*Estudio español en Madrid y mi clase comienza a las diez y cuarto.*
   * 中文：我在馬德里學西班牙文，我的課十點十五分開始。
   * 重點：`estudiar` 第一人稱單數現在式為 `estudio`；「十點十五分」為 `las diez y cuarto`。
5. **l02_u02_05**（female）：*Regreso a casa a las seis y ceno con mi familia a las nueve.*
   * 中文：我六點回家，九點和家人一起吃晚餐。
   * 重點：西班牙人晚餐時間普遍較晚（約晚上 9 點至 10 點半）；`regresar` 和 `cenar` 皆為規則 `-ar` 動詞。

### L02_U03：教室物品與空間方位
1. **l02_u03_01**（male）：*En la clase hay una pizarra, un mapa y veinte sillas.*
   * 中文：教室裡有一塊黑板、一張地圖和二十張椅子。
   * 重點：注意 `mapa` 雖然以 `-a` 結尾，但屬於陽性名詞，須搭配 `un mapa / el mapa`。
2. **l02_u03_02**（female）：*La mochila está encima de la mesa y la papelera está debajo.*
   * 中文：後背包在桌子上面，字紙簍在桌子下面。
   * 重點：指出特定物品的位置用「定冠詞 + 名詞 + `está` + 方位詞」；`encima de`（在…上面）、`debajo`（在下面）。
3. **l02_u03_03**（male）：*El ordenador está al lado de la ventana, allí.*
   * 中文：電腦就在那邊，窗戶旁邊。
   * 重點：西班牙本土稱「電腦」為 `ordenador`（拉美多用 `computadora`）；方位副詞依距離近到遠為 `aquí` → `ahí` → `allí`。
4. **l02_u03_04**（female）：*¿Dónde están los bolígrafos? Están aquí, encima del cuaderno.*
   * 中文：原子筆在哪裡？在這裡，筆記本上面。
   * 重點：複數物品用 `están`；介系詞 `de` 遇到陽性單數定冠詞 `el` 時，必須縮寫為 `del`（`encima del cuaderno`）。
5. **l02_u03_05**（male）：*Mi silla está delante de la mesa y la pizarra está enfrente.*
   * 中文：我的椅子在桌子前面，黑板就在對面。
   * 重點：`delante de` 表示「在…前方」，`detrás de` 表示「在…後方」，`enfrente` 表示「在對面」。

### L02_U04：描述人物外貌、性格與比較級
1. **l02_u04_01**（male）：*Me llamo Juan. Soy alto, rubio y tengo los ojos verdes.*
   * 中文：我叫 Juan。我個子高、金髮，而且有雙綠色的眼睛。
   * 重點：描述身高髮色用 `ser`（`soy alto, rubio`）；描述眼睛或頭髮特徵固定用 `tener` + 定冠詞（`tengo los ojos verdes`）。
2. **l02_u04_02**（female）：*Elisa es morena, tiene el pelo corto y lleva gafas.*
   * 中文：Elisa 是深色頭髮，留著短髮，而且戴眼鏡。
   * 重點：表達「戴眼鏡、穿戴衣物或飾品」固定用動詞 `llevar`（`lleva gafas` / `lleva una camisa roja`）。
3. **l02_u04_03**（male）：*Mi amiga Pilar es muy simpática, inteligente y amable.*
   * 中文：我的朋友 Pilar 非常親切、聰明又友善。
   * 重點：形容性格特質用 `ser`；以 `-o/-a` 結尾的形容詞需配合性別（`simpática`），以 `-e` 結尾則男女同形（`inteligente, amable`）。
4. **l02_u04_04**（female）：*Paco es más alto que Pedro, pero Pedro es tan simpático como Paco.*
   * 中文：Paco 比 Pedro 高，但 Pedro 和 Paco 一樣親切。
   * 重點：比較級句型：較高級用「`más` + 形容詞 + `que`」；同等級用「`tan` + 形容詞 + `como`」。
5. **l02_u04_05**（male）：*Este piso es menos luminoso que el tuyo, pero es más barato.*
   * 中文：這間公寓沒有你的那麼明亮，但是比較便宜。
   * 重點：較低級比較句型為「`menos` + 形容詞 + `que`」，可同時用來比較人或住宅等事物。
