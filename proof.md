# Exponential tails for the critical droplet of a disordered matching

We answer [Physics Commons PC-1529](https://openrsi.foundation/openrsi-physics/#commons/p/PC-1529), the vertex question of [Krishnan and Ray, §7, Question 7.1](https://arxiv.org/abs/2406.13089). Write $\nu$ for the common cost law on vertices and edges. We use independence and a continuous density strictly positive on its support interval $(a,\infty)$, allowing $a=-\infty$. No moment or shift-integrability assumption is needed.

**Theorem.** On $\mathbb Z^d$, $d\ge2$, in every joint periodic subsequential limit from the question, the critical droplet is almost surely a finite simple alternating path starting at the origin, together with the two changed endpoint monomers. If $L$ denotes the number of differing dimers, then for every integer $m\ge1$

$$
 b^{m+1}\ \le\ \Pr(L\ge m)\ \le\ C e^{-cm} \tag{1}
$$

for positive constants depending only on the law and the degree. Thus the size counting both dimers and monomers is $L+2$. The same bounds hold for the maximum graph distance reached by the droplet. The estimates below give constants. Moreover, finite observations in the joint periodic limit can be determined from random finite boxes, with exponential tails for their required radii.

The proof uses an operation on a **single common cost field**. It is inspired by the selected-step measure comparison in [Denis Titov, PC-1530, #7867](https://github.com/DTitovAI/physics-commons-research/blob/e9f98ce003a664812cbf5e21fb91ac191afd9778/pc-1530-disagreement-tail/proof.md). That problem has independently refreshed edge costs available. Here replacing the costs in one copy alone is impossible. A dual certificate at a tie makes it possible to terminate the alternating path at a selected vertex in both constrained problems simultaneously. For the passage to the limit we give a separate comparison against every exterior in [locality.md](locality.md). The path-window estimates in [#7860](https://github.com/OpenRSI-Foundation/physics-commons/issues/7860) and [#7861](https://github.com/OpenRSI-Foundation/physics-commons/issues/7861) are related finite-volume comparisons. None of these submissions is needed as a lemma.

## 1. A tied pair on any finite bipartite graph

Let $G$ be a finite simple bipartite graph of maximum degree at most $D$, where $D=2d$ will suffice. A configuration partitions its vertices into edges and singletons, paying the cost of each part once. The partner of a singleton is itself. Fix a nonisolated vertex $o$. Let $A$ be optimal with $o$ a monomer and $B$ optimal with $o$ in a dimer. All finite optimization problems with prescribed inclusions and exclusions have unique minima almost surely when feasible. For each pair of distinct candidates condition on all costs but one distinguishing item.

The differing edges form a single simple path
$$
 o=v_0,v_1,\ldots,v_L,\qquad L\ge1.
$$
Indeed degrees in their union are at most two and colors alternate. The origin has degree one. Any component avoiding it could be exchanged in both configurations, including the endpoint monomers where present. One exchange would improve a constrained optimum, since ties are absent. Apart from $o$ only $v_L$ changes monomer status.

Keeping all other costs, replace the price at $o$ for purposes of the argument by the unique real number $\tau$ at which $A,B$ tie. They both minimize the unrestricted cost at this price, which need not lie in the support. Their constrained choices do not depend on the price at $o$. Use $c_o=\tau$ and $c_v=J_v$ otherwise. There are real potentials satisfying

$$
 z_v\le c_v,\qquad z_v+z_w\le J_{vw}, \tag{2}
$$

with equality for every part used by either optimum. To see this, relax the indicators of all edges and monomers to nonnegative variables with their incident sum at each vertex equal to one. The constraint matrix consists of edge incidence columns and unit columns. After reversing the signs of one color class's rows it is totally unimodular. Indeed in any square minor one can expand along a column having at most one nonzero entry, or all column sums vanish. The polytope is bounded and its vertices are integral by the determinant formula. Linear programming duality now gives (2) with $\sum_v z_v$ equal to the minimum. The sum of the slacks over each optimal partition is zero.

In particular along the path the potentials are fixed by

$$
 z_{v_L}=J_{v_L},\qquad z_{v_i}=J_{v_iv_{i+1}}-z_{v_{i+1}}\qquad(i<L). \tag{3}
$$

No selection of a particular optimal dual off the path is required.

## 2. Stopping the path at an internal vertex

Choose a compact interval $K=[\ell,T]\subset(a,\infty)$ with $T>0$ and let $\rho=1-\nu(K)$. Call an internal vertex $x=v_i$, $1\le i<L$, good if it is at graph distance at least two from $o$ and the costs of all the following items belong to $K$,

* $x$ and its vertex neighbors,
* the edges incident to $x$.

Let $N$ count the good internal vertices. We prove that $N$ has a uniform exponential tail.

Fix a good vertex $x$ and denote its incoming and outgoing path edges by $e=yx$ and $f=xw$, respectively. From (2) and (3),
$$
 \ell-T\le z_y,z_x\le T,\qquad z_b\le T\quad (b\sim x).
$$
Choose $U>T$ and sample $u$ from $\nu$ conditioned on $I=[U,U+1]$. Perform the following edits to the common cost field.

1. Replace $J_x$ by $u$ and $J_e$ by $u+z_y=J_e+u-z_x$.
2. Replace the costs of **every other** edge incident to $x$ by fresh independent samples from $\nu$ conditioned to exceed $U+1+T$. Leave all remaining costs unchanged.

At the same tie price $\tau$ retain all potentials except $z_x$, which is replaced by $u$. They still satisfy (2). The configuration using $e$ stays tight throughout. In the other configuration keep the prefix through $v_{i-1}$, use a monomer at $x$, and copy the first configuration strictly beyond $x$ on the path. This is feasible because the first configuration uses $e$ and the other one used $f$. All its parts are tight as well. Thus these are optimal for their respective constraints even at the original price of the origin. By the measure comparison below the output has no constrained ties almost surely. Its disagreement path is precisely the old prefix ending at $x$.

## 3. Cost of selecting the stopping point

Write $p_J$ for the density and set

$$
 H=[U+\ell-T,U+1+T]\subset(a,\infty),\quad
 h=\nu((U+1+T,\infty)),\qquad
 C_0=\frac{\max_K p_J}{\min_H p_J}\frac{1}{\nu(I) h^{D-1}} .
$$

The constants are finite and positive. For fixed $x$, incident edges $e,f$ in that order and a choice of which constrained optimum uses $e$, restrict the input measure to the event that these are the data of the selected good vertex. Do **not** renormalize this restriction. Its edited measure is at most $C_0$ times the original product law.

Here is the detail accounting for selection using the whole environment. Condition first on all costs except $J_x$ and the costs of the incident edges. Compute both constrained candidates with the extra requirements that one use $e$ and the other $f$. They are fixed under this conditioning because the cost from the unexposed items is constant in each constrained problem. When the specified event occurs these candidates give precisely the old optima. In particular their path and suffix are fixed. When no such candidates or path exist, the restricted part is empty.

Now fix all remaining old costs except $J_e$. On the specified event (3) gives $z_x$ from the suffix starting with $f$, so this value does not depend on $J_e$. At fixed $u$ the edited price of $e$ is a translation of $J_e$ with derivative one. On the event, the old price is in $K$ and the new price is in $H$. Thus the restricted pushforward is bounded by $(\max_K p_J)/(\min_H p_J)$ times $\nu$ for that coordinate. The extra samples have densities relative to their original laws bounded by $1/\nu(I)$ and $1/h$ respectively. Integrating out the discarded old coordinates proves the claimed bound. In particular there is no assumption that a cost has its unconditioned law given the selected path.

For $j\ge1$ select the $j$-th good internal vertex whenever $N\ge j$. Its output has between $j-1-D$ and $j-1$ good internal vertices. The retained prefix has lost the selected vertex, which is now terminal. Earlier vertices can lose goodness only at neighbors of $x$. None can gain goodness, because $J_x$ is now outside $K$ and every earlier vertex whose test touches a changed item is a neighbor of $x$.

The terminal vertex in the output is $x$. Hence when the fixed-data bounds are added there are at most $2D(D-1)$ possible tuples per output. Put $B=2D(D-1)C_0$, $\gamma=B/(1+B)<1$, and $P_j=\Pr(N\ge j)$ with $P_j=1$ for $j\le0$. We obtain
$$
 P_j\le B(P_{j-D-1}-P_j),\qquad
 P_j\le \gamma^{\lceil j/(D+1)\rceil}. \tag{4}
$$

## 4. Counting exceptional sites

Take $K$ so large that
$$
 D\,2^{2D+1}\rho^{1/(2(D+1))}\le 1/2.
$$
This is possible by compact exhaustion. On a fixed simple path of $m$ edges from $o$, consider the $m-1$ internal vertices. At most $D$ of them are neighbors of $o$. Each internal vertex tests at most $2D+1$ items. A vertex cost can occur in at most $D+1$ tests and an edge cost in at most two. If at least $m/2$ internal vertices fail the compact-cost condition, at least $m/(2(D+1))$ distinct tested costs lie outside $K$. A union bound over subsets of the at most $(2D+1)m$ items and over at most $D^m$ deterministic paths gives probability at most $2^{-m}$ for the existence of such a path.

Outside this event $L\ge m$ implies $N\ge\lfloor m/4\rfloor$ for $m\ge4(D+1)$ by looking at the first $m$ edges. Thus on every finite bipartite graph as above,

$$
 \Pr(L\ge m)\le 2^{-m}+
 \gamma^{\lceil\lfloor m/4\rfloor/(D+1)\rceil},\qquad m\ge4(D+1). \tag{5}
$$

The same estimate applies to the disagreement between an unconstrained optimum and the optimum after deleting one vertex, counting differing edges and ignoring the deleted monomer. Indeed the latter optimum is the monomer-constrained one with its fixed monomer removed. If the vertex was isolated or already a monomer there is no edge change.

## 5. Infinite volume and a matching lower exponential order

By [the locality argument](locality.md), every joint periodic limit agrees on finite observations with the limit of free bipartite boxes, in both constrained coordinates and the unconstrained one. Thus (5) transfers, since the first $m$ steps can be seen in a fixed ball. No additional disagreement component can appear in the limit. In finite boxes a disagreement at any particular vertex of distance at least $m$ requires $L\ge m$, and with $L\le m$ every disagreement belongs to the origin path inside the ball of radius $m$. Equivalently, on the cylinder event that the origin path stops by step $m$, disagreement at any given site outside this path is impossible, an assertion that passes to the limit. Take the countable union over sites and $m$. The unrestricted matching equals the constrained one corresponding to its origin status, also by finite observations. This identifies the critical droplet in the question.

For the lower bound fix a straight segment $v_0=o,\ldots,v_m$ of $m$ edges. Choose $t>\max(1,a)$ and require the terminal monomer cost to lie in $[t,t+1]$. Put $z_m=J_{v_m}$. Starting from the far end, require each segment edge cost $J_{v_iv_{i+1}}$ to lie in $[t+z_{i+1},t+1+z_{i+1}]$, setting $z_i=J_{v_iv_{i+1}}-z_{i+1}$. These conditional probabilities are at least
$$
 c_*=\min_{s\in[2t,2t+2]}p_J(s)>0.
$$
All $z_i$ then belong to $[t,t+1]$. Require all other vertex costs on the segment or adjacent to it to lie in $[t+2,t+3]$, and all nonsegment edges incident to the segment to cost more than $2(t+3)$. Set the temporary origin price to $z_0$. No high edge can be selected in an unrestricted optimum, by replacing it with its two monomers. The two alternating coverings of the segment, using monomers at the ends where necessary, both realize the lower bound $\sum_{i=0}^m z_i$ on segment cost. Complete both by the same optimum outside. They solve the two constrained problems even after restoring the true origin cost. Hence $L=m$ and the path reaches distance $m$.

This event has probability at least $b^{m+1}$, where one may take
$$
 b=\min(1,c_*)\nu([t,t+1])\nu([t+2,t+3])^{D+1}
                 \nu((2(t+3),\infty))^{D}.
$$
Indeed there are at most $(D+1)(m+1)$ vertex conditions and $D(m+1)$ nonsegment edge conditions, and the segment edges can be tested sequentially. The argument works in every sufficiently large free box. The fixed path and its stopping event are local, giving the lower bound in the joint limit and proving (1).
