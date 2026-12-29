# 1. Excess energy in vortex crystals

**Xinglang Zhang** (Independent Researcher) and **Zhiqing Cui** (HKUST)\
Equal proposers, including supervision and computing resources.

In a rotating superfluid, many different arrays of straight vortices can be stationary in the rotating frame. How much extra energy can a local minimum store? We ask this in the unbounded planar point-vortex approximation, without wall images. The same energy describes like-signed logarithmic defects in a quadratic trap.

## Question

Take $N\ge2$ identical defects at distinct $z_1,\ldots,z_N\in\mathbb C$. Use natural logarithms and units with energy
$$
 E_N(Z)=\frac12\sum_{i=1}^N |z_i|^2-\sum_{i<j}\log|z_i-z_j|,\qquad
 e_N=\min_Z E_N(Z).
$$
A minimum exists by confinement and the divergence at collisions. Let $\mathcal L_N$ contain all local minima in the ordinary Euclidean topology of the full configuration space. They need not be strict, even modulo common rotations. In particular we impose no discrete symmetry, lattice, fixed impulse, or ring constraint.

**Is it true that**
$$
 \lim_{N\to\infty}\ \sup_{Z\in\mathcal L_N}
 \frac{E_N(Z)-e_N}{N}=0\,? \tag{1}
$$
A disproof could give $c>0$ and arbitrarily large $N$ with a local minimum at least $cN$ above some competing array. It would not require identifying a ground state.

## Why the scale matters

For the unit-disk convention in [1], (8), take $\omega=1/(2\pi)$ and $x_i=z_i/\sqrt N$. Up to an additive constant our energy is $2\pi$ times theirs. In the rotating model [2], (3), take $2\pi\omega=1$ and divide by two, again ignoring a constant. Neither a continuum density nor a comparison of order-$N^2$ terms resolves (1).

\newpage

# 2. Results offered for review

Let $R=\sqrt N$, $D_R=\{|z|\le R\}$. Call a configuration **second-order stationary** if it is critical and its real Hessian is positive semidefinite. We prove the following bounds for this entire class, with absolute constants:
$$
\begin{aligned}
 &\min_{i\ne j}|z_i-z_j|\ge1,\qquad
 d_{\rm H}(\{z_i\},D_R)\le C,\\
 &\left|\#\{z_i\in B\}-\frac{|B\cap D_R|}{\pi}\right|
 \le C(1+\mathrm{radius}(B)),\\
 &E_N(Z)=\frac38 N^2-\frac14 N^2\log N+O(N).
\end{aligned} \tag{2}
$$
Here $d_{\rm H}$ is Hausdorff distance, $B$ is any disk, and $|\cdot|$ on regions denotes area. In particular the supremum in (1) is bounded. We do not know whether the order-$N$ term is universal among local minima.

## Ingredients

The Hessian controls the local complex field. We obtain a bounded-distance estimate all the way to the edge by rescaling a putative large gap. In the rescaled limit, a Lipschitz analytic continuation argument forces a convex contact set. An exact stress identity fixes the position of its boundary. These estimates do not use the ability to move a particle an arbitrary distance at no gain in energy.

## Concentric rings and finite examples

We also construct discrete equilibria converging, along subsequences, to any fixed finite set of equilibrium rings, including the two-ring example in [1]. This addresses their first question on p. 27 in the weak-limit sense. The approximants are unstable. An increasing number of rings is a different issue; we give a necessary resolution scale.

Finally we certify pairs of distinct local minimum energies at eight sizes up to $N=200$. These give finite lower bounds on the supremum, not a nonzero asymptotic lower bound.


\newpage

# 3. A uniform Lipschitz field

At a critical point, and for any complex vector $v$ of displacements,
$$
 \sum_{j\ne i}\frac1{z_i-z_j}=\bar z_i,\qquad
 D^2E_N[v,v]=\|v\|^2+\Re\sum_{i<j}
                   \frac{(v_i-v_j)^2}{(z_i-z_j)^2}.
 \tag{3}
