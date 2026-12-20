---
title: "Green's First Identity"
prerequisites:
  - gauss-divergence-theorem
optional_prerequisites:
  - finite-perimeter-and-gauss-green
---

# Green's First Identity

## 1. Overview

格林第一恆等式（Green's first identity）是拉普拉斯算子的分部積分公式。對區域內的積分 \(\int_\Omega u\Delta v\,dV\)，它把 \(v\) 的二階導數改寫成兩個一階梯度的內積，並保留邊界上的法向通量項。

## 2. Prerequisites

## 3. Definitions

- \(\partial\Omega\) 是開集 \(\Omega\) 的邊界，\(\overline\Omega\) 是其閉包。\(C^k(\overline\Omega)\) 表示函數及其在 \(\Omega\) 內至多 \(k\) 階的偏導數都能連續延拓至邊界。
- \(\mathbf n\) 是邊界的外單位法向量。沿此外法向的導數記為 \(\partial_n v=\nabla v\cdot\mathbf n\)。\(dV\) 與 \(dS\) 分別是體積與邊界面積元素。

本文用 \(\Delta\) 表示拉普拉斯算子，也常記為 \(\nabla^2\)。

\[
\Delta v=\nabla\cdot\nabla v=\sum_{j=1}^n\frac{\partial^2v}{\partial x_j^2}.
\]

## 4. Assumptions

