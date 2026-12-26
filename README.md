# Rigidity closure and clique completion in all dimensions

Zirun Nie · Qiuzhen College, Tsinghua University · Version 3.0, 26 December 2026

[Paper](paper.pdf) · [XeLaTeX source](paper.tex) · [File checksums](SHA256SUMS) · [Version 2](https://github.com/GhoulRabbit/rigidity-clique-completion/tree/v2.0) · [Version 1](https://github.com/GhoulRabbit/rigidity-clique-completion/tree/v1.0)

## Closure on every edge subset

On every subset of a minimally weakly saturated graph, rigidity closure equals clique completion in all dimensions. We prove the Dubin–Peled converse in dimension four and for n ≤ d+7 or a K₄,₄-free complement.

Start with a weakly saturated graph of minimum size. Retain an arbitrary subset of its bars. Which other distances are stationary to first order in every infinitesimal motion at a generic placement? Mark the retained pairs. Whenever all but one pair on d+2 vertices are marked, mark the missing pair. Theorem 1.1 proves that the marked pairs at termination are exactly the answer.

The obstacle is cancellation. A missing pair may have many expansions by successive substitutions, and distinct paths can acquire the same weight under every diagonal change of coordinates. Restricting a row expansion to a flat simplex gives a rank-one residue. The coefficients for later rows avoiding the chosen column retain all their algebraic relations. Proposition 4.2 uses these facts to rule out cancellation even for arbitrarily many optimal paths.

## The converse from general-position rigidity

The [first version](https://github.com/GhoulRabbit/rigidity-clique-completion/tree/v1.0) considered sparse separators. The [second version](https://github.com/GhoulRabbit/rigidity-clique-completion/tree/v2.0) settled dimension four. The present version separates the all-dimensional closure theorem from the converse and analyzes a side with three interior vertices through a vector-valued quadratic form. This extends the converse from n ≤ d+6 to n ≤ d+7 and from K₃,₄-free to K₄,₄-free complements. The unrestricted converse in dimensions five and higher remains open here.

The proof is analytic and combinatorial. The Acknowledgment describes my research choices and the work of Astra, an AI assistant from OpenAI. Compile paper.tex three times with XeLaTeX, Times New Roman and TeX Gyre Termes Math.

## Problem and version links

[Dubin and Peled, conjecture after Theorem 1.5](https://arxiv.org/pdf/2612.01128v2#page=4) · [Paper page](https://ghoulrabbit.github.io/rigidity-clique-completion/) · [Version 3.0](https://github.com/GhoulRabbit/rigidity-clique-completion/tree/v3.0) · [Citation](CITATION.cff)

Does infinitesimal rigidity in every general position at the minimum edge count imply weak saturation by cliques? For d ≥ 2 and any K_(d+2)-weakly saturated graph on n ≥ d+1 vertices with dn − d(d+1)/2 edges, the generic rigidity closure of each edge subset is exactly its closure under completion of a clique on d+2 vertices with one pair missing. For the converse from rigidity it suffices to assume that the pure condition of a generic basis does not change sign inside any general-position chamber. The converse holds for d ≤ 4, n ≤ d+7, or a complement containing no K₄,₄. Theorem 1.3 gives a more general local condition.

从一张边数最少的弱饱和图任取一部分边，哪些点对的距离在所有无穷小运动中都保持一阶不变？在泛位置下，答案恰好是反复补齐只差一条边的 d+2 点团得到的点对。这条结论适用于所有维数 d≥2。反向从一般位置刚性判定弱饱和，本文证明了四维、任意维数下顶点数至多 d+7 以及补图不含 K₄,₄ 等情形。

Zirun Nie. Rigidity closure and clique completion in all dimensions. Preprint, version 3.0, 26 December 2026. https://github.com/GhoulRabbit/rigidity-clique-completion/tree/v3.0
