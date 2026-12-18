---
title: "Lorentz Force and Power"
prerequisites:
  - relativistic-momentum-and-energy
---

# Lorentz Force and Power

## 1. Overview

洛侖茲力給出帶電粒子在電場和磁場中的動量變化率。要算粒子得到多少能量，則取力在速度方向的分量。磁力垂直於速度，因此純磁場中的粒子可以改變運動方向，同時維持固定速率 [\[1\]](#ref-1)。

## 2. Prerequisites

## 3. Definitions

令 \(q\) 為粒子的帶符號電荷，\(\mathbf E\) 與 \(\mathbf B\) 為粒子所在位置的電場和磁場，\(\mathbf v=d\mathbf r/dt\) 為速度。\(\mathbf p=\gamma m\mathbf v\) 和 \(\mathcal E=\gamma mc^2\) 分別是相對論動量與總能量。本篇使用 SI 單位制，力的瞬時功率為 \(\mathbf F\cdot\mathbf v\) [\[1\]](#ref-1)。

## 4. Assumptions

固定一個實驗室慣性系，\(t\) 為此參考系的時間。粒子有固定正靜質量 \(m\)，速率小於 \(c\)，速度對時間可微。運動方程採用給定外部電磁場下的單粒子洛侖茲力，這也是後續均勻磁場軌道計算所用的模型 [\[2\]](#ref-2)。

## 5. Main Results

**洛侖茲力定律。** 在 SI 制中，帶電粒子的動量滿足 [\[1\]](#ref-1)

\[
\frac{d\mathbf p}{dt}=q\bigl(\mathbf E+\mathbf v\times\mathbf B\bigr).
\]

**功率。** 能量變化率是 [\[1\]](#ref-1) [\[3\]](#ref-3)

\[
\frac{d\mathcal E}{dt}
=\mathbf v\cdot\frac{d\mathbf p}{dt}
=q\mathbf E\cdot\mathbf v.
\]

因此在 \(\mathbf E=\mathbf 0\) 的情形，\(\mathcal E\)、\(\gamma\) 和速率保持固定。

## 6. Proofs and Derivations

### 由相對論動量得到功率

*Proof.* 洛侖茲力的形式是有實驗依據的力定律。以下以此力定律與相對論運動方程 \(\mathbf F=d\mathbf p/dt\) 為起點。令 \(\mathbf a=d\mathbf v/dt\)，\(\gamma=(1-|\mathbf v|^2/c^2)^{-1/2}\)。沿著粒子軌跡對 \(\gamma\) 微分，有 [\[1\]](#ref-1)

\[
\frac{d\gamma}{dt}=\frac{\gamma^3}{c^2}\,\mathbf v\cdot\mathbf a.
\]

由 \(\mathcal E=\gamma mc^2\)，立刻得 \(d\mathcal E/dt=m\gamma^3\mathbf v\cdot\mathbf a\)。另一方面，對 \(\mathbf p=\gamma m\mathbf v\) 用乘積法則，

\[
\begin{aligned}
\mathbf v\cdot\frac{d\mathbf p}{dt}
 &=m\gamma\,\mathbf v\cdot\mathbf a
\\[-4pt]
 &\quad+m|\mathbf v|^2\frac{d\gamma}{dt}\\
 &=m\left(\gamma+\gamma^3\frac{|\mathbf v|^2}{c^2}\right)
   \mathbf v\cdot\mathbf a\\
 &=m\gamma^3\mathbf v\cdot\mathbf a.
\end{aligned}
\]

最後一步使用 \(\gamma^{-2}=1-|\mathbf v|^2/c^2\)。這就得到 \(\mathbf v\cdot d\mathbf p/dt=d\mathcal E/dt\)。沿路徑積分時，\(d\mathbf r=\mathbf v\,dt\)，所以力所做的總功等於總能量的變化 [\[1\]](#ref-1)。 \(\square\)

### 磁力的功率為零

*Proof.* 將洛侖茲力代入功率關係。由於外積 \(\mathbf v\times\mathbf B\) 垂直於 \(\mathbf v\)，有 \(\mathbf v\cdot(\mathbf v\times\mathbf B)=0\)，故只剩 \(q\mathbf E\cdot\mathbf v\)。若 \(\mathbf E=\mathbf0\)，總能量為常數，\(\gamma=\mathcal E/(mc^2)\) 也是常數。由 \(\gamma\) 的定義可知速度大小固定 [\[1\]](#ref-1) [\[3\]](#ref-3)。 \(\square\)

## 7. Physical Interpretation

在純磁場中，\(\mathbf v\) 垂直於 \(\mathbf B\) 的分量產生磁力，沿磁場的分量對外積沒有貢獻。速度和磁場平行時，磁力為零。速度具有垂直分量時，磁力使軌跡彎曲，粒子仍保持原來的速率 [\[1\]](#ref-1)。

## 8. Applications

在 [Relativistic Motion in a Uniform Magnetic Field](relativistic-motion-in-a-uniform-magnetic-field.md) 的條件下，\(\gamma\) 為常數，所以 \(d(\gamma m\mathbf v)/dt=\gamma m\,d\mathbf v/dt\)。這讓三維運動方程化成一組具有常係數的速度分量方程 [\[2\]](#ref-2)。

## References

1. <span id="ref-1"></span> D. J. Griffiths, *Introduction to Electrodynamics*, 4th ed., Pearson, 2013, §5.1.2, Eqs. (5.1)–(5.2), (5.11), pp. 212–215, and §12.2.4, Eqs. (12.59), (12.62)–(12.64), pp. 542–544.
2. <span id="ref-2"></span> J. D. Jackson, *Classical Electrodynamics*, 3rd ed., Wiley, 1999, §§12.1–12.2, Eqs. (12.1)–(12.3), (12.37)–(12.38), pp. 579–580, 585.
3. <span id="ref-3"></span> D. Tong, *Lectures on Electromagnetism*, University of Cambridge, §5.4.1, Eqs. (5.32)–(5.33), pp. 115–116. [PDF](https://davidtong.org/pdfs/teaching/electromagnetism/electro4.pdf#page=22)
