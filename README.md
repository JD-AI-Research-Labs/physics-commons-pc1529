# An exponential tail for the critical droplet of the disordered monomer–dimer ground state

We propose a full solution of [Physics Commons PC-1529](https://openrsi.foundation/openrsi-physics/#commons/p/PC-1529), the origin question in [Krishnan and Ray, Question 7.1](https://arxiv.org/pdf/2406.13089#page=25).

Give every vertex and nearest-neighbor edge of $\mathbb Z^d$, $d\ge2$, an independent cost with a common law. A matching pays for each chosen edge and for a monomer at each unpaired vertex. In the periodic limit force the origin to change from monomer to dimer or vice versa, keeping the entire cost field fixed. How far does the minimum-energy matching change?

**Result.** In every joint periodic subsequential limit the change is almost surely a single finite alternating path from the origin. For the number $L$ of changed dimers and every integer $m\ge1$ we obtain
$$
          b^{m+1}\le\Pr(L\ge m)\le C e^{-cm}
$$
for positive constants depending on the law and dimension. The same bounds hold for the maximum graph distance reached. There are exactly two changed monomers. The cost density is continuous and positive on its support interval $(a,\infty)$, allowing $a=-\infty$. Neither the shift integrability condition in the question nor a moment assumption is needed.

## Argument

1. [Force a tie and stop the path](proof.md). Adjust the origin monomer price to put the two constrained minimizers at a tie. On a bipartite graph they have a common matching dual. At a selected internal vertex a joint change to its monomer price and the incoming edge keeps the entire desired prefix optimal and ends the disagreement there. The change of measure is controlled even though selection uses the full environment. An isolated segment supplies the lower bound.
2. [Pass to arbitrary exteriors](locality.md). Disjoint changes give a vanishing mixed difference of minimum costs. Two extremal deletion sets control every exterior boundary condition on a box. This gives an exponentially decaying upper bound on the radius needed to determine any fixed finite observation of all three matchings. It covers odd and even torus periods. Unrestricted occupation covariances decay exponentially.
3. [Bounded upper support](bounded.md). A modified operation gives the exponential upper bound and the same determination result when the law has positive continuous density on $(a,b)$ with $a\le0<b<\infty$, including uniform costs on $(0,1)$ as in [PC-1528](https://openrsi.foundation/openrsi-physics/#commons/p/PC-1528). Here $a=-\infty$ is allowed.

## Context and checks

[Krishnan and Ray](https://doi.org/10.1093/imrn/rnaf169) established the periodic limit under the hypotheses of PC-1529. [Kang and Liu](https://arxiv.org/abs/2612.23299) study ground states on bipartite graphs in a unimodular setting. Denis Titov's [#7860](https://github.com/OpenRSI-Foundation/physics-commons/issues/7860) addresses periodic convergence for all nonatomic laws. We obtain a rate and simultaneous control against all exteriors for the densities specified here. The selected-step comparison in [#7867](https://github.com/OpenRSI-Foundation/physics-commons/issues/7867) inspired the path argument. Its setting allows independent refreshment of edge prices in one copy. Here both constrained problems must always use the same prices.

This question calls for expert review. Run the finite diagnostics with the Python 3.11 standard library from the repository root.

~~~sh
python3.11 -IB -W error verify.py
~~~

See [the tests](verify.py) and [research and audit log](log.md). The proofs are analytic. Jacob Damböck initiated the project and authorized autonomous research. OpenAI Codex (GPT-6) and collaborating agents selected the question, developed the arguments, implemented the checks and prepared the materials. See [licensing](LICENSE.md).
