# 臺灣公立館保存修護公開資料索引（持續整理）

## 摘要 / Abstract

本索引將臺灣公立館官方年報、年度成果與業務報告中的保存修護紀錄整理為可回查資料，逐筆保留原值、作業詞、單位、期間、完成用語、來源版本與頁段定位。公開v0.23.0含311列公立紀錄（308列原報觀測、1列推算、2列脈絡）及351個來源版本，另列14則環境作業統計、8則一般保存作業文字與私立館公開來源試辦，提供JSON、CSV、JSONL、SQLite、文件及查詢網站。v0.23.0的公私立分層補充共217則（169帶量值、48文字），本輪新增184則（148帶量值、36文字）；公立及相關典藏97則、私立藝術／典藏館92則、私立大學館28則，分檔保存。來源與原件核對不等於人工雙校，人工完成核讀仍為0；有界、非機率的來源集合及分階段比例不能推成全國總量、公開率或館所績效，異質單位、跨年、脈絡與缺量亦不得無據相加或補零。

This index structures preservation and conservation records from official annual reports, activity summaries and administrative reports of Taiwanese public museums and related collections. Each record retains original values, activity terms, units, periods, completion wording, source versions and page/section locations. Public v0.23.0 contains 311 public-sector records (308 reported observations, one derived value and two contextual records) and 351 source versions, with 14 environmental-operation statistics, eight general-preservation texts and a private-museum public-source pilot kept separately. JSON, CSV, JSONL, SQLite, documentation and a query website support source tracing. v0.23.0 contains 217 separately stored supplemental records (169 quantitative and 48 textual), adding 184 records in this stage (148 quantitative and 36 textual). Public and related collections (97), private art/collection museums (92), and private university museums (28) remain separate. Source checks do not constitute human double review; completed human reading remains zero. The bounded, non-probability source set and stage proportions do not support national totals, disclosure rates or institutional performance estimates. Heterogeneous units, cross-year/contextual records and missing quantities cannot be summed or filled with zero without evidence.

將官方年報、年度成果與業務報告中的保存修護資料整理成可回查索引，保留原數字、作業詞、單位、期間、完成用語、來源版本與定位。私立館的公開來源試辦另列。

