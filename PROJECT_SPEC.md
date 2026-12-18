# Project Specification

**Project Name:** Mathematical Foundations of Classical Electrodynamics（古典電動力學的數學基礎）  
**Purpose:** Classical Electrodynamics 的開放式繁體中文數學補充教材

## 1. 核心理念

本專案以 J. D. Jackson《Classical Electrodynamics》（第三版）及研究所電動力學課程脈絡作為參考起點，但不重寫或取代任何教科書，而是聚焦於補充推導背後常被略過的數學理論：

- 明確的數學定義與函數空間設定
- 定理與恆等式成立所需的完整假設
- 無跳步的證明與推導過程
- 數學結構與古典電動力學物理問題之間的對應關係

## 2. 網站架構與讀者假設

本網站設定為物理系大二以上程度閱讀，預設讀者具備微積分與大學以前數學能力。文章 frontmatter 與 `data/planned_articles.yml` 記錄各主題的直接先備關係。網站建置時會遞迴展開關係，在 `Prerequisites` 產生分階段閱讀順序與知識樹，並標示需要自學的待撰寫主題。

主分類、子分類與文章歸屬皆在 `data/article_categories.yml` 管理，每篇文章只登記一次。分類頁、側邊導覽及相關文章由這份檔案產生。文章平鋪存放於 `docs/articles/<slug>.md`，網址以檔名為準。[Classical Electrodynamics](docs/classical-electrodynamics/index.md)

## 3. 文章標準與品質控管

所有文章遵循 `docs/article-template.md` 的學術論文格式規範。純數學文章可省略 Physical Interpretation 與 Applications。正文以 `[1]`、`[2]` 等編號引註，文末以不編章節號的 `References` 列出引用文獻。

1. Overview
2. Prerequisites
3. Definitions
4. Assumptions
5. Main Results
6. Proofs and Derivations
7. Physical Interpretation
8. Applications

透過 `scripts/check_articles.py` 與 `mkdocs build --strict` 在 CI 流程中檢查 metadata 完整性、分類登記、必要章節、站內連結及先備關係中的未知主題與循環依賴。

## 4. 技術棧

- **靜態網站生成器**：MkDocs + Material for MkDocs
- **數學公式渲染**：PyMdown Extensions (`arithmatex`) + MathJax 3
- **自動化與部署**：GitHub Actions + GitHub Pages
