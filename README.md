# 古典電動力學的數學基礎

**Mathematical Foundations of Classical Electrodynamics** 是一個以繁體中文為主、英文分類標題的開放式學術網站，旨在系統整理古典電動力學背後的數學定義、定理條件與嚴謹推導。

## 目錄結構

- `docs/`：網站內容、文章模板與靜態資源
- `data/`：文章分類與待撰寫主題
- `hooks/`：MkDocs 建置掛鉤，產生分類索引、導覽與先備知識
- `scripts/`：文章 metadata 與必要章節檢查腳本
- `.github/`：GitHub Actions 自動部署設定與 Pull Request 模板

## 本機開發與預覽

本網站使用 [MkDocs](https://www.mkdocs.org/) 與 [Material for MkDocs](https://squidfunk.github.io/mkdocs-material/) 建置。

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
mkdocs serve
```

啟動後，於瀏覽器開啟終端機顯示的本機網址即可預覽。

## 驗證檢查

提交前請確認文章檢查與嚴格建置皆通過：

```bash
python scripts/check_articles.py
mkdocs build --strict
```

## 授權

程式碼採用 MIT License，教材文字內容採用 CC BY 4.0 授權，詳見 [LICENSE](LICENSE)。
