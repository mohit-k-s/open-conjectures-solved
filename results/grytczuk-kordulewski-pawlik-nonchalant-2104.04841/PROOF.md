# Refutation of Conjecture 6 of Grytczuk–Kordulewski–Pawlik (arXiv:2104.04841)

## 1. Conjecture Statement

In *Square-free Extensions of Words* (`arXiv:2104.04841`; *Journal of Integer Sequences* **24** (2021), Article 21.8.7), Grytczuk, Kordulewski, and Pawlik define the **$P$-nonchalant sequence** $(N_i)_{i \ge 1}$ over the ordered alphabet $\mathbb{A}_n = \{\mathtt{1}, \mathtt{2}, \dots, \mathtt{n}\}$ for a pattern $P$ as follows:

- Start with $N_1 = \mathtt{1}$.
- Given a $P$-free word $N_i$, define $N_{i+1} = N_i' x N_i''$ to be the $P$-free single-letter extension of $N_i$ (by inserting a letter $x \in \mathbb{A}_n$ at some position, including the beginning or end) such that the suffix $N_i''$ is as short as possible (i.e., the insertion position is as far to the right as possible), and among those, $x \in \mathbb{A}_n$ is as small as possible.
- If no $P$-free single-letter extension of $N_i$ exists (i.e., $N_i$ is an *extremal $P$-free word*), the sequence terminates at $N_i$.

Let $\mu(P)$ denote the *avoidability index* of $P$, i.e., the smallest alphabet size $k$ for which there exists an infinite $P$-free word over a $k$-letter alphabet.

> **Conjecture 6 (Grytczuk–Kordulewski–Pawlik, `arXiv:2104.04841`).**  
> For every avoidable pattern $P$ and any integer $n \ge \mu(P)$, the sequence of $P$-nonchalant words over $\mathbb{A}_n$ is infinite and converges to a unique infinite word $\mathcal{N}_n^{(P)}$.

## 2. Counterexample

Take the pattern
$$P = \mathtt{AABBCC}$$
and $n = 2$, over the ordered binary alphabet $\mathbb{A}_2 = \{\mathtt{1}, \mathtt{2}\}$.

### Step 1: $P = \mathtt{AABBCC}$ is $2$-avoidable ($\mu(\mathtt{AABBCC}) = 2$)

An occurrence of $\mathtt{AABBCC}$ in a word $w$ is a factor of the form $uuvvww$ with nonempty words $u, v, w$ (not necessarily distinct).

Clearly $\mu(\mathtt{AABBCC}) > 1$, since $\mathtt{1}^6 = \mathtt{1}\mathtt{1}\mathtt{1}\mathtt{1}\mathtt{1}\mathtt{1}$ contains $\mathtt{AABBCC}$ ($A=B=C=\mathtt{1}$).

That $\mathtt{AABBCC}$ is $2$-avoidable — i.e., $\mu(\mathtt{AABBCC}) = 2$ — is a classical theorem in combinatorics on words (Cassaigne, *Motifs évitables et régularité dans les mots*, PhD thesis, Université Paris VI, 1994; Ochem, *A generator of morphisms for infinite words*, *RAIRO–Theor. Inf. Appl.* **40** (2006), 427–441). Thus $n = 2$ satisfies $n \ge \mu(P)$.

### Step 2: The $\mathtt{AABBCC}$-nonchalant sequence over $\mathbb{A}_2$ terminates at $N_{21}$

Running the deterministic $P$-nonchalant procedure from $N_1 = \mathtt{1}$ over $\mathbb{A}_2 = \{\mathtt{1}, \mathtt{2}\}$ yields the exact sequence of $21$ $\mathtt{AABBCC}$-free words:

| $i$ | $N_i$ | Inserted letter | Insertion index (0-based) | Suffix length $|N_{i-1}''|$ |
|---:|:---|:---:|---:|---:|
| 1 | `1` | — | — | — |
| 2 | `11` | `1` | 1 | 0 |
| 3 | `111` | `1` | 2 | 0 |
| 4 | `1111` | `1` | 3 | 0 |
| 5 | `11111` | `1` | 4 | 0 |
| 6 | `111112` | `2` | 5 | 0 |
| 7 | `1111121` | `1` | 6 | 0 |
| 8 | `11111211` | `1` | 7 | 0 |
| 9 | `111112111` | `1` | 8 | 0 |
| 10 | `1111121111` | `1` | 9 | 0 |
| 11 | `11111211111` | `1` | 10 | 0 |
| 12 | `111112111112` | `2` | 11 | 0 |
| 13 | `1111121111121` | `1` | 12 | 0 |
| 14 | `11111211111211` | `1` | 13 | 0 |
| 15 | `111112111112111` | `1` | 14 | 0 |
| 16 | `1111121111121112` | `2` | 15 | 0 |
| 17 | `11111211111211121` | `1` | 16 | 0 |
| 18 | `121111211111211121` | `2` | 1 | 16 |
| 19 | `1211112111112111212` | `2` | 18 | 0 |
| 20 | `11211112111112111212` | `1` | 1 | 18 |
| 21 | `211211112111112111212` | `2` | 0 | 20 |

### Step 3: $N_{21}$ is an extremal $\mathtt{AABBCC}$-free binary word

For
$$N_{21} = \mathtt{211211112111112111212}$$
(of length $21$), there are $22$ insertion positions ($0, 1, \dots, 21$) and $2$ letters ($\mathtt{1}, \mathtt{2}$), giving $44$ candidate single-letter extensions $N_{21}' x N_{21}''$. Exhaustive verification (implemented in [verify.py](verify.py)) confirms that:

1. Each $N_1, \dots, N_{21}$ is $\mathtt{AABBCC}$-free, and at every step $i \to i+1$, every candidate insertion strictly to the right (or at the same position with a smaller letter) contains an explicit occurrence of $\mathtt{AABBCC}$.
2. Every one of the $44$ single-letter extensions of $N_{21}$ contains an explicit occurrence of $\mathtt{AABBCC}$.

Hence the $\mathtt{AABBCC}$-nonchalant sequence over $\mathbb{A}_2$ is **finite** (terminating at length $21$), refuting Conjecture 6 of Grytczuk–Kordulewski–Pawlik. $\blacksquare$
