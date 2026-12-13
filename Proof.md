# Validated continuation of the growing near-parallel root

**Claim.** In PC-000053, `tests/verifier/statement.md`, let $k$ denote
$k_{\rm physical}d_p$ and $W=(\omega+i\gamma)/\Omega_p$. The root selected
at $k_0=0.8356939559271132$ continues to 1.57. Its growth decreases strictly
on $[1.53,1.57]$ and vanishes exactly once there, inside

$$[1.547304242155444344,\;1.547304242155451744].$$

## Operator and trial centers

Use the benchmark masses, densities, charges, parallel betas, temperature
ratios and drifts, in that order. The last column is $U=100V/c$.

| Population | $m$ | $d$ | $q$ | $\beta$ | $A$ | $U$ |
|---|---:|---:|---:|---:|---:|---:|
| Electron | 0.0005446 | 1 | −1 | 0.28 | 1 | 0 |
| Core | 1 | 0.90 | 1 | 0.32404077 | 1.05969 | −0.155 |
| Beam | 1 | 0.09 | 1 | 0.05569226 | 0.993344 | 1.311 |
| Hammerhead | 1 | 0.01 | 1 | 0.00331034 | 4.07306 | 2.568 |

For $C=\cos(\pi/18000)$ and $S=\sin(\pi/18000)$ define

$$
\begin{aligned}
v&=\sqrt{\beta/(dm)},& b&=mkv\sqrt A S,& \lambda&=b^2/2,\\
p&=d/m,& j&=qp/\sqrt A,& V_0&=U/v,\\
\xi&=W/(kCv)-V_0,& z_n&=\xi-nq/(mkCv),& G_n&=e^{-\lambda}I_{|n|}(\lambda).
\end{aligned}
$$

Use the Landau continuation $Z(z)=i\sqrt\pi e^{-z^2}\operatorname{erfc}(-iz)$.
Set $X_n=A-1+[\xi+(A-1)z_n]Z(z_n)$, $Y_n=\xi+(z_n+V_0)X_n$,
$H_n=\xi z_n+X_n(z_n+V_0)^2$. With $D_0=(W/100)^2-k^2(1+C^2)/2$ the six
components, summed over all populations and harmonics unless marked, are

