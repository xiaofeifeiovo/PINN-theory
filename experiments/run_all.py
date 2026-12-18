"""Rebuild all numerical checks and vector graphics. Requires only Python 3.9+."""

from collections import deque
from pathlib import Path
from math import sqrt, exp, log, log10, sin, cos, acos, pi, fsum, factorial, atan2
from random import Random
import json

HERE = Path(__file__).resolve().parent
FIG = HERE.parent / "paper" / "figures"
COLORS = ["ocean", "rust", "pine", "purple"]
STYLES = ["solid", "dashed", "densely dotted", "dash dot"]


def panel(xlab, ylab, series, xt, yt):
    """Linear axes. Callers explicitly transform log data and labels."""
    x = lambda z: 5.12 * (z - xt[0]) / (xt[-1] - xt[0])
    y = lambda z: 3.06 * (z - yt[0]) / (yt[-1] - yt[0])
    out = [r"\begin{tikzpicture}[font=\scriptsize,line cap=round,line join=round]"]
    for t in yt:
        out.append(
            rf"\draw[black!14] (0,{y(t)}) node[left,black]{{${t:g}$}} -- (5.12,{y(t)});"
        )
    for t in xt:
        out.append(rf"\draw ({x(t)},0) -- ++(0,-.06) node[below]{{${t:g}$}};")
    out += [
        r"\draw (0,3.06) -- (0,0) -- (5.12,0);",
        rf"\node at (2.56,-.64) {{{xlab}}};",
        rf"\node[anchor=west] at (-.12,3.36) {{{ylab}}};",
    ]
    for i, (label, data) in enumerate(series):
        style = f"{COLORS[i]},line width=1pt,{STYLES[i]}"
        pts = " ".join(f"({x(a):.5f},{y(b):.5f})" for a, b in data)
        assert all(-0.001 <= x(a) <= 5.121 and -0.001 <= y(b) <= 3.061 for a, b in data)
        out.append(rf"\draw[{style}] plot coordinates {{{pts}}};")
        left, top = (i % 2) * 2.68, -0.99 - 0.37 * (i // 2)
        out.append(
            rf"\draw[{style}] ({left},{top}) -- ++(.5,0) node[right,black] {{{label}}};"
        )
    return "\n".join(out + [r"\end{tikzpicture}"])


def figure(name, a, b):
    (FIG / (name + ".tex")).write_text(a + "%\n\\hspace{.05\\linewidth}%\n" + b + "\n")


def phase():
    rates, conditions = {}, {}
    for alpha in (0.75, 1, 1.5, 2, 3):
        r = [(1 + k * k) ** (2 - alpha) for k in range(65)]
        rates[alpha] = r
        cond = max(r) / min(r)
        sup = (1 + 64**2) ** alpha
        assert (cond < sup) == (alpha > 1)
        assert (
            all((r[i + 1] - r[i]) * (2 - alpha) > 0 for i in range(64))
            if alpha != 2
            else cond == 1
        )
        conditions[alpha] = [cond, sup]
    # d=m=1, alpha=3. Count both signs of each nonconstant Fourier mode.
    decays = {}
    for a in (3, 5):

        def risk(t):
            return fsum(
                (1 if k == 0 else 2) * (1 + k * k) ** (-a) * exp(-4 * t / (1 + k * k))
                for k in range(50001)
            )

        exponent = log(risk(4096) / risk(16384), 4)
        assert abs(exponent - (a - 0.5)) < 0.001
        decays[a] = exponent
    peaks, curves = {}, []
    for label, a, s, l in [("peak", 3, 9, 1), ("notch", 1, 1, 10)]:
        grid = [(i / 100, (l + i / 100) ** 2 / (s + i / 100) ** a) for i in range(4001)]
        extreme = (max if a > 2 else min)(grid, key=lambda pair: pair[1])
        assert abs(extreme[0] - (2 * s - a * l) / (a - 2)) < 0.011
        peaks[label] = extreme
        curves.append((label, [(k, v / extreme[1]) for k, v in grid[::25]]))
    figure(
        "phase",
        panel(
            "$k$",
            r"$\log_{10} r_k$",
            [
                (rf"$\alpha={a}$", [(k, log10(v)) for k, v in enumerate(rates[a])])
                for a in (1, 2, 3)
            ],
            [0, 16, 32, 48, 64],
            [-4, -2, 0, 2, 4],
        ),
        panel(
            "$k^2$", "Rate / extremal rate", curves, [0, 10, 20, 30, 40], [0, 1, 2, 3]
        ),
    )
    return dict(
        conditions=conditions, extrema=peaks, rates=rates, decay_exponents=decays
    )


def transpose(a):
    return list(map(list, zip(*a)))


def mul(a, b):
    cols = transpose(b)
    return [[fsum(x * y for x, y in zip(row, col)) for col in cols] for row in a]


def diff(a, b):
    return [[x - y for x, y in zip(r, s)] for r, s in zip(a, b)]


def norm2(a):
    return fsum(x * x for row in a for x in row)


def diag(d):
    return [[v if i == j else 0 for j in range(len(d))] for i, v in enumerate(d)]


def eig(a):
    """Orthogonal Jacobi diagonalization of small symmetric matrices."""
    n = len(a)
    u = diag([1] * n)
    scale = sqrt(norm2(a))
    for _ in range(100 * n * n):
        v, i, j = max((abs(a[i][j]), i, j) for i in range(n) for j in range(i))
        if v <= scale * 2e-15:
            order = sorted(range(n), key=lambda i: -a[i][i])
            return [a[i][i] for i in order], [[row[i] for i in order] for row in u]
        angle = 0.5 * atan2(2 * a[i][j], a[i][i] - a[j][j])
        rot = diag([1] * n)
        rot[i][i] = rot[j][j] = cos(angle)
        rot[i][j], rot[j][i] = -sin(angle), sin(angle)
        a = mul(transpose(rot), mul(a, rot))
        u = mul(u, rot)
    raise ArithmeticError("Jacobi iteration failed")


def spectral(u, d):
    return mul(mul(u, diag(d)), transpose(u))


def rank():
    # Dirichlet Helmholtz eigenvalues j^2 - omega^2 on (0,pi)
    omega2 = 1 - 3 / 127
    amplification = ((4 - omega2) / (1 - omega2)) ** 2 / 1.01
    n = 9
    h = 1 / (n + 1)
    faces = [(1 + 2 * (i + 0.5) * h) / h**2 for i in range(n + 1)]
    L = diag([faces[i] + faces[i + 1] + 1 for i in range(n)])
    for i in range(1, n):
        L[i - 1][i] = L[i][i - 1] = -faces[i]
    b = [
        [
            sqrt(2 * h) * sin(pi * (i + 1) * (j + 1) * h) * v
            for j, v in enumerate([1, 0.4, 0.7, 2, 0.5, 1.4, 0.2, 0.9, 0.3])
        ]
        for i in range(n)
    ]
    assert norm2(diff(mul(L, mul(b, transpose(b))), mul(mul(b, transpose(b)), L))) > 1
    lam, u = eig(L)
    power = lambda t: spectral(u, [v**t for v in lam])
    exact = power(-1)
    sweep = []
    for i in range(41):
        s = i / 40
        y = mul(power(s - 1), b)
        d, v = eig(mul(y, transpose(y)))
        assert d[1] > d[2]
        g = mul(power(-s), mul(spectral(v, [1, 1] + [0] * (n - 2)), power(s - 1)))
        err = norm2(mul(diff(g, exact), b))
        sweep.append([s, err, sqrt(norm2(diff(g, transpose(g))) / norm2(g))])
    supervised = sweep[0][1]
    for row in sweep:
        row[1] /= supervised
        assert row[1] >= 1 - 1e-10
    assert 16000 < amplification < 16500
    assert [s for s, e, r in sweep if r < 1e-10] == [0.5]
    xt = [0, 0.25, 0.5, 0.75, 1]

    def plot(j, title, lab):
        top = max(row[j] for row in sweep)
        step = (int(top * 10 / 4) + 1) / 10
        return panel(
            "$s$",
            title,
            [(lab, [(r[0], r[j]) for r in sweep])],
            xt,
            [step * i for i in range(5)],
        )

    figure(
        "rank",
        plot(1, "Relative solution risk", r"$e/e_2^*$"),
        plot(2, "Relative asymmetry", r"$\|G-G^*\|_F/\|G\|_F$"),
    )
    return dict(helmholtz=amplification, sweep=sweep, supervised=supervised)


def stein_checks():
    """Integrate both sides separately for a quartic Gibbs tilt and a uniform law."""

    def midpoint(radius, n, func):
        step = 2 * radius / n
        return step * fsum(func((i + 0.5) * step - radius) for i in range(n))

    def phi(x):
        return x + x**3

    def density(x):
        return exp(-x * x / 2 - x**4 / 4)

    z = midpoint(5, 20000, density)
    lhs = midpoint(5, 20000, lambda x: x * phi(x) * density(x)) / z
    rhs = midpoint(5, 20000, lambda x: (1 + 3 * x * x - phi(x) * x**3) * density(x)) / z
    uniform = midpoint(1, 100000, lambda x: x * phi(x)) / 2
    weighted = midpoint(1, 100000, lambda x: (1 + 3 * x * x) * (1 - x * x) / 2) / 2
    tangent = 3 * (weighted - 1 / 3) ** 2
    assert abs(lhs - rhs) < 1e-12
    assert abs(uniform - weighted) < 2e-9
    assert abs(tangent - 3 / 25) < 2e-9 and tangent < 1 / 7
    return dict(gibbs=[lhs, rhs], uniform=[uniform, weighted], tangent=tangent)


def chaos():
    # Squared monomial polynomial expectation vs squared Hermite coefficients.
    def moment(n):
        return 0 if n % 2 else factorial(n) / (2 ** (n // 2) * factorial(n // 2))

    def derivative(p):
        return [i * v for i, v in enumerate(p) if i]

    def square(p):
        return fsum(
            x * y * moment(i + j) for i, x in enumerate(p) for j, y in enumerate(p)
        )

    p = [0.3, -0.7, 0.2, 0.08, -0.04, 0.01]
    risk, tangent = square(p), square(derivative(p))
    levels = []
    while p:
        levels.append(
            fsum(v * moment(i) for i, v in enumerate(p)) ** 2 / factorial(len(levels))
        )
        p = derivative(p)
    gap = tangent - risk + levels[0]
    errors = [
        abs(risk - fsum(levels)),
        abs(gap - fsum((i - 1) * v for i, v in enumerate(levels) if i >= 2)),
    ]
    assert max(errors) < 1e-14
    # S(a,b)=(a,b+a^2), a=x+delta, b=x visible, symmetric hidden sign.
    points = []
    for i in range(51):
        h, x = i / 50, 0.4
        bias = x + x * x - fsum(x + (x + d) ** 2 for d in (-h, h)) / 2
        assert abs(bias + h * h) < 1e-14
        points.append((h, bias))
    figure(
        "chaos",
        panel(
            "Chaos order $n$",
            "Squared contributions",
            [
                ("defect", list(enumerate(levels))),
                ("tangent", [(i, i * v) for i, v in enumerate(levels)]),
            ],
            list(range(6)),
            [0, 0.2, 0.4, 0.6, 0.8, 1],
        ),
        panel(
            "Hidden amplitude $h$",
            "Physics minus conditional solution",
            [("component 2", points)],
            [0, 0.25, 0.5, 0.75, 1],
            [-1, -0.75, -0.5, -0.25, 0],
        ),
    )
    return dict(
        risk=risk,
        tangent=tangent,
        gap=gap,
        levels=levels,
        errors=errors,
        jensen=points,
        stein=stein_checks(),
    )


def solve(a, b):
    """Pivoted elimination with multiple right hand sides."""
    n = len(a)
    z = [r + s for r, s in zip(a, b)]
    for i in range(n):
        j = max(range(i, n), key=lambda j: abs(z[j][i]))
        z[i], z[j] = z[j], z[i]
        z[i] = [x / z[i][i] for x in z[i]]
        for j in range(n):
            if i != j:
                z[j] = [x - z[j][i] * y for x, y in zip(z[j], z[i])]
    return [r[n:] for r in z]


def channels():
    rng = Random(71)
    n = 40000
    samples = [(rng.gauss(0, 1), rng.gauss(0, 2), rng.gauss(0, 2)) for _ in range(n)]
    denom = fsum((f + a) ** 2 for f, a, b in samples)
    fit = []
    for i in range(21):
        rho = i / 20
        slope = (
            fsum(
                (f + a) * (f + rho * a + sqrt(1 - rho * rho) * b) for f, a, b in samples
            )
            / denom
        )
        fit.append((rho, slope, (1 + 4 * rho) / 5))
    assert max(abs(a - b) for _, a, b in fit) < 0.01
    m2 = fsum(f * f for f, a, b in samples) / n
    var = fsum((f * f - m2) ** 2 for f, a, b in samples) / n
    assert abs(var - 2) < 0.08
    # Phi=(1+d) f. Analytic Stein estimate retains Phi^2.
    variance = [
        (i / 50, var * (i / 50) ** 4, var * (1 + i / 50) ** 4) for i in range(26)
    ]
    L = [[2, 1], [-0.5, 3]]
    F = [[1, 0, 2], [1, 2, -1]]
    gram = [
        [exp(-0.2 * sum((a - b) ** 2 for a, b in zip(x, y))) for y in transpose(F)]
        for x in transpose(F)
    ]
    T = solve(mul(transpose(L), L), diag([1, 1]))

    # Block Gram matrix for observed residuals, then evaluate at a new input.
    def predict(A, B, Y):
        D = mul(mul(A, B), transpose(A))
        mat = [
            [gram[i // 2][j // 2] * D[i % 2][j % 2] + 0.3 * (i == j) for j in range(6)]
            for i in range(6)
        ]
        coeff = solve(mat, [[x] for r in transpose(Y) for x in r])
        k = [exp(-0.2 * ((a - 0.3) ** 2 + (b + 0.6) ** 2)) for a, b in transpose(F)]
        return mul(
            mul(B, transpose(A)),
            [[sum(k[i] * coeff[2 * i + j][0] for i in range(3))] for j in range(2)],
        )

    I = diag([1, 1])
    err = sqrt(norm2(diff(predict(L, T, F), predict(I, I, solve(L, F)))))
    assert err < 1e-12
    figure(
        "channels",
        panel(
            r"$\rho$",
            "Regression slope",
            [
                ("OLS", [(r, a) for r, a, b in fit]),
                ("Bayes", [(r, b) for r, a, b in fit]),
            ],
            [0, 0.25, 0.5, 0.75, 1],
            [0, 0.25, 0.5, 0.75, 1],
        ),
        panel(
            "$d$",
            "Per-sample variance",
            [
                ("paired", [(d, a) for d, a, b in variance]),
                ("Stein", [(d, b) for d, a, b in variance]),
            ],
            [0, 0.1, 0.2, 0.3, 0.4, 0.5],
            [0, 3, 6, 9, 12],
        ),
    )
    return dict(fit=fit, variance=variance, green_error=err)


FC = 2 / (3 * sqrt(3))


def roots(c):
    theta = acos(max(-1, min(1, c / FC))) / 3
    return sorted(2 * cos(theta + 2 * pi * k / 3) / sqrt(3) for k in range(3))


def action(c):
    def primitive(a):
        return a**7 / 7 - 2 * a**5 / 5 + a**3 / 3 - c * a**4 / 2 + c * a * a + c * c * a

    l, _, u = roots(c)
    return primitive(u) - primitive(l)


def dp(M, density, resolution=400):
    """Free endpoints. Sliding minima, storing only signed predecessor offsets."""
    assert resolution % 20 == 0 and 0 < resolution // 20 <= 127
    n = 30 * M
    dc = 1.5 / n
    radius = resolution // 20
    size = 27 * resolution // 10 + 1
    q = [(i / resolution - 1.35) ** 3 - (i / resolution - 1.35) for i in range(size)]
    cost = [0.0] * size
    history = []
    floor = 0.0
    for i in range(n + 1):
        c = -0.75 + i * dc
        w = density(c) * dc * (0.5 if i in (0, n) else 1)
        queue = deque()
        offsets = bytearray(size)
        floor += w * min((v - c) ** 2 for v in q)
        row = []
        for j in range(size + radius):
            if j < size:
                v = cost[j]
                while queue and cost[queue[-1]] >= v:
                    queue.pop()
                queue.append(j)
            if j < radius:
                continue
            if queue[0] < j - 2 * radius:
                queue.popleft()
            k = queue[0]
            offsets[j - radius] = k - j + 2 * radius
            row.append(cost[k] + w * (q[j - radius] - c) ** 2)
        cost = row
        history.append(offsets)
    k = cost.index(min(cost))
    path = []
    for i in reversed(range(n + 1)):
        path.append((-0.75 + i * dc, k / resolution - 1.35))
        k += history[i][k] - radius
    path.reverse()
    assert max(abs(b - a) for (_, a), (_, b) in zip(path, path[1:])) <= M * dc + 1e-12
    recovered = dc * fsum(
        density(c) * (a**3 - a - c) ** 2 * (0.5 if i in (0, n) else 1)
        for i, (c, a) in enumerate(path)
    )
    assert abs(recovered - min(cost)) < 1e-12
    switches = [c for (x, a), (c, b) in zip(path, path[1:]) if a < 0 <= b]
    return dict(
        M=M,
        scaled=M * min(cost),
        grid_floor=M * floor,
        switches=switches,
        ends=[path[0][1], path[-1][1]],
    )


def fold():
    results = {}
    series = []
    for label, mu, sd in [
        ("uniform", 0, None),
        ("skew", 0.3, 0.6),
        ("narrow", 0.26, 0.14),
    ]:

        def weight(c):
            return exp(-0.5 * ((c - mu) / sd) ** 2) if sd else 1

        z = fsum(weight(-0.75 + (i + 0.5) * 0.0001) for i in range(15000)) * 0.0001

        def density(c):
            return weight(c) / z

        value, c0 = min(
            (density(c) * action(c), c)
            for c in (FC * i / 10000 for i in range(-10000, 10001))
        )
        rows = [dp(M, density) for M in (20, 40, 80, 160)]
        results[label] = dict(prediction=value, location=c0, rows=rows)
        if label != "narrow":
            assert abs(rows[-1]["scaled"] / value - 1) < 0.04
            assert abs(rows[-1]["switches"][0] - c0) < 0.015
            series.append((label, [(r["M"], r["scaled"] / value) for r in rows]))
        else:
            assert all(not r["switches"] and min(r["ends"]) > 0 for r in rows)
    # Uniform latent u on [-1.5,1.5]. Conditional weights are reciprocal slopes.
    left = []
    for i in range(-95, 96):
        c = i * FC / 100
        a = roots(c)
        weights = [1 / abs(3 * x * x - 1) for x in a]
        mean = sum(x * w for x, w in zip(a, weights)) / sum(weights)
        left.append((c, mean, mean**3 - mean - c))
    # With a uniform prior, signed partial fractions give the middle root.
    assert max(abs(r) for c, b, r in left) < 1e-12
    tilted = []
    for c, _, _ in left:
        a = roots(c)
        weights = [(1 + 0.5 * x) / abs(3 * x * x - 1) for x in a]
        mean = sum(x * w for x, w in zip(a, weights)) / sum(weights)
        tilted.append((c, mean, mean**3 - mean - c))
    assert abs(tilted[95][1] - 0.25) < 1e-12 and abs(tilted[95][2]) > 0.2
    results["refined_uniform"] = dp(160, lambda c: 2 / 3, 800)
    assert (
        results["refined_uniform"]["scaled"] < results["uniform"]["rows"][-1]["scaled"]
    )
    results.update(uniform_left=left, tilted_left=tilted)
    ticks = [20, 40, 80, 120, 160]
    figure(
        "fold",
        panel(
            "$M$", r"$M J_{\rm grid}/\min pK$", series, ticks, [0, 0.3, 0.6, 0.9, 1.2]
        ),
        panel(
            "$c$",
            "Residual at posterior mean",
            [
                ("uniform", [(c, r) for c, b, r in left]),
                ("tilted", [(c, r) for c, b, r in tilted]),
            ],
            [-0.4, -0.2, 0, 0.2, 0.4],
            [-0.5, -0.25, 0, 0.25, 0.5],
        ),
    )
    return results


def design():
    rng = Random(97)
    nu, tau, lam = [4, 1, 2], [1, 3, 0.5], [1, 3, 8]
    n, reps = 16, 12000

    def normalize(x):
        return [v / sum(x) for v in x]

    optimal = normalize([sqrt(v * w) / l for v, w, l in zip(nu, tau, lam)])
    # Common random numbers. Generate OLS errors on standard-normal columns.
    errors = []
    for _ in range(reps):
        row = []
        for j in range(3):
            x = [rng.gauss(0, 1) for _ in range(n)]
            row.append(
                (sum(v * rng.gauss(0, 1) for v in x) / sum(v * v for v in x)) ** 2
            )
        errors.append(row)
    mc = [sum(col) / reps for col in transpose(errors)]
    risks = {}
    for label, law in [
        ("matched", normalize(nu)),
        ("optimal", optimal),
        ("flat", [1 / 3] * 3),
    ]:
        factors = [v * w / (l * l * s) for v, w, l, s in zip(nu, tau, lam, law)]
        pred = sum(factors) / (n - 2)
        measured = sum(v * w for v, w in zip(factors, mc))
        assert abs(measured / pred - 1) < 0.04
        risks[label] = [pred, measured]
    assert risks["optimal"][1] < risks["matched"][1]

    def water(t):
        lo, hi = 0, 4 * t * max(nu)
        for _ in range(80):
            theta = (lo + hi) / 2
            law = [
                max(0, log(4 * t * v / theta)) / (4 * t * l * l)
                for v, l in zip(nu, lam)
            ]
            if sum(law) > 1:
                lo = theta
            else:
                hi = theta
        assert abs(sum(law) - 1) < 1e-10
        return law

    def loss(s, t):
        return sum(v / l**2 * exp(-4 * t * l * l * a) for a, v, l in zip(s, nu, lam))

    times = [i / 100 for i in range(1, 201)]
    allocation = [water(t) for t in times]
    budgets = []
    for t in [0.1, 0.5, 1]:
        exact = loss(water(t), t)
        random_best = min(
            loss(normalize([rng.expovariate(1) for j in range(3)]), t)
            for _ in range(2000)
        )
        assert exact <= random_best + 1e-12
        budgets.append([t, exact, random_best])
    # A separate simulation evaluates actual test samples for the projected
    # residual optimum, compared to projection onto the leading solution axis.
    samples = [(rng.gauss(0, 1), rng.gauss(0, 1)) for _ in range(200000)]
    ratios = []
    simulated = []
    for k in (4, 8, 16, 32, 64):
        e = 1 / k

        def objective(a):
            return (cos(a) ** 2 + e * e * sin(a) ** 2) * (
                cos(a - pi / 4) ** 2 + e * e * sin(a - pi / 4) ** 2
            )

        best, angle = min(
            (objective(i * pi / 100000), i * pi / 100000) for i in range(100000)
        )
        tr = (1 + e * e) ** 2 / 2
        small = 2 * e**4 / (tr + sqrt(tr * tr - 4 * e**4))
        ratios.append([k, best / small, k * k / 4])
        assert best / small >= k * k / 4 - 1e-9
        direction = 0.5 * atan2(e * (1 - e * e), (1 - e * e) * (1 + e * e) / 2)
        vx, vy = cos(angle), sin(angle)
        projected, supervised = 0.0, 0.0
        for x, y in samples:
            a, b = (x - e * y) / sqrt(2), (x + e * y) / sqrt(2)
            projected += (vx * a + vy * b) ** 2 * (vx * vx + (e * vy) ** 2)
            supervised += (e * b * cos(direction) - a * sin(direction)) ** 2
        simulated.append([k, projected / supervised])
        assert abs((projected / supervised) / (best / small) - 1) < 0.02
    # Compute powers by multiplication, including a nonnormal transient.
    R = [[0.8, 2], [0, 0.5]]
    B = diag([0.1, 1])
    seq = []
    for k in range(1, 513):
        B = mul(R, B)
        seq.append((k, norm2(B) ** (0.5 / k)))
    assert abs(seq[-1][1] - 0.8) < 0.004
    figure(
        "design",
        panel(
            "$t$",
            r"Share of budget (\%)",
            [
                (rf"$j={j + 1}$", [(t, 100 * s[j]) for t, s in zip(times, allocation)])
                for j in (1, 2)
            ],
            [0, 0.5, 1, 1.5, 2],
            [0, 2, 4, 6, 8, 10],
        ),
        panel(
            r"$\log_2 K$",
            "Root of multi-step loss",
            [
                ("computed", [(log(k, 2), v) for k, v in seq if k < 50 or k % 8 == 0]),
                ("radius", [(0, 0.8), (9, 0.8)]),
            ],
            [0, 3, 6, 9],
            [0, 0.5, 1, 1.5, 2, 2.5],
        ),
    )
    return dict(
        times=times,
        allocation=allocation,
        risks=risks,
        optimal=optimal,
        ratios=ratios,
        sampled_ratios=simulated,
        budget_checks=budgets,
        gelfand=seq,
    )


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run without -O so numerical assertions are active.")
    FIG.mkdir(parents=True, exist_ok=True)
    results = {}
    for suite in (phase, rank, chaos, channels, fold, design):
        results[suite.__name__] = suite()
        print(suite.__name__, "passed", flush=True)
    (HERE / "results.json").write_text(
        json.dumps(results, indent=2, allow_nan=False) + "\n"
    )
