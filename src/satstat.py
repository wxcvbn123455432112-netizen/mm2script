# satstat.py - 9. STATISTICS & DATA ANALYSIS
# mean, median, mode, range, min/max, quartiles, IQR,
# population & sample variance / SD, outliers, frequency
# tables, weighted mean, add/remove values, missing value
# for a target mean, z-scores, comparing data sets, margin
# of error, linear / exponential / quadratic regression.
import math
import satcore as C
from satcore import P, ask, num, nums, show, fmt, ex
from satpoly import gauss, pstr, snap


def getdata(force=0):
  if C.DATA and not force:
    P("Data: n=%d (" % len(C.DATA) + ",".join([fmt(x) for x in C.DATA[:6]]) +
      ("..." if len(C.DATA) > 6 else "") + ")")
    s = input("EXE=use, N=new: ").strip().upper()
    if s != "N":
      return C.DATA
  P("Values separated by commas")
  C.DATA = nums("Data: ")
  return C.DATA


def med(l):
  # median of a sorted list
  n = len(l)
  if n == 0:
    return None
  return l[n // 2] if n % 2 else (l[n // 2 - 1] + l[n // 2]) / 2


def summary(d):
  l = sorted(d)
  n = len(l)
  s = sum(l)
  m = s / n
  P("n = %d, sum = " % n + fmt(s))
  P("Mean = sum/n = " + ex(m))
  md = med(l)
  P("Median = " + ex(md) + (" (middle)" if n % 2 else " (avg of 2)"))
  cnt = {}
  for x in l:
    cnt[x] = cnt.get(x, 0) + 1
  mx = max(cnt.values())
  mo = sorted([k for k in cnt if cnt[k] == mx])
  P("Mode = " + ("none (all once)" if mx == 1 and n > 1 else
                 ", ".join([fmt(x) for x in mo[:5]]) + " (x%d)" % mx))
  P("Min = " + fmt(l[0]) + ", Max = " + fmt(l[-1]))
  P("Range = max-min = " + fmt(l[-1] - l[0]))
  if n >= 2:
    lo = l[:n // 2]
    hi = l[(n + 1) // 2:]
    q1, q3 = med(lo), med(hi)
    P("Q1 = " + fmt(q1) + ", Q3 = " + fmt(q3))
    P("IQR = Q3-Q1 = " + fmt(q3 - q1))
    a, b = q1 - 1.5 * (q3 - q1), q3 + 1.5 * (q3 - q1)
    o = [x for x in l if x < a or x > b]
    P("Outliers (1.5 IQR): " + (",".join([fmt(x) for x in o]) if o else "none"))
  ss = sum([(x - m) ** 2 for x in l])
  P("Pop var σ² = Σ(x-μ)²/n")
  P("  = " + fmt(ss / n) + ", σ = " + fmt(math.sqrt(ss / n)))
  if n > 1:
    P("Sample var s² = Σ(x-x̄)²/(n-1)".replace("x̄", "m"))
    P("  = " + fmt(ss / (n - 1)) + ", s = " + fmt(math.sqrt(ss / (n - 1))))
  P("Mean " + (">" if m > md + 1e-12 else "<" if m < md - 1e-12 else "=") +
    " median: " + ("right skew" if m > md + 1e-12 else "left skew"
                    if m < md - 1e-12 else "symmetric-ish"))


def s_one():
  summary(getdata(1))


def s_again():
  summary(getdata())


def s_freq():
  P("Frequency table")
  v = nums("Values: ")
  f = nums("Frequencies: ", len(v))
  if sum(f) > 1000 or min(f) < 0:
    C.err("frequencies too large")
    return
  d = []
  for i in range(len(v)):
    d += [v[i]] * int(round(f[i]))
  C.DATA = d
  P("Total count = %d" % len(d))
  P("Mean = Σ(v·f)/Σf")
  summary(d)


def s_wmean():
  v = nums("Values: ")
  w = nums("Weights: ", len(v))
  if sum(w) == 0:
    C.err("weights sum to 0")
    return
  P("Weighted mean = Σ(w·x)/Σw")
  t = sum([v[i] * w[i] for i in range(len(v))])
  P(" = " + fmt(t) + "/" + fmt(sum(w)))
  show(" ", t / sum(w))


def s_edit():
  d = getdata()
  m0 = sum(d) / len(d)
  md0 = med(sorted(d))
  k = C.menu("EDIT", ["Add value", "Remove value", "Change value"])
  if k == 0:
    raise C.Back()
  C.hdr("Edit data")
  if k == 1:
    d = d + [num("value=")]
  else:
    x = num("value to remove=" if k == 2 else "old value=")
    if x not in d:
      C.err("not in data")
      return
    d = d[:]
    d.remove(x)
    if k == 3:
      d.append(num("new value="))
  if not d:
    C.err("empty")
    return
  C.DATA = d
  m1 = sum(d) / len(d)
  md1 = med(sorted(d))
  P("Mean: " + fmt(m0) + " -> " + fmt(m1))
  P("Median: " + fmt(md0) + " -> " + fmt(md1))
  P("Range: " + fmt(max(d) - min(d)))
  P("SD (pop): " + fmt(math.sqrt(sum([(x - m1) ** 2 for x in d]) / len(d))))


def s_missing():
  P("Find value x so that the")
  P("mean equals a target")
  d = nums("Known values: ")
  t = num("Target mean=")
  k = int(num("How many unknown values=", 1))
  P("Total needed = mean × n")
  n = len(d) + k
  show("  total", t * n)
  P("x = (" + fmt(t * n) + " - " + fmt(sum(d)) + ")/" + str(k))
  show("x", (t * n - sum(d)) / k)


def s_z():
  m = num("mean=")
  s = num("SD=", 1)
  x = num("value=")
  P("z = (x - mean)/SD")
  show("z", (x - m) / s)
  P("Within 1 SD: " + fmt(m - s) + " to " + fmt(m + s))
  P("Within 2 SD: " + fmt(m - 2 * s) + " to " + fmt(m + 2 * s))


def s_cmp():
  a = nums("Set A: ")
  b = nums("Set B: ")
  for n, d in (("A", a), ("B", b)):
    l = sorted(d)
    m = sum(l) / len(l)
    sd = math.sqrt(sum([(x - m) ** 2 for x in l]) / len(l))
    P(n + ": mean " + fmt(m) + " med " + fmt(med(l)))
    P("   range " + fmt(l[-1] - l[0]) + " SD " + fmt(sd))
  P("Larger SD = more spread out")


def s_moe():
  e = num("estimate=")
  m = num("margin of error=", 1)
  P("Interval: estimate ± MOE")
  P("(" + fmt(e - m) + ", " + fmt(e + m) + ")")
  P("Plausible true value lies in")
  P("this interval. Larger sample")
  P("=> smaller margin of error.")


def s_reg():
  k = C.menu("REGRESSION", ["Linear y=mx+b", "Exponential",
                            "Quadratic"])
  if k == 0:
    raise C.Back()
  C.hdr("Regression")
  x = nums("x list: ")
  y = nums("y list: ", len(x))
  n = len(x)
  if n < 2:
    C.err("need 2+ points")
    return
  if k == 2:
    if min(y) <= 0:
      C.err("y must be > 0")
      return
    y = [math.log(v) for v in y]
  if k == 3:
    A = [[sum([t ** (i + j) for t in x]) for j in range(3)] for i in range(3)]
    b = [sum([y[m] * x[m] ** i for m in range(n)]) for i in range(3)]
    s = gauss([[A[2 - i][2 - j] for j in range(3)] for i in range(3)],
              [b[2], b[1], b[0]])
    if s[0] != "one":
      C.err("need 3+ distinct x")
      return
    c = [snap(v) for v in s[1]]
    P("y = " + pstr(c))
    res(lambda t: c[0] * t * t + c[1] * t + c[2], x, y)
    return
  mx = sum(x) / n
  my = sum(y) / n
  sxx = sum([(t - mx) ** 2 for t in x])
  syy = sum([(t - my) ** 2 for t in y])
  sxy = sum([(x[i] - mx) * (y[i] - my) for i in range(n)])
  if sxx == 0:
    C.err("x values all equal")
    return
  m = sxy / sxx
  b = my - m * mx
  r = sxy / math.sqrt(sxx * syy) if syy else 1.0
  if k == 1:
    P("m = Σ(x-x̄)(y-ȳ)/Σ(x-x̄)²".replace("x̄", "mx").replace("ȳ", "my"))
    P("y = " + fmt(m) + "x " + ("+ " if b >= 0 else "- ") + fmt(abs(b)))
    f = lambda t: m * t + b
  else:
    a, g = math.exp(b), math.exp(m)
    P("y = a·b^x (fit on ln y)")
    P("y = " + fmt(a) + "·" + fmt(g) + "^x")
    P(("growth " if g > 1 else "decay ") + fmt(abs(g - 1) * 100) + "% per x")
    f = lambda t: a * g ** t
  P("r = " + fmt(r) + ", r² = " + fmt(r * r))
  P(("strong " if abs(r) > 0.8 else "moderate " if abs(r) > 0.5 else "weak ") +
    ("positive" if r > 0 else "negative") + " association")
  if k == 1:
    P("Slope: y changes " + fmt(m) + " per 1 x")
  res(f, x, y if k == 1 else [math.exp(v) for v in y])


def res(f, x, y):
  # predictions and residuals
  while True:
    s = input("Predict at x (EXE=end): ").strip()
    if not s:
      return
    try:
      t = C.val(s)
      yh = f(t)
      P("y^(" + fmt(t) + ") = " + fmt(yh))
      if t in x:
        a = y[x.index(t)]
        P("residual = y - y^ = " + fmt(a - yh))
    except Exception:
      C.err("invalid")


def run():
  C.loop("STATISTICS", ["Enter data", "Summary again", "Freq table",
                        "Weighted mean", "Add/remove", "Missing value",
                        "z-score/SD", "Compare sets", "Margin error",
                        "Regression"],
         [s_one, s_again, s_freq, s_wmean, s_edit, s_missing, s_z,
          s_cmp, s_moe, s_reg])
