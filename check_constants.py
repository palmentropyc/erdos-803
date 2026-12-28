"""Check 1: the main inequalities between constants in Sections 2 to 5 of PROOF.md, with the real parameters in logarithmic scale.  n = 2^L, all logarithms have base 2."""
import sys, time, math, bisect
bad = 0; t0 = time.time(); lg = math.log2
def need(c, s):
    global bad
    print(('ok   ' if c else 'FAIL ')+s, flush=True); bad += not c

# --- Theorem 1 (small D), pure inequalities; y = log L may be large, so L is a float
def thm1_fails(a, eps, y, slack=6.0):
    L = 2.0**y; eta = 1-a/2-eps; g = math.sqrt(L**a/y); q = math.ceil(48/eps*g); s1 = math.ceil(L**(1-eps)); f = set()
    if g < 2: f.add('g >= 2')
    if s1 < g: f.add('s_1 >= g')
    if L**eta+slack > s1/g: f.add('log D + 4 <= s_1/g')
    if L**(eps/2) < 4 or (g/2)*math.log(L/(2*s1))*q < 4*(L+2)**a: f.add('number of edges')
    if lg(q) > L/2: f.add('q <= b_J')
    if 16*(L/4+4-lg(q)) < 3*(L+4): f.add('small m')
    for x in (s1, 1.0*s1+1, L/4, 3*L/4):
        if x-x/g >= s1 and q*x/g < 3*(x+4): f.add('high levels')
    return f
for a in (.25, .5, 1, 1.25, 1.5, 1.75):
    for part in (.25, .5):
        eps = part*(1-a/2); ys = [k/4 for k in range(8, 800)]
        last = max([y for y in ys if thm1_fails(a, eps, y)] or [0])
        need(last < 150, f'Theorem 1, a = {a}, eps = {eps:.4f}: all inequalities hold for log log n from {last+.25} to 200')
need('log D + 4 <= s_1/g' in thm1_fails(1, .25, 100, slack=2.0**50+4-2.0**25), 'control: log D = (log n)^(1/2) is rejected for a = 1')

# --- Proposition 5 (between the ranges); ly = log log n, T = log D
def prop5_fails(a, ly, T, start=6.0):
    L = 2.0**ly; y = L**(1-a/2)/(T+6); f = set()
    if y < 16: return None
    g = math.sqrt(L**a/lg(y)); q = math.ceil(48*g); s1 = math.ceil(g*(T+start)); J = g/2*math.log(L/(2*s1))
    if g < 2: f.add('g >= 2')
    if s1 < g or T+4 > s1/g*(1+1e-12): f.add('log D + 4 <= s_1/g')
    if L/(2*s1) < math.sqrt(y): f.add('L/(2 s_1) >= sqrt(y)')
    if q*J < 4*(L+2)**a: f.add('number of edges')
    if lg(q) > L/2 or 16*(L/4+4-lg(q)) < 3*(L+4): f.add('small m')
    if any(q*x/g < 3*(x+4) for x in (s1, L/4, 3*L/4)): f.add('high levels')
    if lg(2+(L+2)**(2-a)/(1+T)**2) > 4*lg(y): f.add('comparison of the logarithms')
    return f
for a in (.25, .5, 1, 1.25, 1.5, 1.75):
    last = seen = 0; first = 999
    for k in range(8, 800):
        L = 2.0**(k/4); top = L**(1-a/2)/16-6
        for i in range(21):
            if top <= 0: continue
            f = prop5_fails(a, k/4, 0 if i == 0 else top**(i/20) if top > 1 else top*i/20); seen += f is not None; first = min(first, k/4 if f is not None else 999)
            if f: last = max(last, k/4)
    need(last < 150 and seen > 5000, f'Proposition 5, a = {a}: all inequalities hold for log log n from {max(first, last+.25)} to 200, up to 21 values of D each (y >= 16 occurs from {first} on)')
need('log D + 4 <= s_1/g' in prop5_fails(1, 100, 2.0**30, start=-2.0**29), 'control: a progression that starts at half the position is rejected')

# --- Theorem 1, explicit lists of levels: spacing, number of levels, at most three middle levels
def levels1(a, eps, L):
    g = math.sqrt(L**a/lg(L)); s = [math.ceil(L**(1-eps))]
    while True:
        t = s[-1]+math.ceil(s[-1]/g)
        if t > L/2: return s, g
        s.append(t)
worst = 0; cases = 0; ok = True
for a, eps in ((.5, .3), (1, .1), (1, .25), (1, .4), (1.5, .1), (1.5, .2)):
    for L in (2**10, 2**13+5, 2**16+1, 2**19, 2**21+77):
        s, g = levels1(a, eps, L)
        if g < 2 or s[0] < g or s[0] > L/2: continue
        ok = ok and all(y >= x*(1+1/g) and y <= x*(1+2/g)+1e-9 for x, y in zip(s, s[1:])) and len(s) >= (g/2)*math.log(L/(2*s[0]))-1e-9
        T = s[0]/g; grid = [i*L/4000 for i in range(-3, 3001)]+[v/(1-1/g)+d for v in s for d in (-1e-6, 0, 1e-6)]+[v-T+1e-6 for v in s]
        for x in grid:
            c = bisect.bisect_left(s, x+T)-bisect.bisect_right(s, x-x/g); worst = max(worst, c); cases += 1
