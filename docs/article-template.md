# 文章撰寫模板（Article Template）

所有文章請統一放置於 `docs/articles/` 第一層目錄下（`docs/articles/<slug>.md`），使用簡潔穩定的英文檔名，並以純粹的學術論文體例撰寫（使用段落標題與 **Definition**、**Theorem**、*Proof.* 等行文格式，不使用彩色提示方框）。

文章網址以檔名為準。調整分類或子分類時，只需編輯 `data/article_categories.yml`。

## 讀者程度與先備知識規範

- 本網站預設讀者具備**物理系大二以上**程度，已熟悉**單變數／多變數微積分**與**大學以前數學**（但不預設已修過應用數學、線性代數進階、複變分析、偏微分方程或泛函分析）。
- 在 frontmatter 填寫理解主要結果與推導所需的**直接先備主題**。網站會沿依賴逐層展開，自動產生 `## 2. Prerequisites` 下的閱讀階段與知識樹。各階段從基礎到進階排列，同階段主題可任選順序。
- 主題 ID 對應文章的英文檔名（例如 `greens-first-identity` 對應 `docs/articles/greens-first-identity.md`）。若站內文章尚未建立，請在儲存庫的 `data/planned_articles.yml` 以該 ID 登記 `title` 與 `prerequisites`。網站會以主題名稱標示讀者需要自學的項目。
- 發布對應文章時，沿用相同 ID，將待撰寫主題的先備 ID 清單轉入文章 frontmatter，並在 `data/article_categories.yml` 登記文章分類，再移除待撰寫項目。引用該 ID 的文章會自動顯示連結。

## YAML Frontmatter 規範

文章 frontmatter 範例

```yaml
---
title: "Article Title in English"
prerequisites:
  - greens-first-identity
# optional_prerequisites:
#   - l2-inner-product-spaces
---
```

- `title`：文章英文標題（與頁面一級標題一致，便於跨文章引用與 URL 對應）。
- `prerequisites`：直接先備主題 ID 的清單。只需本站預設數學基礎時填 `[]`。
- `optional_prerequisites`（選用）：只用於補充說明或應用的直接先備主題 ID。

## 文章分類

在 `data/article_categories.yml` 登記文章 ID（檔名去掉 `.md`）。每篇文章只登記一次，放入主分類的 `articles`，或放入該分類的 `subcategories` 底下。分類頁與側邊導覽依檔案中的順序顯示。

```yaml
Boundary-Value Problems in Electrostatics:
  description: 靜電學邊界值問題。
  articles:
    - uniqueness-of-dirichlet-problem
  subcategories:
    Green's Functions:
      - greens-functions-for-poissons-equation
```

## 學術數學體例約定

文中定義、假設、定理、推論、證明與補充說明請直接以標準學術排版書寫：

- 定義：`**Definition（名稱）. ** ...`
- 假設：`**Assumptions.**` 條列或段落敘述
- 定理／命題／推論：`**Theorem（定理名稱）. ** ...`、`**Lemma.**`、`**Corollary.**`
- 證明：`*Proof.* ...` 並於證明結尾加上 `$\square$`
- 補充說明：`*Remark.* ...`

正文按文獻首次出現的順序編號，在相關敘述後加上 `[1]`、`[2]` 等引註。文末使用不編章節號的 `References`，依同一順序列出正文引用的文獻，並在可確認時標明章節、定理、公式或頁碼。可用 `[\[1\]](#ref-1)` 將正文引註連到文獻條目。

## 標準文章結構範本

```markdown
---
title: "Article Title"
prerequisites: []
---

# Article Title

## 1. Overview

說明本篇要處理的核心數學問題與動機。

## 2. Prerequisites

## 3. Definitions

**Definition.** 明確定義符號、函數空間、區域與算子。

## 4. Assumptions

**Assumptions.** 列出區域連通性、邊界光滑度、可微性與收斂性等必要假設。

## 5. Main Results

**Theorem.** 清楚敘述主要定理或恆等式 [\[1\]](#ref-1)。

**Corollary.** 若有重要推論，緊接於定理之後陳述。

## 6. Proofs and Derivations

*Proof.* 提供完整且無跳步的推導；若引用外部定理，明確寫出該定理名稱與所需條件。 $\square$

## 7. Physical Interpretation

（純數學文章可省略此節與第 8 節。）

## 8. Applications

（說明電磁學應用。）

## References

1. <span id="ref-1"></span> 作者，*作品名稱*，出版資訊，年份，正文引用的章節或頁碼。
```
