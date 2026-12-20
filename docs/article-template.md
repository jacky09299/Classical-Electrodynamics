# 稿件範例

先看[排版預覽](#preview)，再下載 Markdown 和示例圖。把兩個檔案放在同一個資料夾，即可對照正文、LaTeX 公式和圖片寫法。

[下載 Markdown 範例](assets/manuscript.txt){ download="manuscript.md" } · [下載示例圖](assets/flux-plane.png){ download="flux-plane.png" }

## 段落怎麼安排

用一個 `#` 寫文章標題，用 `##` 開主要章節，章內需要分段時用 `###`。範例先說明要算什麼，再交代符號與假設、列出計算、解讀算例，最後放參考文獻。章名和節數可依論述調整。正文引註可寫成 `[1]`，文末列書名或論文名，並標出能核對的章、頁、定理或公式編號。

行內數學用 `\(...\)`，獨立公式用 `\[...\]`。多步推導可用 `aligned` 對齊等號。

## 圖片怎麼放

圖片和 Markdown 放在同一個資料夾，在正文第一次談到該圖的段落附近插入圖片。方括號寫圖片的替代文字，圓括號填附件檔名。下一個段落寫圖說，把圖號、圖意、來源與授權交代清楚。

```markdown
![平面片的截面，以及法向量與向量場的方向。](flux-plane.png)

**圖 1.** 有向平面片的截面示意。圖為自行繪製，隨稿以 CC BY 4.0 提供。
```

投稿時將 PNG、JPEG 或 WebP 隨 Markdown 一起附上。第三方圖表請寫明作者或權利人、來源及適用的授權，或附上公開使用許可。

## 先備知識樹怎麼建

作者在 Markdown 稿件的「先備知識」一節交代**直接用到的概念、用在哪一段，以及各概念之間的先後關係**。正文保留這些說明。

### 在稿件開頭列出站內主題

已知站內文章時，可把最後一段網址當作主題識別碼，寫在 Markdown 檔開頭的兩條 `---` 之間。用 `prerequisites` 列必讀主題，用 `optional_prerequisites` 列延伸主題。網站會從這些欄位自動展開知識樹。

```yaml
---
prerequisites:
  - c1-boundaries-and-outward-normals
optional_prerequisites:
  - gauss-divergence-theorem
---
```

直接列出本文需要的主題即可。若概念尚無站內文章，在正文的先備節註明「站內待撰寫」，寫出學習目標和可自學的來源。已有主題識別碼的待撰寫節點也可填入欄位。

### 網站可整理成的知識樹

- **目標文章**　均勻向量場穿過平面的通量
    - **第二階段**　[邊界、外法向量與通量](articles/c1-boundaries-and-outward-normals.md)
        - **第一階段**　[歐幾里得空間拓撲](articles/rn-topology.md)

讀者從最底層往上讀。第一階段是「邊界、外法向量與通量」本身的先備，由網站展開。散度定理會另外列為延伸閱讀。

## 排版預覽 { #preview }

<!-- manuscript-example -->
