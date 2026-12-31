# Deriving the restricted missing-country threshold

This section derives the restricted-missingness threshold
$\delta_g^\ast$ summarized in Supplementary Table S2.
For notational simplicity, the country-group subscript $g$ is retained
where useful and the two endpoint years are denoted by 18 and 24.

Let $N_t$ be the total number of denominator records in year $t$,
$O_t$ the number with observed first-listed-author country, and
$M_t=N_t-O_t$ the number with missing country information. Let

$$
s_{g,t}=\frac{C_{g,t}}{O_t},
\qquad
m_t=\frac{M_t}{N_t},
$$

where $C_{g,t}$ is the observed fractional country credit for group
$g$. If the mean country credit among records with missing country is
$q_{g,t}$, the corresponding denominator share is

$$
\widetilde{s}_{g,t}(q_{g,t})
=
\frac{C_{g,t}+q_{g,t}M_t}{N_t}.
$$

Because $C_{g,t}=s_{g,t}O_t$, this expression can be rewritten as

$$
\begin{aligned}
\widetilde{s}_{g,t}(q_{g,t})
&=
\frac{s_{g,t}O_t+q_{g,t}M_t}{N_t} \\
&=
s_{g,t}
+
\frac{M_t}{N_t}
\left(q_{g,t}-s_{g,t}\right) \\
&=
s_{g,t}+m_t\left(q_{g,t}-s_{g,t}\right).
\end{aligned}
\tag{S.1}
$$

Thus, before truncation at 0 or 1, setting

$$
q_{g,t}=s_{g,t}\pm\delta
$$

changes the denominator share to

$$
\widetilde{s}_{g,t}
=
s_{g,t}\pm m_t\delta.
\tag{S.2}
$$

Let $a_{g,t}$ denote the observed accepted-paper share under the
numerator specification under consideration. The corresponding PRI is

$$
\mathrm{PRI}_{g,t}
=
\frac{a_{g,t}}
{\widetilde{s}_{g,t}}.
\tag{S.3}
$$

Since $a_{g,t}>0$, PRI is monotonically decreasing in the denominator
share $\widetilde{s}_{g,t}$.


## Interior solution

Suppose first that the observed endpoint change is positive,

$$
\mathrm{PRI}_{g,24}
-
\mathrm{PRI}_{g,18}
>0.
$$

To move this difference toward zero as rapidly as permitted by a given
$\delta$, the 2024 denominator share is increased and the 2018
denominator share is decreased. Before either allocation reaches a
boundary,

$$
q_{g,24}=s_{g,24}+\delta,
\qquad
q_{g,18}=s_{g,18}-\delta,
$$

and therefore

$$
\widetilde{s}_{g,24}
=
s_{g,24}+m_{24}\delta,
\qquad
\widetilde{s}_{g,18}
=
s_{g,18}-m_{18}\delta.
$$

The endpoint difference first reaches zero when the two PRIs are equal:

$$
\frac{a_{g,24}}
{s_{g,24}+m_{24}\delta}
=
\frac{a_{g,18}}
{s_{g,18}-m_{18}\delta}.
$$

Cross-multiplication gives

$$
a_{g,24}s_{g,18}
-
a_{g,24}m_{18}\delta
=
a_{g,18}s_{g,24}
+
a_{g,18}m_{24}\delta,
$$

and hence

$$
\delta_g^\ast
=
\frac{
a_{g,24}s_{g,18}
-
a_{g,18}s_{g,24}
}{
a_{g,24}m_{18}
+
a_{g,18}m_{24}
}.
\tag{S.4}
$$

If the observed endpoint change is negative, the extremal allocation is
reversed:

$$
q_{g,24}=s_{g,24}-\delta,
\qquad
q_{g,18}=s_{g,18}+\delta.
$$

Solving the corresponding equality gives the same expression in
absolute-value form,

$$
\delta_g^\ast
=
\frac{
\left|
a_{g,24}s_{g,18}
-
a_{g,18}s_{g,24}
\right|
}{
a_{g,24}m_{18}
+
a_{g,18}m_{24}
}.
\tag{S.5}
$$

Equation (S.5) is valid provided that the required allocations remain
inside the admissible interval $[0,1]$.


## Boundary-constrained cases

The restricted sensitivity model imposes

$$
q_{g,t}
\in
\left[
\max(0,s_{g,t}-\delta),
\min(1,s_{g,t}+\delta)
\right].
$$

Consequently, Equation (S.5) applies only until one of the extremal
allocations reaches 0 or 1.

Define the sign of the observed endpoint change as

$$
\sigma_g
=
\operatorname{sign}
\left(
\frac{a_{g,24}}{s_{g,24}}
-
\frac{a_{g,18}}{s_{g,18}}
\right).
$$

The allocations that move the endpoint difference toward zero are

$$
q_{g,24}^{\ast}(\delta)
=
\min\!\left[
1,
\max\!\left(
0,
s_{g,24}+\sigma_g\delta
\right)
\right],
\tag{S.6}
$$

and

$$
q_{g,18}^{\ast}(\delta)
=
\min\!\left[
1,
\max\!\left(
0,
s_{g,18}-\sigma_g\delta
\right)
\right].
\tag{S.7}
$$

Using Equation (S.1), the corresponding denominator shares are

$$
D_{g,t}(\delta)
=
s_{g,t}
+
m_t
\left[
q_{g,t}^{\ast}(\delta)-s_{g,t}
\right].
\tag{S.8}
$$

The boundary-constrained endpoint contrast is therefore

$$
F_g(\delta)
=
\frac{a_{g,24}}{D_{g,24}(\delta)}
-
\frac{a_{g,18}}{D_{g,18}(\delta)}.
\tag{S.9}
$$

Within each region defined by the clipping points,
$D_{g,t}(\delta)$ is either linear in $\delta$ or constant.
Therefore, Equation (S.9) can be solved analytically within each
piecewise region; a numerical grid search is not required.

The threshold is the smallest admissible value satisfying

$$
\sigma_g F_g(\delta)\leq 0.
\tag{S.10}
$$

If the interior candidate in Equation (S.5) occurs before either
allocation reaches a boundary, Equation (S.5) gives
$\delta_g^\ast$ directly. Otherwise, the first boundary is imposed
and Equation (S.9) is solved in the resulting piecewise region.

If Equation (S.10) is not satisfied even after the extremal allocations
reach their unrestricted limits, then no
$\delta_g^\ast\in[0,1]$ exists under the stated sensitivity model.
In that case, the direction of the endpoint PRI change remains
identified over the full admissible range of missing-country
allocations.
