---
title: "Relativistic Momentum and Energy"
prerequisites:
  - lorentz-transformations-and-proper-time
---

# Relativistic Momentum and Energy

## 1. Overview

相對論把動量和能量合在同一個四向量裡。它的空間分量給出粒子動量，時間分量給出總能量。這個表示也能說明，在固定質量下，總能量若保持不變，速率與洛侖茲因子也隨之固定 [\[1\]](#ref-1) [\[2\]](#ref-2)。

## 2. Prerequisites

## 3. Definitions

沿用[洛侖茲變換、固有時間與四速度](lorentz-transformations-and-proper-time.md)的記號。令 \(m\) 為粒子的靜質量，\(\mathbf v\) 為所選慣性系測得的速度，\(v=|\mathbf v|\)，\(U=\gamma(v)(c,\mathbf v)\)。**四動量**定義為 \(P=mU\)，寫成 \(P=(\mathcal E/c,\mathbf p)\)。\(\mathbf p\) 是動量，\(\mathcal E\) 是包含靜止能量在內的總能量 [\[1\]](#ref-1)。

## 4. Assumptions

本文只考慮具有固定正靜質量 \(m>0\)、速率小於 \(c\) 的粒子。\(m\) 在更換慣性參考系時取同一個值。以下陳述的是粒子在任一慣性系、任一時刻的動量與能量關係。

## 5. Main Results

**動量、總能量與動能。** 在上述假設下 [\[1\]](#ref-1) [\[2\]](#ref-2)，

\[
\begin{aligned}
\mathbf p&=\gamma(v)m\mathbf v,\\
\mathcal E&=\gamma(v)mc^2,\\
K&=\mathcal E-mc^2=(\gamma(v)-1)mc^2.
\end{aligned}
\]

**能量與動量的關係。** 令 \(p=|\mathbf p|\)，則

\[
\begin{aligned}
\mathcal E^2&=m^2c^4+p^2c^2,\\
\mathbf v&=\frac{c^2\mathbf p}{\mathcal E}.
\end{aligned}
\]

## 6. Proofs and Derivations

### 四動量的分量

*Proof.* 採用四動量的定義 \(P=mU\)。由於靜質量在慣性系之間不變，\(P\) 與 \(U\) 遵守同一個四向量變換規則。將四速度代入，得

\[
\begin{aligned}
P&=m\gamma(v)(c,\mathbf v)\\
 &=\left(\gamma(v)mc,\,\gamma(v)m\mathbf v\right).
\end{aligned}
\]

把第一個分量與 \(\mathcal E/c\) 比較、其餘分量與 \(\mathbf p\) 比較，就得到總能量與動量的公式。\(v=0\) 時 \(\gamma(0)=1\)，故靜止能量為 \(mc^2\)。從總能量扣除靜止能量便得到動能 [\[1\]](#ref-1) [\[2\]](#ref-2)。 \(\square\)

### 消去速率

*Proof.* 將兩組分量平方後相減，

\[
\begin{gathered}
\mathcal E^2-c^2p^2\\
=\gamma(v)^2m^2c^4-\gamma(v)^2m^2c^2v^2\\
=m^2c^4\,\gamma(v)^2\left(1-\frac{v^2}{c^2}\right)\\
=m^2c^4.
\end{gathered}
\]

再將 \(\mathbf p\) 除以 \(\mathcal E\)，約去兩者共有的 \(\gamma(v)m\)，便得 \(\mathbf p/\mathcal E=\mathbf v/c^2\) [\[1\]](#ref-1) [\[2\]](#ref-2)。 \(\square\)

### 低速極限

*Proof.* 當 \(v/c\) 很小時，取 \((1-v^2/c^2)^{-1/2}\) 的泰勒展開，可得 \(\gamma(v)=1+\tfrac12v^2/c^2+O(v^4/c^4)\)。所以 \(\mathbf p\) 的最低階是 \(m\mathbf v\)，而 \(K=(\gamma(v)-1)mc^2\) 的最低階是 \(\tfrac12mv^2\) [\[1\]](#ref-1)。 \(\square\)

## 7. Physical Interpretation

固定 \(m\) 時，\(\gamma(v)=\mathcal E/(mc^2)\)。若外力只改變粒子的動量方向，\(p\) 仍為常數，能量與動量的關係便給出總能量守恆。速度方向可以改變，速率由 \(\gamma(v)\) 決定 [\[2\]](#ref-2)。

## 8. Applications

在 [Lorentz Force and Power](lorentz-force-and-power.md) 中，可用同一組 \(\mathbf p\) 與 \(\mathcal E\) 計算電磁力造成的動量變化和功率。在均勻靜磁場中，固定的 \(\gamma(v)\) 會出現在迴旋頻率公式內 [\[2\]](#ref-2)。

## References

1. <span id="ref-1"></span> D. J. Griffiths, *Introduction to Electrodynamics*, 4th ed., Pearson, 2013, §12.2.2, Eqs. (12.46)–(12.54), pp. 535–537.
2. <span id="ref-2"></span> J. D. Jackson, *Classical Electrodynamics*, 3rd ed., Wiley, 1999, §11.5, Eqs. (11.46)–(11.55), pp. 533–538, and §12.2, pp. 585–586.
