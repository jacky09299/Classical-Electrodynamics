---
title: "Sets of Locally Finite Perimeter and the Gauss–Green Theorem"
prerequisites:
  - gauss-divergence-theorem
  - radon-and-hausdorff-measures
  - rectifiable-sets-and-blow-ups
  - finite-perimeter-compactness
---

# Sets of Locally Finite Perimeter and the Gauss–Green Theorem

## 1. Overview

古典散度定理以邊界面積與外法向量計算通量。若集合有稜角，甚至拓撲邊界無法視為光滑曲面，可以先從體積積分 \(\int_E\nabla\cdot\mathbf F\,dx\) 定出通量測度，再問這個測度能否寫成某個邊界上的面積積分。對局部有限周長集合，積分所在的集合稱為**約化邊界**，其外法向量由通量測度在小球中的極限給出 [\[1\]](#ref-1)。

## 2. Prerequisites

## 3. Definitions

**局部有限周長。** 對 Lebesgue 可測集合 \(E\subseteq\mathbb R^n\) 及開集 \(A\subseteq\mathbb R^n\)，令 [\[1\]](#ref-1)

\[
P(E;A)=\sup_{\substack{\mathbf F\in C_c^1(A;\mathbb R^n)\\
                       \|\mathbf F\|_\infty\le1}}
\int_E\nabla\cdot\mathbf F\,dx.
\]

這裡的測試向量場一階連續可微，且支撐為 \(A\) 內的緊集。積分時將它在 \(A\) 外視為零。若每個有界開集 \(A\) 都有 \(P(E;A)<\infty\)，稱 \(E\) 有**局部有限周長**。若 \(P(E;\mathbb R^n)<\infty\)，稱 \(E\) 有**有限周長**，並寫 \(P(E)=P(E;\mathbb R^n)\)。

**Gauss–Green 測度。** 局部有限周長等價於存在唯一的向量值 Radon 測度 \(\mu_E\)，使每個 \(\mathbf F\in C_c^1(\mathbb R^n;\mathbb R^n)\) 都滿足 [\[1\]](#ref-1)

\[
\int_E\nabla\cdot\mathbf F\,dx
=\int_{\mathbb R^n}\mathbf F\cdot d\mu_E.
\]

採此符號約定時，正通量對應外法向。\(|\mu_E|\) 是 \(\mu_E\) 的總變差測度，且 \(P(E;A)=|\mu_E|(A)\)。公式中的 \(dx\) 是 Lebesgue 體積測度。

**約化邊界與外法向。** 以 \(B(x,r)\) 表示中心在 \(x\)、半徑為 \(r\) 的開球。約化邊界 \(\partial^*E\) 由 \(\operatorname{supp}|\mu_E|\) 中使下列極限存在且長度為 \(1\) 的點組成。極限向量 \(\nu_E(x)\) 稱為測度論外單位法向量 [\[1\]](#ref-1)。

\[
\nu_E(x)=\lim_{r\downarrow 0}
\frac{\mu_E(B(x,r))}{|\mu_E|(B(x,r))}.
\]

支撐上的每個點在任意小的球內都有正的周長測度，因此分母為正。這個比值可看作球內外法向量依周長測度加權的平均。它的極限長度為 \(1\)，表示在越來越小的尺度下，通量方向越來越一致。

## 4. Assumptions

設 \(n\ge 2\)，\(E\subseteq\mathbb R^n\) 為 Lebesgue 可測且有局部有限周長的集合，\(\mathbf F\in C_c^1(\mathbb R^n;\mathbb R^n)\)。\(E\) 可以無界。由於 \(\mathbf F\) 有緊支撐，積分只涉及有限體積與有限周長的部分。

用 \(\mathcal H^{n-1}\) 表示 \((n-1)\) 維 Hausdorff 測度。它在 \((n-1)\) 維平面上與平面面積一致。符號 \(\lambda\lfloor S\) 表示把測度 \(\lambda\) 限制在集合 \(S\) 上。

## 5. Main Results

**定理（Gauss–Green 公式）。** 在上述假設下，周長測度就是約化邊界上的面積測度，向量值通量測度則由外單位法向量加權而得 [\[1\]](#ref-1)。

\[
\begin{aligned}
|\mu_E|&=\mathcal H^{n-1}\lfloor\partial^*E,\\
\mu_E&=\nu_E\,\mathcal H^{n-1}\lfloor\partial^*E.
\end{aligned}
\]

因此

\[
\int_E\nabla\cdot\mathbf F\,dx
 =\int_{\partial^*E}\mathbf F\cdot\nu_E\,d\mathcal H^{n-1}.
\]

若 \(E\) 是具有 \(C^1\) 邊界的開集，\(\partial^*E=\partial E\)，\(\nu_E\) 就是古典的外單位法向量。由此回到 [Gauss Divergence Theorem](gauss-divergence-theorem.md) 中的邊界積分 [\[1\]](#ref-1)。

## 6. Proofs and Derivations

### 從體積積分得到周長測度

*Proof.* 令 \(L(\mathbf F)=\int_E\nabla\cdot\mathbf F\,dx\)。若 \(\mathbf F\) 支撐於有界開集 \(A\) 內，將非零的 \(\mathbf F\) 除以其最大長度，並對 \(-\mathbf F\) 使用相同估計，可得 \(|L(\mathbf F)|\le P(E;A)\|\mathbf F\|_\infty\)。這個估計讓 \(L\) 以一致近似延拓到緊支撐的連續向量場。對每個這樣的向量場，選一個含其支撐的有界開集，並在該開集內取光滑近似。同一個估計保證極限存在，且與近似選擇無關 [\[1\]](#ref-1)。

向量值的 Riesz 表示定理給出唯一的向量值 Radon 測度 \(\mu_E\) 表示 \(L\)。反過來，若 \(\mu_E\) 存在，定義中的每個測試向量場都滿足

\[
\left|\int_E\nabla\cdot\mathbf F\,dx\right|
 \le \|\mathbf F\|_\infty\,|\mu_E|(A).
\]

取上確界得 \(P(E;A)\le |\mu_E|(A)\)。由總變差的連續測試場表示式，\(|\mu_E|(A)\) 等於 \(\int\mathbf F\cdot d\mu_E\) 在 \(A\) 內緊支撐且 \(\|\mathbf F\|_\infty\le 1\) 的連續向量場上的上確界。以非負、積分為 \(1\) 的光滑函數作卷積，可在保持這個上界和支撐於 \(A\) 內的條件下作一致近似，所以上確界也等於 \(P(E;A)\) [\[1\]](#ref-1)。 \(\square\)

### 將通量測度分解為大小與方向

*Proof.* 向量值測度的極分解給出 \(\mu_E=g\,|\mu_E|\)，其中 \(|g|=1\) 對 \(|\mu_E|\) 幾乎處處成立。Lebesgue–Besicovitch 微分定理表明，\(g\) 在球上的 \(|\mu_E|\) 平均值對 \(|\mu_E|\) 幾乎處處收斂到 \(g(x)\)。因此幾乎每個周長測度所見的點都符合約化邊界的定義，而且該點的 \(g(x)\) 等於 \(\nu_E(x)\)。由此得到

\[
\begin{aligned}
\mu_E&=\nu_E\,|\mu_E|\lfloor\partial^*E,\\
|\mu_E|(\mathbb R^n\setminus\partial^*E)&=0.
\end{aligned}
\]

至此已確定通量方向。接下來要確定的是 \(|\mu_E|\) 在約化邊界上等於哪一種面積測度 [\[1\]](#ref-1)。 \(\square\)

### 在約化邊界上放大集合與測度

令 \(x\in\partial^*E\)，設 \(\nu=\nu_E(x)\)、\(\Phi_{x,r}(y)=(y-x)/r\)，並寫 \(E_{x,r}=\Phi_{x,r}(E)\)。目標是證明 \(E_{x,r}\) 在每個有界球內以指示函數的 \(L^1\) 距離收斂到半空間 \(H=\{z:z\cdot\nu<0\}\)，且放大後的周長測度收斂到 \(\partial H\) 上的面積測度。以下是局部放大定理的證明 [\[1\]](#ref-1)。

*Proof.* **控制小球內的周長。** 將測試場換元，Gauss–Green 測度滿足 \(\mu_{E_{x,r}}=r^{1-n}(\Phi_{x,r})_\#\mu_E\)，其中 \(\#\) 表示推前測度。記 \(B_r=B(x,r)\)。截取 \(E\cap B_r\) 時，截球引理給出對幾乎每個 \(r\) 的測度分解

\[
\begin{aligned}
\mu_{E\cap B_r}&=\mu_E\lfloor B_r\\
 &\quad+\nu_{B_r}\,\mathcal H^{n-1}\lfloor(E\cap\partial B_r).
\end{aligned}
\]

這兩項分別集中在球內與球面。令 \(S(r)=\mathcal H^{n-1}(E\cap\partial B_r)\)。因此

\[
P(E\cap B_r)=P(E;B_r)+S(r).
\]

取在閉球附近等於 \(1\) 的光滑緊支撐純量測試函數，再乘上各座標單位向量代入測度公式，截得集合的體積積分為零。故 \(|\mu_E(B_r)|\le S(r)\)。約化邊界的定義又給出在充分小的 \(r\) 下 \(P(E;B_r)\le 2|\mu_E(B_r)|\)。因此對幾乎每個充分小的 \(r\)，有 \(P(E\cap B_r)\le 3S(r)\) 且 \(P(E;B_r)\le 2S(r)\)。由球面面積的上界與 \(P(E;B_r)\) 對 \(r\) 的單調性，後一估計給出所有充分小的 \(r\) 都有 \(P(E;B_r)\le C_n r^{n-1}\) [\[1\]](#ref-1)。

**排除放大後只剩全空或全滿。** 寫 \(m(r)=|E\cap B(x,r)|\)，這裡 \(|\cdot|\) 表示 Lebesgue 體積。球座標積分給出 \(m'(r)=S(r)\) 幾乎處處成立。因為 \(x\) 在 \(|\mu_E|\) 的支撐上，\(m(r)>0\)。否則 \(\int_E\nabla\cdot\mathbf F=0\) 對所有支撐於該球的測試場成立，該球的周長測度便為零。歐氏等周不等式及上一步的估計給出

\[
\begin{gathered}
m(r)^{(n-1)/n}\le P(E\cap B_r)\le 3m'(r)
\end{gathered}
\]

對幾乎每個充分小的 \(r\) 成立。除以 \(m(r)^{(n-1)/n}\)，再由 \(r=0\) 積分，可得 \(m(r)^{1/n}\ge r/(3n)\)。同樣的估計也適用於補集，因為其通量測度是 \(-\mu_E\)，約化邊界相同。於是 \(E\) 與其補集在小球內的體積都至少為 \((r/(3n))^n\) [\[1\]](#ref-1)。

**識別每個子序列的極限。** 固定 \(R>0\)。周長估計經換元後給出，當 \(r\) 足夠小時 \(P(E_{x,r};B(0,R))\le C_nR^{n-1}\)。因此任給 \(r_j\downarrow0\)，由局部周長緊緻性，可取子序列使 \(E_{x,r_j}\) 在局部 \(L^1\) 收斂到局部有限周長集合 \(G\)，而 \(\mu_{E_{x,r_j}}\) 弱星收斂到 \(\mu_G\)。再取子序列使 \(|\mu_{E_{x,r_j}}|\) 弱星收斂到一個 Radon 測度 \(\lambda\)。這裡弱星收斂表示對緊支撐連續測試函數的積分收斂 [\[1\]](#ref-1)。

寫 \(B_R=B(0,R)\)。對滿足 \(\lambda(\partial B_R)=0\) 的半徑，向量測度與總變差在 \(B_R\) 上的值都收斂。由約化邊界的定義及換元公式，

\[
\begin{aligned}
\frac{\mu_{E_{x,r_j}}(B_R)}{|\mu_{E_{x,r_j}}|(B_R)}
 &=\frac{\mu_E(B(x,r_jR))}{|\mu_E|(B(x,r_jR))}\\
 &\longrightarrow\nu.
\end{aligned}
\]

由於分母有一致上界，取極限得到 \(\nu\cdot\mu_G(B_R)=\lambda(B_R)\)。局部周長的下半連續性又給出

\[
\begin{gathered}
|\mu_G|(B_R)\le\lambda(B_R)\\
=\nu\cdot\mu_G(B_R)\le |\mu_G|(B_R).
\end{gathered}
\]

以上等號對幾乎每個 \(R\) 成立。這些球上的等號，以及對任意緊支撐測試場取弱星極限得到的 \(|\mu_G|\le\lambda\)，合起來給出 \(\lambda=|\mu_G|\)。同時，對這些球有 \(\int_{B_R}(1-\nu\cdot\nu_G)\,d|\mu_G|=0\)。被積函數非負，令這些球覆蓋全空間，得到 \(\nu_G=\nu\) 對 \(|\mu_G|\) 幾乎處處成立 [\[1\]](#ref-1)。

固定法向量的半空間判別法現在適用。其證明是將 \(\mathbf 1_G\) 光滑化，由 \(\mu_G=\nu|\mu_G|\) 得知所有切向導數為零，沿 \(\nu\) 的導數非正。取回 \(\mathbf 1_G\) 的局部 \(L^1\) 極限後，它只依賴 \(z\cdot\nu\) 且沿此方向不增。由於指示函數只取 \(0\) 或 \(1\)，其非平凡的情形必為半空間 \(\{z:z\cdot\nu<\alpha\}\)，相差體積零的集合視為相同。前一步的兩個體積下界經換元，在極限的每個原點球內都成立。若 \(\alpha<0\)，一個充分小的原點球與此半空間的交集為空，違反 \(E\) 的下界。若 \(\alpha>0\)，則違反其補集的下界。下界也排除了全空或全滿，故 \(\alpha=0\) [\[1\]](#ref-1)。

**取回完整的極限。** 任意趨向零的半徑序列都可取出上述收斂子序列，且每次得到的集合都相同，總變差的極限也都是 \(|\mu_H|\)。若整個族不收斂，就能選出在某個球內的 \(L^1\) 距離或對某個固定測試函數的積分與所述極限相差至少一個正數的序列，與子序列結論矛盾。最後，對半空間作散度積分可得 \(\mu_H=\nu\,\mathcal H^{n-1}\lfloor\nu^\perp\)。這就給出 [\[1\]](#ref-1)

\[
\frac{(\Phi_{x,r})_\#|\mu_E|}{r^{n-1}}
 \stackrel{*}{\rightharpoonup}
\mathcal H^{n-1}\lfloor\nu_E(x)^\perp.
\]

\(\square\)

### 從平面極限得到邊界積分

*Proof.* 使用 Radon 測度的平面放大判準。若正 Radon 測度 \(\lambda\) 集中在 Borel 集 \(M\) 上，且對每個 \(x\in M\)，\(r^{-k}(\Phi_{x,r})_\#\lambda\) 都弱星收斂到某個 \(k\) 維平面上的 \(\mathcal H^k\)，則 \(\lambda=\mathcal H^k\lfloor M\)。此判準也給出，忽略一個 \(\mathcal H^k\) 零測集後，\(M\) 可由可數個 Lipschitz 映射 \(\mathbb R^k\to\mathbb R^n\) 的像覆蓋 [\[1\]](#ref-1)。

取 \(\lambda=|\mu_E|\)、\(M=\partial^*E\)、\(k=n-1\)。約化邊界是 Borel 集，第二段的分解證明了測度集中在它上面。上一段的局部放大定理又把每一點的放大極限識別為法向量 \(\nu_E(x)\) 所垂直的平面面積測度。因此判準給出

\[
|\mu_E|=\mathcal H^{n-1}\lfloor\partial^*E.
\]

把此式代入 \(\mu_E=\nu_E|\mu_E|\lfloor\partial^*E\)，再代入第一段建立的測試場積分公式，得到

\[
\begin{aligned}
\int_E\nabla\cdot\mathbf F,dx
 &=\int_{\mathbb R^n}\mathbf F\cdot d\mu_E\\
 &=\int_{\partial^*E}\mathbf F\cdot\nu_E\,d\mathcal H^{n-1}.
\end{aligned}
\]

支撐內的約化邊界面積等於同一緊集的周長測度，因而有限。最後一個積分絕對收斂，定理得證 [\[1\]](#ref-1)。 \(\square\)

令 \(\mathbf F=u\nabla v\) 便可把這個公式用於 [Green's First Identity](greens-first-identity.md) 的非光滑邊界版本。

## References

1. <span id="ref-1"></span> F. Maggi, *Sets of Finite Perimeter and Geometric Variational Problems: An Introduction to Geometric Measure Theory*, Cambridge University Press, 2012. 定理 4.7、5.8、10.8，命題 4.30、12.1、12.15，推論 12.27，式 (12.38)、(13.3)，定理 15.5、引理 15.11–15.12、命題 15.15，以及推論 16.1。 [第 15 章](https://doi.org/10.1017/CBO9781139108133.019) · [第 16 章](https://doi.org/10.1017/CBO9781139108133.020)
