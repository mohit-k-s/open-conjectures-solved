# Disproof of Conjecture 2.1 of Zhi-Wei Sun (`arXiv:1208.2683`)

## 1. Conjecture

Let $p_1 < p_2 < p_3 < \dots$ be the sequence of prime numbers.

**Conjecture 2.1 (Zhi-Wei Sun, `arXiv:1208.2683`, 2012).**
*For any $\alpha > 0$, we have*
$$\frac{1}{n} \sum_{k=1}^n p_k^\alpha < \frac{p_n^\alpha}{\alpha + 1} \qquad \text{for all } n \ge 2\lceil \alpha \rceil^2 + \lceil \alpha \rceil + 6.$$

---

## 2. Refutation

**Theorem.** *There exists $\alpha_0 > 0$ (in particular, $\alpha = 1/1000$ works) such that for all $\alpha \in (0, \alpha_0)$ and $n = 9$, the hypothesis $n \ge 2\lceil \alpha \rceil^2 + \lceil \alpha \rceil + 6$ holds, yet*
$$\frac{1}{9} \sum_{k=1}^9 p_k^\alpha > \frac{p_9^\alpha}{\alpha + 1}.$$

*Proof.* Take $n = 9$, so $(p_1, \dots, p_9) = (2, 3, 5, 7, 11, 13, 17, 19, 23)$ and $p_9 = 23$. For every $\alpha \in (0, 1]$, we have $\lceil \alpha \rceil = 1$, and hence
$$2\lceil \alpha \rceil^2 + \lceil \alpha \rceil + 6 = 2(1)^2 + 1 + 6 = 9 = n.$$

Dividing the conjectured inequality by $p_9^\alpha = 23^\alpha > 0$, it is equivalent to $f(\alpha) < 0$, where
$$f(\alpha) := \frac{1}{9} \sum_{k=1}^9 \left(\frac{p_k}{23}\right)^\alpha - \frac{1}{\alpha + 1}.$$
The function $f$ is smooth on $(-1, \infty)$ with $f(0) = \frac{1}{9}(9) - 1 = 0$, and its derivative at $\alpha = 0$ is
$$f'(0) = \frac{1}{9} \sum_{k=1}^9 \log\left(\frac{p_k}{23}\right) + 1 = \frac{1}{9} \log\left(\frac{\prod_{k=1}^9 p_k}{(23/e)^9}\right).$$

We compute the primorial
$$23\# = \prod_{k=1}^9 p_k = 2 \cdot 3 \cdot 5 \cdot 7 \cdot 11 \cdot 13 \cdot 17 \cdot 19 \cdot 23 = 223{,}092{,}870.$$
Since $e > 2.71828$, we have $23/e < 23 / 2.71828 < 8.461233$, and hence
$$\left(\frac{23}{e}\right)^9 < (8.461233)^9 < 222{,}282{,}000 < 223{,}092{,}870 = 23\#.$$
Therefore,
$$f'(0) = \frac{1}{9} \log\left(\frac{23\#}{(23/e)^9}\right) > 0.$$
Since $f(0) = 0$ and $f'(0) > 0$, there exists $\alpha_0 > 0$ such that $f(\alpha) > 0$ for all $\alpha \in (0, \alpha_0)$. In particular, for $\alpha = 1/1000$,
$$\frac{1}{9} \sum_{k=1}^9 \left(\frac{p_k}{23}\right)^{1/1000} - \frac{1}{1 + 1/1000} \approx +2.314 \times 10^{-7} > 0,$$
contradicting Conjecture 2.1. $\blacksquare$
