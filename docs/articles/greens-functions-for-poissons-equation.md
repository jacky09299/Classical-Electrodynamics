---
title: "Green's Functions for Poisson's Equation"
prerequisites:
  - greens-second-identity
  - uniqueness-of-dirichlet-problem
optional_prerequisites:
  - elliptic-dirichlet-existence
  - distributions-and-dirac-delta
---

# Green's Functions for Poisson's Equation

## 1. Overview

Poisson 方程的源項 \(f\) 描述區域內部的影響，Dirichlet 資料 \(g\) 則指定邊界上的函數值。格林函數把兩者對內點 \(x\) 的貢獻寫成體積積分與邊界積分。構造時先取帶有點源奇異性的基本解，再減去一個調和函數，使兩者在邊界上恰好抵消。這樣，表現公式中的邊界積分只需要已知的 \(g\) [\[1\]](#ref-1)。

## 2. Prerequisites

## 3. Definitions

本文採用 \(-\Delta u=f\)。固定內點 \(x\)，以 \(y\) 作為積分變數，寫 \(\Delta_y\) 表示對 \(y\) 取拉普拉斯算子。若 \(y\in\partial\Omega\)，則 \(\partial_{n_y}\) 是沿著區域外單位法向量對 \(y\) 求導。

**基本解。** 記 \(s_{n-1}\) 為 \(\mathbb R^n\) 中單位球面的面積。對 \(z\ne 0\)，\(-\Delta\) 的基本解為 \(\Gamma(z)=\gamma(|z|)\)，其中 [\[1\]](#ref-1) [\[2\]](#ref-2)

\[
\gamma(r)=
\begin{cases}
-\dfrac{\log r}{2\pi},& n=2,\\[6pt]
\dfrac{r^{2-n}}{(n-2)s_{n-1}},& n\ge 3.
\end{cases}
\]

寫 \(\Gamma_x(y)=\Gamma(y-x)\)。例如三維時 \(s_2=4\pi\)，所以 \(\Gamma_x(y)=1/(4\pi|y-x|)\)。

**校正函數與 Dirichlet 格林函數。** 對固定 \(x\in\Omega\)，若 \(H_x\) 滿足

\[
\begin{aligned}
\Delta_y H_x&=0 &&(y\in\Omega),\\
H_x(y)&=\Gamma_x(y) &&(y\in\partial\Omega).
\end{aligned}
\]

則定義 \(G(x,y)=\Gamma_x(y)-H_x(y)\)，其中 \(y\in\overline\Omega\setminus\{x\}\)。因此 \(G(x,y)=0\) 在 \(y\in\partial\Omega\) 上成立，而 \(G(x,\cdot)-\Gamma_x=-H_x\) 可調和地延伸至 \(y=x\) [\[1\]](#ref-1)。

## 4. Assumptions

設 \(n\ge 2\)，\(\Omega\subset\mathbb R^n\) 為有界開集，\(\partial\Omega\) 為 \(C^1\) 邊界。表現公式使用 \(u\in C^2(\overline\Omega)\) 且 \(-\Delta u=f\)、\(u|_{\partial\Omega}=g\)。帶有 \(G\) 的公式與對稱性證明另使用相關內點的校正函數 \(H_x\in C^2(\overline\Omega)\) [\[1\]](#ref-1)。

**一組保證存在的條件。** 設 \(0<\alpha<1\)。若 \(\Omega\) 是有界 \(C^{2,\alpha}\) 區域，\(f\in C^{0,\alpha}(\overline\Omega)\)，且 \(g\) 是某個 \(C^{2,\alpha}(\overline\Omega)\) 函數在邊界上的限制，古典 Dirichlet 存在與正則性定理給出 \(C^{2,\alpha}(\overline\Omega)\) 的解。這裡 \(C^{k,\alpha}\) 表示 \(k\) 階導數另外滿足 Hölder 條件，例如 \(|D^k u(y)-D^k u(z)|\le C|y-z|^\alpha\)。對校正問題，\(f=0\)，而 \(\Gamma_x\) 在邊界附近光滑。將 \(\Gamma_x\) 乘上在邊界附近為 \(1\)、在 \(x\) 附近為 \(0\) 的光滑函數，並在 \(x\) 處將乘積定為 \(0\)，就得到符合該定理的邊界資料延拓。因此在這組條件下，每個 \(H_x\) 都存在且具備表現公式所需的正則性 [\[3\]](#ref-3)。

## 5. Main Results

**定理（基本解表現公式）。** 對任何滿足第 4 節正則性的古典解及內點 \(x\)，有 [\[1\]](#ref-1)

\[
\begin{aligned}
u(x)&=\int_\Omega\Gamma_x(y)f(y)\,dy\\
 &\quad+\int_{\partial\Omega}\Gamma_x(y)\,\partial_{n_y}u(y)\,dS_y\\
 &\quad-\int_{\partial\Omega}g(y)\,\partial_{n_y}\Gamma_x(y)\,dS_y.
\end{aligned}
\]

**定理（Dirichlet 格林函數表現公式）。** 若校正函數 \(H_x\) 存在且具備上述正則性，則 [\[1\]](#ref-1)

\[
\begin{aligned}
u(x)&=\int_\Omega G(x,y)f(y)\,dy\\
 &\quad-\int_{\partial\Omega}g(y)\,\partial_{n_y}G(x,y)\,dS_y.
\end{aligned}
\]

校正函數由 Dirichlet 唯一性定理唯一決定。若對所有內點都能作此構造，則 \(G(x,y)=G(y,x)\) 對相異內點成立 [\[1\]](#ref-1)。

## 6. Proofs and Derivations

### 基本解在小球上的法向通量

*Proof.* 寫 \(\Gamma(z)=\gamma(r)\)，其中 \(r=|z|>0\)。兩種維度的公式都給出 \(\gamma'(r)=-1/(s_{n-1}r^{n-1})\)。因為徑向函數的拉普拉斯算子是 \(r^{1-n}(r^{n-1}\gamma'(r))'\)，故 \(\Delta\Gamma=0\) 在原點以外成立 [\[1\]](#ref-1) [\[2\]](#ref-2)。

半徑為 \(r\) 的球面面積為 \(s_{n-1}r^{n-1}\)。沿球的外法向 \(\nu=(y-x)/r\)，有 \(\partial_\nu\Gamma_x=\gamma'(r)\)，因此

\[
-\int_{\partial B_r(x)}\partial_\nu\Gamma_x\,dS=1.
\]

用格林第二恆等式時要把小球挖掉。挖孔後的區域在內球面上的外法向量指向球心，即 \(-\nu\)。沿這個方向的導數因此是正的 \(1/(s_{n-1}r^{n-1})\) [\[1\]](#ref-1) [\[2\]](#ref-2)。 \(\square\)

### 挖去奇異點並取極限

*Proof.* 取 \(\varepsilon>0\) 使 \(\overline{B_\varepsilon(x)}\subset\Omega\)，定義 \(\Omega_\varepsilon=\Omega\setminus\overline{B_\varepsilon(x)}\)。令 \(\nu_\varepsilon\) 為 \(\Omega_\varepsilon\) 的外法向量。由於 \(\Delta_y\Gamma_x=0\) 在挖孔區域成立，對 \(u\) 與 \(\Gamma_x\) 使用 [Green's Second Identity](greens-second-identity.md)，得到 [\[1\]](#ref-1)

\[
\begin{aligned}
\int_{\Omega_\varepsilon}\Gamma_x f\,dy
 &=\int_{\partial\Omega}u\,\partial_{n_y}\Gamma_x\,dS_y\\
 &\quad-\int_{\partial\Omega}\Gamma_x\,\partial_{n_y}u\,dS_y\\
 &\quad+\int_{\partial B_\varepsilon(x)}u\,\partial_{\nu_\varepsilon}\Gamma_x\,dS_y\\
 &\quad-\int_{\partial B_\varepsilon(x)}\Gamma_x\,\partial_{\nu_\varepsilon}u\,dS_y.
\end{aligned}
\]

在內球面上，\(\partial_{\nu_\varepsilon}\Gamma_x=1/(s_{n-1}\varepsilon^{n-1})\)，所以 \(\int u\,\partial_{\nu_\varepsilon}\Gamma_x\,dS_y\) 恰為 \(u\) 在該球面上的平均。平均值與 \(u(x)\) 的差至多為球面上 \(|u(y)-u(x)|\) 的最大值，故隨 \(\varepsilon\downarrow0\) 趨近零。

另一個內球面積分的絕對值至多為 \(\sup|\nabla u|\cdot s_{n-1}\varepsilon^{n-1}|\gamma(\varepsilon)|\)，其中梯度上界可取在 \(x\) 附近一個固定閉球上。\(n\ge3\) 時，球面面積乘上基本解的大小是常數乘 \(\varepsilon\)。\(n=2\) 時則是 \(\varepsilon|\log\varepsilon|\)。兩者都趨近零 [\[1\]](#ref-1) [\[2\]](#ref-2)。

體積積分刪去的部分，其絕對值至多為 \(\sup|f|\cdot s_{n-1}\int_0^\varepsilon |\gamma(r)|r^{n-1}\,dr\)。\(n\ge3\) 時徑向被積函數是常數乘 \(r\)，\(n=2\) 時是常數乘 \(r|\log r|\)。它們在原點附近都可積，且小球內的積分隨半徑趨零。故令 \(\varepsilon\downarrow0\) 後，左側收斂至完整的體積積分，右側的內球面項收斂至 \(u(x)\)。把外邊界項移到左側並整理，即得基本解表現公式 [\[1\]](#ref-1) [\[2\]](#ref-2)。 \(\square\)

### 用校正函數消去未知的法向導數

*Proof.* 由 \(\Delta H_x=0\)，在整個 \(\Omega\) 上對 \(u\) 與 \(H_x\) 使用第二恆等式，可得 [\[1\]](#ref-1)

\[
\begin{aligned}
0&=\int_\Omega H_x f\,dy\\
 &\quad+\int_{\partial\Omega}H_x\,\partial_{n_y}u\,dS_y\\
 &\quad-\int_{\partial\Omega}g\,\partial_{n_y}H_x\,dS_y.
\end{aligned}
\]

從基本解表現公式減去這個等式右側，所有的 \(\Gamma_x-H_x\) 合成 \(G(x,\cdot)\)。由於 \(G=0\) 在 \(\partial\Omega\) 上成立，乘上未知 \(\partial_{n_y}u\) 的那一項消失，留下 \(-\int_{\partial\Omega}g\,\partial_{n_y}G\,dS_y\)。若有兩個校正函數，它們的差調和且邊界值為零，故由 [Dirichlet 唯一性定理](uniqueness-of-dirichlet-problem.md) 得知兩者相同。 \(\square\)

### 對稱性

*Proof.* 取相異內點 \(a,b\)，令 \(v(y)=G(a,y)\)、\(w(y)=G(b,y)\)。挖去以 \(a,b\) 為中心的兩個互不相交小球，使其閉包都在 \(\Omega\) 內。在剩下的區域上，兩函數皆調和，且在原來的外邊界上皆為零。第二恆等式於是給出，兩個內球面上的 \(\int(v\,\partial_\nu w-w\,\partial_\nu v)\,dS\) 之和為零，這裡 \(\nu\) 指向各自的球心 [\[1\]](#ref-1)。

在 \(a\) 附近，\(v=\Gamma_a-H_a\)，而 \(w\) 光滑。以 \(a\) 為中心的球面積分中，\(v\,\partial_\nu w\) 由前面同樣的球面估計趨近零。\(-w\,\partial_\nu v\) 中，校正函數的法向導數有界，乘上球面面積後趨近零。基本解的法向導數給出帶負號的 \(w\) 球面平均，故整個積分趨近 \(-w(a)\)。在 \(b\) 的球面上，奇異項改為 \(w\)，相同的論證給出 \(v(b)\)。因此 \(-w(a)+v(b)=0\)，即 \(G(a,b)=G(b,a)\) [\[1\]](#ref-1)。 \(\square\)

### 分布形式

在表現公式中取 \(u=\varphi\in C_c^\infty(\Omega)\)，則 \(g=0\)，\(f=-\Delta\varphi\)。所得等式正是 \(-\Delta_yG(x,y)=\delta_x\) 的分布意義，其中 \(\delta_x\) 作用在 \(\varphi\) 上的值為 \(\varphi(x)\) [\[1\]](#ref-1) [\[2\]](#ref-2)。

\[
\int_\Omega G(x,y)\,(-\Delta\varphi(y))\,dy=\varphi(x).
\]

## 7. Physical Interpretation

在三維靜電學中，將 \(f=\rho/\varepsilon_0\) 代入表現公式，體積積分便是電荷密度對電位的貢獻，邊界積分則給出指定電位 \(g\) 的貢獻。當整個邊界都接地，\(g=0\)，位於 \(x\) 的電荷 \(q\) 在 \(y\) 處產生的電位為 \(qG(x,y)/\varepsilon_0\)。其中 \(q\Gamma_x/\varepsilon_0\) 是自由空間的庫侖電位，\(-qH_x/\varepsilon_0\) 是接地導體上感應電荷的貢獻。對稱性使點源與觀測點可以互換 [\[2\]](#ref-2) [\[4\]](#ref-4)。

## 8. Applications

### 單位球的格林函數

令 \(B=B_1(0)\)，取 \(x\in B\)、\(x\ne 0\)，並令 \(x^*=x/|x|^2\)。這個反演點在球外，所以 \(y\mapsto\Gamma(|x|(y-x^*))\) 在閉球附近光滑，在球內調和。對 \(|y|=1\)，展開平方可得 \(|x|^2|y-x^*|^2=|y-x|^2\)，因此這個函數在球面上等於 \(\Gamma_x(y)\)。由校正函數的唯一性，得到 [\[1\]](#ref-1)

\[
\begin{aligned}
G_B(x,y)&=\Gamma(y-x)\\
 &\quad-\Gamma\bigl(|x|(y-x^*)\bigr).
\end{aligned}
\]

若 \(x=0\)，基本解在單位球面上取同一常數 \(\gamma(1)\)，直接取 \(H_0\equiv\gamma(1)\) 即可。這給出 \(G_B(0,y)=\Gamma(y)-\gamma(1)\)。

### 單位球的 Poisson 核

在 \(|y|=1\) 上，外單位法向量就是 \(y\)。利用 \(\nabla\Gamma(z)=-z/(s_{n-1}|z|^n)\) 和球面上的距離等式，可得兩個梯度 [\[1\]](#ref-1)。

\[
\begin{aligned}
\nabla_y\Gamma_x(y)&=-\frac{y-x}{s_{n-1}|x-y|^n},\\
\nabla_y H_x(y)&=-\frac{|x|^2 y-x}{s_{n-1}|x-y|^n}.
\end{aligned}
\]

兩者相減再與 \(-y\) 取內積，便得到邊界積分所用的 Poisson 核。

\[
-\partial_{n_y}G_B(x,y)=\frac{1-|x|^2}{s_{n-1}|x-y|^n}.
\]

此式在 \(x=0\) 直接由 \(G_B(0,y)\) 的徑向導數得到。若 \(f=0\)，Dirichlet 表現公式只剩這個核對邊界資料的加權積分。

## References

1. <span id="ref-1"></span> L. C. Evans, *Partial Differential Equations*, American Mathematical Society, 1998, §§2.2.1, 2.2.4, Eqs. (24)–(31), (37)–(43), Theorems 12–13, pp. 20–21, 33–40.
2. <span id="ref-2"></span> J. K. Hunter, *Notes on Partial Differential Equations*, University of California, Davis, 2014, §§2.6–2.7, Eqs. (2.12), (2.14)–(2.15), (2.18)–(2.22), pp. 33–36. [PDF](https://www.math.ucdavis.edu/~hunter/pdes/pde_notes.pdf#page=39)
3. <span id="ref-3"></span> D. Gilbarg and N. S. Trudinger, *Elliptic Partial Differential Equations of Second Order*, 2nd ed., Springer, 2001, §6.3, Theorem 6.14. [出版資訊](https://doi.org/10.1007/978-3-642-61798-0)
4. <span id="ref-4"></span> M. Fowler, *Electrostatics II: Conductors, Green's Theorem, Green's Functions*, University of Virginia, lecture 7, “The Dirichlet Green’s Function” and “Formal Solution of Electrostatic Boundary-Value Problems with Green’s Functions.” [講義](https://galileoandeinstein.phys.virginia.edu/Elec_Mag/2022_Lectures/EM_07_Electrostatics_II.html)
