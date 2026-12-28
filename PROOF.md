# Problem 803: how dense a D-balanced subgraph must be, as a function of D

Graphs are finite and simple. |H| and e(H) are the numbers of vertices and edges of H. A graph with at least one edge is *D-balanced* (D ≥ 1) if its maximum degree is at most D times its minimum degree; so a 1-balanced graph is a regular graph. All logarithms have base 2; ln is the natural logarithm.

## 1. What is known, and the results

**Problem 803** (Erdős and Simonovits 1970): does every graph with n vertices and at least n log n edges contain an O(1)-balanced subgraph with m vertices and at least εm log m edges, ε > 0 a constant, where m → ∞ as n → ∞?

**Noga Alon answered this in 2008 (no):** "Problems and results in extremal combinatorics II", Discrete Math. 308 (2008), Proposition 2.1, cited as [A]: for n > 10⁵ there is a graph with at most 2n vertices and at least 2n log(2n) edges such that every subgraph with m vertices, average degree at least d and maximum degree at most Dd satisfies d < 36(4√(log m) + log(64D) + 18). (In the statement of [A] the graph is chosen after D; the graph constructed in the proof does not depend on D.)

**Lower bounds.** Janzer and Sudakov (arXiv 2204.12455, Forum Math. Pi 2023), cited as [JS], Theorem 6.3: there is a 64-balanced subgraph with m ≥ m₀ vertices and at least εm√(log m)/(log log m)^{3/2} edges. Chakraborti, Janzer, Methuku and Montgomery (arXiv 2411.11785), cited as [CJMM], prove more, although they do not mention this question:

- [CJMM, Theorem 1.4]: every graph with n ≥ 3 vertices and average degree at least C₀r² log log n contains an r-regular subgraph.
- [CJMM, Theorem 1.5]: every graph with n vertices and average degree at least C₀r log(n/r), r ≤ n/2, contains an r-regular subgraph.

**What follows from [CJMM] for bounded D.** Theorem 1.4 with r of order √(log n/log log n) gives, for graphs with n log n edges, a regular subgraph with at least cm√(log n/log log n) edges. In the other direction, [CJMM, Proposition 1.6] gives graphs with n log n edges without an r-regular subgraph for an r of the order √(log n/log log n), and by [CJMM, Theorem 1.13] a D-balanced graph of average degree d has an r-regular subgraph for all r ≤ c(D)d; in their proof c(D) is a constant times D⁻³. So for each fixed D the order √(log n/log log n), in terms of n, can be read off from [CJMM]. Jiang and Longbrake (arXiv 2507.03261, after Theorem 1.3) make the same combination of two results of [CJMM] for graphs with n^{1+ε} edges and fixed D: there the average degree d(G)/log n is best possible. For n log n edges we have not found the remark in the literature; [JS] and the public notes on the problem leave a gap between √(log m) and √(log m)/(log log m)^{3/2}. We do not claim the case of fixed D as new.

**What is new here** is the dependence on D, for D that may grow with n, and also for other numbers of edges. For a > 0, D ≥ 1 and n so large that graphs with n vertices and at least n(log n)^a edges exist, let F_a(n, D) be the largest number F such that every graph with n vertices and at least n(log n)^a edges has a D-balanced subgraph H with e(H) ≥ F|H|. It does not decrease when D grows.

For a = 1 and D ≤ 2^{√(log n)}, [A] and [CJMM] already give the order up to a factor √(log log n): [CJMM, Theorem 1.4] from below, and C√(log n) from [A] from above. Theorem 1 removes this factor for log D ≤ (log n)^{1/2−ε}. Theorem 2 is the lower bound that belongs to the term log D in [A].

**Theorem 1 (small D, upper bound).** Let 0 < a < 2 and 0 < ε < 1 − a/2. There are C and n₀, depending on a and ε only, such that for every n ≥ n₀ there is a graph G with n vertices and at least n(log n)^a edges with the following property. For every D with 1 ≤ D and log D ≤ (log n)^{1 − a/2 − ε}, every D-balanced subgraph of G with m ≥ 3 vertices has at most C·m·√((log m)^a/log log m) edges.

