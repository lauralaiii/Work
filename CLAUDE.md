# 共享班表（Work）— 給 Claude 的說明

使用者是程式新手，請用繁體中文、一步一步說明，多用手機截圖確認。

## 架構
- 網站：GitHub Pages，https://lauralaiii.github.io/Work/ （main 分支、根目錄）
- 單一檔案 `index.html`（無建置步驟），Firebase compat SDK 10.12.2
- `config.js`：Firebase 設定（專案 `work-b20e5`，使用者的 Google 帳號擁有）
- 登入：Firebase Authentication（Google），**只用 signInWithPopup**（iPhone Safari 用 redirect 會出現 missing initial state 錯誤）
- 任何 Google 帳號都能登入（沒有白名單）

## 資料（Firestore）
- `schedules/{uid}`：{name, email, viewers:[分享對象 email 小寫], types:[班別], theme, u}
- `schedules/{uid}/months/{YYYY-MM}`：{d:{"1":班別id,...}, u}
- 誰能看：本人，或 email 在對方 `viewers` 裡的人（唯讀）
- 規則在 `firestore.rules`；改了要把全文給使用者貼到
  Firebase → 資料庫和儲存空間 → Firestore → 規則 → 發布

## 試用版
- claude.ai artifact「共享班表（預覽）」slug 313e9e80-8238-48fb-8314-a30cd1058c67
- 由 index.html 把 Firebase 換成 localStorage 假資料產生（假登入＋範例朋友「小美」）
