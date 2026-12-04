# sattool.py - Tools & settings: angle mode, digits,
# calculator, fraction/decimal, rounding, scientific
# notation, significant figures, constants, GCD/LCM.
import math
import satcore as C
from satcore import P, ask, num, show, fmt, ex, frac, fs, gcd, val


def t_mode():
  C.DEG = 0 if C.DEG else 1
  P("Angle mode: " + ("DEGREES" if C.DEG else "RADIANS"))


def t_asc():
  C.ASC = 0 if C.ASC else 1
  P("Symbols: " + ("ASCII (sqrt, pi, <=)" if C.ASC else "Unicode (√ π ≤)"))
  P("Use ASCII if symbols show")
  P("as boxes on your calculator")


def t_dig():
  P("Now: %d significant digits" % C.DIG)
  n = int(num("Digits (3-12)="))
  C.DIG = max(3, min(12, n))
  P("Set to %d" % C.DIG)


def t_calc():
  P("Any expression: 3/4+2^5,")
  P("sqrt(50), sin(30), log(8,2)")
  while True:
    s = ask("> ")
    try:
      P("  = " + ex(val(s)))
    except C.Back:
      raise
    except Exception as e:
      C.err(str(e))


def t_f2d():
  p = num("Numerator=")
  q = num("Denominator=")
  if q == 0:
    C.err("division by 0")
    return
  P("Formula: a/b = a ÷ b")
  P("Fraction = " + C.ratio(p, q))
  P("Decimal = " + fmt(p / q))
  P("Percent = " + fmt(100 * p / q) + "%")


def t_d2f():
  P("Repeating: 0.(3) or 1.2(45)")
  s = ask("Decimal=").strip()
  if "(" in s and s.endswith(")"):
    # repeating decimal a.b(c): x = (abc - ab)/(10^.. )
    a, r = s[:-1].split("(")
    neg = a.startswith("-")
    a = a.lstrip("-")
    if "." not in a:
      a += "."
    ip, dp = a.split(".")
    n1 = int(ip + dp + r)
    n0 = int(ip + dp) if (ip + dp) else 0
    den = (10 ** len(r) - 1) * 10 ** len(dp)
    p = n1 - n0
    if neg:
      p = -p
    P("x=" + s + ": (10^k x - x) trick")
    P("Fraction = " + fs(p, den))
    P("Decimal ≈ " + fmt(p / den))
    return
  x = val(s)
  f = frac(x, 10000)
  if f:
    p, q = f
    P("Fraction = " + fs(p, q))
    if abs(p) > q and q > 1:
      w = abs(p) // q
      P("Mixed = " + ("-" if p < 0 else "") + "%d %d/%d" % (w, abs(p) - w * q, q))
  else:
    # terminating decimal: x = N/10^k
    k = 0
    while k < 9 and not C.isint(x * 10 ** k, 1e-12):
      k += 1
    n = int(round(x * 10 ** k))
    P("Approx fraction = " + fs(n, 10 ** k))


def t_round():
  x = num("Number=")
  n = int(num("Decimal places="))
  r = round(x, n)
  P("Rounded = " + (("%." + str(max(n, 0)) + "f") % r if n >= 0 else str(int(r))))
  P("Nearest whole = %d" % int(math.floor(x + 0.5)))
  P("Floor/Ceil = %d / %d" % (math.floor(x), math.ceil(x)))


def t_sci():
  P("Number or m*10^e")
  x = num("Number=")
  P("Scientific = " + C.sci(x, C.DIG))
  P("Standard = " + ("%.12f" % x).rstrip("0").rstrip("."))


def t_sig():
  s = ask("Number=").strip()
  # count significant figures of the typed number
  d = s.lstrip("-+")
  m = d.split("e")[0].split("E")[0]
  if "." in m:
    dg = m.replace(".", "").lstrip("0")
    c = len(dg)
  else:
    c = len(m.lstrip("0").rstrip("0")) if m.strip("0") else 1
  P("Sig figs in " + s + ": %d" % c)
  x = val(s)
  n = int(num("Round to how many s.f.? "))
  if x == 0 or n < 1:
    P("Result = 0")
    return
  e = int(math.floor(math.log(abs(x)) / math.log(10)))
  r = round(x, n - 1 - e)
  P("Result = " + C.sci(r, n) + (" = " + fmt(r) if abs(e) < 9 else ""))


def t_const():
  for n, v in (("π", math.pi), ("e", math.e), ("√2", 2 ** .5),
               ("√3", 3 ** .5), ("φ golden", (1 + 5 ** .5) / 2),
               ("1 rad (deg)", 180 / math.pi), ("1° (rad)", math.pi / 180)):
    P(n + " = " + fmt(v))
  P("Circle: 360° = 2π rad")
  P("Triangle angle sum = 180°")


def t_gcd():
  l = C.nums("Integers (a,b,..)=")
  l = [int(round(x)) for x in l]
  g = 0
  m = 1
  for x in l:
    g = gcd(g, x)
    m = abs(m * x) // gcd(m, x) if x else 0
  P("GCF = %d" % g)
  P("LCM = %d" % m)
  for x in l[:3]:
    P("%d = %s" % (x, pf(x)))


def pf(n):
  # prime factorization text
  n = abs(n)
  if n < 2:
    return str(n)
  out = []
  d = 2
  while d * d <= n:
    k = 0
    while n % d == 0:
      n //= d
      k += 1
    if k:
      out.append(str(d) + ("^" + str(k) if k > 1 else ""))
    d += 1
  if n > 1:
    out.append(str(n))
  return "*".join(out)


def run():
  C.loop("TOOLS", ["Deg/Rad mode", "Digits", "Calculator",
                   "Frac->Dec", "Dec->Frac", "Rounding",
                   "Sci notation", "Sig figs", "Constants",
                   "GCF/LCM", "ASCII mode"],
         [t_mode, t_dig, t_calc, t_f2d, t_d2f, t_round, t_sci,
          t_sig, t_const, t_gcd, t_asc])