**Theorem 2 (large D, lower bound).** Let n ≥ 2, ℓ ≥ 16 and 2 log log n + 8 ≤ log D ≤ log n. Every graph with n vertices and at least ℓn edges contains a D-balanced subgraph H with

  e(H) ≥ (ℓ log D/(64 log n))·|H|.

**Theorem 3 (large D, upper bound).** Let a > 0. There are C and n₀, depending on a only, such that for every n ≥ n₀ there is a graph G with n vertices and at least n(log n)^a edges with the following property. For every D ≥ 2 with log D ≥ (log n)^{1 − a/2}, every D-balanced subgraph H of G has e(H) ≤ C(log n)^{a−1}·log D·|H|.

For a = 1, Theorem 3 is Proposition 2.1 of [A] up to the constant.

**Theorem 4 (order of F_a).** The constants in ≍ depend on a and ε only, and n is sufficiently large.

(i) If 0 < a < 2, 0 < ε < 1 − a/2 and 0 ≤ log D ≤ (log n)^{1−a/2−ε}, then F_a(n, D) ≍ √((log n)^a/log log n).

(ii) If a > 0 and max((log n)^{1−a/2}, 2 log log n + 8) ≤ log D ≤ log n, then F_a(n, D) ≍ (log n)^{a−1}·log D.

For the original question, a = 1:

- for all D from 1 up to 2^{(log n)^{1/2−ε}} the density that can be guaranteed has the order √(log n/log log n). To allow such a D instead of D = 1 (regular subgraphs) gains only a constant factor;
- from D = 2^{√(log n)} on, the order is log D.

*Proof of Theorem 4 from the rest.* (i) The upper bound is Theorem 1, because log m ≤ log n and y^a/log y is, up to a constant factor depending on a, non-decreasing for y ≥ log 3 (subgraphs with m = 2 have one edge). Lower bound: the average degree is at least 2(log n)^a, so by [CJMM, Theorem 1.4] there is an r-regular subgraph with r = ⌊(2(log n)^a/(C₀ log log n))^{1/2}⌋. It is D-balanced for all D ≥ 1 and has r/2 edges per vertex. (ii) Theorem 2 with ℓ = (log n)^a, and Theorem 3. ∎

**Proposition 5 (between the two ranges).** Let 0 < a < 2. There are C and n₀, depending on a only, such that for n ≥ n₀ and 0 ≤ log D ≤ (log n)^{1−a/2}

  F_a(n, D) ≤ C·√((log n)^a / log(2 + (log n)^{2−a}/(1 + log D)²)).

The graph depends on D here. Let log D ≥ 1 and write log D = (log n)^{1−a/2}/w, w ≥ 1. By Proposition 5, F_a ≤ C(log n)^{a/2}/√(log(2 + w²)) (with another C). By [CJMM, Theorem 1.4] and, if log D ≥ 2 log log n + 8, by Theorem 2, F_a ≥ c(log n)^{a/2}·max(1/√(log log n), 1/w). So the order is known up to the factor min(w, √(log log n))/√(log(2 + w²)), which is at most a constant times √(log log n/log log log n), the value for w = √(log log n). (If log D < 2 log log n + 8, then w > √(log log n) for large n, and the bound of [CJMM] is enough.)

For a ≥ 2 and 2 ≤ D < 2⁸(log n)², [CJMM, Theorem 1.5] and Theorem 3 give c(log n)^{a−1} ≤ F_a ≤ C(log n)^{a−1} log D, so the order is known up to the factor log D = O(log log n).

**Corollary (the question with D growing with n).** Let ε > 0. (a) If log D(n)/log n → 0, there are, for all large n, graphs with n vertices and at least n log n edges in which every D(n)-balanced subgraph with at least εm log m edges, m the number of its vertices, has m ≤ 2^{16/ε}. (b) If D(n) ≥ n^η, 0 < η ≤ 1, then for large n every graph with n vertices and at least n log n edges has a D(n)-balanced subgraph H with e(H) ≥ (η/64)·|H| log n; so |H| → ∞ and e(H) ≥ (η/64)·|H| log |H|.