**v0.23.0｜2026-12-03**。[查詢網站](https://poplolioi11.github.io/tw-public-museum-conservation/)與[固定v0.23.0發行版本](https://github.com/poplolioi11/tw-public-museum-conservation/releases/tag/v0.23.0)各依實際版本與讀回結果引用。

## 從這裡開始

- **本版分層增補：** [本輪逐機構清單](docs/EXPANSION_V023.md)／[作業類型對照](docs/SUPPLEMENT_ACTION_CLASSES.md)／ [範圍與期間](docs/CONSERVATION_SUPPLEMENT.md)／[公立補查](https://poplolioi11.github.io/tw-public-museum-conservation/supplement-public.html)／[私立館補充](https://poplolioi11.github.io/tw-public-museum-conservation/supplement-private.html)／[名稱候選](https://poplolioi11.github.io/tw-public-museum-conservation/supplement-scope.html)。各層分檔，不進原公立分母。
- **依館所找數字：** [館所索引](catalog/README.md)、[互動查詢](https://poplolioi11.github.io/tw-public-museum-conservation/)及[資料樣貌](catalog/SAMPLE.md)。
- **回查一筆：** 依[觀測JSONL](data/observations.jsonl)的observation_id查原值，再以source_id連[來源表](data/sources.csv)與官方原頁。見[查找與引用](docs/QUERYING.md)。
- **累計、計畫與跨年另看：** [公立脈絡頁](https://poplolioi11.github.io/tw-public-museum-conservation/context.html)／[6則JSON](data/public_context_notes.json)，不代填單年已施作量。
- **一般作業文字：** [8則文字與限制](docs/PRESERVATION_TEXTS.md)／[網站](https://poplolioi11.github.io/tw-public-museum-conservation/preservation-texts.html)／[CSV](data/preservation_texts.csv)。修護方式、系統與流程不轉成人數、檢視量或待修存量。
- **環境作業另看：** [官方環境作業附表](docs/PRESERVATION_STATISTICS.md)／[網站](https://poplolioi11.github.io/tw-public-museum-conservation/preservation.html)／[14則CSV](data/preservation_statistics.csv)。與修護主表及公立分母分開。
- **私立館另列：** [私立試辦頁](https://poplolioi11.github.io/tw-public-museum-conservation/private-art.html)／[獨立JSON](data/private_art_pilot.json)／[CSV](data/private_art_observations.csv)。這是館方公開來源，不是使用者私人紀錄；不混入公立分母。
- **判讀界線：** [關係附表](docs/RELATIONS.md)、[完成語覆核](docs/COMPLETION_REVIEW.md)、[缺量註記](docs/ABSENCE.md)、[覆蓋率分母](docs/COVERAGE.md)及[SQLite](data/museum-conservation.sqlite)。
- **研究與品質核讀：** [研究筆記](docs/RESEARCH_NOTE_DRAFT.md)說明v0.23.0資料範圍；[分階段比例](docs/STAGE_RATES_V018.md)固定採v0.18.0快照。另見[人工核讀方法](docs/MANUAL_READING.md)及[官方統計公開範圍](docs/OFFICIAL_STATISTICS_SCOPE.md)。實際核讀材料與比對鍵分開私存，博物館人工完成0／50、圖書館0／120。

## 本版整理範圍

本輪補入奇美、順益、李澤藩、佛陀紀念館、中台世界、臺灣五十等私立館來源，以及清大、臺大植物標本館、關渡、北師、華岡等大學典藏來源；另補國史館臺灣文獻館、人權館、紀念館與地方館的指定作業。詳細角色與逐機構新增筆數見[擴充清單](docs/EXPANSION_V023.md)。44個補充機構工作列含文獻單位、分館、父機關和籌設計畫，**不是44座新增實體博物館**。

|資料層|本版筆數|意義|
|---|---:|---|
|公立公開紀錄|311|308原報觀測、1推算、2既有脈絡；不是物件合計|
|公立來源版本|351|311 PDF、40 HTML；原件取得與正文核讀分層|
|公立查核含歷史／目前葉節點|636／501|同館年多來源保留，不取最高狀態|
|公立已查館年格|489|含期間外2015、2016兩格|
|指定段未定位量註記|283則／277格|282則說明支持、1則資訊不足；不是未公開機構數|
|原關係／原完成語覆核|86／14|原字典與判讀保持，沒有重做全批原件|
|私立試辦|1館、4列、6則查核|6個來源版本；原內容保持、完全另列|
|公立及相關典藏補充|97則|73量值、24文字；包含公立大學、文獻與限定計畫主體|
|私立藝術／典藏館補充|92則|74量值、18文字；與公立層分檔|
|私立大學館補充|28則|22量值、6文字；其他館與名稱候選另留0紀錄索引|

v0.21.0曾依6個既存官方來源，新增8則一般保存作業文字，另設JSON／CSV／JSONL及網站頁。原311列觀測逐欄保持，14則環境作業的原值及限制也保持；文字附表不進主表、SQLite觀測或公立分母。另實開原PDF補齊4個來源缺失的頁數，原件SHA、bytes與來源版次不變。詳見[文字附表與範圍](docs/PRESERVATION_TEXTS.md)。

校史館章段只連既有臺大博物館群查找索引，不擴為全館群；史博的應用系統建置不當實體檢視完成量，修復師及委外方式不推人數，跨年規畫不當完成日，保存程序不當待修存量。經費、個人／廠商、詳細庫位與安全配置、私人台帳及核讀控制鍵不公開。

博物館固定50題的定位準備第二版已補足已知兩題缺口；題目、順序與v0.18.0母體保持，人工完成仍為0／50。圖書館沿用原120題材料，人工完成0／120。定位準備不等於人工核讀。研究筆記的工作集合比例固定採v0.18.0，不作全國估計；本版未改抽樣及研究比例；補充館所與紀錄另見分層附表，不進原公立集合。

v0.18.0為桃園2024新增113年9月工作報告「典藏品年度修復計畫」的限定N，只表示該子段未明載適用完成數量或年月。作品名稱不自行計數，紀錄片發表日不當修復完成日。2024年報附件網址另已定位，原件及適用正文仍待取得，獨立P持續保留。

新竹於v0.18.0新增5份完整官方PDF與8則既有館年P延伸。已核的指定段落仍是館群／父機構合列、展覽服務或非動產內容，未確立可獨立歸館的保存處理量；原件取得與部分頁段已看不表示館級保存全文已讀。跨年施政報告保留原期段，不借作2025全年。師大與政大該輪續查沒有可採增量。詳見[前版來源續補](docs/SOURCE_FOLLOWUP_V018.md)。

## 分母與期間

原71組織×2020–2025歷史索引仍426格。全期間已查489格、與原索引聯集555格；2020–2025已查487格、同期間聯集553格。兩個歷史格另列，五個集合／年份子集重疊，不能相加。全聯集66格無館年查核索引，與已查找而未定位來源不同。師大另列公立擴充候選，不改原71組織；朱銘不進任何公立集合。

覆蓋率只描述本版有界來源查核，不是全國資料公開率、作業量成長或館所績效。工作批次不是官方館類，權管及島群只映射原證據，未知保留unknown。見[覆蓋率JSON](metadata/coverage.json)與[研究筆記草稿](docs/RESEARCH_NOTE_DRAFT.md)。

## 原值與引用

91個metric_class為歷史分類值；34個完成詞保留原義；25個單位欄相異值含null及「未明列」，不能稱25種量詞。[作業](docs/METRIC_CLASS_MAP.md)、[完成詞](docs/COMPLETION_STATUS_MAP.md)及[單位](docs/UNIT_MAP.md)別名只供搜尋，不換算、不拆年、不授予加總資格。未知不補零，分項、借展、跨年及可能重疊批次沒有證據便不相加。

引用本版請使用[固定v0.23.0](https://github.com/poplolioi11/tw-public-museum-conservation/releases/tag/v0.23.0)，並保留公開投影SHA、逐筆官方來源及頁碼／段落。本版DOI以正式封存後的發行說明為準；[v0.22.0版本DOI：10.5281/zenodo.23982836](https://doi.org/10.5281/zenodo.23982836)只識別舊版，[概念DOI：10.5281/zenodo.23982835](https://doi.org/10.5281/zenodo.23982835)識別跨版本作品。分階段比例快照另固定引用v0.18.0。原件SHA、匯出manifest與網站manifest各自核對。[AI_USAGE](AI_USAGE.md)說明實際AI與本機Python範圍；不稱人類二校、館方或專家認證。研究筆記維持repo草稿，未投稿、未經正式同儕審查或寄送；資料集DOI不表示期刊發表。

公開只含必要事實與定位；PDF、完整HTML、整頁圖文及私人補充紀錄不重發布。原創程式與文件採MIT，第三方權利依來源。見[公開範圍](docs/PUBLICATION.md)、[授權](LICENSE.md)、[版本紀錄](CHANGELOG.md)及[更新計畫](docs/UPDATE_PLAN.md)。

整理者：曲宸宇（Chu, Chen-Yu；GitHub：[poplolioi11](https://github.com/poplolioi11)），[ORCID](https://orcid.org/0009-0003-9738-6914)。姓名與帳號為同一位整理者。
