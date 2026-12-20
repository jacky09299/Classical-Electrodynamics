---
title: "Gauss's Divergence Theorem in Euclidean Space"
prerequisites:
  - ck-functions-on-closures
  - c1-boundaries-and-outward-normals
---

# Gauss's Divergence Theorem in Euclidean Space

## 1. Overview

Gauss 散度定理把區域內的散度積分表成通過整個邊界的外向通量。在高維空間中，可以先在單片邊界圖形附近使用一維微積分基本定理，再加總各處的結果。格林第一恆等式正是把本定理用於特定向量場的例子。

## 2. Prerequisites

## 3. Definitions

對向量場 \(F=(F_1,\ldots,F_n)\)，其**散度**定義為

\[
\operatorname{div}F=\sum_{i=1}^n\partial_i F_i,
\qquad
\partial_i=\frac{\partial}{\partial x_i}.
\]

在邊界上，\(\nu\) 表示外單位法向量，\(F\cdot\nu\) 是向量場的外向法向分量 [\[1\]](#ref-1) [\[2\]](#ref-2)。

證明會使用**光滑單位分解**。對覆蓋閉包的一組開集，取非負光滑函數 \(\chi_j\)，使每個 \(\chi_j\) 的支撐落在其中一個開集內，且它們的總和在閉包上等於 \(1\)。這樣就可以將 \(F\) 寫成局部向量場 \(\chi_j F\) 的和 [\[3\]](#ref-3)。

## 4. Assumptions

設 \(n\ge2\)，\(\Omega\subseteq\mathbb R^n\) 有界且開，\(\partial\Omega\) 為 \(C^1\) 邊界，並取 \(F\in C^1(\overline\Omega;\mathbb R^n)\)。\(dV\) 是體積元素，\(dS\) 是邊界面積元素 [\[1\]](#ref-1) [\[3\]](#ref-3)。

## 5. Main Results

**定理（Gauss 散度定理）。** 在上述假設下，

\[
\int_\Omega \operatorname{div}F\,dV
=\int_{\partial\Omega}F\cdot\nu\,dS.
\]

逐座標的形式是對 \(f\in C^1(\overline\Omega)\) 與 \(i=1,\ldots,n\)，

\[
\int_\Omega \partial_i f\,dV
=\int_{\partial\Omega} f\,\nu_i\,dS.
\]

令第 \(i\) 個座標公式中的 \(f\) 為 \(F_i\)，再對 \(i\) 加總，便回到向量形式 [\[1\]](#ref-1) [\[2\]](#ref-2)。

## 6. Proofs and Derivations

### 將積分分成內部與邊界附近的貢獻

*Proof.* 用 \(\Omega\) 本身及可將邊界表示為局部圖形的開鄰域覆蓋 \(\overline\Omega\)。對閉包內每個點取一對同心球，小球含該點，大球的閉包落在某一個覆蓋成員中。由緊緻性，有限個小球就能覆蓋 \(\overline\Omega\)。對每一對球取非負光滑截斷函數 \(\psi_j\)，在小球上為正，支撐包含在大球內。這些函數的和在閉包及其某個開鄰域上為正，故可在該鄰域上令

\[
\chi_j=\frac{\psi_j}{\sum_k\psi_k}.
\]

每個 \(\chi_j\) 的支撐仍落在原來的覆蓋成員中，並且 \(\sum_j\chi_j=1\)。因此 \(F=\sum_j\chi_j F\) 是有限和。體積與邊界積分都對向量場線性，故只須對每個局部向量場證明公式 [\[3\]](#ref-3) [\[4\]](#ref-4)。

對支撐完全落在 \(\Omega\) 內的一項，以零延拓至包含 \(\Omega\) 的一個長方體。這個延拓在 \(\partial\Omega\) 附近為零。依 Fubini 定理，對每個 \(\partial_i F_i\) 先沿 \(x_i\) 積分，結果是長方體兩端的 \(F_i\) 值之差，兩端都為零。故體積積分和邊界通量都為零。以下用 \(F\) 記一個支撐在單片邊界附近的局部向量場 [\[3\]](#ref-3)。

### 在一片邊界圖形上計算

選取直角座標 \((x',t)\)，使邊界在此處為 \(t=g(x')\)，區域在其下方。令 \(D\) 為圖形的參數域，並令 \(a\) 為局部座標範圍的下端。局部向量場的支撐限制讓 \(F\) 在底面 \(t=a\) 與側邊附近為零。外法向量與面積元素的乘積如下 [\[2\]](#ref-2) [\[3\]](#ref-3)。

\[
\nu\,dS=(-\nabla g,\,1)\,dx'.
\]

對最後一個分量，沿 \(t\) 使用微積分基本定理，

\[
\begin{gathered}
\int_D\int_a^{g(x')}\partial_tF_n(x',t)\,dt\,dx'\\
=\int_D F_n(x',g(x'))\,dx'.
\end{gathered}
\]

右側是 \(F_n\nu_n\) 的邊界積分，底面項因 \(F_n(x',a)=0\) 消失 [\[3\]](#ref-3)。

對 \(i<n\)，對上限依 \(x'\) 變動的積分使用微分法則，

\[
\begin{gathered}
\partial_i\left(\int_a^{g(x')}F_i(x',t)\,dt\right)\\
=\int_a^{g(x')}\partial_i F_i(x',t)\,dt\\
\quad+F_i(x',g(x'))\,\partial_i g(x').
\end{gathered}
\]

括號內的函數在 \(D\) 的側邊附近為零。將左側對 \(D\) 積分，可在 \(D\) 外補零後沿 \(x_i\) 使用微積分基本定理，得到零。因此

\[
\begin{gathered}
\int_D\int_a^{g(x')}\partial_i F_i(x',t)\,dt\,dx'\\
=-\int_D F_i(x',g(x'))\,\partial_i g(x')\,dx'.
\end{gathered}
\]

右側正是 \(F_i\nu_i\) 在該圖形上的邊界積分 [\[3\]](#ref-3)。

現在對所有分量加總，便得到單片邊界附近的散度公式。再把單位分解中的內部項與各個邊界項加回去，就得到整個 \(\Omega\) 上的公式。將向量場取為 \(f e_i\)，得到逐座標的形式 [\[1\]](#ref-1) [\[3\]](#ref-3)。 \(\square\)

*Remark.* 立方體的角與稜需要採用適用於逐段光滑邊界的散度定理版本 [\[5\]](#ref-5)。

## References

1. <span id="ref-1"></span> Lawrence C. Evans, *Partial Differential Equations*, 1st ed., American Mathematical Society, 1998, §C.2, pp. 627–628.
2. <span id="ref-2"></span> Michael E. Taylor, *Introduction to Analysis in Several Variables: Advanced Calculus*, American Mathematical Society, 2020, [§4.4, The classical Gauss, Green, and Stokes formulas](https://mtaylor.web.unc.edu/wp-content/uploads/sites/16915/2018/04/analmv.pdf#page=190).
3. <span id="ref-3"></span> Ross Ogilvie, *Introduction into Partial Differential Equations*, University of Mannheim, 2023, [§2.5, Theorem 2.7](https://www.wim.uni-mannheim.de/media/Lehrstuehle/wim/schmidt/HWS2023/IntroPDE/introPDE-script-2023.pdf#page=31).
4. <span id="ref-4"></span> Ko Honda, *Differential Geometry Course Notes*, University of California, Los Angeles, [Proposition 20.7](https://www.math.ucla.edu/~honda/math225a/revised%20course%20notes.pdf#page=43).
5. <span id="ref-5"></span> John K. Hunter, *Notes on Partial Differential Equations*, University of California, Davis, 2014, [§1.12, Divergence theorem](https://www.math.ucdavis.edu/~hunter/pdes/pde_notes.pdf#page=23).
