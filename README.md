# 古典電動力學的數學基礎

繁體中文的古典電動力學教材站。讀者透過主題索引與先備路徑查閱教材。作者以 Markdown 和 LaTeX 投稿，由編輯統一排版並安排審稿。

## 本機預覽

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
mkdocs serve
```

```bash
python scripts/check_articles.py
mkdocs build --strict
```

建置結果位於 `site/`。公式引擎隨網站提供，文章閱讀無須連到公式 CDN。

## 維護位置

| 位置 | 內容 |
| --- | --- |
| `docs/articles/` | 可公開的學術正文 |
| `data/article_categories.yml` | 分類、子分類與文章歸屬 |
| `data/planned_articles.yml` | 待撰寫的先備、目標、已查核的免費來源 |
| `data/publications.yml`、`data/editions/` | 公開版次與文章快照 |
| `data/errata.yml` | 可公開的勘誤 |
| `theme/`、`docs/assets/` | 全站共用的版式、公式引擎及互動 |
| `scripts/editorial.py` | 私下案卷、審閱、對版及本機發布檢核 |

[編輯維護指南](CONTRIBUTING.md) · [系統設計文件](design/古典電動力學的數學基礎%20企業系統重新分析.docx)

## 部署與聯絡方式

GitHub Pages 採用 GitHub Actions 建置靜態網站。部署工作流程會在主分支檢查通過後發布。以下為工作流程可讀取的儲存庫變數，本機執行時也可使用同名環境變數。

| 變數 | 內容 |
| --- | --- |
| `PUBLICATION_CONTACT_EMAIL` | Gmail 投稿草稿預填的收件地址。留空時，投稿頁提供公開詢問收件方式的入口。 |
| `PUBLICATION_FEEDBACK_URL` | 選用的匿名 Google 表單 HTTPS 網址。 |
| `PUBLICATION_FEEDBACK_TOPIC_FIELD` | 表單的主題識別碼欄位，例如 `entry.12345`。 |
| `PUBLICATION_FEEDBACK_EDITION_FIELD` | 表單的公開版次欄位，例如 `entry.67890`。 |

啟用表單前以未登入瀏覽器測試預填、提交權限及回覆隱私。可公開的問題由文章上的 GitHub Issues 入口處理。

授權見 [LICENSE](LICENSE)。隨站提供的公式引擎使用 [MathJax 授權](docs/assets/mathjax-license.txt)。
