---
title: "Uniqueness of the Dirichlet Boundary-Value Problem"
prerequisites:
  - greens-first-identity
optional_prerequisites:
  - weak-maximum-principle-and-sobolev-spaces
---

# Uniqueness of the Dirichlet Boundary-Value Problem

## 1. Overview

給定 Poisson 方程的源項和整個邊界上的函數值，兩個候選解的差必定在區域內滿足 Laplace 方程，且在邊界上為零。有界開集上的極大值原理可用來證明，這個差在內部也處處為零。若邊界與函數都更光滑，也可以用格林第一恆等式的能量形式證明 [\[1\]](#ref-1) [\[2\]](#ref-2)。

## 2. Prerequisites

## 3. Definitions

設 \(\Omega\subset\mathbb R^n\) 為非空開集，\(\overline\Omega\) 是其閉包，\(\partial\Omega\) 是其邊界。Poisson 方程的 **Dirichlet 邊界值問題**是給定源項 \(f\) 與邊界值 \(g\)，找實值函數 \(u\in C^2(\Omega)\cap C(\overline\Omega)\) 使 [\[1\]](#ref-1)

\[
\begin{cases}
-\Delta u=f & \text{在 }\Omega,\\
u=g & \text{在 }\partial\Omega.
\end{cases}
\]

此處 \(\Delta=\sum_{j=1}^n\partial_j^2\) 為拉普拉斯算子。\(f=0\) 時方程成為 Laplace 方程，滿足它的函數稱為調和函數。\(g=0\) 稱為齊次 Dirichlet 邊界條件。若改為指定外法向導數 \(\partial_n u=\nabla u\cdot\mathbf n\)，則稱為 Neumann 邊界條件。

## 4. Assumptions

主定理取 \(\Omega\) 為有界開集，給定相同的 \(f\in C(\Omega)\) 與 \(g\in C(\partial\Omega)\)，並在 \(C^2(\Omega)\cap C(\overline\Omega)\) 中比較候選解。這個版本允許不連通的開集和非光滑邊界 [\[1\]](#ref-1) [\[3\]](#ref-3)。

格林第一恆等式的證明另取 \(C^1\) 邊界，且候選解屬於 \(C^2(\overline\Omega)\)，使公式中的外法向導數與邊界積分可以直接使用 [\[2\]](#ref-2)。

## 5. Main Results

**定理（有界開集上的 Dirichlet 唯一性）。** 在第 4 節的主定理假設下，至多有一個古典解 [\[1\]](#ref-1) [\[3\]](#ref-3)。

**推論（同一 Neumann 資料下的解之差）。** 在能量證明的假設下，若兩個解有相同的源項與相同的外法向導數，它們的差在每個連通分支上為常數。當 \(\Omega\) 連通時，兩解整體只可能相差一個常數 [\[2\]](#ref-2)。

## 6. Proofs and Derivations

### 有界開集上的證明

*Proof.* 假設 \(u_1,u_2\) 滿足相同的 Poisson 方程及 Dirichlet 條件。令 \(w=u_1-u_2\)。相減後 \(\Delta w=0\) 於 \(\Omega\)，而 \(w=0\) 於 \(\partial\Omega\)。以下用弱極大值原理的擾動證明處理 \(w\) [\[1\]](#ref-1) [\[3\]](#ref-3)。

取 \(R>0\) 使 \(\overline\Omega\subset B_R(0)\)。對任意 \(\varepsilon>0\)，令 \(w_\varepsilon(x)=w(x)+\varepsilon|x|^2\)。它在緊緻的 \(\overline\Omega\) 上達到最大值。若最大值在內點，沿每一座標方向的二階偏導數均不大於零，因此該點的 \(\Delta w_\varepsilon\le 0\)。可是 \(\Delta w_\varepsilon=2n\varepsilon>0\) 在整個 \(\Omega\) 成立。因此最大值在邊界，而 \(w=0\) 給出

\[
\begin{aligned}
w(x)&\le w_\varepsilon(x)\\
    &\le \max_{\partial\Omega}w_\varepsilon\le\varepsilon R^2
       \qquad (x\in\Omega).
\end{aligned}
\]

令 \(\varepsilon\downarrow0\)，得 \(w\le 0\)。將相同論證用於 \(-w\)，得 \(w\ge 0\)。於是 \(w=0\)，兩個候選解相同。這個論證只用到閉包的緊緻性、區域內的二階偏導數和邊界上的函數值 [\[3\]](#ref-3)。 \(\square\)

### 光滑情形的能量證明與 Neumann 推論

*Proof.* 同樣取 \(w=u_1-u_2\)，有 \(\Delta w=0\)。在 [Green's First Identity](greens-first-identity.md) 中令兩個函數都等於 \(w\)，得到 [\[2\]](#ref-2)

\[
\begin{aligned}
\int_\Omega|\nabla w|^2\,dV
 &=\int_{\partial\Omega}w\,\partial_n w\,dS\\
 &\quad-\int_\Omega w\Delta w\,dV.
\end{aligned}
\]

對 Dirichlet 資料，\(w=0\) 使邊界積分為零。對相同的 Neumann 資料，\(\partial_n w=0\) 也使邊界積分為零。體積積分因 \(\Delta w=0\) 而消失。因此 \(\int_\Omega|\nabla w|^2\,dV=0\)。若某一點的 \(|\nabla w|^2\) 為正，連續性會使它在該點附近的一個小球內有正下界，積分便會大於零。故 \(\nabla w=0\) 在 \(\Omega\) 各點成立 [\[2\]](#ref-2)。

[歐氏空間的拓撲](rn-topology.md)給出連通開集的折線連通性。沿連通分支內任一條折線積分 \(\nabla w\)，便知端點的 \(w\) 值相等，所以每個分支上的 \(w\) 都是常數。每個非空有界分支都有邊界，且其邊界落在 \(\partial\Omega\)。若分支的某個邊界點位於 \(\Omega\) 內，該點就有一個包含於 \(\Omega\) 的小球與分支相交。這個球連通，因而屬於同一分支，使該點成為分支的內點，與它位於邊界矛盾。Dirichlet 情形下，沿分支內的點趨近該分支的任一邊界點，連續性使分支上的常數等於邊界值 \(0\)。Neumann 情形則得到每個分支各自的常數 [\[2\]](#ref-2)。 \(\square\)

### 無界區域與無窮遠條件

在三維單位球的外部，\(w(x)=1-|x|^{-1}\) 與零函數都調和，且在 \(|x|=1\) 上都為零。兩者都有界，但 \(w(x)\to 1\)，零函數的極限為零。這個反例說明，只給外部區域有限邊界的電位，連要求解有界也可能有多個解 [\[4\]](#ref-4)。

**定理。** 設 \(\Omega\) 為無界開集。若兩個古典解具有相同的源項與 Dirichlet 資料，且它們的差 \(w(x)\to0\) 當 \(|x|\to\infty\)、\(x\in\Omega\)，則兩個解相同。兩解都趨近同一個指定常數是滿足此條件的一種方式 [\[5\]](#ref-5)。

*Proof.* 固定 \(x\in\Omega\) 及 \(\varepsilon>0\)。由無窮遠條件，可取 \(R>|x|\) 足夠大，使 \(|w|\le\varepsilon\) 在 \(\overline\Omega\) 與半徑 \(R\) 的球面交會處成立。原先在 \(\Omega\) 內得到的界，會由連續性延伸到其閉包上的這些點。令 \(\Omega_R=\Omega\cap B_R(0)\)。\(\partial\Omega_R\) 的點要麼在原邊界上，此時 \(w=0\)，要麼在半徑 \(R\) 的球面上，此時 \(|w|\le\varepsilon\)。在有界開集 \(\Omega_R\) 對 \(w\) 與 \(-w\) 使用弱極大值原理，得 \(|w(x)|\le\varepsilon\)。由於 \(\varepsilon\) 任意，故 \(w(x)=0\) [\[5\]](#ref-5)。 \(\square\)

### Sobolev 空間中的弱解唯一性

設 \(\Omega\) 有界，\(f\in L^2(\Omega)\)。用 \(H^1(\Omega)\) 表示函數及其一階弱導數皆平方可積的空間，\(H_0^1(\Omega)\) 是光滑緊支撐函數在 \(H^1\) 範數下的閉包。給定一個固定的 \(G\in H^1(\Omega)\) 代表邊界資料。弱解須滿足 \(u-G\in H_0^1(\Omega)\) 且 [\[2\]](#ref-2)

\[
\begin{aligned}
\int_\Omega\nabla u\cdot\nabla\varphi\,dx
 &=\int_\Omega f\varphi\,dx,\\
 &\hphantom{=} \varphi\in H_0^1(\Omega).
\end{aligned}
\]

*Proof.* 若 \(u_1,u_2\) 對同一個 \(G\) 與 \(f\) 滿足上述條件，則 \(w=u_1-u_2\in H_0^1(\Omega)\)。將兩式相減後取 \(\varphi=w\)，得到 \(\int_\Omega|\nabla w|^2\,dx=0\)。有界開集上的 Poincaré 不等式給出 \(\|w\|_{L^2(\Omega)}\le C_\Omega\|\nabla w\|_{L^2(\Omega)}=0\)，所以兩解幾乎處處相等 [\[2\]](#ref-2)。 \(\square\)

## 7. Physical Interpretation

在靜電學中，\(-\Delta\Phi=\rho/\varepsilon_0\)，電場為 \(\mathbf E=-\nabla\Phi\)。給定體積電荷密度 \(\rho\) 以及整個邊界的電位後，若古典解存在，電位與電場就由這些資料唯一決定 [\[6\]](#ref-6)。

例如，若封閉的導體空腔內沒有電荷，腔壁電位為同一常數 \(V_0\)，則 \(\Phi\equiv V_0\) 滿足腔內的 Laplace 方程及邊界條件。由唯一性，整個空腔的電位都等於 \(V_0\)，因此 \(\mathbf E=0\) [\[6\]](#ref-6)。

## 8. Applications

- **鏡像法。** 以接地平面與上方的點電荷為例，候選電位須滿足平面上的零電位、無窮遠處的衰減，以及實際電荷位置的庫侖奇異項。比較兩個候選電位時，若其餘部分在電荷位置附近都是調和函數，扣掉共同的奇異項後，兩者的差就在整個上半空間調和。此時無界版本保證兩者相等 [\[6\]](#ref-6)。
- **分離變數法。** 驗證求得的級數和滿足方程、邊界值及相應的正則性後，唯一性定理確定它就是該問題的解。若在無界區域求解，還要驗證指定的無窮遠條件 [\[6\]](#ref-6)。
- **Dirichlet 格林函數。** 固定源點後，若兩個格林函數具有相同的基本解奇異項，且其調和修正都滿足相同邊界值，兩個修正在有界開集上必定相同。可接著閱讀 [Green's Functions for Poisson's Equation](greens-functions-for-poissons-equation.md) [\[1\]](#ref-1)。

## References

1. <span id="ref-1"></span> L. C. Evans, *Partial Differential Equations*, American Mathematical Society, 1998, §2.2.3, Theorems 4–5, pp. 27–28, and §2.2.4, pp. 33–36.
2. <span id="ref-2"></span> J. K. Hunter, *Notes on Partial Differential Equations*, University of California, Davis, 2014, §2.5, Theorem 2.24, p. 32, and §§4.2, 4.4–4.5, Definition 4.2, Poincaré inequality (4.11), and Theorem 4.11. [古典能量證明](https://www.math.ucdavis.edu/~hunter/pdes/pde_notes.pdf#page=38) · [弱解](https://www.math.ucdavis.edu/~hunter/pdes/ch4.pdf)
3. <span id="ref-3"></span> D. Rule, *Partial Differential Equations (TATA27)*, 2019, §§5.1–5.2, pp. 10–12. [PDF](https://users.mai.liu.se/davru72/documents/notes_pdes.pdf#page=10)
4. <span id="ref-4"></span> S. Axler, P. Bourdon, and W. Ramey, *Harmonic Function Theory*, 2nd ed., Springer, 2001, Ch. 4, remark following Theorem 4.11, p. 66. [作者公開 PDF](https://www.axler.net/HFT.pdf#page=72)
5. <span id="ref-5"></span> University of Toronto, *Lecture 26. Potential Theory and Around*, Theorem 5. [無界區域的唯一性證明](https://www.math.utoronto.ca/courses/mat394h1/20139/L26.html)
6. <span id="ref-6"></span> R. Fitzpatrick, *Classical Electromagnetism*, University of Texas at Austin lecture notes, §§5.8, 5.10, 5.12. [PDF](https://www.physics.ntua.gr/konstant/ph03/doc/Fitzpatrick.R.%40.Classical.Electromagnetism.pdf#page=172)
