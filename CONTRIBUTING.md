# 貢獻指南（Contributing Guidelines）

感謝您考慮為 **古典電動力學的數學基礎（Mathematical Foundations of Classical Electrodynamics）** 貢獻內容。本專案旨在建立一份嚴謹、可獨立閱讀且持續擴充的開放式數學補充教材。

## 可以貢獻的項目

- 新增文章並標註所屬的物理主題分類
- 補充既有推導中省略的步驟與邊界條件討論
- 修正數學錯誤、定理條件遺漏或符號不一致
- 改善物理詮釋與電磁學應用案例
- 補充可靠的學術參考文獻與排版修正

## 數學品質要求

提交或修改文章時，請遵守以下標準：

1. **明確定義**：重要符號、函數空間（如 $C^k(\overline{\Omega})$、$L^2(\Omega)$）與區域幾何須先界定。
2. **完整假設**：清楚列出定理或推導成立所需條件（區域有界性、連通性、邊界光滑度、正則性、無窮遠漸近條件等）。
3. **推導透明**：避免未經說明的「顯然」、「容易證明」跳步；若引用外部定理（如 Gauss 散度定理、弱極大值原理），應明確指出該定理名稱與前提。
4. **先備知識規範**：在 frontmatter 填寫超出微積分與大學以前數學範圍的直接先備主題 ID。站內尚無文章時，將主題及其直接先備 ID 登記至 `data/planned_articles.yml`。網站會在 `Prerequisites` 自動產生閱讀階段與知識樹。
5. **統一格式與永久網址**：依文章模板撰寫，將文章直接置於 `docs/articles/<slug>.md`，並在 `data/article_categories.yml` 登記一次。分類頁與側邊導覽會使用這份分類檔，文章網址沿用檔名。[文章撰寫模板](docs/article-template.md)

## 參考資料與版權原則

- **嚴禁複製受版權保護教科書的大段文字、推導段落或圖表**（包含 J. D. Jackson《Classical Electrodynamics》等教材）。
- 請以自己的語言整理數學內容，在正文用 `[1]`、`[2]` 等編號引註，並在文末 `References` 列出對應文獻。
- 除另有說明外，本專案程式碼採用 MIT License，教材文字內容採用 CC BY 4.0（詳見 [LICENSE](LICENSE)）。

## 本機檢查與測試

提交 Pull Request 前，請於本機虛擬環境執行以下檢查：

```bash
python scripts/check_articles.py
mkdocs build --strict
```

亦可啟動 `mkdocs serve` 在瀏覽器實際確認 LaTeX 公式、內部連結與排版是否正常。

## Pull Request 流程

1. Fork 本 Repository 並從 `main` 建立新分支（branch）。
2. 新增或修改 Markdown 文章，完成本機 `check_articles.py` 與 `mkdocs build --strict` 驗證。
3. 提交 Pull Request，並依 Pull Request 範本填寫檢查項目與參考來源。
4. 經內容與數學正確性審查後合併至 `main`，系統將自動建置並更新網站。
