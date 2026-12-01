# Disproof of Conjecture 1 and Proof of the Mixing-Time Bound (MO 188072)

## 1. Exact Resolvent Characterization
A probability vector $\mu$ satisfies $\mu \ge (1 - \epsilon)\mu P$ if and only if $\nu := \mu - (1 - \epsilon)\mu P \ge 0$. Summing coordinates gives $\sum_i \nu_i = 1 - (1 - \epsilon) = \epsilon$, so $\rho := \epsilon^{-1}\nu$ is an arbitrary probability distribution, and
$$\mu = \epsilon \rho (I - (1 - \epsilon)P)^{-1} = \epsilon \sum_{k=0}^\infty (1 - \epsilon)^k (\rho P^k).$$

## 2. Disproof of Conjecture 1 (Spectral Gap Bound)
**Theorem.** *For every constant $c > 0$, there exists a sequence of reversible lazy stochastic matrices $P_n$ ($p_{ii} \ge 1/2$, uniform stationary distribution $\pi_i = 1/n$, spectral gap $1 - \lambda_2(P_n) \ge \gamma > 0$ uniformly in $n$) and distributions $\mu^{(n)}$ satisfying $\mu^{(n)} \ge (1 - \epsilon)\mu^{(n)} P_n$ with $0 < \epsilon < c(1 - \lambda_2(P_n))$, such that*
$$\min_{1 \le i \le n} \frac{\mu^{(n)}_i}{\pi_i} = O(n^{-\alpha}) \longrightarrow 0 \quad (n \to \infty)$$
*for some constant $\alpha = \alpha(c, \gamma) > 0$.*

### Proof
Let $(G_n)$ be any family of $d$-regular expander graphs on $n$ vertices (e.g., the explicit Gabber–Galil expanders on $(\mathbb{Z}/m\mathbb{Z})^2$), and let $P_n = \frac{1}{2}I + \frac{1}{2d} A(G_n)$ be the lazy simple random walk. Then $P_n$ is reversible with uniform stationary distribution $\pi_i = 1/n$, satisfies $p_{ii} \ge 1/2$, and has spectral gap $1 - \lambda_2(P_n) \ge \gamma > 0$ independent of $n$.

Fix $\epsilon = \min\!\big(\frac{1}{2}, \frac{c}{2}(1 - \lambda_2(P_n))\big) < c(1 - \lambda_2(P_n))$, so $\epsilon \ge \min(\frac{1}{2}, \frac{c\gamma}{2}) > 0$ uniformly in $n$, and choose $\rho = \delta_1$ (point mass at vertex $1$), so $\mu = \epsilon \sum_{k=0}^\infty (1-\epsilon)^k (\delta_1 P_n^k)$.
Let $D = \lfloor \frac{1}{2} \log_d n \rfloor$. For every vertex $v$ at graph distance $\mathrm{dist}(1, v) \ge D$, we have $(\delta_1 P_n^k)_v = 0$ for all $k < D$. Therefore,
$$\sum_{v : \mathrm{dist}(1, v) \ge D} \mu_v \le \sum_{k=D}^\infty \epsilon (1 - \epsilon)^k = (1 - \epsilon)^D.$$
On the other hand, the ball of radius $D - 1$ in a $d$-regular graph has at most $1 + d + d^2 + \dots + d^{D-1} \le 2 d^{D-1} \le \frac{2}{d}\sqrt{n} < n/2$ vertices for large $n$. Hence at least $n/2$ vertices lie at distance $\ge D$ from vertex $1$. By averaging, there exists a vertex $v$ with
$$\mu_v \le \frac{(1 - \epsilon)^D}{n/2} = 2(1 - \epsilon)^{\lfloor \frac{1}{2}\log_d n \rfloor}\,\pi_v \longrightarrow 0 \cdot \pi_v \quad (n \to \infty). \quad \blacksquare$$

## 3. Proof of the $\ell_\infty$-Mixing-Time Bound (Conjecture 2)
Let $\tau = \tau_{\mathrm{mix}}^\infty(\frac{1}{2})$ be the smallest integer such that $(\rho P^k)_i \ge \frac{1}{2}\pi_i$ for all $k \ge \tau$, all initial distributions $\rho$, and all $i$. Then for every $i$,
$$\mu_i = \epsilon \sum_{k=0}^\infty (1 - \epsilon)^k (\rho P^k)_i \ge \epsilon \sum_{k=\tau}^\infty (1 - \epsilon)^k \cdot \frac{1}{2}\pi_i = \frac{1}{2}(1 - \epsilon)^\tau \pi_i.$$
In particular, whenever $\epsilon \le \frac{1}{10\tau}$, we have $\mu_i \ge \frac{1}{2}(1 - \frac{1}{10\tau})^\tau \pi_i \ge \frac{1}{2}e^{-1/9}\pi_i > 0.44\,\pi_i > \frac{1}{10}\pi_i$. $\blacksquare$
