"""Check 2: the statements of PROOF.md on actual graphs.
(A) Lemma 1 and the counting inequalities of Section 2 on random graphs G(q; s_1..s_J), against dense subgraphs found by peeling and against D-balanced subgraphs.
(B) the procedure in the proof of Theorem 2, run to the end on several families of graphs; the output is tested from the edge list alone."""
import sys, time, math, random, heapq
bad = 0; t0 = time.time(); lg = math.log2
def need(c, s):
    global bad
    print(('ok   ' if c else 'FAIL ')+s, flush=True); bad += not c

def level_graph(k, levels, q, rng, uniform=True):
    """A = 0..n-1, n = 2^k; B_i has n/2^s vertices; returns edges (a, b, i) and number of vertices"""
    n = 2**k; off = n; E = []; w = q if uniform else None
    for i, s in enumerate(levels):
        b = n >> s
        for a in range(n):
            for v in (rng.sample(range(b), q) if uniform else range(q)): E.append((a, off+v, i))
        off += b
    return n, off, E

def peel(N, E):
    """repeatedly delete a vertex of minimum degree; yields (m, e) for all the nested vertex sets"""
    adj = [[] for _ in range(N)]
    for a, b, *_ in E: adj[a].append(b); adj[b].append(a)
    deg = [len(x) for x in adj]; alive = [d > 0 for d in deg]; m = sum(alive); e = len(E); h = [(d, v) for v, d in enumerate(deg) if d]; heapq.heapify(h); out = [(m, e)]
    while h:
        d, v = heapq.heappop(h)
        if not alive[v] or d != deg[v]: continue
        alive[v] = False; m -= 1; e -= d
        for u in adj[v]:
            if alive[u]: deg[u] -= 1; heapq.heappush(h, (deg[u], u))
        if m: out.append((m, e))
    return out

def lam_min(n, b, q, m):
    """smallest lambda >= q m/b with (lambda b/(q m))^lambda >= (16 n/m)^3 (the left side increases there)"""
    lo = q*m/b; hi = max(2*lo, 1.0); R = 3*lg(16*n/m); f = lambda x: x*lg(x*b/(q*m))
    while f(hi) < R: hi *= 2
    for _ in range(60):
        mid = (lo+hi)/2
        if f(mid) >= R: hi = mid
        else: lo = mid
    return hi

def lemma1(n, N, E, levels, q):
    """number of (set, level) pairs tested and number of violations of Lemma 1"""
    t = v = 0; ratio = 0.0
    for j in range(len(levels)):
        for m, e in peel(N, [x for x in E if x[2] <= j]):
            L = lam_min(n, n >> levels[j], q, m); t += 1; v += e >= L*m; ratio = max(ratio, e/(L*m))
    return t, v, ratio

rng = random.Random(803)
tt = vv = 0; rr = 0.0
for k, levels, q in ((9, [1, 2, 3, 4], 2), (10, [1, 3, 5], 3), (11, [1, 2, 3, 4, 5], 1), (11, [2, 4, 5], 4), (12, [1, 2, 4, 6], 2)):
    n, N, E = level_graph(k, levels, q, rng); t, v, r = lemma1(n, N, E, levels, q); tt += t; vv += v; rr = max(rr, r)
need(vv == 0, f'Lemma 1 on 5 random graphs: {tt} pairs (dense set found by peeling, level), no violation, largest e/(lambda m) = {rr:.2f}')
n, N, E = level_graph(11, [1, 2, 3, 4, 5], 12, rng, uniform=False); t, v, r = lemma1(n, N, E, [1, 2, 3, 4, 5], 12)
need(v > 0, f'control: when all vertices of A are joined to the same vertices, Lemma 1 fails ({v} of {t} pairs)')

def spanning_balanced(k, levels, q, d, r):
    """a balanced subgraph with almost all vertices of A, in which low levels occur: every vertex of B with at least d edges keeps d random ones.  returns n, m, D, edges per level, largest degree of a vertex of A into one level"""
    n, N, E = level_graph(k, levels, q, r); nb = {}; lev = {}
    for a, b, i in E: nb.setdefault(b, []).append(a); lev[b] = i
    dA = {}; into = {}; eL = [0]*len(levels)
    for b, x in nb.items():
        if len(x) < d: continue
        eL[lev[b]] += d
        for a in r.sample(x, d): dA[a] = dA.get(a, 0)+1; into[a, lev[b]] = into.get((a, lev[b]), 0)+1
    m = len(dA)+sum(eL)//d; D = max(d, *dA.values())/min(d, *dA.values()); return n, m, D, eL, max(into.values())
