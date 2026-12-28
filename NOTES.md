# Notes on problem 803

The question as printed (read 28 December 2026 through the page of plasma-ai/erdos and in Alon's paper) is solved: Alon 2008, no. This folder determines the order of the density that can be guaranteed, as a function of the balance parameter D, except in a short range of D.

## Submissions of others on the site, and its working report
- List of submissions (regenerated 28 December 2026, 2671 submissions): none on 803. The working report for 803 does not exist (page not found). So there is no identifier to compare with.
- The nearest public work is on the statement itself: formal proofs in Lean of the negative answer, of Alon's proposition and of the theorem of Janzer and Sudakov (plby/lean-proofs, carterjrichardson-beep, ChironTheCentaur, lefttosolve2, Jayyhk). None of them has a bound that is not in the two papers. Our result is not contained in them: they do not have the factor √(log log), nor D growing with n beyond Alon's log D.
- rjwalters/lean-genius lists as an open question to close the gap of powers of log log m between Alon and Janzer–Sudakov. For fixed D this follows from arXiv 2411.11785 (PROOF.md, section 1); for D ≤ 2^{√(log n)} the two papers give the order up to √(log log n). Theorem 1 removes this factor, uniformly in D, and gives the bound with the number m of vertices of the subgraph.

## How the result was found
1. Janzer and Sudakov leave a factor (log log m)^{3/2}. Theorem 1.4 of arXiv 2411.11785 removes its larger part, and its Proposition 1.6 with Theorem 1.13 gives the matching upper bound for fixed D. This is a corollary in two lines and was not enough.
2. Alon's bound contains the term log D. The question was whether it is needed. A heuristic count (weight of the levels at position s proportional to 1/(s/d + log D)) suggested: no for log D < √(log n), yes above.
3. For the first half we use the positions in geometric progression of Proposition 5.1 of arXiv 2411.11785; only their start, at (log n)^{1−ε}, is new. The second half needed a lower bound of the order log D, which is Theorem 2.
4. Proposition 5 was suggested by the reviewer (the same change with a start that depends on D). The proof in PROOF.md is ours.

## Searches (28 December 2026)
- Status lists: 803 solved, one claim (Alon); no counted partial results.
- GitHub, repositories (all words): erdos 803; balanced subgraph; almost regular subgraph; erdos simonovits regular; balanced subgraph erdos; regular subgraphs density; pyber rodl szemeredi; Erdos803. GitHub, code: Erdos803, not_erdos_803. Also found by the reviewer: mathdb-lean/problems (E803.lean, statement only) and ryantuck/erdos-ai (its review file covers only the statement; 803.lean was not opened). Opened: the files on 803 in plasma-ai/erdos, grandchallenge/MATH-PROGRAMME, google-deepmind/formal-conjectures, oneski/left-to-solve-dossiers, ChironTheCentaur/formal-conjectures-proofs, rjwalters/lean-genius, carterjrichardson-beep (all repositories of this account by title).
- arXiv through DataCite: "almost-regular subgraph"; "almost regular subgraphs" Erdős Simonovits; "Erdős Problem 803"; "balanced subgraph" "log m" edges; Alon "Problems and results in extremal combinatorics" regular subgraph; "nearly regular subgraph" average degree; "almost regular" subgraph "average degree" logarithmic; regularization graphs "maximum degree" "minimum degree" subgraph dense; "Regular subgraphs" "average degree"; "Erdős-Sauer problem"; "Regularization" "extremal numbers"; "regularisation" "almost-regular" subgraph sparse graphs; "degree ratio" subgraph "average degree".
- Web search (four): the question with the order √(log m/log log m); dependence on the ratio K growing with n; Alon's proposition with log D; consequences of arXiv 2411.11785 for the question. Only the papers cited.
- Zenodo and other DataCite records of 2026: 23 titles with the number 803, none on this problem; no record has the bare number as its title.
- GitHub, repositories, by surnames of the authors of the sources and topic (28 December, before publication): jiang longbrake; janzer sudakov; chakraborti janzer; erdos simonovits; pyber regular; alon extremal; alon balanced; janzer regular; chakraborti regular; methuku montgomery; longbrake regular; simonovits balanced; sudakov regular; balanced question; regularization conjecture. Hits only on problems 182, 641, 575 and 82 and on other subjects. The index xiao-qiu-qiu/lean4-open-problems was read: nothing on almost regular subgraphs.
- Papers that cite arXiv 2411.11785 (12) and 2204.12455 (25), lists obtained by the reviewer from Semantic Scholar: by title none is about a balance parameter that grows. The reviewer searched 2610.26763, 2612.28629, 2207.02170 and 2306.09157 by keyword: nothing on growing D.
- arXiv 1809.01468 (Bucić, Kwan, Pokrovskiy, Sudakov, Tran, Wagner), Proposition A.1, opened: for graphs with average degree N^ε, a subgraph with degrees in [d, Kd] has d ≤ 64K³N^ε/⌊(1 − ε) log N − 2⌋. Another number of edges, and a loss that is polynomial in K.
- Opened: Alon, Problems and results in extremal combinatorics II (author's copy, section 2 to the end of the proof of Proposition 2.1); arXiv 2204.12455 (concluding remarks); arXiv 2411.11785 (sections 1, 4, 5, 6 and the proof of Theorem 1.13); arXiv 2507.03261 (introduction). Abstracts only: 2404.07190.

Not opened: Erdős and Simonovits 1970; Pyber, Rödl and Szemerédi 1995 (quoted from the papers above). MathSciNet and Google Scholar were not used; OpenAlex was not available (daily limit).

## Weak points
- The lower bound in the range of small D is a published theorem, not ours; for fixed D nothing is new except the form with m. For growing D the gain of Theorem 1 is the factor √(log log n), by a small change of a published construction.
- For n log n edges the upper bound of order log D is Alon's. New there is the lower bound (Theorem 2), the main contribution. Its proof is short, and its two main steps (blocks of degrees, random part of one side) are in Janzer and Sudakov, proof of Theorem 5.3 and Lemma 3.7.
- "n sufficiently large" in Theorem 1 is very large: for a = 1, ε = 1/4 the inequalities hold from log log n = 16 on.
- The range (log n)^{1/2−ε} < log D < (log n)^{1/2} stays open up to a factor √(log log n/log log log n).
- The random graphs of check_graphs.py are too small for the range of D in Theorem 2; the smallest density that is guaranteed in these tests is 0.83, so they test the procedure and not the strength of the bound.

## Review before publication
An independent review by a second AI agent (28 December 2026), which had not taken part in the work, rederived every step of PROOF.md by hand, compared the quotations with the sources, and tested Theorems 1 to 3 with its own programs. Verdict: correct. It is not a review by a human mathematician. Changes made after it:
- it is stated what was known for D ≤ 2^{√(log n)}, and that the construction of Theorem 1 is a change of a published one; the two main steps of Theorem 2 are attributed to Janzer and Sudakov;
- the sentence "part (a) of the corollary follows also from [A]" was not true as written (the statement of Alon's proposition does not suffice for small m) and was replaced;
- a test of the inequality for the low levels was empty, because no low level occurred in it; it was replaced by four subgraphs in which low levels occur, with a control;
- Proposition 5 was added after the review. Its proof repeats that of Theorem 1 with other parameters; it has been checked by the author and by check_constants.py, not by the reviewer, who had only stated the bound for a = 1;
- several sentences were made more precise.

## Files
`logs/` has the output of the last run. The random graphs use a fixed seed.
