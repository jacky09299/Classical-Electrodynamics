---
title: "Continuously Differentiable Functions up to the Boundary"
prerequisites:
  - rn-topology
---

# Continuously Differentiable Functions up to the Boundary

## 1. Overview

偏導數先在開集 \(\Omega\) 的內部定義。若積分公式需要使用邊界上的梯度分量，就必須說明這些分量從區域內趨近邊界時是否有一致的極限。記號 \(C^k(\overline\Omega)\) 把這項要求加到 \(C^k(\Omega)\) 的條件上 [\[1\]](#ref-1)。

## 2. Prerequisites

## 3. Definitions

以多重指標 \(\alpha=(\alpha_1,\ldots,\alpha_n)\) 表示偏導數 \(D^\alpha u\)，其階數為 \(|\alpha|=\alpha_1+\cdots+\alpha_n\)。當 \(|\alpha|=0\) 時，\(D^\alpha u=u\)。若所有 \(|\alpha|\le k\) 的偏導數都存在且在 \(\Omega\) 上連續，則 \(u\in C^k(\Omega)\) [\[1\]](#ref-1)。

對有界開集 \(\Omega\)，本文以 \(u\in C^k(\overline\Omega)\) 表示 \(u\in C^k(\Omega)\)，且每個 \(D^\alpha u\)（包括 \(u\) 本身）都能從 \(\Omega\) 連續延拓至 \(\overline\Omega\)。向量場屬於 \(C^k(\overline\Omega;\mathbb R^m)\)，是指各分量都具有這個性質 [\[1\]](#ref-1)。

若對任意 \(\varepsilon>0\) 都可取同一個 \(\delta>0\)，使得定義域內任意 \(x,y\) 滿足 \(|x-y|<\delta\) 時便有 \(|f(x)-f(y)|<\varepsilon\)，則稱 \(f\) **一致連續** [\[2\]](#ref-2)。

## 4. Assumptions

設 \(\Omega\subseteq\mathbb R^n\) 為有界開集，\(k\) 為非負整數，函數取實值。這裡的延拓以閉包為終點。邊界上的 \(D^\alpha u\) 指上述連續延拓的值。

## 5. Main Results

**定理（閉包上的正則性判準）。** 設 \(u\in C^k(\Omega)\)。則 \(u\in C^k(\overline\Omega)\) 當且僅當所有 \(D^\alpha u\)（\(|\alpha|\le k\)）在 \(\Omega\) 上一致連續。滿足條件時，各個延拓唯一 [\[1\]](#ref-1) [\[2\]](#ref-2) [\[3\]](#ref-3)。

例如 \(u\in C^2(\overline\Omega)\) 時，\(u\)、梯度的每個分量及所有二階偏導數都能取到連續的邊界值。這正是格林第一恆等式所用的函數正則性。

## 6. Proofs and Derivations

### 一致連續函數的延拓

*Proof.* 設 \(f:\Omega\to\mathbb R\) 一致連續。對 \(x\in\overline\Omega\)，取 \(x_j\in\Omega\) 且 \(x_j\to x\)。因為 \((x_j)\) 是 Cauchy 序列，給定 \(\varepsilon>0\)，可用一致連續性使充分大的 \(j,l\) 滿足 \(|f(x_j)-f(x_l)|<\varepsilon\)。因此 \((f(x_j))\) 是實數中的 Cauchy 序列，有極限。若 \(y_j\in\Omega\) 也趨近 \(x\)，則 \(|x_j-y_j|\to0\)。一致連續性給出 \(|f(x_j)-f(y_j)|\to0\)，所以兩條序列得到相同的極限。定義 \(\widetilde f(x)=\lim_j f(x_j)\)。若 \(x\in\Omega\)，取常數序列可得 \(\widetilde f(x)=f(x)\) [\[3\]](#ref-3)。

為證連續性，對給定的 \(\varepsilon>0\) 取 \(\delta>0\)，使得區域內兩點距離小於 \(\delta\) 時函數值相差小於 \(\varepsilon/2\)。若 \(x,y\in\overline\Omega\) 且 \(|x-y|<\delta/3\)，可以分別用 \(x_j,y_j\in\Omega\) 趨近它們。充分大的 \(j\) 滿足 \(|x_j-y_j|<\delta\)。令 \(j\to\infty\)，便得 \(|\widetilde f(x)-\widetilde f(y)|\le\varepsilon/2<\varepsilon\)。若另一個連續延拓在 \(\Omega\) 上同樣等於 \(f\)，沿著 \(x_j\to x\) 取極限就會得到相同的值。因此延拓唯一 [\[3\]](#ref-3)。 \(\square\)

### 證明正則性判準

*Proof.* 若所有 \(D^\alpha u\) 在 \(\Omega\) 上一致連續，對每個偏導數套用上面的延拓結果即可。反過來，若它們都有連續延拓，因為 \(\Omega\) 有界，\(\overline\Omega\) 由 Heine–Borel 定理為緊緻集。連續延拓在緊緻集上一致連續，限制回 \(\Omega\) 後仍一致連續 [\[1\]](#ref-1) [\[2\]](#ref-2) [\[3\]](#ref-3)。 \(\square\)

## References

1. <span id="ref-1"></span> Lawrence C. Evans, *Partial Differential Equations*, 1st ed., American Mathematical Society, 1998, Appendix A, pp. 617–618.
2. <span id="ref-2"></span> Walter Rudin, *Principles of Mathematical Analysis*, 3rd ed., McGraw-Hill, 1976, Ch. 4, Theorem 4.19.
3. <span id="ref-3"></span> Rajesh K. Srivastava, *MA224: Real Analysis*, Indian Institute of Technology Guwahati, [Theorem 2.60](https://www.iitg.ac.in/rksri/MA224%20Real%20Analysis%202026%20Lecturenotes.pdf#page=36).
