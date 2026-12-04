# satprob.py - 10. PROBABILITY
# basic, complement, independent, union (or), dependent
# draws, conditional, two-way tables, permutations,
# combinations, factorial, expected value, binomial.
import satcore as C
from satcore import P, ask, num, nums, show, fmt, ex, ratio


def fact(n):
  r = 1
  for i in range(2, n + 1):
    r *= i
  return r


def perm(n, k):
  r = 1
  for i in range(n - k + 1, n + 1):
    r *= i
  return r


def comb(n, k):
  k = min(k, n - k)
  r = 1
  for i in range(k):
    r = r * (n - i) // (i + 1)
  return r


def pr(lbl, x):
  # probability as fraction + decimal + percent
  P(lbl + " = " + ex(x) + (" = " + fmt(x * 100) + "%" if 0 < x < 1 else ""))


def getp(p):
  v = num(p)
  if not 0 <= v <= 1:
    raise ValueError("P must be 0..1")
  return v


def p_basic():
  f = num("favorable outcomes=")
  t = num("total outcomes=", 1)
  if f > t or f < 0:
    C.err("need 0 <= f <= total")
    return
  P("P = favorable / total")
  P("P = " + ratio(f, t))
  P("Not: " + ratio(t - f, t))
  P("Odds for = " + fmt(f) + ":" + fmt(t - f))


def p_comp():
  a = getp("P(A)=")
  P("P(not A) = 1 - P(A)")
  pr("P(not A)", 1 - a)
  P("'At least one' = 1 - P(none)")


def p_ind():
  a = getp("P(A)=")
  b = getp("P(B)=")
  P("Independent: P(A∩B)=P(A)P(B)")
  pr("P(A and B)", a * b)
  pr("P(A or B)", a + b - a * b)
  pr("P(neither)", (1 - a) * (1 - b))
  pr("P(exactly one)", a + b - 2 * a * b)
  try:
    n = int(num("Repeat A n times (EXE skip) n=", 1))
    pr("P(A all n)", a ** n)
    pr("P(at least one A)", 1 - (1 - a) ** n)
  except C.Back:
    pass


def p_or():
  a = getp("P(A)=")
  b = getp("P(B)=")
  ab = getp("P(A and B) (0 if excl.)=")
  P("P(A∪B) = P(A)+P(B)-P(A∩B)")
  pr("P(A or B)", a + b - ab)
  if ab == 0:
    P("Mutually exclusive")
  elif abs(ab - a * b) < 1e-12:
    P("Independent (P(A∩B)=P(A)P(B))")
  else:
    P("Dependent events")


def p_dep():
  P("Draw without replacement")
  N = int(num("total items N=", 1))
  K = int(num("'success' items K="))
  n = int(num("draws n=", 1))
  if K > N or n > N:
    C.err("invalid counts")
    return
  P("All successes:")
  s = "P = " + "·".join(["%d/%d" % (K - i, N - i) for i in range(min(n, 4))])
  P(s + ("·..." if n > 4 else ""))
  if n <= K:
    P(" = " + ratio(perm(K, n), perm(N, n)))
  else:
    P(" = 0")
  k = int(num("exactly k successes, k="))
  P("C(K,k)C(N-K,n-k)/C(N,n)")
  if k > n or k > K or n - k > N - K:
    P("P = 0")
  else:
    P("P = " + ratio(comb(K, k) * comb(N - K, n - k), comb(N, n)))


def p_cond():
  k = C.menu("GIVEN", ["P(A∩B), P(B)", "counts"])
  if k == 0:
    raise C.Back()
  C.hdr("Conditional")
  P("P(A|B) = P(A∩B)/P(B)")
  if k == 1:
    ab = getp("P(A and B)=")
    b = getp("P(B)=")
    if b == 0:
      C.err("P(B)=0")
      return
    pr("P(A|B)", ab / b)
  else:
    ab = num("# in both A and B=")
    b = num("# in B (given group)=", 1)
    P("P(A|B) = " + ratio(ab, b))


def p_table():
  P("Two-way table: enter each row")
  r = int(num("rows=", 1))
  c = int(num("columns=", 1))
  T = [nums("row %d (%d values)=" % (i + 1, c), c) for i in range(r)]
  rt = [sum(x) for x in T]
  ct = [sum([T[i][j] for i in range(r)]) for j in range(c)]
  g = sum(rt)
  if g == 0:
    C.err("empty table")
    return
  P("Row totals: " + ", ".join([fmt(x) for x in rt]))
  P("Col totals: " + ", ".join([fmt(x) for x in ct]))
  P("Grand total: " + fmt(g))
  while True:
    s = input("cell row,col (EXE=end): ").strip()
    if not s:
      return
    try:
      i, j = [int(C.val(t)) - 1 for t in C.splitl(s)]
      v = T[i][j]
      P("Cell = " + fmt(v))
      P("P(both) = " + ratio(v, g))
      P("P(col|row) = " + ratio(v, rt[i]))
      P("P(row|col) = " + ratio(v, ct[j]))
      P("P(row) = " + ratio(rt[i], g))
      P("P(col) = " + ratio(ct[j], g))
    except Exception:
      C.err("e.g. 1,2")


def p_count():
  n = int(num("n="))
  r = int(num("r="))
  if n < 0 or r < 0 or r > n:
    C.err("need 0 <= r <= n")
    return
  P("nPr = n!/(n-r)!  (order)")
  P("nPr = %d" % perm(n, r))
  P("nCr = n!/(r!(n-r)!) (no order)")
  P("nCr = %d" % comb(n, r))
  P("n! = %d" % fact(n) if n <= 20 else "n! = " + C.sci(float(fact(n))))
  P("Fundamental: multiply choices")


def p_ev():
  v = nums("values: ")
  p = nums("probabilities: ", len(v))
  s = sum(p)
  if abs(s - 1) > 1e-9:
    P("! probs sum to " + fmt(s) + " (not 1)")
  e = sum([v[i] * p[i] for i in range(len(v))])
  P("E(X) = Σ x·P(x)")
  show("E(X)", e)
  var = sum([p[i] * (v[i] - e) ** 2 for i in range(len(v))])
  show("Var", var)
  show("SD", var ** 0.5)


def p_bin():
  n = int(num("trials n=", 1))
  p = getp("P(success)=")
  k = int(num("successes k="))
  if k > n or k < 0:
    C.err("0 <= k <= n")
    return
  P("P = C(n,k) p^k (1-p)^(n-k)")
  x = comb(n, k) * p ** k * (1 - p) ** (n - k)
  pr("P(X=k)", x)
  pr("P(X≤k)", sum([comb(n, i) * p ** i * (1 - p) ** (n - i) for i in range(k + 1)]))
  pr("P(X≥k)", sum([comb(n, i) * p ** i * (1 - p) ** (n - i) for i in range(k, n + 1)]))
  show("Mean np", n * p)


def run():
  C.loop("PROBABILITY", ["Basic P", "Complement", "Independent",
                         "A or B", "Dependent", "Conditional",
                         "2-way table", "nPr nCr n!", "Expected val",
                         "Binomial"],
         [p_basic, p_comp, p_ind, p_or, p_dep, p_cond, p_table,
          p_count, p_ev, p_bin])