So for the density asked for in the question, D = n^{o(1)} is not enough and D = n^η is enough for every fixed η > 0. Part (a), with another function of ε in place of 2^{16/ε}, follows also from the proof in [A]: for large n its Claim gives e(H) < (4√(log m) + 16)m for all subgraphs with m ≤ n^{1/4} vertices, and [A, Proposition 2.1] covers larger m.

*Proof.* (a) Take the graph of Theorem 3 with a = 1. If H is D(n)-balanced it is also D′-balanced for D′ = max(D(n), 2^{√(log n)}), so e(H) ≤ C log D′·m = o(log n)·m. Suppose that e(H) ≥ εm log m. If m ≥ n^{1/5}, then e(H) ≥ (ε/5)m log n, impossible for large n. If m < n^{1/5}, then e(H) < 16m by (5) in section 2 (where the number called n is at least a quarter of the number of vertices), so ε log m < 16. (b) Theorem 2 with ℓ = log n and D = n^η, and |H| ≤ n. ∎

## 2. The random graph

Theorems 1 and 3 and Proposition 5 use one construction, a form of that of Pyber, Rödl and Szemerédi, as in [A] and [CJMM, Proposition 5.1]. The division of the edges into low, middle and high levels below is also theirs. The positions in geometric progression in section 3 are, up to rounding, those of [CJMM, Proposition 5.1], where the sets have the sizes n/2^{2^{20i/r}}, i from (1/20)·r·log r + r on, and each vertex of A has ⌊r/8⌋ neighbours in each set; what is changed is that the progression starts later, so that consecutive sets differ in size by a factor larger than D.

Let n = 2^L with an integer L ≥ 2. Let q ≥ 1 and 1 ≤ s₁ < s₂ < … < s_J ≤ L/2 be integers, b_i = n/2^{s_i}, and q ≤ b_J. Let A be a set of n vertices and B_1, …, B_J disjoint sets, disjoint from A, with |B_i| = b_i. For all v ∈ A and all i, independently, join v to a uniformly random set of q vertices of B_i. The bipartite graph obtained is G. It has nqJ edges, and at most 2n vertices because Σ 2^{−s_i} < 1. The set B_i is called level i; s_i is its *position*.

**Lemma 1.** Let 1 ≤ m ≤ |V(G)|, 1 ≤ j ≤ J, and let λ > 0 be a real number with

  (λb_j/(qm))^λ ≥ (16n/m)³.                     (1)

The probability that some set of at most m vertices of A ∪ B_1 ∪ … ∪ B_j spans at least λm edges is at most (16n/m)^{−2m}.

*Proof.* The right side of (1) is greater than 1, so λb_j/(qm) > 1. We may add vertices, or count sets of at most m vertices of G: their number is at most (e·2n/m)^m ≤ (16n/m)^m. Let u = ⌈λm⌉. Such a set S contains at most m²/4 pairs between A and the levels, so the number of ways to choose u of them is at most (e·m²/(4u))^u ≤ (m/λ)^u. For a vertex v ∈ A and a level i ≤ j, the probability that t given vertices of B_i are all joined to v is ∏_{h<t}(q − h)/(b_i − h) ≤ (q/b_i)^t ≤ (q/b_j)^t. By independence u given pairs are all edges with probability at most (q/b_j)^u. So the probability in question is at most

  (16n/m)^m·(qm/(λb_j))^u ≤ (16n/m)^m·(qm/(λb_j))^{λm} ≤ (16n/m)^m·(16n/m)^{−3m}. ∎

If for every m with 1 ≤ m ≤ |V(G)| we choose at most M pairs (j, λ) with (1), then the probability that the event of Lemma 1 occurs for one of them is at most M·Σ_m (m/(16n))^{2m} ≤ M·2n/(256n²) = M/(128n), because (m/(16n))^{2m} is decreasing in m for m ≤ 2n < 16n/e. If M < 128n, there is a graph G for which none of these events occurs.

**Counting in a balanced subgraph.** Let H be a D-balanced subgraph of G with m vertices and at least one edge, δ and Δ its minimum and maximum degree, and x = log(n/m), so m = n/2^x and x ≥ −1. Let T be a real number with T ≥ log D.

(2) *Low levels.* The levels with s_i ≥ x + T + 4 have together at most Σ_{s ≥ x+T+4} n/2^s ≤ 2m/2^{T+4} ≤ m/(8D) vertices. Each has degree at most Δ ≤ Dδ ≤ D·2e(H)/m in H. So at most e(H)/4 edges of H go to these levels.

