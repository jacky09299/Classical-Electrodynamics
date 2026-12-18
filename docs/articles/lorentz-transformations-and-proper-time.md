---
title: "Lorentz Transformations, Proper Time, and Four-Velocity"
prerequisites: []
---

# Lorentz Transformations, Proper Time, and Four-Velocity

## 1. Overview

洛侖茲變換給出同一事件在兩個慣性參考系中的座標。沿著粒子的軌跡，可以用粒子自己所攜帶的鐘來計時。這個時間稱為固有時間，用它對時空座標微分，就得到後續定義相對論動量會用到的四速度 [\[1\]](#ref-1)。

## 2. Prerequisites

## 3. Definitions

**事件**是一個時空點，以 \(X=(ct,x,y,z)=(ct,\mathbf r)\) 表示，其中 \(c\) 是真空光速。粒子的事件序列形成一條**世界線**。在參考系 \(S\) 中，粒子的三維速度為 \(\mathbf v=d\mathbf r/dt\)。速率為 \(s<c\) 時，記 \(\gamma(s)=1/\sqrt{1-s^2/c^2}\) [\[1\]](#ref-1)。

**固有時間** \(\tau\) 是沿世界線移動的鐘所記錄的時間。四速度定義為 \(U=dX/d\tau\)。若一組四個分量在不同慣性系之間按與時空位移相同的規則變換，就稱這組分量構成一個四向量 [\[1\]](#ref-1)。

## 4. Assumptions

假設物理定律在所有慣性參考系中形式相同，真空光速在這些參考系中皆為 \(c\)。兩個慣性系 \(S,S'\) 的座標軸平行，原點在 \(t=t'=0\) 時重合，\(S'\) 沿著 \(S\) 的正 \(x\) 方向以速度 \(V\) 移動。粒子的世界線為類時，即其速率在每一點都小於 \(c\) [\[1\]](#ref-1) [\[2\]](#ref-2)。

## 5. Main Results

**洛侖茲變換。** 對上述兩個慣性系 [\[1\]](#ref-1) [\[2\]](#ref-2)，

\[
\begin{aligned}
x'&=\gamma(V)(x-Vt),\\
t'&=\gamma(V)\left(t-\frac{Vx}{c^2}\right),\\
y'&=y,\qquad z'=z.
\end{aligned}
\]

**固有時間與四速度。** 若 \(v=|\mathbf v|\)，則 [\[1\]](#ref-1)

\[
\begin{aligned}
d\tau&=\sqrt{dt^2-\frac{|d\mathbf r|^2}{c^2}}
       =\frac{dt}{\gamma(v)},\\
U&=\gamma(v)(c,\mathbf v).
\end{aligned}
\]

## 6. Proofs and Derivations

### 從光鐘得到時間膨脹與長度收縮

*Proof.* 取兩面相距 \(h\) 的鏡子，使光線往返方向與參考系的相對運動垂直。沿運動方向的反射對稱性使垂直距離在兩系的測量中相同。光鐘靜止時，半次往返所需的時間為 \(\Delta t'/2=h/c\)。從 \(S\) 觀察，鏡子在半次往返期間移動了 \(V\Delta t/2\)，光路長度則是 \(c\Delta t/2\)。由畢氏定理 [\[1\]](#ref-1)，

\[
\left(\frac{c\Delta t}{2}\right)^2
=h^2+\left(\frac{V\Delta t}{2}\right)^2.
\]

代入 \(h=c\Delta t'/2\)，得 \(\Delta t=\gamma(V)\Delta t'\)。

再取一根沿 \(x\) 軸放置、靜止於 \(S'\) 的桿，靜止長度為 \(L_0\)。從後端往前端發光、在前端反射，再回到後端，\(S'\) 測得往返時間為 \(2L_0/c\)。設桿在 \(S\) 同時測量兩端所得的長度為 \(L\)。在 \(S\) 中，去程光線追上移動的前端需要 \(L/(c-V)\)，回程光線與後端相向而行需要 \(L/(c+V)\)。往返總時間為 \(2\gamma(V)^2 L/c\)。發射與接收都在後端的同一座鐘上發生，故時間膨脹公式給出 \(2\gamma(V)^2 L/c=\gamma(V)\,2L_0/c\)，即 \(L=L_0/\gamma(V)\) [\[1\]](#ref-1)。 \(\square\)

### 由長度收縮得到座標變換

*Proof.* 事件在 \(S\) 發生的時刻為 \(t\)，此時 \(S'\) 的原點在 \(x=Vt\)。事件的位置與該原點在 \(S\) 同一時刻的有向距離為 \(x-Vt\)。把它視為一根靜止於 \(S'\) 的刻度尺在 \(S\) 所測得的長度，便有 \(x-Vt=x'/\gamma(V)\)，所以 \(x'=\gamma(V)(x-Vt)\)。交換兩參考系後速度改為 \(-V\)，同理得 \(x=\gamma(V)(x'+Vt')\)。將第一式代入第二式並整理，即得 \(t'=\gamma(V)(t-Vx/c^2)\)。若 \(V=0\)，兩系的座標直接相同。垂直於運動方向的座標維持 \(y'=y\)、\(z'=z\) [\[1\]](#ref-1) [\[2\]](#ref-2)。 \(\square\)

### 從不變間隔得到四速度

*Proof.* 將座標變換用在相鄰事件的位移，展開平方，有 [\[1\]](#ref-1)

\[
\begin{gathered}
c^2dt'^2-dx'^2\\
 =\gamma(V)^2\left(1-\frac{V^2}{c^2}\right)(c^2dt^2-dx^2)\\
 =c^2dt^2-dx^2.
\end{gathered}
\]

再減去未變換的 \(dy^2+dz^2\)，得到完整的時空間隔不變。在粒子的瞬時靜止慣性系，空間位移為零，這個間隔就等於 \(c^2d\tau^2\)。在任一慣性系改寫，得 \(d\tau^2=dt^2-|d\mathbf r|^2/c^2\)，取向未來方向的正根即為 \(dt/\gamma(v)\)。

最後，\(dX=(c\,dt,d\mathbf r)\) 按洛侖茲規則變換，\(d\tau\) 在兩系相同，所以 \(dX/d\tau\) 也是四向量。將 \(d\tau=dt/\gamma(v)\) 代入，得到 \(U=\gamma(v)(c,\mathbf v)\) [\[1\]](#ref-1)。 \(\square\)

可接著閱讀 [Relativistic Momentum and Energy](relativistic-momentum-and-energy.md)。

## References

1. <span id="ref-1"></span> D. J. Griffiths, *Introduction to Electrodynamics*, 4th ed., Pearson, 2013, §§12.1.2–12.1.4, Eqs. (12.5)–(12.18), and §12.2.1, Eqs. (12.37)–(12.43).
2. <span id="ref-2"></span> J. D. Jackson, *Classical Electrodynamics*, 3rd ed., Wiley, 1999, §§11.3–11.4, pp. 524–532.
