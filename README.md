# General-position rigidity and clique completion in dimension four

Zirun Nie · Qiuzhen College, Tsinghua University · Version 2.0, 26 December 2026

[Paper](paper.pdf) · [XeLaTeX source](paper.tex) · [Checksums](SHA256SUMS) · [First edition](https://github.com/GhoulRabbit/rigidity-clique-completion/tree/v1.0)

## The four-dimensional case

The Dubin–Peled conjecture holds in dimension four. At the minimum edge count, a constant weak sign on each general-position chamber suffices. Generic rigidity closure equals clique completion on every edge subset.

For example, in four dimensions a step takes five vertices and a sixth joined to all but one of them, with all ten edges among the five already present. It adds the last missing pair. Theorem 1.1 identifies every pair forced by generic rigidity from any subset of the given edges.

Two distinct perfect matchings on a four-vertex separator have exactly the same degree vector. Section 3 finds a flat simplex at which an expansion coefficient has a pole while the coefficients of competing rows stay finite and nonzero. Sections 4 and 5 apply this distinction even when an entire degree group would disappear from the separator determinant.

## Editions and proof

The [first edition](https://github.com/GhoulRabbit/rigidity-clique-completion/tree/v1.0) appeared as *General-position rigidity and clique completion at sparse separators*. Its auxiliary enumeration is preserved there. Version 2 removes the separator restriction in dimension four, allows zeros without a sign change and proves the small-side statement directly. The proof uses no computation. In dimensions at least five, configurations of missing pairs outside the scope of Theorem 1.2 remain open.

Compile paper.tex three times with XeLaTeX, Times New Roman and TeX Gyre Termes Math.

## Problem and version links

[Dubin and Peled, conjecture after Theorem 1.5](https://arxiv.org/pdf/2612.01128v2#page=4) · [Paper page](https://ghoulrabbit.github.io/rigidity-clique-completion/) · [Version 2.0](https://github.com/GhoulRabbit/rigidity-clique-completion/tree/v2.0) · [Citation](CITATION.cff)

Does infinitesimal rigidity in every general position at the minimum edge count imply weak saturation by cliques? In dimension four, every graph with 4n − 10 edges that is infinitesimally rigid at every general-position placement is K₆-weakly saturated. A generic rigidity basis has this property exactly when its pure condition never changes sign within a chamber. For any d ≥ 2, the same conclusions hold on up to d+6 vertices and when the complement contains no K₃,₄. Theorem 1.2 gives a more general incidence-matrix criterion.

在四维，一张有 4n−10 条边的图只要在每个一般位置都无穷小刚性，就能逐步补齐只差一条边的六点团，直至得到完全图。每个边子集的泛刚性闭包都恰好等于按这条规则能补出的边集。任意维数下还处理了顶点不超过 d+6、补图不含 K₃,₄ 等情形。

Zirun Nie. General-position rigidity and clique completion in dimension four. Preprint, version 2.0, 26 December 2026. https://github.com/GhoulRabbit/rigidity-clique-completion/tree/v2.0