$$
Multiply the first identity by $z_i$ and sum to get $\sum |z_i|^2=N(N-1)/2$. Write the complex quadratic sum as $v^T M v$ with $M$ symmetric. Semidefiniteness and common phase shifts give $|v^TMv|\le\|v\|^2$. Polarizing on unit vectors using $u\pm v$ gives $|u^T Mv|\le1$. Thus
$$
 |z_i-z_j|^{-2}\le1,\qquad
 \left|\sum_{j\ne i}(z_i-z_j)^{-2}\right|\le1.
$$
Separation bounds the number of points in a unit-width annulus of radius $s$ by $C(1+s)$ by packing. In particular $\sum_{j\ne i}|z_i-z_j|^{-3}\le C$, and splitting the absolute first-power sum at $R$ gives $|z_i|\le CR$ by (3).

## Regularization

Set $g(z)=\sum_i (z-z_i)^{-1}$. On $0<|t|\le a=1/4$,
$$
 g(z_i+t)=1/t+\bar z_i+O(|t|),\quad
 g'(z_i+t)=-1/t^2+O(1),
$$
by the diagonal and third-power bounds. The maximum principle applied to $g'$ outside the core disks gives a uniform bound there. Replace $1/t$ inside each core by $\bar t/a^2$ to obtain $\tilde g$. This continuous field is globally Lipschitz with absolute constant, agrees with $\bar z_i$ at the particles, and is analytic outside the cores. Its complex conjugate is a real gradient: the radial logarithmic potential of each point has been continued inside by a matching quadratic.


\newpage

# 4. First the macroscopic disk

Let $L=d_{\rm H}(\{z_i\},D_R)$. We first show $L=o(R)$ as $N\to\infty$. Extract any Hausdorff limit $K$ of the sets $\{z_i/R\}$, using the radius bound. Along a further subsequence $\tilde g(Rw)/R$ converges locally uniformly to a Lipschitz function $G(w)$ by page 3 and compactness. It equals $\bar w$ on $K$ and is analytic off $K$. At infinity $G(w)=1/w+O(1/|w|^2)$ by total mass and the radius bound.

Now $wG(w)$ has imaginary part zero on $K$ and tending to zero at infinity. By the maximum principle it is real everywhere, hence constant on every complementary component. On the unbounded component it equals one. The boundary of that component must therefore lie on the unit circle. The component contains all of $|w|>1$ by connectedness there. It cannot enter $|w|<1$, since it would then contain zero. Thus the entire unit circle belongs to $K$.

Any remaining complementary component is bounded. Its boundary must likewise lie on a circle about zero, since $wG$ is constant on the component. Such a bounded component can only be the inside of that circle, again impossible by evaluation at zero (a single boundary point cannot enclose a bounded open set). Hence $K=D_1$. This works for every subsequence.


## A bound inside the expanded disk

Every point of $D_{R+L+1}$ is within $2L+1$ of some particle by radial projection and definition of $L$. Page 3 gives
$$
 |\tilde g(z)-\bar z|\le C(1+L)\qquad (|z|\le R+L+1).
 \tag{4}
$$
Outside the cores we can use $g$ here. This estimate on its own does not fix the edge to within a bounded distance. We next exploit cancellation of the singularities in a quadratic expression.

\newpage

# 5. A stress identity

Off the particles put
$$
 F=g-\bar z,\qquad T=F^2+g',\qquad
 \partial_{\bar z}=(\partial_x+\mathrm i\partial_y)/2 .
$$
At every particle $F(z_i+t)=1/t+O(|t|)$ by stationarity. Thus $T$ is bounded in the punctured cores, uniformly. In particular
$$
 \partial_{\bar z}T=-2F \quad\text{in distributions},\qquad
 \sup_{D_s\setminus\{z_i\}}|T|\le C(1+L)^2,\qquad s=R+L+1 .
 \tag{5}