(3) *Middle levels.* At most q|A ∩ V(H)| ≤ qm edges of H go to any one level.

(4) *High levels.* If (1) holds for (j, λ) and the event of Lemma 1 does not occur, fewer than λm edges of H go to the levels 1, …, j.

*Small m.* Suppose m < n^{1/4}. All levels have b_i ≥ n^{1/2}, so with j = J and λ = 16 the left side of (1) is at least (16n^{1/4}/q)^{16}, and the right side is at most (16n)³. In logarithms, (1) holds if 16(L/4 + 4 − log q) ≥ 3(L + 4), that is L + 52 ≥ 16 log q. In both proofs q is at most a power of L, up to a constant factor, so this is true for large L. We include (J, 16) among the pairs for every m < n^{1/4}. Then

  e(H) < 16m if m < n^{1/4}.                     (5)

For m ≥ n^{1/4} we have −1 ≤ x ≤ 3L/4.

*Number of vertices.* Given a large integer N, let L = ⌊log N⌋ − 1 and n = 2^L, so 2n ≤ N < 4n and L + 1 ≤ log N < L + 2. We construct G with n and add isolated vertices to get N vertices. If qJ ≥ 4(L + 2)^a, the number of edges is at least 4n(L + 2)^a > N(log N)^a. In both proofs below the theorem is proved for N in place of n.

## 3. Proof of Theorem 1

Let 0 < a < 2, 0 < ε < 1 − a/2 and η = 1 − a/2 − ε, so 0 < η < 1. Let L be large and

  g = √(L^a/log L), q = ⌈(48/ε)g⌉, s₁ = ⌈L^{1−ε}⌉, s_{i+1} = s_i + ⌈s_i/g⌉ as long as this is at most L/2.

For large L we have g ≥ 2, and s₁/g ≥ L^{1−ε−a/2}√(log L) = L^η√(log L) ≥ L^η + 6. In particular s_i ≥ s₁ ≥ g, hence

  s_i(1 + 1/g) ≤ s_{i+1} ≤ s_i(1 + 1/g) + 1 ≤ s_i(1 + 2/g).            (6)

**Number of edges.** The construction stops when the next position is greater than L/2, so s₁(1 + 2/g)^J > L/2. As s₁ ≤ 2L^{1−ε}, J ≥ (g/2)·ln(L^ε/4) ≥ (g/2)·(ε/2)·ln L if L^{ε/2} ≥ 4. So qJ ≥ (48/ε)g·(εg/4)·ln L = 12g² ln L = 12·(ln 2)·L^a > 8L^a ≥ 4(L + 2)^a for large L, because (1 + 2/L)^a → 1.

**The pairs (j, λ).** For m < n^{1/4} the pair (J, 16). For m ≥ n^{1/4} let x = log(n/m); if s₁ ≤ x − x/g, take λ = q and j the last level with s_j ≤ x − x/g. Then x ≥ s₁ ≥ 1, and the left side of (1) is (b_j/m)^q = 2^{(x−s_j)q} ≥ 2^{qx/g} ≥ 2^{48x} ≥ 2^{3(x+4)} = (16n/m)³. So (1) holds. This is at most one pair for each m, and there is a graph G for which no event of Lemma 1 occurs.

**The bound.** Let H be D-balanced with m vertices, where D ≥ 1 and log D ≤ (log N)^η ≤ (L + 2)^η ≤ L^η + 2. Put T = log D, so T + 4 ≤ L^η + 6 ≤ s₁/g. If m < n^{1/4}, then e(H) < 16m by (5). Let m ≥ n^{1/4}.

*There are at most three levels with x − x/g < s_i < x + T + 4.* If x ≤ 0 there are none, because x + T + 4 ≤ s₁/g < s₁. Let x > 0, and suppose that there are four consecutive ones, the first at position y. By (6) the last one is at a position at least y(1 + 1/g)³ > y(1 + 3/g + 3/g²). On the other hand x < y/(1 − 1/g) ≤ y(1 + 1/g + 2/g²), because g ≥ 2, and T + 4 ≤ s₁/g ≤ y/g. So the last position is less than y(1 + 2/g + 2/g²), a contradiction.

