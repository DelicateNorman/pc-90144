# Equal decompositions of quantum channels from rank bounds

**Xinglang Zhang** (Independent Researcher) and **Zhiqing Cui** (HKUST)

Physics Commons PC-90144 / Partial result / 17 December 2026

## Result

Write $d$ for the input dimension, $n$ for the output dimension and
$r$ for the Choi rank. All Hilbert spaces are complex. The following
sufficient conditions hold for **every** channel $M_d\to M_n$, without
a commutativity or genericity hypothesis on the channel.

**Theorem 1.** The channel is an equal mixture of $n$ channels of
Choi rank at most $d$ if
$$
                    r^2\le d^2+2dn.                       \tag{1}
$$
There is a strengthening for even term counts. For $n=2^a b$ with $b$ odd, put
$u=\lfloor\sqrt{d^2+2db}\rfloor$. It suffices that
$$
                    r\le d+2^a(u-d+1)-1.                \tag{2}
$$
In particular, $r\le d+n-1$ suffices for every power-of-two output
dimension. These are guarantees, not obstructions outside the bounds.

**Corollary 2.** Independently of the output dimension, for $s=\max(0,r-d)$
there is an equal mixture with $2^{\lceil\log_2(s+1)\rceil}$ terms of
rank at most $d$. This is at most $2s$ for $s\ge1$. The number here
need not equal $n$; in Theorem 1 it does.

For example, at input dimension three the guarantees for outputs
$4,5,6,8$ include ranks through $6,6,8,10$, respectively. For
output dimension $n=2^q$ the improvement over a logarithmic
rank allowance grows with $q$. In the qutrit-to-qutrit case we recover
rank five; we do **not** decide ranks six to nine.

## Relation to earlier work

Ruskai [1, Section 2] records the conjecture. Kumar and Wolf [2,
Theorems 5–7, Corollary 2] obtain, among other results, a general
equal-mixture count at most $2^s$, strong results for qubit input
and for classical–quantum and quantum–classical channels, and a
three-term guarantee allowing unequal weights for qutrits. Qian [3] proves
the strong three-output result for $r\le d+2$ when $d\ge3$ by two
synchronized rank drops, also in a linear formulation. Our approach
covers arbitrary term counts and gives a linear bound for the
unrestricted count. We use the constraint idea in Blagojević, Frick
and Ziegler's proof [4,5] of Dobbins' polytope theorem. The positive
matrix sets below are not in general polytopes. Instead of assuming
connectivity of a skeleton of a curved body, we construct test
directions that expose only small faces.

\newpage

## A small maximizing face with equal measurements

Let $V$ be a finite-dimensional real Euclidean space. For a nonempty
compact convex set $K\subset V$ and $c\in V$ write
$$
 F(c)=\{y\in K:\langle c,y\rangle=\max_{z\in K}\langle c,z\rangle\}.
$$
Dimensions of convex sets mean affine dimensions. We allow $F(c)=K$.

**Lemma 3.** Suppose $p$ is prime and $C_p$ acts orthogonally on
$V$, preserving $K$. For any continuous equivariant map
$f:K\to W_p=\{v\in\mathbb R^p:\sum_i v_i=0\}$, with cyclic coordinate
permutation on $W_p$, some $F(c)$ of dimension at most $p-1$ contains
a zero of $f$.

**Proof, step 1: volume estimate.** Put $D=\dim V$. Within the closed
unit ball of directions consider the set $B_a$ of $c$ for which $F(c)$
contains a Euclidean $p$-ball of radius $a>0$ in some affine $p$-plane.
If $p>D$ the set is empty. Otherwise its $\delta$-neighborhood has
$D$-volume $O_a(\delta^p)$ for $0<\delta<1$.

Indeed, for $y\in F(c)$ and $y'\in F(c')$ the maximizing inequalities
give $\langle y-y',c-c'\rangle\ge0$, so
$$
          \|(c+y)-(c'+y')\|\ \ge\ \|c-c'\|.
$$
Take a maximal $\delta$-separated subset of $B_a$, finite by boundedness.
For each selected $c$ translate the corresponding $p$-ball by $c$.
These translated balls have mutual distance at least $\delta$ and
lie in a common bounded set. Thickening each in the perpendicular
directions by $\delta/3$ gives disjoint cylinders of volume
$C_{D,p}a^p\delta^{D-p}$, with the zero-dimensional factor interpreted
as one. Thus there are $O_a(\delta^{-(D-p)})$ selected points. The
$2\delta$-balls about the selected **directions** cover the required
neighborhood, proving the estimate. No assumption on the smoothness
or affine span of $K$ is involved.