$$
Indeed away from the particles this is direct differentiation. Boundary integrals on shrinking circles vanish by boundedness, and $F$ is locally integrable. The estimate outside the cores follows from (4) and the bound for $g'$.

## Exterior measurement

For $|w|>s$ we have exactly
$$
 \int_{D_s}\frac{F(z)}{(\bar w-\bar z)^2}\,dA(z)
 =-\pi\overline{\left(g(w)-\frac{N}{w}\right)} .
 \tag{6}
$$
Here $dA$ is planar area. To see this, expand the denominator in powers of $\bar z$. For $k\ge0$,
$$
 \int_{D_s}\frac{\bar z^k}{z-z_i}\,dA(z)
 =-\frac{\pi\bar z_i^{k+1}}{k+1}.
$$
On circles inside $|z_i|$ the angular mean comes from $-z^k/z_i^{k+1}$ in the expansion of the pole, and outside it the mean is zero. This also treats $z_i=0$ directly. The background term $-\bar z$ contributes zero in (6). Sum the geometric series to conclude.

\newpage

# 6. The field seen from outside

Integrate by parts in (6) using (5). For $t=|w|-s>0$ the boundary and area terms are bounded by $C(1+L)^2$ times, respectively,
$$
 \int_{\partial D_s}\frac{|dz|}{|w-z|^2}
 =\frac{2\pi s}{|w|^2-s^2},\qquad
 \int_{D_s}\frac{dA}{|w-z|^3}\le\frac{2\pi}{t}.
$$
The boundary formula follows by the geometric series, the area bound by integrating outside the radius-$t$ disk about $w$. Thus
$$
 |g(w)-N/w|\le C(1+L)^2/t .
 \tag{7}
$$
The gain at distances large compared to $L$ will fix the location of a limiting straight edge.

## Rescaling a gap

Suppose now that $L\to\infty$ along a sequence. By page 4, $L/R\to0$. About a center $z_*$ within $O(L)$ of a particle use coordinates $z=z_*+Lw$ and fields
$$
 G_N(w)=\frac{\tilde g(z_*+Lw)-\bar z_*}{L}.
$$
We may rotate the entire configuration before doing this. By compactness pass to a locally uniform limit $G$ of these fields and of the distance functions to the rescaled particle sets, denoting the limiting closed set by $K$. Indeed the distance functions are 1-Lipschitz and locally bounded; extracting nearest points shows that their limit is distance to its zero set.

The function $G$ is globally Lipschitz, equals $\bar w$ on $K$, and is analytic off $K$. Moreover $w-\overline{G(w)}$ is the gradient of a real $C^{1,1}$ potential $U$, since this is true before passing to the limit and integrals along closed paths pass to the limit. Off $K$ we have $\Delta U=2$. The set $K$ in the applications below will contain at least two points.


\newpage

# 7. Convexity in the gap limit

We show $G$ of page 6 is 1-Lipschitz if $K$ contains two distinct points. If $K$ has area zero, $\partial_{\bar w}G=0$ distributionally by Lipschitz continuity and analyticity off $K$. Thus $G$ is entire affine (mollify and use Liouville on the derivatives), and two points of contact force derivative of modulus one.

## Boundary comparison for positive area

Suppose $K$ has positive area. A bounded analytic function off $K$ with boundary upper limits of its modulus at most one, except possibly at one point $p\in K$, has modulus at most one there. For completeness take a compact positive-area portion $K_0\subset K$ and use
$$
 B(w)=C_0+2\fint_{K_0}\log|w-\xi|\,dA(\xi)-\log|w-p|.
$$
The average potential is continuous and finite everywhere by local integrability and bounded density. Thus $B$ is harmonic off $K$, tends to infinity at infinity and at $p$, and can be made positive by a constant. Subtract $\epsilon B$ from the modulus, apply the subharmonic maximum principle on the complement truncated near $p$ and infinity, then send $\epsilon$ to zero.

Apply this first to
$$
 \frac{G(w)-G(p)}{w-p}