By (4), fewer than qm edges of H go to levels with s_i ≤ x − x/g; by (3), at most 3qm go to middle levels; by (2), at most e(H)/4 go to the others. So (3/4)e(H) ≤ 4qm and

  e(H) ≤ (16/3)qm ≤ (C₁/ε)·m·√(L^a/log L), with an absolute constant C₁, for m ≥ n^{1/4}.     (7)

**In terms of m.** If m ≥ n^{1/4}, then L ≤ 4 log m. Also m ≤ N < 2^{L+2}, so log log m ≤ log(L + 2) ≤ 2 log L. Hence L^a/log L ≤ 2·4^a(log m)^a/log log m. If 3 ≤ m < n^{1/4}, we use e(H) < 16m and the fact that (log m)^a/log log m, for m ≥ 3, is at least a positive constant that depends on a only. ∎

**Proof of Proposition 5.** We write N for the number of vertices and use L, n of section 2. Let T = log D, 0 ≤ T ≤ (log N)^{1−a/2}, and y = L^{1−a/2}/(T + 6), so y ≤ L. For large L, (log N)^{2−a}/(1 + T)² ≤ 72y², because log N ≤ L + 2 and T + 6 ≤ 6(T + 1).

*If y < 16*, then log(2 + (log N)^{2−a}/(1 + T)²) ≤ 15. By monotonicity F_a(N, D) ≤ F_a(N, D₁) with log D₁ = (log N)^{1−a/2}, and Theorem 3 gives F_a(N, D₁) ≤ C(log N)^{a/2}.

*Let y ≥ 16.* We repeat the proof of Theorem 1 with

  g = √(L^a/log y), q = ⌈48g⌉, s₁ = ⌈g(T + 6)⌉, s_{i+1} = s_i + ⌈s_i/g⌉ as long as this is at most L/2.

As log y ≤ log L, g ≥ 2 for large L. Also s₁ ≥ g, so (6) holds, and T + 4 ≤ s₁/g. We have s₁ ≤ 2g(T + 6) = 2L/(y√(log y)), hence L/(2s₁) ≥ y√(log y)/4 ≥ y/2 ≥ √y, and J ≥ (g/2)·ln(L/(2s₁)) ≥ (g/4)·ln y. So qJ ≥ 12g² ln y = 12·(ln 2)·L^a ≥ 4(L + 2)^a. With λ = q the left side of (1) is again at least 2^{qx/g} ≥ 2^{48x} ≥ 2^{3(x+4)}. The rest of the proof uses only (6), g ≥ 2 and T + 4 ≤ s₁/g, and gives e(H) ≤ (16/3)qm for m ≥ n^{1/4} and e(H) < 16m for m < n^{1/4}. So F_a(N, D) ≤ C′g. Finally log(2 + 72y²) ≤ 4 log y for y ≥ 16, so g ≤ 2√(L^a/log(2 + (log N)^{2−a}/(1 + T)²)). ∎

## 4. Proof of Theorem 3

Let a > 0 and L large, and

  r = ⌈L^{1−a}⌉, q = ⌈32·3^a·L^{a−1}·r⌉, s_i = ir for 1 ≤ i ≤ J = ⌊L/(2r)⌋.

If a ≥ 1, then r = 1. As L^{a−1}r ≥ 1, q ≤ 33·3^a·L^{a−1}·r. For large L we have L ≥ 2r, so J ≥ L/(4r) and qJ ≥ 8·3^a·L^a ≥ 4(L + 2)^a.

**The integers T.** Let T be an integer with max(1, L^{1−a/2}) ≤ T ≤ L + 3. Then T ≥ r: if a ≥ 1 this is T ≥ 1, and if a < 1 then T is an integer with T ≥ L^{1−a/2} ≥ L^{1−a}.

