---
title: "C¹ Boundaries, Outward Normals, and Flux"
prerequisites:
  - rn-topology
---

# C¹ Boundaries, Outward Normals, and Flux

## 1. Overview

散度定理的邊界積分需要兩項幾何資料：哪個方向指向區域外部，以及如何衡量一小塊邊界的面積。對 \(C^1\) 邊界，可以在每個邊界點附近把邊界寫成函數圖形，再用該函數的一階偏導數計算外法向量和面積元素。

## 2. Prerequisites

## 3. Definitions

**定義（\(C^1\) 邊界）。** 設 \(\Omega\subseteq\mathbb R^n\) 為開集。若每個 \(p\in\partial\Omega\) 附近都可選取直角座標，使邊界成為一個 \(C^1\) 函數 \(g\) 的圖形，且 \(\Omega\) 局部恰在圖形的一側，則稱 \(\partial\Omega\) 為 \(C^1\) 邊界。以下把座標方向選成 \(\Omega\) 在圖形下方，寫 \(x=(x',x_n)\)，其中 \(x'\in\mathbb R^{n-1}\)。在適當的鄰域 \(U\) 內得到以下表示 [\[1\]](#ref-1) [\[2\]](#ref-2)。

\[
\begin{aligned}
\Omega\cap U&=\{x\in U:x_n<g(x')\},\\
\partial\Omega\cap U&=\{x\in U:x_n=g(x')\}.
\end{aligned}
\]

**定義（外法向量與通量）。** 外單位法向量 \(\nu\) 與邊界切平面正交，長度為一，指向 \(\Omega\) 外側。若 \(u\) 的梯度可連續延拓至邊界，外法向導數定義為 \(\partial_\nu u=\nabla u\cdot\nu\)。向量場 \(F\) 通過邊界片 \(\Sigma\) 的外向通量是 \(\int_\Sigma F\cdot\nu\,dS\)，其中 \(dS\) 為純量面積元素 [\[1\]](#ref-1) [\[2\]](#ref-2)。

## 4. Assumptions

以下取 \(n\ge2\)，以 \((x',g(x'))\) 參數化一片 \(C^1\) 邊界，且沿用區域在圖形下方的座標約定。計算通量時，\(F\) 在該邊界片上連續，並假設積分存在，例如取緊緻邊界片。

## 5. Main Results

在圖形 \(x_n=g(x')\) 上，外單位法向量與面積元素為

\[
\begin{aligned}
\nu(x',g(x'))&=\frac{(-\nabla g(x'),\,1)}{\sqrt{1+|\nabla g(x')|^2}},\\
dS&=\sqrt{1+|\nabla g(x')|^2}\,dx'.
\end{aligned}
\]

因此在參數域 \(D\subseteq\mathbb R^{n-1}\) 所對應的邊界片 \(\Sigma\) 上，

\[
\begin{aligned}
\int_\Sigma F\cdot\nu\,dS
 &=\int_D F(x',g(x'))\\
 &\qquad\cdot(-\nabla g(x'),\,1)\,dx'.
\end{aligned}
\]

這個寫法可直接在投影平面上計算通量 [\[2\]](#ref-2)。

## 6. Proofs and Derivations

**法向量。** 對參數化 \(\Phi(x')=(x',g(x'))\) 的第 \(i\) 個變數微分，得到切向量 \((e_i,\partial_i g)\)，其中 \(e_i\) 是 \(\mathbb R^{n-1}\) 的第 \(i\) 個標準基向量。向量 \((-\nabla g,1)\) 與每個切向量的內積都是零。它的最後一個分量為正，而外側在局部位於 \(x_n>g(x')\) 的一側，所以它指向外部。除以長度即得 \(\nu\) [\[2\]](#ref-2)。

**面積元素。** 表面積分在參數 \(x'\) 下的面積倍率為 \(\sqrt{\det G}\)，其中 \(G\) 是切向量的內積矩陣。對圖形參數化，其分量為 \(G_{ij}=\delta_{ij}+\partial_i g\,\partial_j g\)。在 \(\nabla g\neq0\) 的點，可旋轉參數域的座標，使第一個座標方向平行於 \(\nabla g\)。在這個基底下，矩陣為對角矩陣，第一個對角元素為 \(1+|\nabla g|^2\)，其餘為 \(1\)。在 \(\nabla g=0\) 的點則 \(G=I\)。兩種情形都得到所列的面積倍率 [\[2\]](#ref-2)。

將 \(\nu\) 和 \(dS\) 代入通量積分，兩個 \(\sqrt{1+|\nabla g|^2}\) 因子相消，得到第 5 節的公式 [\[2\]](#ref-2)。 \(\square\)

## References

1. <span id="ref-1"></span> Lawrence C. Evans, *Partial Differential Equations*, 1st ed., American Mathematical Society, 1998, §§C.1–C.2, pp. 626–628.
2. <span id="ref-2"></span> Michael E. Taylor, *Introduction to Analysis in Several Variables: Advanced Calculus*, American Mathematical Society, 2020, [§3.2, Surfaces and surface integrals](https://mtaylor.web.unc.edu/wp-content/uploads/sites/16915/2018/04/analmv.pdf#page=136) and [§4.4, The classical Gauss, Green, and Stokes formulas](https://mtaylor.web.unc.edu/wp-content/uploads/sites/16915/2018/04/analmv.pdf#page=190).