$$
for every $p\in K$, using $G=\bar w$ there. Hence the Lipschitz bound with constant one holds between any point and any contact. Repeat with $p$ off $K$, where the singularity is removable and all boundary bounds now hold (use any exceptional point in the barrier). This proves the assertion.

## Consequence

Since $\nabla U=w-\overline G$, the gradient is monotone by Cauchy–Schwarz and $U$ is convex. All points of $K$ are global minima. Every open set of minima is contained in $K$ since $\Delta U=2$ outside it. In particular if the closed convex hull of $K$ has interior, it equals $K$ by continuity and closedness.


\newpage

# 8. Excluding a large empty region

If the Hausdorff distance is attained at a point $z_*\in D_R$ with distance $L$ to the particles, first consider $(R-|z_*|)/L\to\infty$. At the scale of page 6, every fixed point of the plane is then within one of $K$. In particular its closed convex hull is the entire plane by separation by lines. Page 7 gives $K=\mathbb C$, contradicting $\mathrm{dist}(0,K)=1$.

In the remaining cases, after a subsequence and rotation, either a point of the disk realizing the gap lies at $R-\beta_N L$ with $0\le\beta_N\to\beta<\infty$, or a particle lies at $R+L$. In either case center the rescaling at $z_*=R$. By the two directions of the Hausdorff bound,
$$
 K\subset\{\Re w\le1\},\qquad
 \mathrm{dist}(w,K)\le1\quad(\Re w\le0).
$$
Indeed any fixed point with strictly negative real part is in the rescaled disk eventually; use continuity at zero real part. Page 7 applies, and $K$ must be a half-plane $X=\Re w\le\alpha$, $-1\le\alpha\le1$. To see this, any finite supporting upper bound for a nonzero linear functional requires the functional to be a positive multiple of $X$, by the distance bound. Intersect the corresponding half-planes.

## Determining the field

On $X>\alpha$, $G(w)=2\alpha-w$. In fact $G$ has exactly those boundary values by contact. Subtract this affine function, extend by zero to the other side, and apply Morera's theorem across the line. Therefore
$$
 G(w)-\bar w=-2(X-\alpha)_+ .
$$
The limit so far still permits either an outward or an inward shift.


\newpage

# 9. Determining the edge

Use (7) at $w_{\rm out}=R+LX$ with fixed real $X>2$. As $L\to\infty$,
$$
 \frac{N/(R+LX)-R}{L}=-\frac{X}{1+LX/R}\longrightarrow -X .
$$
The left side with $N/(R+LX)$ replaced by $g(R+LX)$ tends instead to $G(X)=2\alpha-X$. Inequality (7) bounds the limiting difference in modulus by $C/(X-1)$, so $\alpha=0$ by sending $X$ to infinity.

If a particle lay at $R+L$, the point $1$ would now be in $K=\{X\le0\}$, impossible. In the empty-disk case we would have $\mathrm{dist}(-\beta,K)=1$, also impossible. This proves the uniform Hausdorff estimate of (2).

## Counting particles

Let $\mu$ be the sum of the uniform probability measures on the core disks, and $\sigma=\pi^{-1}\mathbf1_{D_R}dA$. Their Cauchy transforms are $\tilde g$ and
$$
 g_0(z)=
 \begin{cases}\bar z,& |z|\le R,\\ N/z,& |z|>R,\end{cases}
$$
by circular averaging of each logarithmic field. Equations (4) and (7), enlarging the radius in (4) by one using Lipschitz continuity, give
$$
 |\tilde g-g_0|\le C\ \text{everywhere},\qquad
 |\tilde g-g_0|\le C/(|z|-s)\ \text{for }|z|>s+1 .
 \tag{8}
$$
In (4)'s exterior strip $|\bar z-N/z|=O(1)$ since $L=O(1)$. The divergence of the conjugate field difference is $2\pi(\mu-\sigma)$, so integration on any disk bounds the mass discrepancy by a constant times its perimeter. Replacing cores by points costs at most $C(1+\mathrm{radius})$ by separation and packing along the boundary. This proves the counting assertion of (2).

