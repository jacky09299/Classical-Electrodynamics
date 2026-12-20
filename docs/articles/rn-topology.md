---
title: "Point-Set Topology in Euclidean Space"
prerequisites: []
---

# Point-Set Topology in Euclidean Space

## 1. Overview

在積分定理中，\(\Omega\) 表示積分區域，\(\partial\Omega\) 表示邊界，而 \(\overline\Omega\) 包含區域及其極限點。這篇介紹三者之間的關係，並證明兩個後續會用到的結果：歐氏空間中閉且有界的集合是緊緻的，連通開集中的任意兩點可以用區域內的折線相連。

## 2. Prerequisites

## 3. Definitions

以 \(B_r(x)=\{y\in\mathbb R^n:|y-x|<r\}\) 表示開球。若某個 \(B_r(x)\) 完全包含在 \(E\) 裡，便稱 \(x\) 是 \(E\) 的**內點**。所有內點構成內部 \(E^\circ\)。若 \(E=E^\circ\)，則 \(E\) 是開集。補集為開集的集合稱為閉集 [\[1\]](#ref-1)。

集合 \(E\) 的**閉包** \(\overline E\) 由 \(E\) 及其極限點組成，也等於包含 \(E\) 的最小閉集。換句話說，\(x\in\overline E\) 當且僅當每個以 \(x\) 為中心的開球都與 \(E\) 相交 [\[1\]](#ref-1)。

**邊界**由每個鄰域同時遇到 \(E\) 及其補集的點組成 [\[2\]](#ref-2)。

\[
\partial E=\overline E\cap\overline{\mathbb R^n\setminus E}
=\overline E\setminus E^\circ .
\]

若每個覆蓋 \(E\) 的開集族都有有限子族仍能覆蓋 \(E\)，則 \(E\) 是**緊緻集**。非空集合 \(E\) 是**連通的**，若它無法分成兩個互不相交、非空且在 \(E\) 中相對開的集合。若任意兩點可用連續映射 \(\gamma:[0,1]\to E\) 相連，則稱 \(E\) 為**道路連通** [\[1\]](#ref-1) [\[3\]](#ref-3)。

## 4. Assumptions

以下固定使用 \(\mathbb R^n\) 的歐氏距離。緊緻性定理以 \(E\subseteq\mathbb R^n\) 為對象。折線連通定理則要求目標集合是非空、開且連通的。

## 5. Main Results

**定理（Heine–Borel）。** \(E\subseteq\mathbb R^n\) 緊緻，當且僅當 \(E\) 閉且有界。特別地，有界開集 \(\Omega\) 的閉包 \(\overline\Omega\) 是緊緻集 [\[1\]](#ref-1)。

**定理（連通開集的道路連通性）。** 設 \(U\subseteq\mathbb R^n\) 是非空連通開集。任意兩點可用一條完全位於 \(U\) 內的有限折線相連，因此 \(U\) 道路連通 [\[4\]](#ref-4)。

## 6. Proofs and Derivations

### Heine–Borel 定理

*Proof.* 空集同時是緊緻、閉且有界的，所以以下設 \(E\) 非空。若 \(E\) 緊緻，以原點為中心、半徑為正整數的開球覆蓋 \(E\)。有限子覆蓋中半徑最大的球包含其餘各球，故 \(E\) 有界。為證明 \(E\) 閉，取 \(x\notin E\)。對每個 \(y\in E\)，選取分別含 \(x\) 與 \(y\) 的兩個不相交開球。以 \(y\) 為中心的球形成 \(E\) 的開覆蓋，取出有限子覆蓋後，對應的 \(x\) 鄰域之交仍是 \(x\) 的開鄰域，且與 \(E\) 不相交。因此 \(\mathbb R^n\setminus E\) 開 [\[1\]](#ref-1)。

反過來，閉而有界的 \(E\) 包含於一個閉立方體 \(Q\)。先證明 \(Q\) 緊緻。若 \(Q\) 有一個開覆蓋無法取出有限子覆蓋，把各邊對半切開得到 \(2^n\) 個較小閉立方體，至少有一個仍無法由有限個覆蓋成員覆蓋。反覆選取這樣的子立方體，得到一串巢狀立方體，邊長趨近於零。各座標上的巢狀閉區間有共同點，所以這些立方體有共同點 \(x\)。原開覆蓋中有一個開集包含 \(x\)，因此包含某個 \(B_r(x)\)。當立方體的直徑小於 \(r\) 時，它整個落入這個開集，與選取方式矛盾 [\[1\]](#ref-1)。

最後，給定 \(E\) 的開覆蓋，把開集 \(\mathbb R^n\setminus E\) 加進去便得到 \(Q\) 的開覆蓋。取出有限子覆蓋後，去掉 \(\mathbb R^n\setminus E\) 仍能覆蓋 \(E\)。故 \(E\) 緊緻 [\[1\]](#ref-1)。 \(\square\)

### 連通開集的道路連通性

*Proof.* 固定 \(a\in U\)，令 \(A\subseteq U\) 為能從 \(a\) 沿著 \(U\) 內的有限折線到達的點集。若 \(x\in A\)，取 \(B_r(x)\subseteq U\)。球內任一點可沿線段與 \(x\) 相連，所以整個球都在 \(A\) 裡。若 \(x\in U\setminus A\)，同樣取 \(B_r(x)\subseteq U\)。若球內有一點屬於 \(A\)，再沿線段接到 \(x\) 就會得到 \(x\in A\)，因此整個球都在 \(U\setminus A\) 裡。於是 \(A\) 和 \(U\setminus A\) 都在 \(U\) 中相對開。因為 \(a\in A\) 且 \(U\) 連通，只能有 \(A=U\) [\[4\]](#ref-4)。 \(\square\)

## References

1. <span id="ref-1"></span> Walter Rudin, *Principles of Mathematical Analysis*, 3rd ed., McGraw-Hill, 1976, Ch. 2, §§2.18–2.47.
2. <span id="ref-2"></span> Jiří Lebl, *Basic Analysis I: Introduction to Real Analysis*, [§7.2.3, Closure and boundary](https://www.jirka.org/ra/html/sec_mettop.html).
3. <span id="ref-3"></span> James R. Munkres, *Topology*, 2nd ed., Prentice Hall, 2000, §§23–25.
4. <span id="ref-4"></span> Rice University, *CAAM 401/502 Homework 2 Solutions*, [p. 4, Additional Problem 1](https://www.cmor-faculty.rice.edu/~caam402/HW/HW2_SOL.pdf#page=4).
