---
title: "Relativistic Motion in a Uniform Magnetic Field"
prerequisites:
  - lorentz-force-and-power
---

# Relativistic Motion in a Uniform Magnetic Field

## 1. Overview

帶電粒子在均勻靜磁場中，沿著磁場方向等速前進，在垂直平面上作圓周運動。兩者合成一條螺旋軌道。以實驗室時間計算時，粒子的能量越高，迴旋角頻率越低。軌道在垂直平面上的半徑則可用來量出垂直於磁場的動量分量 [\[1\]](#ref-1)。

## 2. Prerequisites

## 3. Definitions

取磁場方向為正 \(z\) 軸，\(\mathbf B=B\hat{\mathbf z}\)，\(B>0\)。把速度分解為沿磁場的 \(v_\parallel=v_z\) 與垂直於磁場的 \(\mathbf v_\perp=(v_x,v_y,0)\)，並令 \(v_\perp=|\mathbf v_\perp|\)。\(v_\parallel\) 可以帶正負號。**迴旋半徑** \(R\) 是軌道在 \(xy\) 平面投影的半徑。**迴旋角頻率** \(\omega_c\) 取正值，旋轉方向由電荷的正負決定 [\[1\]](#ref-1) [\[2\]](#ref-2)。

## 4. Assumptions

取固定正靜質量 \(m\) 與非零電荷 \(q\) 的單粒子。在實驗室慣性系，外加磁場空間均勻、時間不變，且 \(\mathbf E=\mathbf 0\)。採用只計外場作用的洛侖茲力模型。Jackson 與 Sturrock 的磁力項使用高斯制的 \(q\mathbf v\times\mathbf B/c\)，以下公式採用 SI 制的 \(q\mathbf v\times\mathbf B\) [\[1\]](#ref-1) [\[2\]](#ref-2) [\[3\]](#ref-3)。

## 5. Main Results

**迴旋頻率與軌道。** 速率、\(\gamma\) 與 \(v_\parallel\) 在運動中保持固定。當 \(v_\perp>0\) 時，投影為圓，粒子沿磁場方向的等速位移使圓周運動疊成螺旋。其角頻率、週期、半徑及每轉一圈的有號軸向位移為 [\[1\]](#ref-1) [\[2\]](#ref-2) [\[3\]](#ref-3)

\[
\begin{aligned}
\omega_c&=\frac{|q|B}{\gamma m},\qquad T=\frac{2\pi}{\omega_c},\\
R&=\frac{v_\perp}{\omega_c}=\frac{p_\perp}{|q|B},\\
\Delta z&=v_\parallel T,
\end{aligned}
\]

其中 \(p_\perp=\gamma m v_\perp\)。若 \(v_\parallel=0\)，軌跡為平面圓。若 \(v_\perp=0\)，則只有沿磁場的等速運動，速率也為零時粒子保持靜止。

## 6. Proofs and Derivations

### 從洛侖茲力得到分量方程

*Proof.* 由 [Lorentz Force and Power](lorentz-force-and-power.md)，純磁場中的 \(d\mathcal E/dt=0\)。故 \(\gamma=\mathcal E/(mc^2)\) 為常數，\(d(\gamma m\mathbf v)/dt=\gamma m\,d\mathbf v/dt\)。將 \(\mathbf B=B\hat{\mathbf z}\) 代入洛侖茲力，得到 [\[1\]](#ref-1) [\[2\]](#ref-2) [\[3\]](#ref-3)

\[
\begin{aligned}
\frac{dv_x}{dt}&=\frac{qB}{\gamma m}v_y,\\
\frac{dv_y}{dt}&=-\frac{qB}{\gamma m}v_x,\\
\frac{dv_z}{dt}&=0.
\end{aligned}
\]

第三式給出 \(v_z(t)=v_\parallel\)。將前兩式分別乘以 \(2v_x\)、\(2v_y\) 後相加，可得

\[
\begin{gathered}
\frac{d}{dt}(v_x^2+v_y^2)\\
=2v_x\frac{qB}{\gamma m}v_y
 -2v_y\frac{qB}{\gamma m}v_x=0.
\end{gathered}
\]

所以 \(v_\perp\) 也保持固定。 \(\square\)

### 解出速度與位置

*Proof.* 若 \(v_\perp>0\)，可以繞 \(z\) 軸選擇 \(x,y\) 方向，使 \(v_x(0)=v_\perp\)、\(v_y(0)=0\)。令 \(s=q/|q|\)，則前兩個分量方程的係數分別為 \(s\omega_c\) 與 \(-s\omega_c\)。第一式再微分一次並代入第二式，得 \(d^2v_x/dt^2+\omega_c^2v_x=0\)。它的初值是 \(v_x(0)=v_\perp\)、\(dv_x/dt(0)=0\)。取符合初值的正弦與餘弦解，再代回第一式求出 \(v_y\)，得到 [\[2\]](#ref-2) [\[4\]](#ref-4)

\[
\begin{aligned}
v_x(t)&=v_\perp\cos(\omega_c t),\\
v_y(t)&=-s v_\perp\sin(\omega_c t),\\
v_z(t)&=v_\parallel.
\end{aligned}
\]

積分並保留初始位置 \((x_0,y_0,z_0)\)，便得 [\[1\]](#ref-1) [\[2\]](#ref-2)

\[
\begin{aligned}
x(t)&=x_0+R\sin(\omega_c t),\\
y(t)&=y_0+sR\bigl(\cos(\omega_c t)-1\bigr),\\
z(t)&=z_0+v_\parallel t,\\
R&=\frac{v_\perp}{\omega_c}.
\end{aligned}
\]

由 \((x-x_0)^2+(y-y_0+sR)^2=R^2\) 可知投影圓的圓心為 \((x_0,y_0-sR)\)。粒子起步時朝正 \(x\) 方向，若 \(q>0\)，其初始加速度朝負 \(y\) 方向。從正 \(z\) 軸朝原點看，正電荷順時針迴旋，負電荷逆時針迴旋。經過 \(T=2\pi/\omega_c\)，投影回到原位置，而 \(z\) 增加 \(v_\parallel T\)。把 \(\omega_c=|q|B/(\gamma m)\) 代入 \(R=v_\perp/\omega_c\)，便得到 \(R=p_\perp/(|q|B)\)。若 \(v_\perp=0\)，橫向速度的兩個初值都是零，分量方程的唯一解為 \(v_x=v_y=0\)，只剩 \(z=z_0+v_\parallel t\) [\[1\]](#ref-1) [\[2\]](#ref-2) [\[4\]](#ref-4)。 \(\square\)

## 7. Physical Interpretation

純磁場保持粒子的速率，但改變速度在垂直平面中的方向。對相同的 \(q,m,B\)，能量較高的粒子有較大的 \(\gamma\)，所以在實驗室中的迴旋週期較長。低速時 \(\gamma\to1\)，角頻率趨近 \(|q|B/m\) [\[1\]](#ref-1) [\[3\]](#ref-3)。

## 8. Applications

**用軌跡量動量。** 已知磁場與電荷大小時，量得軌跡在垂直於磁場平面上的投影半徑 \(R\)，即可得到 \(p_\perp=|q|BR\)。若量得螺旋線與磁場的夾角 \(\theta\)，且 \(\sin\theta>0\)，則 \(p=p_\perp/\sin\theta\)。在 \(\theta=\pi/2\) 的圓軌道上，\(p_\perp\) 就等於總動量大小 [\[1\]](#ref-1) [\[2\]](#ref-2)。

## References

1. <span id="ref-1"></span> J. D. Jackson, *Classical Electrodynamics*, 3rd ed., Wiley, 1999, §12.2, Eqs. (12.37)–(12.42), pp. 585–586.
2. <span id="ref-2"></span> P. A. Sturrock, *Plasma Physics: An Introduction to the Theory of Astrophysical, Geophysical, and Laboratory Plasmas*, Cambridge University Press, 1994, §3.1, pp. 19–22. [章節 PDF](https://www.astro.gsu.edu/~martens/Plasma-8120_Spring2025/Plasma-physics-an-introduction.pdf#page=29)
3. <span id="ref-3"></span> D. Tong, *Lectures on Electromagnetism*, University of Cambridge, §§5.4.1–5.4.2, “Constant Magnetic Field,” pp. 115–118. [PDF](https://davidtong.org/pdfs/teaching/electromagnetism/electro4.pdf#page=22)
4. <span id="ref-4"></span> J. Stewart, *Calculus: Early Transcendentals*, 8th ed., Cengage Learning, 2016, §17.1, pp. 1154–1159.
