# Exact shielding from the exterior

We use only the one-vertex deletion consequence of [the finite estimate (5)](proof.md). The argument is uniform in the exterior and works for both parities of a torus period.

Write $F(G)$ for the minimum cost of a complete monomer–dimer partition on a finite graph $G$, with $F(\varnothing)=0$. For a vertex $v$ still present, define the deletion value
$$
 X_G(v)=F(G)-F(G-v)
 =\min\left(J_v,\ \min_{w\sim v}\{J_{vw}-X_{G-v}(w)\}\right). \tag{6}
$$
This follows by splitting the configurations according to the part containing $v$. An empty inner minimum is $+\infty$. Use the same costs in every induced subgraph. Almost surely all these finite optimum choices are unique.

## 1. A distant deletion rarely changes the value

Let $G$ be a finite simple bipartite graph of degree at most $D$, and let $v,u$ be different vertices at graph distance at least $R$. We claim
$$
 \Pr\big(X_G(v)\ne X_{G-u}(v)\big)\le C e^{-cR}. \tag{7}
$$
Constants depend only on $D,\nu$ and can change from line to line.

Consider the four optima on $G,G-u,G-v,G-u-v$. Each of the four adjacent comparisons is deletion of a single vertex from a deterministic induced graph. Count that vertex itself in the affected set even if it is an isolated monomer. This set consists of the deletion path vertices including the deleted vertex, or just that vertex. By (5) with a union bound, except on probability $C e^{-cR}$ all four affected sets lie within distance strictly less than $R/2$ of the corresponding deleted vertex, measured in $G$. No independence between the four comparisons is used.

On this event the two changes from $G$ to the single deletions have disjoint vertex supports. Applying both to the optimum on $G$ gives a feasible configuration on $G-u-v$ of cost $F(G-u)+F(G-v)-F(G)$. Every changed part has all its vertices in the corresponding support. For the other direction start with the optimum on $G-u$. Apply simultaneously the change that adds $u$ to recover the optimum on $G$ and the change that deletes $v$ to recover the optimum on $G-u-v$. These changes again have disjoint supports. Together they give a feasible configuration on $G-v$ of cost $F(G)+F(G-u-v)-F(G-u)$. The two inequalities imply
$$
 F(G)+F(G-u-v)=F(G-u)+F(G-v).
$$
This proves (7). The disconnected case also follows directly by additivity.

## 2. Arbitrary boundary deletions

For deterministic weights in a bipartite graph, deleting a vertex other than $v$ in $v$'s color class can only **decrease** $X_G(v)$. Deleting a vertex in the other class can only **increase** it. This follows by induction on the number of vertices in (6). The neighbor $w$ has the opposite color, so the change of its deletion value has the opposite sign, and it enters with a minus. Removing an option from the inner minimum can only increase the result and occurs only when an opposite-color vertex is deleted.

Let $B$ be a deterministic set of vertices at distance at least $R$ from $v$, and write $B_0$ for those in $v$'s color class and $B_1$ for the others. Then for **every** $S\subseteq B$ simultaneously
$$
 X_{G-B_0}(v)\le X_{G-S}(v)\le X_{G-B_1}(v).
$$
Delete each color class separately from $G$, one vertex at a time in fixed order. Distances cannot decrease. Every graph used in this procedure is deterministic, so (7) and a union bound give
$$
 \Pr\{\exists S\subseteq B:\ X_{G-S}(v)\ne X_G(v)\}
       \le C |B| e^{-cR}. \tag{8}
$$
Equality of the two extremal deletion values provides a certificate using the costs in $G$ alone.

## 3. Application to the joint periodic limit

Write $\Lambda_R=[-R,R]^d\cap\mathbb Z^d$ and let $B$ be its outermost vertex layer. Consider the origin $o$ and observations of partners at every $x\in\Lambda_h$, with $0\le h\le R-3$. Free boxes are bipartite. For a finite extension having this box as an induced subgraph with external edges only at $B$, the optimum restricts inside to an optimum with a subset $S\subseteq B$ removed, namely the vertices paired to the outside. This statement remains true with either of the two origin constraints, since a better interior completion would improve the full constrained cost. The subset may differ between the three problems and can depend on all costs.

The following finite list suffices for all three choices, taking $G=\Lambda_R$.

* The constrained monomer uses the free optimum on $G-o$. For the constrained dimer choose the minimizing neighbor $w$ by comparing $J_{ow}-X_{G-o}(w)$ and then use the free optimum on $G-o-w$. The unconstrained choice also compares the minimum with $J_o$.
* For each $H=\{o\}$ or $H=\{o,w\}$ with $w\sim o$, and each observed site $x\notin H$, its free partner in $G-H$ is determined by the candidate costs in (6) using $X_{G-H-x}(z)$ for neighbors $z$ of $x$ still present. The partners of the forced sites are already specified.

Use the list also with $S$ deleted everywhere. No observed site or its neighbors can be deleted by $S$. To compare the answers it suffices to check (8) for the at most $D+D(D+1)|\Lambda_h|$ listed deletion values in their deterministic graphs. Their distances to $B$ are at least $R-h-1$. Consequently outside an event determined inside the box of probability at most
$$
           C(1+|\Lambda_h|)\,|B|\,e^{-c(R-h-1)},                 \tag{9}
$$
all the specified partners agree simultaneously with the free-box answers for **every** extension, in all three problems. Ties in the finite list have probability zero. Even if an exterior creates multiple global minimizers, their restrictions on the observed sites agree on this event.

For a fixed $h$ the bound decays exponentially in $R$. Couple larger boxes to a single i.i.d. lattice field. The first radius where the finite certificates succeed determines the observed partners permanently, and has an exponential upper tail by (9). The limits are measurable in this field. For either parity, a side-$n$ torus with $n>2R+1$ contains the same box as an induced subgraph around the origin. Its internal costs can be coupled exactly to these lattice costs. Its observations then agree with the limit except on the event in (9). This proves joint local convergence with the disorder and uniqueness of the joint periodic limit. In particular it justifies the use of free-box estimates in (1). No estimate on nonbipartite optimization duals is needed.

## 4. A spatial consequence

For the unrestricted model, after translating the box argument to each tested site, there are constants depending only on the dimension and law such that for any two item indicators $I_x,I_y$ at distance $r$,
$$
             |\operatorname{Cov}(I_x,I_y)|\le C e^{-cr}.
$$
Here the distance between items is the minimum graph distance between their incident vertices, using the periodic distance on a torus. This holds in the periodic limit and uniformly on finite tori. Use one endpoint per item. For large $r$ take independent free-box predictors centered at the chosen sites of radii $\lfloor r/(8d)\rfloor$. The boxes are disjoint and embed as required, also on the torus since $r\le dn/2$. The total error probability for the two bounded indicators is at most $C e^{-cr}$ by (9), absorbing the polynomial factor. Replacing the predictors by the true indicators in the product and in the two means gives the estimate. This improves the logarithmic covariance bound proposed in [PC-1531, #7861](https://github.com/OpenRSI-Foundation/physics-commons/issues/7861) for the cost laws considered here.
