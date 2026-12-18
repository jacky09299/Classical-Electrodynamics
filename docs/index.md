# 古典電動力學的數學基礎

**Mathematical Foundations of Classical Electrodynamics** 是一個以繁體中文撰寫的開放式數學補充教材，致力於系統整理古典電動力學背後的數學定義、定理條件與推導細節。

在學習電磁學的過程中，許多教科書為了聚焦物理直覺與核心結論，常會略過定理成立的前置假設或關鍵推導步驟。本網站希望補足這段距離，讓數學工具本身——例如 \(\nabla \cdot \mathbf{E} = \rho / \varepsilon_0\) 與 Poisson 方程

\[
\nabla^2 \Phi = -\frac{\rho}{\varepsilon_0}
\]

所涉及的函數空間、邊界條件、積分恆等式與 Green's functions 理論——能以明確且嚴謹的形式獨立閱讀。

## 主題架構與讀者假設

本網站設定為**物理系大二以上**程度閱讀，預設讀者已熟悉微積分與大學以前數學。每篇文章的「Prerequisites」會列出從基礎到進階的閱讀階段，並以知識樹呈現各主題的依賴關係。站內已有的主題可點入閱讀，待撰寫的主題會標示需要自學。

全站文章統一歸納於 **[Classical Electrodynamics](classical-electrodynamics/index.md)** 的十七個分類之下（包含不涉及物理的 `Pure Mathematics` 與十六個電磁學物理主題）。每篇文章只保存一份正式版本，自動出現在對應分類底下。

## 學習路徑示範：靜電邊界值問題與 Green's Functions

目前已完成一組相互連貫的基礎文章，建議依下列順序閱讀：

1. [Green's First Identity](articles/greens-first-identity.md) — 高維分部積分公式與靜電能量表現式。
2. [Green's Second Identity](articles/greens-second-identity.md) — Laplacian 算子的對稱性與互易關係。
3. [Uniqueness of the Dirichlet Boundary-Value Problem](articles/uniqueness-of-dirichlet-problem.md) — 邊界值問題唯一性的嚴格證明與無界區域討論。
4. [Green's Functions for Poisson's Equation](articles/greens-functions-for-poissons-equation.md) — 挖除奇異球推導積分表現式與 Dirichlet Green's function 構造。

如需了解專案背景、文章撰寫模板或參與貢獻，請參考 [Article Template](article-template.md)、[About](about.md) 與 [Contribution](contribution.md)。