$$
\begin{aligned}
R&=D_0+\sum p[n(G_n-G_{n+1})-\lambda G'_n]X_n,\\
L&=D_0+\sum p[-n(G_n-G_{n-1})-\lambda G'_n]X_n,\\
D&=(kS)^2/2+\sum p\lambda G'_n X_n,\\
D_{13}&=k^2SC+\sum 2jnG_nY_n/b,\\
D_{23}&=-\sum jbG'_nY_n,\\
D_{33}&=(W/100)^2-(kS)^2+\sum(2p/A)G_nH_n
          +\sum_{\rm species}(2p/A)V_0(V_0+2\xi).
\end{aligned}
$$

Primes on $G$ mean differentiation in $\lambda$. For $M_\pm=D_{13}\pm D_{23}$
the scalar equation is

$$F=R-\frac{1}{L}\left[D^2+\frac{(RM_-^2+LM_+^2)/2-DM_+M_-}{D_{33}}\right]=0.$$

Neither $L$ nor $D_{33}$ contains zero on the checked boxes. In particular
the pole exclusion and the nonzero angle are part of the calculation.

The generator evaluates the Faddeeva expression at 40 decimal digits for
$|n|\le4$, using $G'_n=(G_{n-1}+G_{n+1})/2-G_n$. Solving the two real
equations at real $W$ locates a trial marginal point near
$1.54730424215544804352$. Two offsets of $\pm3.7\times10^{-15}$ are inserted
into a mesh of 170 segments to 1.53 and 40 more to 1.57. At each rounded
abscissa a complex secant solve starts near the previous root. These 213
centers only propose a path; no root identity is inferred from the solver.

## Special-function enclosures

The official verifier uses 44-digit interval values and first derivatives.
For $|\operatorname{Im}z|\le1/2$, the integral
$Z=i\int_0^\infty e^{-t^2/4+izt}\,dt$ bounds the absolute derivative of order
$r$ by the integral of $t^r e^{1/2-t^2/8}$. Its first two moments are below
6 and 8, and higher moments follow by multiplication by $4(r-1)$ from
order $r-2$. These give the degree-20 Taylor and differentiated remainder
bounds. Real chart centers use the positive series for
$\int_0^c e^{t^2}dt/c$ with continuous value 1 at zero, followed by
$Z'=-2(1+zZ)$. The remaining series tail is at most twice its first term.

When $|\operatorname{Re}z|\ge8$, one may instead write
$Z=\pi^{-1/2}\int_{\mathbb R-i}e^{-t^2}/(t-z)\,dt$. This follows by moving
the Gaussian contour below the pole, or by inserting the Laplace integral
of the denominator on that line. Expand the denominator through power 31
in $t/z$; the polynomial moments shift back to the real line and odd ones
vanish. For $a=\inf|\operatorname{Re}z|$, the remainder is at most
$6\,\mathbb E[(1+T^2)^{16}]/a^{32}$ for density $e^{-T^2}/\sqrt\pi$:
the contour contributes $e$, and $|t-z|\ge1/2$. Differentiating multiplies
this bound by at most $2+32/a$.

For the retained Bessel weights, the positive series after the leading
factor has successive ratios $\lambda^2/[4r(|n|+r)]$, $r\ge1$. The
verifier keeps degrees 0 through 3 and bounds the rest by twice the next
term. Differentiated weights use the neighboring-order recurrence twice.

### Omitted harmonics

Here is a conservative check of the verifier's $10^{-16}$ component padding.
Use $\|f\|_*=|f|+|f_k|+|f_W|$ at fixed independent $k,W$; this norm is
submultiplicative. Write $N=|n|\ge5$, $a_r=(10^{-7}/2)^r/r!$ and
$b_{\max}=\sqrt{2\cdot10^{-7}}$. The boxes satisfy $k>0.835$, $|W|<3.5$,
$|\operatorname{Im}W|\le0.051$, $0<\lambda\le10^{-7}$. From the table,
$|\xi|\le12$, $|\xi_k|+|\xi_W|\le12$, $|z_n|,|z_n+V_0|\le105N$ and
$|(z_n)_k|+|(z_n)_W|\le130N$. For protons $|z_n|\le5N$; for electrons
$A=1$. Thus $|\xi+(A-1)z_n|\le18N$. Here $|\operatorname{Im}z_n|<0.11$,
so $e^{-t^2/4+0.11t}\le e^{0.0242-t^2/8}$ gives $|Z|<3$, $|Z'|<5$.
The product rule now gives

$$\|X_n\|_*\le15000N^2,\qquad \|Y_n\|_*\le4\cdot10^6N^3,
\qquad \|H_n\|_*\le9\cdot10^8N^4.$$

For $r\ge4$, $s=0,1,2$, direct differentiation of the Bessel series bounds
$|\lambda^s G_r^{(s)}|$ by $2(r+1)^s(\lambda/2)^r/r!$: the differentiated
terms acquire at most $(r+2l+1)^s$ at series index $l$, and the remaining
ratios are below $10^{-14}$. Use $\lambda'=2\lambda/k$, $b'=b/k$ here for
the **wavenumber** derivatives. In terms divided by $b$, maximize
$\lambda^{r-1/2}$ at the upper end, not $1/b$ alone. With $p,|j|<2000$ and
$2p/A<4000$, the resulting coefficient norms multiplying $X_n,Y_n,H_n$ in
any one component are bounded respectively by

$$10^5N^2 a_{N-1},\qquad 2\cdot10^5 N^2 a_N/b_{\max},\qquad 4\cdot10^4 N a_N.$$

Multiplying the two triples termwise and summing, including four species
and both signs, gives less than $2.08\cdot10^{-18}$ at $N=5$. Each successive
majorant ratio is below $3\cdot10^{-8}$. Thus the padding covers values and
both partials, with a further factor $1+|s|$ sufficient for a derivative
along a path of complex slope $s$.

The frequency derivative in the light term uses the binary64 representation
of $1/100$. Its contribution to the derivative error is bounded by
$2(3.5)|\mathrm{fl}(1/100)-1/100|/100<1.46\times10^{-20}$. Including this
term and the geometric harmonic tail gives a combined bound below
$2.10\times10^{-18}$, within the existing $10^{-16}$ component allowance.

## Continuation and the marginal event

On each segment let $c(k)$ join the submitted complex endpoints linearly,
$s=c'$, $m$ the segment midpoint and $\rho=0.001$. Enclose $F_W$ and
$H=F_k+sF_W$ on the tube $\|W-c(k)\|_\infty\le\rho$ using interval jets.
The algebraic substitution $W=sk+(W-sk)$ keeps the intercept bounded when
forming $\xi$. For the complex preconditioner $B$ chosen from the midpoint
of $F_W$, put $q=\sup|1-BF_W|_1$, where $|z|_1=|\Re z|+|\Im z|$ bounds
complex multiplication in the coordinate maximum norm. The tests are

$$q<1,\qquad
\sup\left|B\left[F(m,c(m))+H([k_i,k_{i+1}]-m)\right]\right|_1+q\rho<\rho.$$

The residual box follows by integrating $H$ on the center line. Thus
$W\mapsto W-BF(k,W)$ maps each closed square strictly into itself and is a
contraction. Neighboring squares coincide at their common endpoint, so the
unique fixed points agree. All 212 segments pass; the maximum $q$ is below
0.036633 and the maximum inclusion left side divided by $\rho$ is below
0.231828. The simple roots form one continuous differentiable branch.

At a knot with center $c$ its coordinate error is bounded by
$|BF(k,c)|_1/(1-q)$. At $k_0$ this puts the root strictly in
$[1.2084,1.2085]+i[0.03207,0.03209]$. The separate contraction bound there
is below 0.002725, excluding a second root in the reference rectangle.
Implicit differentiation gives $W'=s-H/F_W$ along the branch. On every
segment in the marginal window its imaginary part is below $-0.05868$.

| Knot | $k$ | Verified sign bound for $\operatorname{Im} W$ |
|---:|---:|---:|
| 188 | 1.547304242155444344 | $>4.13\cdot10^{-18}$ |
| 189 | 1.547304242155451744 | $<-4.09\cdot10^{-18}$ |

The bracket follows by continuity and the zero is unique by strict decrease.
The exact width is $7.4\cdot10^{-15}<0.02963453$. This is a statement about
this mode in this window, not a bound on every instability in the distribution.
