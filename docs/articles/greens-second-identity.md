---
title: "Green's Second Identity"
prerequisites:
  - greens-first-identity
optional_prerequisites:
  - finite-perimeter-and-gauss-green
---

# Green's Second Identity

## 1. Overview

格林第二恆等式（Green's second identity）比較兩個體積積分 \(\int_\Omega u\Delta v\,dV\) 和 \(\int_\Omega v\Delta u\,dV\)。把格林第一恆等式中的 \(u\) 與 \(v\) 交換再相減，兩個梯度的內積會抵消。剩下的邊界項決定這兩個體積積分何時相等 [\[1\]](#ref-1)。

## 2. Prerequisites

## 3. Definitions

沿用 [Green's First Identity](greens-first-identity.md) 的記號。\(\Delta v=\sum_{j=1}^n\partial_j^2v\) 是拉普拉斯算子作用在 \(v\) 上的結果。\(\mathbf n\) 是 \(\partial\Omega\) 上的外單位法向量，\(\partial_n v=\nabla v\cdot\mathbf n\) 是外法向導數。\(dV\) 與 \(dS\) 分別表示體積和邊界面積元素。

**齊次邊界條件。** 對函數 \(w\)，齊次 Dirichlet 條件指 \(w=0\) 在 \(\partial\Omega\) 上成立，齊次 Neumann 條件則指 \(\partial_n w=0\) 在 \(\partial\Omega\) 上成立。

## 4. Assumptions

古典版本取有界開集 \(\Omega\subset\mathbb R^n\)，其邊界為 \(C^1\)，且 \(u,v\in C^2(\overline\Omega)\) 為實值函數。這裡 \(C^2(\overline\Omega)\) 表示函數及其在 \(\Omega\) 內至多二階的偏導數都能連續延拓至閉包。兩個函數都以二階導數出現在體積積分中 [\[1\]](#ref-1)。

## 5. Main Results

**定理（格林第二恆等式）。** 在第 4 節的假設下，下式成立 [\[1\]](#ref-1)。

\[
\begin{gathered}
\int_\Omega (u\Delta v-v\Delta u)\,dV\\
=\int_{\partial\Omega}(u\,\partial_n v-v\,\partial_n u)\,dS.
\end{gathered}
\]

**推論（齊次邊界條件下的對稱性）。** 若 \(u,v\) 都滿足齊次 Dirichlet 條件，邊界上兩項中的函數值都為零。若兩者都滿足齊次 Neumann 條件，兩項中的外法向導數都為零。兩種情形均有 [\[1\]](#ref-1)

\[
\int_\Omega u(-\Delta v)\,dV=\int_\Omega v(-\Delta u)\,dV.
\]

## 6. Proofs and Derivations

### 古典版本

*Proof.* 把第一恆等式依序用於 \((u,v)\) 和 \((v,u)\)，得到 [\[1\]](#ref-1)

\[
\begin{gathered}
\int_\Omega \bigl(u\Delta v+\nabla u\cdot\nabla v\bigr)\,dV\\
 =\int_{\partial\Omega}u\,\partial_n v\,dS,\\[6pt]
\int_\Omega \bigl(v\Delta u+\nabla v\cdot\nabla u\bigr)\,dV\\
 =\int_{\partial\Omega}v\,\partial_n u\,dS.
\end{gathered}
\]

兩式中的梯度內積相同，因為 \(\nabla u\cdot\nabla v=\nabla v\cdot\nabla u\)。以第一式減去第二式，體積積分只留下 \(u\Delta v-v\Delta u\)，邊界積分則留下 \(u\,\partial_n v-v\,\partial_n u\)，即得定理。 \(\square\)

### 局部有限周長集合上的版本

設 \(E\subseteq\mathbb R^n\) 為局部有限周長集合，且 \(n\ge 2\)。用 \(\partial^*E\) 表示約化邊界，\(\nu_E\) 表示其測度論外單位法向量，\(\mathcal H^{n-1}\) 表示 \((n-1)\) 維 Hausdorff 測度。這些量的定義與邊界積分公式見 [Sets of Locally Finite Perimeter and the Gauss–Green Theorem](finite-perimeter-and-gauss-green.md)。

**定理。** 設 \(u,v\in C^2(\mathbb R^n)\) 為實值函數，且 \(\mathbf F=u\nabla v-v\nabla u\) 有緊支撐。例如只要 \(u,v\) 其中之一有緊支撐，\(\mathbf F\) 就符合這個條件。此時

\[
\begin{gathered}
\int_E(u\Delta v-v\Delta u)\,dx\\
 =\int_{\partial^*E}(u\nabla v-v\nabla u)\cdot\nu_E\,d\mathcal H^{n-1}.
\end{gathered}
\]

*Proof.* 向量場 \(\mathbf F\) 一階連續可微。乘積法則給出 \(\nabla\cdot(u\nabla v)=\nabla u\cdot\nabla v+u\Delta v\)，互換 \(u,v\) 後相減，便得到 \(\nabla\cdot\mathbf F=u\Delta v-v\Delta u\) [\[2\]](#ref-2)。套用局部有限周長集合上的 Gauss–Green 公式，\(\int_E\nabla\cdot\mathbf F\,dx\) 就等於上式的邊界積分 [\[3\]](#ref-3)。\(\nabla\cdot\mathbf F\) 在 \(\mathbf F\) 的支撐外為零，且該支撐的周長測度有限，所以兩個積分都絕對收斂。 \(\square\)

若 \(E\) 有界，只要 \(u,v\) 在包含 \(\overline E\) 的開鄰域上是 \(C^2\)，就可以使用同一公式。取一個支撐在該開鄰域內、且在 \(\overline E\) 附近等於 \(1\) 的光滑截斷函數，乘到 \(\mathbf F\) 上，再以零延拓到全空間。所得向量場屬於 \(C_c^1\)。因為 \(E\) 與 \(\partial^*E\) 都包含在 \(\overline E\) 中，截斷後的向量場及其散度在兩個積分的區域上均等於原式 [\[3\]](#ref-3)。

## 7. Physical Interpretation

考慮同一靜電區域 \(\Omega\subset\mathbb R^3\) 內的兩組電荷密度 \(\rho_1,\rho_2\) 與相應的電位 \(\Phi_1,\Phi_2\)。假設電位符合第 4 節的正則性，且在真空中滿足 Poisson 方程 \(-\Delta\Phi_i=\rho_i/\varepsilon_0\)。把 \(u=\Phi_1\)、\(v=\Phi_2\) 代入格林第二恆等式，再用 Poisson 方程消去兩個拉普拉斯項，便得到 [\[4\]](#ref-4)

\[
\begin{gathered}
\int_\Omega (\rho_1\Phi_2-\rho_2\Phi_1)\,dV\\
=\varepsilon_0\int_{\partial\Omega}
     (\Phi_1\,\partial_n\Phi_2-\Phi_2\,\partial_n\Phi_1)\,dS.
\end{gathered}
\]

若兩組電位在整個邊界都為零，例如同一個完全接地的導體腔，右側消失。於是 \(\int_\Omega\rho_1\Phi_2\,dV=\int_\Omega\rho_2\Phi_1\,dV\)。也就是說，交換體積電荷與用來對它加權的電位所屬的兩組配置，積分值相同 [\[4\]](#ref-4)。

## 8. Applications

**Poisson 方程的格林函數。** 為得到電位的積分表現式，先挖去基本解奇異點附近的小球，在剩餘的區域對電位與基本解使用第二恆等式，再讓球的半徑趨近零。Dirichlet 格林函數的對稱性可以用同樣的做法證明，此時對應於兩個不同奇異點各挖去一個小球。表現式與邊界條件的用法見 [Green's Functions for Poisson's Equation](greens-functions-for-poissons-equation.md) [\[1\]](#ref-1)。

**不同特徵值所對應的特徵函數正交。** 設 \(u_1,u_2\) 是滿足第 4 節正則性的非零函數，\(-\Delta u_i=\lambda_i u_i\)，且兩者都滿足齊次 Dirichlet 條件。把特徵值方程代入第 5 節的對稱性公式，得到 [\[5\]](#ref-5)

\[
(\lambda_2-\lambda_1)\int_\Omega u_1u_2\,dV=0.
\]

當 \(\lambda_1\ne\lambda_2\) 時，\(\int_\Omega u_1u_2\,dV=0\)，這正是兩個實值特徵函數在體積積分內積下正交的含義。

## References

1. <span id="ref-1"></span> L. C. Evans, *Partial Differential Equations*, American Mathematical Society, 1998, Appendix C.2, Theorem 3(ii)–(iii), pp. 627–628, and §2.2.4, Theorems 12–13, pp. 33–36.
2. <span id="ref-2"></span> J. K. Hunter, *Notes on Partial Differential Equations*, University of California, Davis, 2014, §2.5, Theorem 2.23, Eq. (2.11), p. 32. [PDF](https://www.math.ucdavis.edu/~hunter/pdes/pde_notes.pdf#page=38)
3. <span id="ref-3"></span> F. Maggi, *Sets of Finite Perimeter and Geometric Variational Problems: An Introduction to Geometric Measure Theory*, Cambridge University Press, 2012, Propositions 12.1 and 12.19, Theorem 15.9, and Corollary 16.1, pp. 122–123, 127, 170, 183–184. [第 15 章](https://doi.org/10.1017/CBO9781139108133.019) · [第 16 章](https://doi.org/10.1017/CBO9781139108133.020)
4. <span id="ref-4"></span> B. T. Tóth, “Efficient Method for Computing Capacitance Changes between Electrodes due to Foreign Objects in Capacitive WPT Systems,” *Periodica Polytechnica Electrical Engineering and Computer Science*, 66(3), 265–269, 2022, §2.2, Eqs. (3)–(6). [DOI](https://doi.org/10.3311/PPee.19551)
5. <span id="ref-5"></span> M. Pernarowski, *Eigenfunctions of the Laplacian*, Math 450 lecture notes, Montana State University, p. 2. [PDF](https://math.montana.edu/pernarow/m450/Notes/PDE_Series_Solns.pdf#page=2)