r2 = random.Random(8031); okc = True; info = []; ctl = []
for k, J, q, d in ((14, 7, 2, 2), (15, 7, 2, 3), (16, 8, 1, 2), (16, 8, 2, 4)):
    lv = list(range(1, J+1)); n, m, D, eL, top = spanning_balanced(k, lv, q, d, r2); part = lambda c: sum(x for x, s in zip(eL, lv) if s >= lg(n/m)+lg(D)+c)
    low = part(4); info.append(round(low/sum(eL), 3)); okc = okc and 0 < low <= sum(eL)/4 and low/d <= m/(8*D) and top <= q and max(eL) <= q*m; ctl.append(4*part(-2) > sum(eL))
need(okc, f'inequalities (2) and (3) on {len(info)} balanced subgraphs with edges in low levels: parts {info} <= 1/4')
need(all(ctl), 'control: with x + log D - 2 in place of x + log D + 4 the part of the low levels is larger than 1/4')

# --- Theorem 2
def densest_by_peeling(edges):
    """subgraph G_0 used in the proof: iterate G <- a denser subgraph found by peeling until none is found; the property used (e(S) <= rho |S| for the set of high degree) is tested separately"""
    while True:
        ids = {}; E = [(ids.setdefault(a, len(ids)), ids.setdefault(b, len(ids))) for a, b in edges]; back = {i: v for v, i in ids.items()}
        seq = peel(len(ids), E); rho = len(E)/len(ids); m, e = max(seq, key=lambda t: t[1]/t[0])
        if e/m <= rho*(1+1e-12): return edges
        adj = {}
        for a, b in edges: adj.setdefault(a, set()).add(b); adj.setdefault(b, set()).add(a)
        h = [(len(x), v) for v, x in adj.items()]
        heapq.heapify(h)
        while len(adj) > m:
            d, v = heapq.heappop(h)
            if v not in adj or d != len(adj[v]): continue
            for u in adj.pop(v): adj[u].discard(v); heapq.heappush(h, (len(adj[u]), u))
        new = [(a, b) for a, b in edges if a in adj and b in adj]
        if len(new)/len(adj) <= rho: return edges
        edges = new

def theorem2(edges, n, T0):
    """the steps of the proof with block width T0; returns (edges of H, rho, sigma)"""
    L = lg(n); E = densest_by_peeling(edges); deg = {}
    for a, b in E: deg[a] = deg.get(a, 0)+1; deg[b] = deg.get(b, 0)+1
    N = len(deg); rho = len(E)/N; high = {v for v in deg if deg[v] >= 8*rho}
    if sum(1 for a, b in E if a in high and b in high) > rho*len(high): return None
    for _ in range(200):
        A = {v for v in deg if v not in high and rng.random() < .5}; E1 = [(a, b) if a in A else (b, a) for a, b in E if (a in A) != (b in A)]
        if len(E1) >= 3/8*rho*N: break
    else: return None
    d = {}
    for a, b in E1: d[b] = d.get(b, 0)+1
    blocks = {}
    for a, b in E1:
        if d[b] >= rho/8: blocks.setdefault(int(math.floor(lg(8*d[b]/rho)/T0)), []).append((a, b))
    kk, E2 = max(blocks.items(), key=lambda t: len(t[1])); sigma = rho*T0/(8*L)
    if len(E2) < sigma*N: return None
    p = 2.0**(-kk*T0); As = {a for a, b in E1}
    for _ in range(2000):
        S = {a for a in A if rng.random() < p}; X = {}
        for a, b in E2:
            if a in S: X[b] = X.get(b, 0)+1
        good = {b for b in X if X[b] <= 4*p*d[b]}; E3 = [(a, b) for a, b in E2 if a in S and b in good]
        if len(E3) > sigma/4*(len(S)+len({b for a, b in E2})): break
    else: return None
    adj = {}
    for a, b in E3: adj.setdefault(a, set()).add(b); adj.setdefault(b, set()).add(a)
    st = [v for v in adj if len(adj[v]) <= sigma/4]
    while st:
        v = st.pop()
        if v not in adj or len(adj[v]) > sigma/4: continue
        for u in adj.pop(v):
            adj[u].discard(v)
            if len(adj[u]) <= sigma/4: st.append(u)
    return [(a, b) for a, b in E3 if a in adj and b in adj], rho, sigma, kk

