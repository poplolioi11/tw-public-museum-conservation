# 保存修護補充資料：作業類型展示對照

目前五層的217則紀錄實際使用45種`action_class_normalized`字串。下列分類只供閱讀與篩選，原字串完整保留；分類不表示物件已修復、來源具有全年全量，或作業可以相加比較。

## 展示分類

|展示分類|全部紀錄|本輪新增紀錄|說明|
|---|---|---|---|
|修護與處理|101|90|修復、修護、清潔、加固、黴害處理或裝裱等原報作業。類型不表示已完工，也不保證所有物件均為本館所有。|
|預防性保存與維護|26|18|保存環境、蟲害防治、保護包裝、保護盒與持續維護。處理頻次、物件量和一般環境文字各按原欄位保留。|
|檢視與檢測|28|24|狀況檢視、分級評估或科學檢測。檢測資料筆數與受檢物件數不同，不當成修復完成量。|
|盤點與整飭|18|16|清點、盤點或藏品整理。累計快照不拆年度，入藏量、存量與數位化量不因此成為修護量。|
|混合作業|34|28|同列包含多種作業，無法依來源分拆。保留原範圍，不把整列量值分配給其中一個程序。|
|計畫|7|6|來源明示的保存修護計畫、安排或處理決定。公告日期已過也不自動升為執行或完成。|
|一般程序與工作範圍|3|2|一般保存敘述、政策、工作方案或保管移交。需依個別紀錄判斷具體事件與完成狀態，不能由類型名稱推得實績。|

若紀錄明列`period_kind=announced_plan`，展示時優先歸入「計畫」，原作業字串仍保留。未知新字串一律先標「待分類」，即使同時標有計畫期間，也不猜測它的作業類型。

「一般程序與工作範圍」包括已收錄的一般保存或政策文字，不因此新增一項已執行的館藏處理事件。混合類型也不拆分為多筆修護量。

## 實際字串逐項對照

本表的「預設展示分類」只對應作業字串；實際展示仍適用上述明示計畫規則。紀錄數是該字串的資料列數。

|原始作業字串|預設展示分類|全部紀錄|本輪新增紀錄|
|---|---|---|---|
|`announced_conservation_plan`|計畫|1|1|
|`arrangement_mounting`|修護與處理|7|2|
|`collection_arrangement`|盤點與整飭|3|3|
|`collection_inventory`|盤點與整飭|5|5|
|`collection_reinforcement`|修護與處理|1|1|
|`condition_assessment`|檢視與檢測|1|1|
|`condition_inspection`|檢視與檢測|7|3|
|`conservation_treatment`|修護與處理|25|19|
|`custodial_transfer_for_preservation`|一般程序與工作範圍|1|1|
|`general_preservation`|一般程序與工作範圍|1|1|
|`inventory`|盤點與整飭|2|0|
|`inventory_check`|盤點與整飭|8|8|
|`inventory_condition_check`|混合作業|1|1|
|`maintenance`|預防性保存與維護|1|1|
|`mixed_arrangement_recording_storage`|混合作業|1|1|
|`mixed_condition_handover`|混合作業|1|1|
|`mixed_condition_inspection_imaging`|混合作業|3|3|
|`mixed_condition_inventory`|混合作業|1|0|
|`mixed_exhibition_preservation`|混合作業|2|2|
|`mixed_general_collection_preservation`|混合作業|1|1|
|`mixed_inspection_housing_arrangement`|混合作業|1|1|
|`mixed_inspection_registration`|混合作業|3|0|
|`mixed_inventory_arrangement`|混合作業|1|1|
|`mixed_inventory_initial_conservation`|混合作業|1|1|
|`mixed_not_separable`|混合作業|10|8|
|`mixed_preservation_treatment`|混合作業|1|1|
|`mixed_registration_preservation`|混合作業|4|4|
|`mixed_treatment_digitization`|混合作業|2|2|
|`mould_treatment`|修護與處理|1|1|
|`packaging_transport_custodial_transfer`|混合作業|1|1|
|`pest_management`|預防性保存與維護|1|1|
|`preservation_policy`|一般程序與工作範圍|1|0|
|`preventive_care`|預防性保存與維護|1|1|
|`preventive_conservation`|預防性保存與維護|11|3|
|`preventive_environment_condition_inspection`|混合作業|1|1|
|`preventive_environmental_control`|預防性保存與維護|1|1|
|`preventive_packaging_arrangement`|預防性保存與維護|1|1|
|`preventive_pest_management`|預防性保存與維護|10|10|
|`preventive_preservation_environment`|預防性保存與維護|1|1|
|`protective_housing`|預防性保存與維護|2|2|
|`public_conservation_program`|一般程序與工作範圍|1|0|
|`restoration`|修護與處理|66|66|
|`scientific_examination`|檢視與檢測|20|20|
|`specimen_conservation`|修護與處理|1|1|
|`surface_cleaning`|修護與處理|1|1|

## 與其他欄位一起使用

`record_kind`區分帶量值與文字；`quantity_raw`及`unit_as_reported`保留原值與量詞，雙量詞另保留元件。`period_kind`、`period_label`與`period_basis`說明期間界線；`completion_status`保留完成詞。需同時閱讀這些欄位，不能由作業字串單獨判定年份、完工、物件數或權屬。

科學檢測的物件數與資料筆數不同；盤點、整飭、入藏、數位化及初製標本也不是同一種處理量。保存環境或一般程序文字若沒有物件量，保持文字，不補零或推算數量。

完整資料見[分層資料說明](CONSERVATION_SUPPLEMENT.md)與[本輪擴充範圍](EXPANSION_V023.md)。新增字串需先補明確對照；本產生器對未列字串保留「待分類」，不修改資料本體。