\newpage

# 10. Energy on the particle scale

For bounded compactly supported densities of mass $N$ write
$$
 I(\nu)=\frac12\int |z|^2\,d\nu-\frac12\iint\log|z-w|\,d\nu(z)d\nu(w).
$$
The logarithmic potential of $\sigma$ is $N\log R+(|z|^2-R^2)/2$ inside $D_R$ and $N\log|z|$ outside, by page 9 and continuity. Hence
$$
 I(\sigma)=3N^2/8-(N^2/4)\log N,\qquad
 I(\mu)-E_N=N(a^2/4-\tfrac12\log a+1/8).
$$
For the latter, disjoint cores preserve cross interactions by the mean value property, the mean added squared radius is $a^2/2$, and the self average of the logarithm on each core is $\log a-1/4$ by the same potential formula.

## Difference of the two continuum energies

Put $P(z)=|z|^2/2-\int\log|z-w|\,d\sigma(w)$. Then
$$
 I(\mu)-I(\sigma)=\int [P(z)-P(0)]\,d\mu(z)
   +\frac1{4\pi}\int_{\mathbb C}|\tilde g-g_0|^2\,dA .
 \tag{9}
$$
Indeed expand the square in the measures and integrate by parts for the potential of $\mu-\sigma$. It is $O(1/|z|)$ at infinity with gradient $O(1/|z|^2)$ for fixed $N$ since the mass is zero, so no boundary term remains.

The first integrand vanishes on the disk and is $O(1)$ on the support of $\mu$ by the bounded thickness estimate and $P'(R)=0$ in radial coordinates. For the second term use (8) up to $s+1$ and then its decay up to $2s+2$. The latter annulus costs $O(s)$ by radial integration. Outside it, $\tilde g-g_0$ is analytic with a zero of order at least two at infinity. Applying the maximum principle to $z^2(\tilde g-g_0)$ gives a bound $Cs/|z|^2$ on the difference there. This proves (2).


\newpage

# 11. What can still differ between minima?

The first integral of (9) is actually $O(R)$ since the part outside $D_R$ involves only particles within a bounded distance of the rim, numbering $O(R)$ by packing. The exterior part of the field integral is likewise $O(R)$ by the proof on page 10. Thus, putting
$$
 W_Z(w)=|\tilde g(w)-\bar w|^2\quad (w\in D_R),