def verify(H, edges, T0, rho, sigma):
    """independent test of the conclusion from the edge lists: H is a subgraph, density > sigma/4, min degree > sigma/4, max degree <= max(8 rho, 2^(T0-1) rho)"""
    S = set(map(frozenset, edges)); R = set(map(frozenset, H)); deg = {}
    for a, b in H: deg[a] = deg.get(a, 0)+1; deg[b] = deg.get(b, 0)+1
    if not H or not R <= S or len(R) != len(H): return 'not a subgraph'
    if len(H)/len(deg) <= sigma/4 or min(deg.values()) <= sigma/4: return 'density or minimum degree'
    if max(deg.values()) > max(8*rho, 2.0**(T0-1)*rho): return 'maximum degree'
    return 'accepted'

def fam(name, k):
    n = 2**k
    if name == 'levels': return level_graph(k, list(range(1, k-5)), 60, rng)
    if name == 'two far levels': return level_graph(k, [1, k-6], 60, rng)
    if name == 'hubs and random':
        E = {(a, n+rng.randrange(64)) for a in range(n) for _ in range(80)} | {(a, n+64+rng.randrange(n)) for a in range(n) for _ in range(120)}; return n, 2*n+64, [x for x in E]
    if name == 'complete bipartite': return n, n+150, [(a, n+b) for a in range(n) for b in range(150)]
    if name == 'power law':
        w = [int(n*rng.random()**2) for _ in range(500*n)]; E = {tuple(sorted((w[2*i], w[2*i+1]))) for i in range(250*n)}; return n, n, [x for x in E if x[0] != x[1]]
res = []; ks = set(); done = 0; cmin = 99
for name in ('levels', 'two far levels', 'hubs and random', 'complete bipartite', 'power law'):
    for k in (10, 11):
        n, N, E = fam(name, k); E = [(x[0], x[1]) for x in E]
        for T0 in (4, 5, 8):
            r = theorem2(E, N, T0)
            if r is None: res.append((name, k, T0, 'procedure failed')); continue
            H, rho, sigma, kk = r; ks.add(kk); done += 1; cmin = min(cmin, sigma/4); v = verify(H, E, T0, rho, sigma)
            if v != 'accepted' or rho < len(E)/N: res.append((name, k, T0, v))
need(not res, f'Theorem 2: procedure and conclusion on {done} pairs (graph, T_0); blocks used {sorted(ks)}; smallest guaranteed density {cmin:.2f}'+(f'; problems {res[:4]}' if res else ''))
n, N, E = fam('hubs and random', 11); rho = len(E)/N; one = {a: (a, b) for a, b in E}
c = [verify(E, E, 4, rho, rho*4/(8*lg(N))), verify(list(one.values()), E, 4, rho, rho*8/lg(N)), verify([(0, 1)], E, 4, rho, 1)]
need(c == ['maximum degree', 'density or minimum degree', 'not a subgraph'], f'control: three wrong outputs are rejected: {c}')

# --- the sampling step of Theorem 2, exact: E[X 1(X > 4 mu)] <= 3 mu/8 for X ~ Bin(d, p), mu = p d >= 2
def lost(d, p):
    mu = d*p; f = math.floor(4*mu); q = (1-p)**d; s = 0.0
    for x in range(d+1):
        if x <= f: s += x*q
        q = q*(d-x)/(x+1)*p/(1-p)
    return (mu-s)/mu
w = max(lost(d, 2.0**-kk) for kk in range(1, 9) for d in range(2*2**kk, 2**kk*2+400, 3))
need(w <= 3/8, f'Theorem 2, sampling step: largest part lost, exact binomials with mean >= 2: {w:.4f} <= 3/8')
need(lost(400, 1/4000) > .001 and max(lost(d, .5**kk) for kk in range(3, 9) for d in (1, 2)) > 3/8, 'control: for means below 2 more than 3/8 can be lost')
print('SOME CHECK FAILED' if bad else 'check_graphs: all ok', '(%.0f s)' % (time.time()-t0)); sys.exit(1 if bad else 0)
