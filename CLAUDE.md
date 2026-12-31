# 共享班表（Work）— 給 Claude 的說明

使用者是程式新手，請用繁體中文、一步一步說明，多用手機截圖確認。

## 架構
- 網站：GitHub Pages，https://lauralaiii.github.io/Work/ （main 分支、根目錄）
- 單一檔案 `index.html`（無建置步驟），Firebase compat SDK 10.12.2
- `config.js`：Firebase 設定（專案 `work-b20e5`，使用者的 Google 帳號擁有）
- 登入：Firebase Authentication（Google），**只用 signInWithPopup**（iPhone Safari 用 redirect 會出現 missing initial state 錯誤）
- 任何 Google 帳號都能登入（沒有白名單）

## 資料（Firestore）
- `schedules/{uid}`：{name, email, viewers:[分享對象 email 小寫], types:[班別 {id,name,short,start,end,color,off,lp?:'f'全薪|'h'半薪|'z'無薪（請假假別）}], theme, u}
- `schedules/{uid}/months/{YYYY-MM}`：{d:{"1":班別id,...}, u}
- `schedules/{uid}/months/{YYYY-MM}` 另有 `n`：{"日":"備註"}（勾選「分享的人也看得到」的備註）
- `schedules/{uid}/private/n-{YYYY-MM}`：{n:{日:私人備註}, ot:{日:時數 或 {h,k:'w'平日|'r'休息日|'h'國定假日}}, ex:[{n,a,t:'+'|'-'}] 當月其他加扣項}；`private/pay`：{mode:'month'|'hour'|'day', base, trate:{班別id:時薪或每班薪}, allow:{班別id:津貼}, mult 國定假日倍數, otc:{w|r|h:[前N小時,倍數,再N小時,倍數,之後倍數]}（空白＝勞基法預設，見 otDef）, oth 加班時薪, lh 請假一天幾小時(預設8), plus:[{n,a}], minus:[{n,a}]}
- 誰能看：本人，或 email 在對方 `viewers` 裡的人（唯讀）；`private/` 只有本人
- 國定假日：index.html 內嵌 2025–2027（來源 github.com/ruyut/TaiwanCalendar，人事行政總處辦公日曆）；每個年份都會在背景向 cdn.jsdelivr.net 確認最新版（每 3 天最多一次，快取在 localStorage），抓不到就用內建/快取
- 規則在 `firestore.rules`；改了要把全文給使用者貼到
  Firebase → 資料庫和儲存空間 → Firestore → 規則 → 發布

## 試用版
- claude.ai artifact「共享班表（預覽）」slug 313e9e80-8238-48fb-8314-a30cd1058c67
- 由 index.html 把 Firebase 換成 localStorage 假資料產生（假登入，無範例朋友）
- 產生方式：`python3 tools/build_preview.py index.html tools/shift_preview_shim.html /tmp/preview.html`，再用 publish_files 更新該 artifact

## 自動更新（重要）
- index.html 有 `var APPV='YYYY-MM-DDx'`；打開或切回 app 時會抓網站上的 index.html 比對，不同就自動重新載入
- **每次改 index.html 都要把 APPV 改成新的值**，否則使用者手機不會自動換新版
- 「設定・分享」頁最下面會顯示版本號，可請使用者確認