$$
for any two second-order stationary arrays $Z,Z'$ we have
$$
 \frac{E_N(Z)-E_N(Z')}{N}
 =\frac1{4\pi N}\int_{D_R}(W_Z-W_{Z'})\,dA+O(N^{-1/2}).
 \tag{10}
$$
Both functions inside are uniformly bounded. Even removing a boundary layer of width $o(R)$ cannot change the difference by order one in (10). An extensive excess would therefore require different field intensities in the interior, not just an anomalous edge energy.

## Consequence for concentric shells

Any sequence in this class, rescaled by $1/R$, converges in empirical distribution to the uniform unit disk by the counting bound. In fact to put **all** the particles within distance $b$ of $m$ concentric circles about zero in our unscaled units requires
$$
 2m(b+C)\ge R .
$$
Indeed the radial interval $[0,R]$ must be covered by the intervals of radius $b+C$ about their radii by the Hausdorff bound. This rules out a bounded number of shells with $o(R)$ thickness, and even $o(\sqrt N)$ shells of bounded thickness. It does not exclude a growing number of diffuse rings.

The distinction between arbitrary critical points and local minima matters here. Next we show that any fixed positive mass partition into equilibrium rings really can arise at discrete critical points.

\newpage

# 12. Discrete approximation of equilibrium rings

Use $x_i=z_i/\sqrt N$ and drop an additive constant. The energy is now
$$
 \mathcal H=\frac N2\sum_i |x_i|^2-\sum_{i<j}\log|x_i-x_j|.
$$
Let $m_1,\ldots,m_s>0$ sum to one and $\nu_r$ be uniform probability on the circle of radius $r$. Define $r_j^2=\sum_{i<j}m_i+m_j/2$. These are the stationary radii under fixed masses by the interaction $\log\max(r_i,r_j)$ averaged over each pair of circles. We show that
$$
 \sum_{j=1}^s m_j\nu_{r_j}
$$
is the weak limit of empirical measures of exact discrete critical points along a sequence $N\to\infty$. No mass stationarity condition is needed, so the solution of [1], (61), is included.

## Rational masses first

Write $m_j=k_j/K$ with $K=\sum k_j$. Fix these integers and let $\ell\to\infty$, $N=\ell K$, $n_j=\ell k_j$. Start with regular $n_j$-gons, each with a vertex on the positive real axis, of radii $a_j$ given by
$$
 Na_j^2=\sum_{i<j}n_i+(n_j-1)/2 .
$$
They are critical for a reference energy: in each interaction between rings $i<j$ replace the sum of negative logarithms by
$$
 -n_i\sum_{x\text{ on ring }j}\log|x|.
$$
Here membership means a label, not a radial constraint on variations. The tangential forces vanish, and each self interaction contributes $-(n_j-1)/2$ per particle to the logarithmic radial derivative, since each pair shares $-1$ equally. The radii tend to the prescribed distinct positive $r_j$.


\newpage

# 13. Invertibility in a symmetry class

At each initial vertex $x$ use the chart $x\mapsto x\exp(\rho+\mathrm i\theta)$. Work in the linear subspace of displacements fixed by simultaneous rotation by $2\pi/\ell$ with relabeling and reflection in the real axis with relabeling. In each ring the real lists $\rho,\theta$ repeat after $k_j$ entries, and are respectively even and odd under index negation. Any critical point in this subspace is a full critical point: the energy is invariant and the gradient at a fixed vector belongs to the fixed subspace. The chart is locally invertible.

## Hessian of the reference energy

In a ring of size $n=n_j$ write $a=a_j$. Its quadratic second derivative is
$$
 2Na^2\sum_l \rho_l^2+
 \sum_{l<t}\frac{(\theta_l-\theta_t)^2-(\rho_l-\rho_t)^2}
                     {4\sin^2(\pi(l-t)/n)} .
 \tag{11}
$$
The reference interactions between rings are linear in the chart. For a within-ring pair factor the exponential difference into the exponential of the mean and twice the hyperbolic sine of half the difference. The second derivative of minus log sinh at the imaginary half-difference gives (11).

On mode $q=0,\ldots,n-1$ the positive difference form in (11) has eigenvalue
$$
 \sum_{j=1}^{n-1}\frac{1-\cos(2\pi qj/n)}{4\sin^2(\pi j/n)}
 =q(n-q)/2 ,
$$
by summing the squared modulus of a geometric series of length $q$ over the roots of unity and omitting 1. Nonconstant allowed modes have $q$ a multiple of $\ell$, so these eigenvalues are at least $\ell^2/2$. No angular constant survives the reflection. The radial constant has eigenvalue $2Na^2\asymp\ell$. Thus the restricted Hessian at zero has inverse norm $O(1/\ell)$ in Euclidean norm, with constants allowed to depend on the fixed integers.


\newpage

# 14. Restoring the full interaction

Each deformed ring in this subspace consists of $k_j$ regular $\ell$-orbits with complex representatives $A$. For a pair of such orbits on different rings, with representatives $A,B$ in increasing radial order, the difference from the reference energy is exactly
$$
 -\ell\log|1-(A/B)^\ell|.
$$
This follows by factoring $X^\ell-A^\ell$ at each point on the outer orbit. In a fixed small chart ball the ratios have modulus at most $\kappa<1$ independent of $\ell$. The formula and its derivatives through order two in the subspace are therefore $O(e^{-c\ell})$ for some $c>0$: differentiating introduces only polynomial factors. There are a fixed number of orbit pairs.

On the much smaller ball of radius $\ell^{-2}$, derivatives of order three of the reference energy are polynomially bounded in $\ell$. Indeed within each initial ring distances are at least a constant times $1/\ell$, still true on this ball. Each differentiated pair costs at most $C\ell^3$, there are $O(\ell^2)$ pairs, and trap derivatives have polynomial bounds too.

## A nearby critical point

Let $B_0$ be the restricted reference Hessian at zero. For the restricted full energy in the chart use the iteration
$$
 b\longmapsto b-B_0^{-1}\nabla\mathcal H(b).
$$
On the closed ball of radius $e^{-c\ell/2}$ its derivative norm tends to zero by the above bounds and page 13, and the displacement of zero is $O(e^{-c\ell}/\ell)$. Thus for all sufficiently large $\ell$ the map contracts this ball into itself. The resulting full equilibria have the claimed convergence for rational masses by uniform spacing in the initial rings and vanishing perturbations.

For arbitrary fixed positive masses take successive rational approximations and at each step choose $\ell$ large enough for existence and vanishing radius, mesh and chart errors. This diagonal sequence works since the target radii are continuous in the masses. It does not assert existence at every integer $N$. By (2) the Hessian has a negative direction eventually, since the fixed ring limit is not the disk.


\newpage

# 15. Certifying genuine local minima

**pairs.json** contains centers $x\in\mathbb R^{2N}$ in the **original** units of page 1. For each, $N\le200$. With $Jx$ the infinitesimal rotation, **verify.py** checks
$$
 \min_{i\ne j}|x_i-x_j|>1,\quad
 \|\nabla E_N(x)\|<10^{-23},\quad
 H=D^2E_N(x)+\frac{Jx(Jx)^T}{\|x\|^2}>\tfrac12 10^{-6} I.
$$
A numerical Cholesky factor $T$ of $H-10^{-6}I$ is only a proposal. The checker verifies every entry of $H-10^{-6}I-TT^T$ has modulus below $10^{-6}/(4N)$ using 180-bit ball arithmetic. This bounds the operator norm by less than $10^{-6}/2$.

## Rotation slice

Restrict to the affine plane through $x$ perpendicular to $Jx$, on a closed ball of radius $r=10^{-12}$. From (3) the Hessian changes in operator norm by at most
$$
 \frac{4r}{(1-2r)^3}\,N .
$$
Indeed differentiate $1/z^2$ along each relative segment of length at most $2r$ and use $\sum_{i<j}|v_i-v_j|^2\le N\|v\|^2$. Thus the slice Hessian exceeds $2\cdot10^{-7} I$. On the sphere the energy increment exceeds
$$
 -10^{-23}r+10^{-7}r^2>0.
$$
There is an interior minimum, strict on the slice. The rotation at that point is transverse to the slice since $\|x\|>1/2$ by separation. The orbit and the slice therefore give a full local minimum strict modulo rotation. Convexity on the ball bounds the drop from the center by $10^{-23}r=10^{-35}$. The energy enclosures allow $10^{-34}$ in addition to rounding. A small residual without the Hessian check would not suffice.

\newpage

# 16. Two minima at each size

Each row compares two certified local minima $Z_-,Z_+$. The table bounds $10^6(E_N(Z_+)-E_N(Z_-))/N$ strictly. We do not claim $Z_-$ is a ground state.

\begin{center}
\begin{tabular}{rrr@{\qquad\qquad}rrr}
$N$ & lower & upper & $N$ & lower & upper \\
\hline
12 & 6532 & 6533 & 80 & 1002 & 1003 \\
24 & 3094 & 3095 & 100 & 698 & 699 \\
30 & 2646 & 2647 & 160 & 748 & 749 \\
48 & 1430 & 1431 & 200 & 483 & 484
\end{tabular}
\end{center}

\begin{center}
\includegraphics[width=.90\linewidth]{crystals.pdf}
\end{center}

Centers scaled by $1/\sqrt N$ with an outermost point rotated onto the positive real axis. The dashed circle is the unit circle, not a wall. The plotting uncertainty from replacing a true minimum by its certified center is invisible at this scale.


\newpage

# 17. Independent checks and limitations

## Local minima

**search.py** uses local numerical optimization and a few Newton steps. The initial scan used 48 starts at each of nine sizes through 100 and 24 at each of three larger sizes. It produced only one distinct energy to eight decimal places among passing candidates at $N=16$. We make no assertion about how many minima the search missed. **refine.py** improves the selected pairs and rounds coordinates to multiples of $10^{-36}$.

**audit.py** checks (3) in complex form and uses singular values of $M$, independently of the real Hessian construction. Indeed the real map $v\mapsto\overline{Mv}$ is symmetric, anticommutes with multiplication by $\mathrm i$, and squares to $M^*M$. Thus the real Hessian eigenvalues are $1\pm s_j(M)$. One singular value is one at stationarity by rotation. The next singular value was below $1-10^{-6}$ throughout the chosen pairs. Replacing the confinement energy by the virial identity in (3) gave the same gap intervals. These are floating-point cross-checks, not the ball proof.

Ten controls in **negative.py** were rejected. In particular a rounded regular 12-gon at radius $\sqrt{11/2}$ passed the distance and force tests but failed the curvature test.

## Two rings

The root of [1], (61), is approximately $0.3979525473$. For a separate test near this split, **rings.py** uses masses $2/5,3/5$ and $\ell=8,12,16,24,32$. We solved for five representative degrees of freedom at 90 decimal digits, then recomputed direct forces over all $5\ell$ sites. The largest residuals were below $10^{-72}$. At $\ell=8$ the spacing was about $1.069$, so our initial diagnostic requiring spacing below one failed. Alternating inward and outward motions of the inner ring gave a negative Hessian quotient in every case, about $-2.267$ at $\ell=8$. These diagnostic calculations are not needed in the subsequence proof.

\newpage

# 18. Sources and scope

1. C. García-Azpeitia and T. Hudson, [Curve-Supported Concentrations of Vortices and Screw Dislocations Subject to Confinement](https://arxiv.org/abs/2611.03866v1). See (8), Theorems 8–9, (61), and the two questions at the end of Section 6.2. Our answer to the first concerns concentric uniform circles and a subsequence of sizes. For the second, the necessary shell-count bound on page 11 does not determine stability near increasingly many circles at particle-scale spacing.
2. A. Cleary and J. Page, [Exploring the free-energy landscape of a rotating superfluid](https://arxiv.org/abs/2306.10870v2), (3), Figures 2–3 and Appendix A. They compute relative equilibria, including saddles, for finite arrays. See also L. J. Campbell and R. M. Ziff, [Vortex patterns and energies in a rotating superfluid](https://doi.org/10.1103/PhysRevB.20.1886) for the historical model.
3. Y. Chen, T. Kolokolnikov and D. Zhirov, [Collective behaviour of large number of vortices in the plane](https://doi.org/10.1098/rspa.2013.0085), [text](https://arxiv.org/abs/1402.0041v1), Section 2. The mean-field disk motivates our finite-particle estimates. We use energy local minimality, not an identification with all notions of stability for Hamiltonian evolution.
4. E. Sandier and S. Serfaty, [2D Coulomb Gases and the Renormalized Energy](https://arxiv.org/abs/1201.3503v2), Theorem 2 and Remark 1.5 on the next energy scale. S. Rota Nodari and S. Serfaty, [Renormalized energy equidistribution and local charge balance in 2D Coulomb systems](https://arxiv.org/abs/1307.3363v2), Theorem 3 on minimizers. F. Marceca and J. L. Romero, [Improved discrepancy for the planar Coulomb gas at low temperatures](https://arxiv.org/abs/2212.14821v3), Section 1 including the Fekete limit.

We did not find (1) stated or answered in these sources. The energy spread over unrestricted local minima is newly posed here. Our bounds neither identify the optimal bulk lattice nor prove crystallization.