**The pairs (j, λ).** For m < n^{1/4} the pair (J, 16). For m ≥ n^{1/4} and each T as above, if r ≤ x − T, let λ = 2qT/r and let j be the last level with s_j ≤ x − T. Then λb_j/(qm) = (2T/r)·2^{x−s_j} ≥ 2^T, so the left side of (1) is at least 2^{λT}. Now λT = 2qT²/r ≥ 64·3^a·L^{a−1}·T² ≥ 64L: if a ≤ 2 because T² ≥ L^{2−a}, and if a > 2 because T ≥ 1 and L^{a−1} ≥ L. As 3(x + 4) ≤ 3L + 12 ≤ 64L, (1) holds. These are at most L + 3 < 128n pairs for each m, and there is a graph G for which no event of Lemma 1 occurs. It does not depend on D.

**The bound.** Let H be a D-balanced subgraph with m vertices, D ≥ 2 and log D ≥ (log N)^{1−a/2}. A subgraph on m ≤ 2n = 2^{L+1} vertices with an edge is always 2^{L+1}-balanced, so for the upper bound we may assume log D ≤ L + 1 (if D is larger, replace it by 2^{L+1}, which satisfies the same condition for large L). Let T = ⌈log D⌉. If a ≤ 2, then T ≥ (log N)^{1−a/2} ≥ L^{1−a/2}; if a > 2, then T ≥ 1 > L^{1−a/2}. So T is one of the integers above, and T ≤ 2 log D.

If m < n^{1/4}, then e(H) < 16m by (5), and L^{a−1}T ≥ 1 (for a ≤ 2 it is at least L^{a/2}). Let m ≥ n^{1/4}.

By (4), fewer than (2qT/r)m edges of H go to levels with s_i ≤ x − T. The positions with x − T < s_i < x + T + 4 are multiples of r in an open interval of length 2T + 4; there are at most (2T + 4)/r + 1 ≤ 7T/r of them, because T ≥ 1 and T ≥ r. By (3) at most (7qT/r)m edges go to them. By (2) at most e(H)/4 edges go to the others. So (3/4)e(H) ≤ 9qTm/r and

  e(H) ≤ 12(q/r)Tm ≤ 396·3^a·L^{a−1}·T·m ≤ 792·3^a·L^{a−1}·log D·m,

and L^{a−1} ≤ 2(log N)^{a−1}, because (log N)/2 ≤ L ≤ log N for large L. Together with the case m < n^{1/4} this proves the theorem with C = 1600·3^a. ∎

## 5. Proof of Theorem 2

Let G be a graph with n vertices and at least ℓn edges, L = log n (now a real number), and

  T₀ = log D − log L − 2.

From 2 log L + 8 ≤ log D ≤ L we get 4 ≤ T₀ ≤ L and T₀ ≥ (log D)/2.

**Step 1: a densest subgraph.** Let G₀ be a subgraph of G with the largest value of e/|·|, and let ρ be this value, N = |G₀|. Then ρ ≥ ℓ ≥ 16, e(G₀) = ρN, N ≤ n, and every set S of vertices of G₀ spans at most ρ|S| edges. Let S be the set of vertices of degree at least 8ρ in G₀. Then |S| ≤ 2ρN/(8ρ) = N/4, so S spans at most ρN/4 edges. At least (3/4)ρN edges have an end outside S.

**Step 2: two classes.** Put each vertex outside S into A or into B, independently with probability 1/2 each, and all vertices of S into B. Each edge with an end outside S goes between A and B with probability 1/2. So there is a choice for which the bipartite graph G₁ of the edges between A and B has at least (3/8)ρN edges. The vertices of A have degree less than 8ρ. For b ∈ B let d(b) be the degree of b in G₁.

**Step 3: a block of degrees.** (Blocks of degrees and the choice of one of them are used in a similar way in [JS, proof of Theorem 5.3].) The vertices b with d(b) < ρ/8 carry at most ρN/8 edges of G₁. For k = 0, 1, 2, … let B_k be the set of b ∈ B with 2^{kT₀}ρ/8 ≤ d(b) < 2^{(k+1)T₀}ρ/8. If B_k is not empty, 2^{kT₀} ≤ 8N/ρ ≤ N/2 < n, so k < L/T₀; there are at most ⌈L/T₀⌉ ≤ 2L/T₀ such k. The B_k carry together at least ρN/4 edges. So for some k the graph G₂ between A and B_k has

  E ≥ (ρN/4)·T₀/(2L) = σN edges, where σ = ρT₀/(8L) ≤ ρ/8.

