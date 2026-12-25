# Bounded upper support, including uniform costs

This supplement concerns [PC-1528](https://openrsi.foundation/openrsi-physics/#commons/p/PC-1528), where [#7860](https://github.com/OpenRSI-Foundation/physics-commons/issues/7860) already proposes qualitative periodic convergence for all nonatomic laws. We give **exponential** determination from the local weights, simultaneously against all exterior conditions, for a subclass including the uniform law in the question. The estimate applies to the constrained and unconstrained problems and their coupling.

Suppose that the cost law has a positive continuous density on $(a,b)$ with $-\infty\le a\le0$ and $0<b<\infty$, and is supported there up to endpoints, with no atoms. The upper tail argument in [proof.md](proof.md) used the ability to make every competing edge very expensive. Here that operation may be impossible. Instead we make a small change at a vertex where the monomer can be made tight. The exponential **upper** bound on the number of differing dimers and all the conclusions of [locality.md](locality.md) still hold. We make no lower-tail assertion for this extension.

## Which vertices can be used?

Use the finite bipartite problem of [proof.md](proof.md), with the potentials (2)–(3) there. Take $K=[\ell,T]\subset(a,b)$ with
$$
 D\,2^{2D+1}(1-\nu(K))^{1/(4(D+1))}\le1/2.
$$
Take $T>\max(0,\ell)$. Use the same distance and compact-cost tests as in §2 there, and in addition require
$$
                      z_x\ge \ell/2.
$$
Call these vertices eligible. The potential at any internal vertex on the path is fixed uniquely by (3), so this is a well-defined event. Since $a\le0$ we have $\ell/2>a$. At any two consecutive internal vertices passing the original tests at least one potential is at least $\ell/2$ by tightness of their common edge.

For counting it is useful to group the internal vertices of a prefix of $m$ edges into $\lfloor(m-1)/2\rfloor$ disjoint consecutive pairs. At most $D$ pairs contain a neighbor of $o$. If at least $m/4$ vertices fail the compact-cost tests, at least $m/(4(D+1))$ distinct costs lie outside $K$. The path union bound of §4 then gives probability at most $2^{-m}$ of such a prefix anywhere starting at $o$. Off this event, for $m\ge8(D+1)$ there are at least $\lfloor m/8\rfloor$ eligible vertices whenever $L\ge m$.

## Making a monomer tight

Set $\eta=(b-T)/5$. At the selected eligible vertex $x$, take $u$ uniform on $[z_x+\eta,z_x+2\eta]$, replace $J_x$ by $u$, and replace $J_e$ on the entering edge by $J_e+u-z_x$. Replace all other edges incident to $x$ by independent samples conditional on their prices exceeding $T+2\eta$. The new monomer price lies in $[\ell/2+\eta,T+2\eta]$ and the new entering price lies in $[\ell+\eta,T+2\eta]$, both compactly inside the support. Indeed $z_x\le J_x\le T$. For every neighbor $w$,
$$
 u+z_w\le J_{xw}+2\eta\le T+2\eta .
$$
Thus the same dual and prefix argument applies with $z'_x=u$. All other potentials on the retained prefix are unchanged, since the incoming price was increased by precisely $u-z_x$.

The conditional comparison of §3 remains valid. With the candidates and discarded coordinates fixed there, the center $z_x$ is a function of the suffix and independent of the free variable $J_e$ in the translation. A uniform bound on the density relative to the original law for each tuple is
$$
 C_0=
 \frac{\max_K p_J}{\min_{[\ell+\eta,T+2\eta]}p_J}
 \frac1{\eta\min_{[\ell/2+\eta,T+2\eta]}p_J}
 \,\nu((T+2\eta,b))^{-(D-1)} .
$$

Let $P_j$ now be the probability of at least $j$ eligible internal vertices, with $P_j=1$ for $j\le0$. When stopping at the $j$-th one, the number remaining lies between $j-1-D$ and $j-1+D$. Only neighbors of the stopping vertex can change a compact-cost test. Their potential tests on the prefix are unchanged. The output terminal still identifies the stopping vertex. Thus, writing $B=2D(D-1)C_0$,
$$
 P_{j+D}\le P_j\le B(P_{j-1-D}-P_{j+D}),\qquad j\ge1 .
$$
This gives geometric decay with step $2D+1$. Together with the path count it proves the exponential upper bound. The arguments in [locality.md](locality.md) require only this bound and uniqueness of finite choices, and therefore apply verbatim.