need(ok, 'Theorem 1: s_i(1+1/g) <= s_(i+1) <= s_i(1+2/g) and J >= (g/2) ln(L/(2 s_1)) for the explicit lists of levels')
need(worst <= 3, f'Theorem 1: at most three middle levels (largest number seen {worst}, {cases} positions x)')
s, g = levels1(1, .25, 2**19)
need(max(bisect.bisect_left(s, x+20*s[0]/g)-bisect.bisect_right(s, x-x/g) for x in range(1, 2**18, 97)) > 3, 'control: with log D + 4 = 20 s_1/g there are more than three middle levels')

# --- Theorem 3 (large D)
def thm3_fails(a, L):
    r = max(1, math.ceil(L**(1-a)-1e-12)); q = math.ceil(32*3**a*L**(a-1)*r-1e-9); J = L//(2*r); f = set()
    if L < 2*r: return {'no level'}
    if q*J < 4*(L+2)**a: f.add('number of edges')
    if q > 33*3**a*L**(a-1)*r+1e-6: f.add('size of q')
    if lg(q) > L/2: f.add('q <= b_J')
    if 16*(L/4+4-lg(q)) < 3*(L+4): f.add('small m')
    if (L+4) >= 128*2.0**min(L, 900): f.add('union bound')
    T0 = max(1, math.ceil(L**(1-a/2)-1e-12))
    for T in sorted({T0, T0+1, 2*T0, 3*T0+1, L//3+T0, L+3}):
        if T < r: f.add('T >= r')
        lam = 2*q*T/r
        for x4 in range(-4, 3*L+1, max(1, L//40)):
            x = x4/4; top = math.floor((x-T)/r)*r                         # last level <= x - T
            if top >= r and lam*(lg(2*T/r)+x-top) < 3*(x+4): f.add('high levels')
            lo = math.floor((x-T)/r)+1; hi = math.ceil((x+T+4)/r)-1       # multiples of r strictly between x-T and x+T+4
            if (hi-lo+1) > 7*T/r: f.add('middle levels')
    return f
for a in (.25, .5, .75, 1, 1.5, 2, 2.5, 3):
    Ls = sorted({int(2**(k/3)) for k in range(6, 61)}); last = max([L for L in Ls if thm3_fails(a, L)] or [0])
    need(last <= 2**14, f'Theorem 3, a = {a}: all inequalities hold for the tested log n with {last} < log n <= {Ls[-1]}')

# --- Lemma 1: first moment with exact binomial coefficients
def first_moment(N, b, q, m, lam):
    e = math.ceil(lam*m); P = m*m//4
    if e > P: return -math.inf
    return lg(sum(math.comb(N, l) for l in range(m+1)))+lg(math.comb(P, e))+e*lg(q/b)
ok = True; worst = cases = 0
for a in (.5, 1, 1.5):
    for L in (2**13+5, 2**16+1, 2**19, 2**21+77):
        for T in (0, 1, 3, 10, 40, 100, 400):
            y = L**(1-a/2)/(T+6)
            if y < 16: continue
            g = math.sqrt(L**a/lg(y)); s = [math.ceil(g*(T+6))]
            if g < 2: continue
            while s[-1]+math.ceil(s[-1]/g) <= L/2: s.append(s[-1]+math.ceil(s[-1]/g))
            ok = ok and len(s) >= g/4*math.log(y) and math.ceil(48*g)*len(s) >= 4*(L+2)**a and lg(2+(L+2)**(2-a)/(1+T)**2) <= 4*lg(y)
            for x in [i*L/2000 for i in range(-1, 1501)]+[v/(1-1/g)+d for v in s for d in (-1e-6, 1e-6)]:
                worst = max(worst, bisect.bisect_left(s, x+T+4)-bisect.bisect_right(s, x-x/g)); cases += 1
need(ok and 0 < worst <= 3, f'Proposition 5: number of levels, number of edges and at most three middle levels for explicit lists of positions (largest number seen {worst}, {cases} positions x)')
ok = True; tested = 0; worst = -math.inf
for k in (8, 10, 12, 14, 16):
    n = 2**k
    for j in range(1, k//2+1):
        b = 2**(k-j)
        for q in (1, 2, 5, 17):
            for m in (2, 5, 9, 20, 40, 90, 200):
                if m > 2*n or q > b: continue
                for lam in (.5, 1, 1.5, 2, 3, 5, 8, 13, 21, 40):
                    base = lam*b/(q*m)
                    if base > 1 and lam*lg(base) >= 3*lg(16*n/m):
                        v = first_moment(2*n, b, q, m, lam); tested += v > -math.inf; worst = max(worst, v+2*m*lg(16*n/m)); ok = ok and worst <= 0
need(ok and tested > 100, f'Lemma 1: first moment <= (16n/m)^(-2m) in {tested} cases that are not empty, n <= 2^16')
need(first_moment(2*2**14, 2**12, 5, 40, 1.0) > 0, 'control: without the condition on lambda the first moment is larger than 1')

# --- Theorem 2: the constants of the last step
ok = True
for L in [16+i*3 for i in range(60)]+[10**3, 10**4, 10**6]:
    for i in range(41):
        lo = 2*lg(L)+8
        if lo > L: continue
        lD = lo+(L-lo)*i/40; T0 = lD-lg(L)-2
        ok = ok and 4 <= T0 <= L and T0 >= lD/2 and T0+lg(16*L/T0) <= lD+1e-9 and T0/32 >= lD/64
need(ok, 'Theorem 2: 4 <= T_0 <= log n, T_0 >= (log D)/2, 16 (log n) 2^(T_0)/T_0 <= D')
print('SOME CHECK FAILED' if bad else 'check_constants: all ok', '(%.0f s)' % (time.time()-t0)); sys.exit(1 if bad else 0)
