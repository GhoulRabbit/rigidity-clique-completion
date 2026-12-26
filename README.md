# General-position rigidity and clique completion at sparse separators

Zirun Nie · Qiuzhen College, Tsinghua University · Version 1.0, 26 December 2026

[Paper](paper.pdf) · [Source](paper.tex) · [Checksums](SHA256SUMS)

The Dubin–Peled conjecture holds in every dimension on up to d+6 vertices, and without a size bound when the complement is K₃,₄-free. Generic rigidity closure then agrees with clique completion on every edge subset.



## Verification

Compile paper.tex with XeLaTeX until the references stabilize. The fonts are Times New Roman and TeX Gyre Termes Math. The paper gives mathematical proofs. This version does not include a Lean formalization.

## Problem and version links

[Dubin and Peled, conjecture after Theorem 1.5](https://arxiv.org/pdf/2612.01128v2#page=4) · [Paper page](https://ghoulrabbit.github.io/rigidity-clique-completion/) · [Version 1.0](https://github.com/GhoulRabbit/rigidity-clique-completion/tree/v1.0) · [Citation](CITATION.cff)

Does infinitesimal rigidity in every general position at the minimum edge count imply weak saturation by cliques? In dimension d ≥ 2 consider a graph with dn − d(d+1)/2 edges rigid at every general-position placement. For A contained in the edge set, generic rigidity closure equals K_(d+2) completion if, on every d-set disjoint from a copy of K₃,₄ in the graph complement, the pairs missing from A form at most one cycle and that cycle is odd. Taking A to be the full edge set proves weak saturation, in particular in dimension four when the complement contains no disjoint K₃,₄ and 4-cycle.

边数最少且在每个一般位置都无穷小刚性的图是否一定弱饱和？任意维数上，顶点至多 d+6 或补图不含 K₃,₄ 时成立，且每个边子集的泛刚性闭包都等于团补边闭包。四维时只需排除补图中互不相交的 K₃,₄ 与四圈。

Zirun Nie. General-position rigidity and clique completion at sparse separators. Preprint, version 1.0, 26 December 2026. https://github.com/GhoulRabbit/rigidity-clique-completion/tree/v1.0