**Step 2: a family of directions.** Let $X$ be the join of $p$ copies
of the discrete group $C_p$, with diagonal translation. A simplex uses
at most one vertex of each copy. Choose one vector independently and
uniformly from the unit ball of $V$ per copy, assign its translates to
that copy's vertices and extend affinely on simplices. This gives an
equivariant $c:X\to V$ with values in the unit ball.

At any fixed point, at least one barycentric coefficient is at least
$1/p$. Conditioning on all other copies gives a distribution of $c(x)$
with density bounded by a constant depending only on $p,D$ (the
case $D=0$ is immediate). In each simplex, take a deterministic
$\delta$-net in barycentric $\ell^1$ distance. There are in total
$O_p(\delta^{-(p-1)})$ points, and $c$ is 1-Lipschitz in that distance
on each simplex. If its image meets $B_a$, some net image lies within
$\delta$ of $B_a$. The union bound gives probability $O_a(\delta)$.
Taking arbitrarily small $\delta$ and then the countable union over
$a=1,1/2,1/3,\ldots$ shows that we can fix one $c$ with
$\dim F(c(x))\le p-1$ everywhere: every convex set of dimension at
least $p$ contains a positive-radius $p$-ball, for example inside a
$p$-simplex. Equivalently one can take the intersection of the net
events along a sequence tending to zero; this needs no measurability
assumption on the original hitting event.


**Step 3: exact synchronization.** For $\eta>0$ let $y_\eta(x)$
maximize $\langle c(x),y\rangle-\eta\|y\|^2$ on $K$. The maximizer
is unique by strict concavity, continuous by compactness and uniqueness,
and equivariant by orthogonality. The join $X$ is $(p-2)$-connected:
joining a space with $p$ points attaches $p$ cones along their common
base, and collapsing one cone gives a wedge of $p-1$ suspensions.
Starting with $p$ points this yields a wedge of $(p-1)$-spheres.
Every nonidentity element acts freely off zero on $W_p$, since its
permutation is a full cycle. By Dold's theorem in the form of [4,
Lemma 4], the equivariant map $f\circ y_\eta$ has a zero $x_\eta$.
For $p=2$ this is also just the intermediate value theorem.

Take a converging subsequence of $(x_\eta,y_\eta(x_\eta))$ as
$\eta\downarrow0$ in $X\times K$. At its limit $(x,y)$, continuity
gives $f(y)=0$. Passing to the limit in the maximizing inequality
against each $z\in K$ gives $y\in F(c(x))$, as required. The
regularization was only used to select continuous maps; we do not
claim that the regularized maximizers themselves lie in small faces.
$\square$

## Rank control for positive matrices

Fix a positive integer $d$. Let $P$ be any positive semidefinite
matrix of rank $r$, and let $L$ be any real linear map on the
Hermitian matrices with target $\mathbb R^{d^2}$. In the rest of the
proof a split into $p$ parts means
$$
        X_i\succeq0,\qquad \sum_i X_i=pP,\qquad L(X_i)=L(P)
                  \quad (1\le i\le p).                     \tag{3}
$$
The parts themselves, **not** their rescalings by $1/p$, have the
specified measurements. They need not be distinct.

**Lemma 4 (prime split).** For prime $p$ and integer $t\ge d$, there
is a split of ranks at most $t$ if
$$
                  r^2\le d^2+p(t^2+2t-d^2).              \tag{4}
$$
For $p=2$ it also suffices that $r\le 2t-d+1$.


**Proof.** If $r\le t$, repeat $P$. Otherwise work on its support.
This loses no possible solutions since $0\preceq X_i\preceq pP$.
In the Euclidean space of $p$ Hermitian $r\times r$ matrices with
the product Frobenius metric, (3) defines a nonempty compact convex
set $K$, invariant under cyclic permutation. Apply Lemma 3 with
$f$ the vector of $(t+1)$-st largest eigenvalues, centered by
subtracting their mean. Ordered eigenvalues are continuous even at
multiplicities. In the resulting tuple $X$ the chosen eigenvalues
are all equal. If they vanish we are done; otherwise all ranks
$r_i$ are at least $t+1$.

Consider variations $D_i$ supported on $\operatorname{ran}X_i$.
The real dimension available before constraints is $\sum_i r_i^2$.
Impose $\sum_iD_i=0$, and $L(D_i)=0$ for the first $p-1$ indices;
the last follows. The surviving space has dimension at least
$$
             p(t+1)^2-r^2-(p-1)d^2.                       \tag{5}