Each vertex of B_k has the same degree in G₂ and in G₁, so |B_k| ≤ E/(2^{kT₀}ρ/8).

**Step 4: a random part of A.** (This step, with the truncation at four times the mean, is a variant of [JS, Lemma 3.7].) Let p = 2^{−kT₀} ≤ 1, and let A′ contain each vertex of A independently with probability p. For b ∈ B_k let X_b be the number of its neighbours in A′. It has a binomial distribution with mean μ_b = p·d(b), and ρ/8 ≤ μ_b < 2^{T₀}ρ/8; in particular μ_b ≥ 2. Let B′ be the set of b ∈ B_k with X_b ≤ 4μ_b. Since

  E[X_b·1(X_b > 4μ_b)] ≤ E[X_b²]/(4μ_b) ≤ (μ_b² + μ_b)/(4μ_b) = (μ_b + 1)/4 ≤ (3/8)μ_b,

the expected number of edges of G₂ between A′ and B′ is at least (5/8)Σμ_b = (5/8)pE. The expected number of vertices is at most

  p|A| + |B_k| ≤ pN + 8pE/ρ ≤ pE/σ + pE/σ = 2pE/σ.

So the expected value of e(A′, B′) − (σ/4)(|A′| + |B′|) is at least (5/8 − 1/2)pE > 0. Fix a choice of A′ for which it is positive, and let H₀ be the graph between A′ and B′.

**Step 5: minimum degree.** Delete from H₀, one after the other, vertices of degree at most σ/4 in the current graph. The value of e − (σ/4)|·| does not decrease, so it stays positive and the process ends with a graph H with at least one edge, e(H) > (σ/4)|H| and minimum degree greater than σ/4. The degrees in H are less than 8ρ on the side of A, and at most 4μ_b < 2^{T₀}ρ/2 on the side of B. As T₀ ≥ 4, both are at most 2^{T₀}ρ/2. So the quotient of maximum and minimum degree is less than

  (2^{T₀}ρ/2)·(4/σ) = 16L·2^{T₀}/T₀ ≤ 4L·2^{T₀} = D,

and e(H)/|H| > σ/4 = ρT₀/(32L) ≥ ℓ log D/(64 log n). ∎

## 6. Checks by computer

The proofs are by hand. The programs test them in two independent ways.

`check_constants.py`: the main inequalities between constants in sections 3, 4 and 5 with the real parameters in logarithmic scale; for explicit lists of positions, that no more than three middle levels occur at the tested positions x in section 3; and Lemma 1 with exact binomial coefficients. Here one also sees from where on "large" holds: in Theorem 1 with a = 1, ε = 1/4 from log log n = 16, in Theorem 3 with a = 1 from about log n = 50.

`check_graphs.py`: Lemma 1 on random graphs of section 2, for the dense vertex sets that one finds by deleting vertices of minimum degree; the inequalities (2) and (3) for four balanced subgraphs in which edges go to low levels; the procedure of section 5, run to the end on 30 cases with an independent test of the output (ten graphs of five kinds, with n = 2^10 and 2^11, where n is the number of vertices of the larger side, and block widths T₀ = 4, 5, 8; these n are too small for the range of D in Theorem 2); the inequality of step 4 with exact binomial distributions.

Each program also contains controls that must fail: log D = √(log n) in Theorem 1, a lower limit for the low levels in (2), too small λ, neighbours that are not random, wrong output graphs, binomial distributions with small mean.

## 7. What is not claimed

- The order of F_a is not determined in the two short ranges named after Theorem 4. For a = 1 the first one is (log n)^{1/2−ε} < log D < (log n)^{1/2}. There Proposition 5 gives an upper bound; we have no lower bound of the same order.
- Constants are not optimised.
- The lower bound in Theorem 4(i) is [CJMM, Theorem 1.4] and is not proved here. Theorems 1, 2 and 3 and Proposition 5 have complete proofs here.
- Theorem 1 is a modification of [CJMM, Proposition 5.1], and its gain over [A] is the factor √(log log n). For a = 1, Theorem 3 is due to Alon; for other a it is a routine variant. The tools of the proof of Theorem 2 are known (section 5).