設 \(\Omega\subset\mathbb R^n\) 為有界開集，\(\partial\Omega\) 為 \(C^1\) 邊界，並取實值函數 \(u,v\in C^2(\overline\Omega)\) [\[1\]](#ref-1)。

上述是第 5 節古典版本的假設。散度定理也適用於某些逐段光滑的邊界，例如立方體的邊界 [\[1\]](#ref-1)。第 6 節另證明局部有限周長集合上的版本。

## 5. Main Results

**定理（格林第一恆等式）。** 在上述假設下，下列恆等式成立 [\[1\]](#ref-1)。

\[
\begin{aligned}
\int_\Omega u\Delta v\,dV
 &=\int_{\partial\Omega}u\,\partial_n v\,dS\\
 &\quad-\int_\Omega \nabla u\cdot\nabla v\,dV.
\end{aligned}
\]

取 \(u=v=w\) 時，梯度內積變成 \(|\nabla w|^2\)，得到能量形式 [\[1\]](#ref-1)。

\[
\begin{aligned}
\int_\Omega |\nabla w|^2\,dV
 &=\int_{\partial\Omega}w\,\partial_n w\,dS\\
 &\quad-\int_\Omega w\Delta w\,dV.
\end{aligned}
\]

## 6. Proofs and Derivations

**逐分量使用乘積法則。** 令 \(\mathbf F=u\nabla v\)，並以 \(\partial_j\) 表示對 \(x_j\) 的偏導數。第 \(j\) 個分量的導數如下 [\[2\]](#ref-2)。

\[
\partial_j(u\,\partial_j v)
=(\partial_j u)(\partial_j v)+u\,\partial_j^2 v.
\]

對 \(j=1,\ldots,n\) 加總，得到

\[
\nabla\cdot\mathbf F=\nabla u\cdot\nabla v+u\Delta v.
\]

**套用散度定理。** 將 \(\mathbf F\) 代入散度定理，得到下列等式 [\[1\]](#ref-1)。

\[
\int_\Omega\nabla\cdot\mathbf F\,dV
=\int_{\partial\Omega}\mathbf F\cdot\mathbf n\,dS.
\]

邊界上的 \(\mathbf F\cdot\mathbf n=u(\nabla v\cdot\mathbf n)=u\,\partial_n v\)，因此

\[
\begin{gathered}
\int_\Omega\bigl(\nabla u\cdot\nabla v+u\Delta v\bigr)\,dV\\
=\int_{\partial\Omega}u\,\partial_n v\,dS.
\end{gathered}
\]

**移項。** 將梯度內積的積分移到右側，即得第 5 節的形式。 \(\square\)

### 局部有限周長集合上的格林第一恆等式

**局部有限周長。** 設 \(E\subseteq\mathbb R^n\) 為 Lebesgue 可測集合。若存在向量值 Radon 測度 \(\mu_E\)，使每個 \(\mathbf F\in C_c^1(\mathbb R^n;\mathbb R^n)\) 都滿足

\[
\int_E \nabla\cdot\mathbf F\,dx
  =\int_{\mathbb R^n}\mathbf F\cdot d\mu_E,
\]

就稱 \(E\) 有局部有限周長。這裡 \(C_c^1\) 表示一階連續可微且具有緊支撐，\(\mu_E\) 的總變差 \(|\mu_E|\) 在每個緊集上有限。若 \(|\mu_E|(\mathbb R^n)<\infty\)，則稱 \(E\) 有有限周長 [\[3\]](#ref-3)。

**約化邊界與外法向量。** 在 \(|\mu_E|\) 的支撐上，令 \(B_r(x)\) 為以 \(x\) 為中心、半徑為 \(r\) 的球。若下列極限存在且長度為 \(1\)，則 \(x\) 屬於約化邊界 \(\partial^*E\)，極限值就是該點的測度論外單位法向量 [\[3\]](#ref-3)。

\[
\nu_E(x)=\lim_{r\downarrow0}\frac{\mu_E(B_r(x))}{|\mu_E|(B_r(x))}.
\]

**定理。** 設 \(E\) 有局部有限周長，且 \(u\in C_c^1(\mathbb R^n)\)、\(v\in C^2(\mathbb R^n)\)。下式成立，其中 \(\mathcal H^{n-1}\) 是 \((n-1)\) 維 Hausdorff 測度，在光滑曲面上給出通常的面積測度。

\[
\begin{gathered}
\int_E u\Delta v\,dx\\
=\int_{\partial^*E}u\,(\nabla v\cdot\nu_E)\,d\mathcal H^{n-1}\\
-\int_E\nabla u\cdot\nabla v\,dx.
\end{gathered}
\]

**證明。** De Giorgi 的結構定理給出 \(\mu_E=\nu_E\,\mathcal H^{n-1}\lfloor\partial^*E\)。此處 \(\lfloor\partial^*E\) 表示將測度限制在約化邊界上。將這個表示式代入局部有限周長的定義，即得 Gauss–Green 公式 [\[3\]](#ref-3)。周長測度的表示如何得出，見 [Sets of Locally Finite Perimeter and the Gauss–Green Theorem](finite-perimeter-and-gauss-green.md)。

\[
\int_E \nabla\cdot\mathbf F\,dx
=\int_{\partial^*E}\mathbf F\cdot\nu_E\,d\mathcal H^{n-1}.
\]

取 \(\mathbf F=u\nabla v\)。因為 \(u\) 和 \(\nabla v\) 都一階連續可微，且 \(u\) 有緊支撐，所以 \(\mathbf F\) 符合 Gauss–Green 公式的假設。再用本節前面逐分量證明的乘積法則，得到

\[
\begin{gathered}
\int_E\bigl(\nabla u\cdot\nabla v+u\Delta v\bigr)\,dx\\
=\int_{\partial^*E}u\,(\nabla v\cdot\nu_E)\,d\mathcal H^{n-1}.
\end{gathered}
\]

兩個體積積分的被積函數都在 \(u\) 的緊支撐外為零。邊界積分也只涉及同一緊集，而其約化邊界面積由 \(|\mu_E|\) 控制，因此三個積分皆有限。將梯度內積項移到右側，即得所述恆等式。 \(\square\)

**有界集合上的用法。** 若 \(E\) 有界，且 \(u\in C^1(U)\)、\(v\in C^2(U)\) 定義於包含 \(\overline E\) 的開集 \(U\)，即可直接使用同一公式。由 \(\overline E\) 的緊緻性，可取一個在 \(\overline E\) 的鄰域上恆等於 \(1\) 的光滑截斷函數 \(\eta\in C_c^\infty(U)\)。將 \(\eta u\)、\(\eta v\) 在 \(U\) 外延拓為零，便可套用上面的定理。因為 \(\mu_E\) 在 \(\overline E\) 外為零，\(\partial^*E\) 包含在 \(\overline E\) 中。兩個延拓函數在所有積分用到的點都和原函數及其導數一致，故積分相同。當 \(E\) 是有界 \(C^1\) 開集時，邊界積分回到通常的外法向通量 [\[3\]](#ref-3)。

**幾何條件的範圍。** 若要求所有上述 \(u,v\) 的邊界項都能以同一個局部有限的向量值 Radon 測度 \(\mu\) 寫成 \(\int u\nabla v\cdot d\mu\)，局部有限周長也是必要條件。對任意 \(u\in C_c^1(\mathbb R^n)\)，取 \(v(x)=x_j\)，則 \(\Delta v=0\) 且 \(\nabla v\) 是第 \(j\) 個座標方向的單位向量。恆等式因此給出 \(\int_E\partial_j u\,dx=\int u\,d\mu_j\)。對每個 \(j\) 分別取 \(u=F_j\) 再加總，就得到定義中的 \(\int_E\nabla\cdot\mathbf F\,dx=\int\mathbf F\cdot d\mu\)。另一方向已由定理證明 [\[3\]](#ref-3)。

## 7. Physical Interpretation

在靜電學中，若 \(v\) 表示電位，電場為 \(\mathbf E=-\nabla v\)，所以 \(\partial_n v\) 是外向電場分量的負值。第一恆等式的邊界項含有這個法向分量，並由 \(u\) 加權。這使電位的邊界值與它的法向導數都出現在同一個積分關係中 [\[1\]](#ref-1)。

## 8. Applications

- **Dirichlet 問題的唯一性。** 若兩個解具有相同源項和相同邊界值，則其差 \(w\) 滿足 \(\Delta w=0\) 且 \(w|_{\partial\Omega}=0\)，因此能量形式右側的兩項都消失，得到 \(\int_\Omega |\nabla w|^2\,dV=0\)，因而 \(\nabla w=0\)。在連通區域上，\(\nabla w=0\) 使 \(w\) 為常數，零邊界值再使這個常數為零 [\[1\]](#ref-1)。可接著閱讀 [Uniqueness of the Dirichlet Boundary-Value Problem](uniqueness-of-dirichlet-problem.md)。
- **格林第二恆等式。** 將第一恆等式分別用於 \((u,v)\) 與 \((v,u)\)，兩式相減後梯度內積項抵消，留下兩個拉普拉斯項與對應的邊界項 [\[1\]](#ref-1)。可接著閱讀 [Green's Second Identity](greens-second-identity.md)。
- **Dirichlet 原理。** 在固定邊界值的 Laplace 問題中，可用第一恆等式證明調和解使 Dirichlet 能量最小 [\[2\]](#ref-2)。

## References

1. <span id="ref-1"></span> J. K. Hunter, *Notes on Partial Differential Equations*, University of California, Davis, 2014, §§1.12, 2.5, 2.6.2, pp. 17–18, 32, 34. [PDF](https://www.math.ucdavis.edu/~hunter/pdes/pde_notes.pdf#page=38)
2. <span id="ref-2"></span> D. Rule, *Partial Differential Equations (TATA27)*, 2019, §§5.4.1, 5.4.3, pp. 15–17. [PDF](https://users.mai.liu.se/davru72/documents/notes_pdes.pdf#page=15)
3. <span id="ref-3"></span> F. Maggi, *Sets of Finite Perimeter and Geometric Variational Problems: An Introduction to Geometric Measure Theory*, Cambridge University Press, 2012, Part II, pp. 117–120, and Ch. 15. [PDF 節錄](https://cvgmt.sns.it/media/doc/paper/1880/Maggi_extract.pdf#page=14)