$$
Each surviving direction is two-sided: for small enough $\epsilon>0$
both $X+\epsilon D$ and $X-\epsilon D$ belong to $K$, by strict
positivity on the respective supports. Since their midpoint maximizes
the exposing functional, both endpoints maximize it too. Thus (5)
bounds the dimension of that maximizing face from below. Under (4)
it is at least $p$, contrary to Lemma 3.

For two parts we can instead use the intersection of their supports.
Its complex dimension is at least $2(t+1)-r\ge d+1$ under the second
condition. On the intersection allow any Hermitian $H$ with $L(H)=0$
and use $(H,-H)$. This gives at least $(d+1)^2-d^2=2d+1$ real
two-sided directions, contradicting face dimension at most one.
$\square$


## Arbitrary term counts and dyadic improvement

First extend (4) to every positive integer $n$ in place of $p$.
For $n=1$ this just says $r^2\le (t+1)^2-1$, hence $r\le t$.
For $n=pk$ with $p$ prime, set
$$
              v=\left\lfloor\sqrt{d^2+k(t^2+2t-d^2)}\right\rfloor .
$$
Then $v\ge t$ and, by integrality,
$$
     v^2\le d^2+k(t^2+2t-d^2)\le (v+1)^2-1.
$$
The right inequality gives $r^2\le d^2+p(v^2+2v-d^2)$, so Lemma 4
splits $P$ into $p$ parts of rank at most $v$. The left inequality
permits the induction hypothesis with $k$ terms on **each** part.
All measurements remain $L(P)$ and averaging the $pk$ descendants
recovers $P$. This proves (1) in the linear problem by setting $t=d$.

\newpage

## Halving the excess rank

For a binary split at rank $r>d$, take
$t=d+\lfloor(r-d)/2\rfloor$. Then $r\le2t-d+1$ in both parities.
Hence $a$ successive rounds of halving give $2^a$ parts of rank at most
$$
              d+\left\lfloor\frac{\max(0,r-d)}{2^a}\right\rfloor .
$$
Branches already at or below $d$ can simply be repeated. Under (2)
each part has rank at most $u$, so (1) for $b$ terms finishes the
linear assertion for $n=2^a b$. When $b=1$, $u=d$. Taking the first
power of two strictly above $s$ gives Corollary 2; if $s\ge1$ the
preceding power is at most $s$.

To compare the two cutoffs, put $h=u-d+1>0$. The definition of $u$
gives $2db<2dh+h^2$. Multiplying by $2^a$ yields
$d^2+2dn<(d+2^a h)^2$, so (1) always implies (2) for integer $r$.


**Application to channels.** Take the unnormalized Choi convention
of [6]. Put $P=J(\Phi)$ and $L=\operatorname{Tr}_{\rm out}$,
identifying the input Hermitian matrices with $\mathbb R^{d^2}$.
In a support compression by an isometry $B$ the map is
$X\mapsto\operatorname{Tr}_{\rm out}(BXB^\dagger)$.
The target remains of dimension $d^2$, even if the map has smaller
rank. Every final part, extended to the original space, is positive
and has output partial trace $I_d$. It is therefore the Choi matrix
of a channel with the required rank. Linearity of the Choi
correspondence gives the stated equal mixture. $\square$


## Sources and scope

1. M. B. Ruskai, [Open Problems in Quantum Information
   Theory](https://arxiv.org/abs/0708.1902), Section 2, Conjectures 2–5.
2. N. Kumar and M. M. Wolf, [The Ruskai–Audenaert conjecture &
   equipartitions of positive operators](https://arxiv.org/abs/2607.23066v1),
   Sections 2–4.
3. Q. Qian, [Equal thirds for quantum channels of Choi rank at most
   $d+2$](https://github.com/OpenRSI-Foundation/physics-commons/issues/2022),
   [pinned proof](https://github.com/QingyunQian/OpenProblemHunter/blob/8356efa3d2f646242f5864d4688b5c4452a0182b/problems/commons-dec17/PC-90144/equal.tex).
4. P. V. M. Blagojević, F. Frick and G. M. Ziegler,
   [Barycenters of points that are constrained to a polytope
   skeleton](https://arxiv.org/abs/1411.4417v2), Lemma 4 (Dold's
   theorem, used as stated) and Theorem 2.
5. The same authors, [Barycenters of polytope skeleta and counterexamples
   to the Topological Tverberg Conjecture, via constraints](https://arxiv.org/abs/1510.07984v2),
   Theorem 2.1 and its proof.
6. Q. Qian, [PC-90144, problem statement](https://github.com/OpenRSI-Foundation/physics-commons/issues/1784).

This is an existence argument. Neither the finite checks nor a generic
numerical optimizer is used to infer any infinite family of cases.
