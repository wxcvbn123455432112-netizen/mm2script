# satcore.py - SAT Math Solver core
# Shared by every module: settings, paged output, input
# helpers, number formatting (exact + decimal) and a SAFE
# expression parser (tokenizer -> RPN -> stack evaluator).
# No eval() is used anywhere.
import math

DEG = 1      # 1 = degrees, 0 = radians (trig angle mode)
DIG = 6      # significant digits shown in decimals
W = 30       # max characters per screen line
H = 10       # lines before a page pause
LN = 0       # lines printed since the last pause
UF = {}      # user functions: name -> (rpn, variable, text)
ASC = 0      # 1 = replace math symbols by plain ASCII
SYM = (("√", "sqrt"), ("π", "pi"), ("∞", "inf"), ("≤", "<="),
       ("≥", ">="), ("≈", "~"), ("±", "+-"), ("∪", " U "),
       ("°", "deg"), ("²", "^2"), ("³", "^3"), ("Δ", "d"),
       ("∅", "{}"), ("ⁿ", "n"), ("÷", "/"), ("θ", "t"),
       ("⁻¹", "^-1"), ("·", "*"), ("×", "*"), ("½", "1/2"),
       ("→", "->"), ("≠", "!="), ("σ", "sd"), ("Σ", "sum"),
       ("μ", "mu"))
PI = math.pi
DATA = []    # statistics data list (kept between menus)


class Back(Exception):
  # raised when the user enters an empty line (= go back)
  pass


# ---------------- output ----------------
def P(*a):
  # print with word-wrap at W chars and a pause every H lines
  global LN
  s = " ".join([str(x) for x in a])
  if ASC:
    for u, v in SYM:
      s = s.replace(u, v)
  for t in s.split("\n"):
    while True:
      if LN >= H:
        pause()
      if len(t) <= W:
        print(t)
        LN += 1
        break
      k = t.rfind(" ", W // 2, W + 1)
      if k < 0:
        k = W
      print(t[:k])
      LN += 1
      t = "  " + t[k:].lstrip()


def pause():
  global LN
  input("[EXE]...")
  LN = 0


def hdr(t):
  # start a new screen section with a title
  global LN
  LN = 0
  print("== " + t + " ==")
  LN = 1


def done():
  # end of a result: wait before returning to the menu
  global LN
  input("-- EXE: continue --")
  LN = 0


def err(m):
  P("! " + m)


# ---------------- input ----------------
def ask(p):
  # read a line; empty line = go back
  s = input(p).strip()
  if s == "":
    raise Back()
  return s


def num(p, pos=0):
  # read a number; accepts expressions like 3/4, 2sqrt(3), pi
  while True:
    s = ask(p)
    try:
      v = val(s)
      if pos and v <= 0:
        err("must be > 0")
        continue
      return v
    except Back:
      raise
    except Exception:
      err("invalid number")


def nums(p, k=0):
  # read a list of numbers separated by , or spaces
  while True:
    s = ask(p)
    try:
      l = [val(x) for x in splitl(s)]
      if k and len(l) != k:
        err("need %d values" % k)
        continue
      if not l:
        continue
      return l
    except Back:
      raise
    except Exception:
      err("invalid list")


def splitl(s):
  # split on commas/spaces/; that are outside parentheses
  out = []
  cur = ""
  d = 0
  for c in s:
    if c in "([":
      d += 1
    elif c in ")]":
      d -= 1
    if d == 0 and c in ", ;":
      if cur:
        out.append(cur)
      cur = ""
    else:
      cur += c
  if cur:
    out.append(cur)
  return out


def menu(t, items):
  # numbered menu; returns choice (1..n) or 0 for back
  global LN
  while True:
    LN = 0
    print("== " + t + " ==")
    n = len(items)
    if n > 9:
      # two columns to fit the screen
      h = (n + 1) // 2
      for i in range(h):
        a = "%d %s" % (i + 1, items[i])
        a = a[:14] + " " * (15 - len(a[:14]))
        if i + h < n:
          a += "%d %s" % (i + h + 1, items[i + h])
        print(a[:W + 2])
    else:
      for i in range(n):
        print("%d %s" % (i + 1, items[i]))
    s = input("0=back > ").strip()
    if s in ("", "0"):
      return 0
    try:
      k = int(s)
      if 1 <= k <= n:
        return k
    except Exception:
      pass


def loop(t, items, fns):
  # generic submenu loop: runs fns[k-1]() for choice k.
  # Back (empty input) inside a tool returns to this menu.
  while True:
    k = menu(t, items)
    if k == 0:
      return
    try:
      hdr(items[k - 1])
      fns[k - 1]()
      done()
    except Back:
      pass
    except MemoryError:
      print("! Memory full - restart sat")
      input()
    except Exception as e:
      print("! Error: " + str(e)[:W])
      input("-- EXE --")


# ---------------- number formatting ----------------
def isint(x, t=1e-9):
  return abs(x - round(x)) < t * max(1, abs(x))


def gcd(a, b):
  a = abs(a)
  b = abs(b)
  while b:
    a, b = b, a % b
  return a


def fmt(x):
  # decimal string with DIG significant digits
  if isinstance(x, complex):
    re = x.real
    im = x.imag
    if abs(im) < 1e-12 * max(1, abs(re)):
      return fmt(re)
    r = fmt(re) if abs(re) > 1e-12 * abs(im) else ""
    s = "-" if im < 0 else ("+" if r else "")
    i = abs(im)
    return r + s + ("" if abs(i - 1) < 1e-12 else fmt(i)) + "i"
  if x != x:
    return "undef"
  if abs(x) > 1e300:
    return ("-" if x < 0 else "") + "∞"
  if x == 0 or abs(x) < 1e-13:
    return "0"
  a = abs(x)
  if a >= 1e10 or a < 1e-4:
    return sci(x, DIG)
  d = DIG - 1 - int(math.floor(math.log(a) / math.log(10)))
  if d < 0:
    d = 0
  s = ("%." + str(d) + "f") % x
  if "." in s:
    s = s.rstrip("0").rstrip(".")
  if s == "-0":
    s = "0"
  return s


def sci(x, n=DIG):
  # scientific notation m*10^e with n significant digits
  if x == 0 or x != x or abs(x) > 1e300:
    return fmt(x) if x else "0"
  e = int(math.floor(math.log(abs(x)) / math.log(10)))
  m = x / 10 ** e
  m = round(m, n - 1)
  if abs(m) >= 10:
    m /= 10
    e += 1
  s = ("%." + str(max(n - 1, 0)) + "f") % m
  if "." in s:
    s = s.rstrip("0").rstrip(".")
  return s + "*10^" + str(e)


def frac(x, md=1000, tol=2e-11):
  # best fraction p/q (q<=md) equal to x (rel. tol); else None
  if isinstance(x, complex) or x != x or abs(x) > 1e12:
    return None
  sg = -1 if x < 0 else 1
  x = abs(x)
  h0, h1, k0, k1 = 0, 1, 1, 0
  y = x
  for i in range(30):
    a = int(math.floor(y))
    h0, h1 = h1, a * h1 + h0
    k0, k1 = k1, a * k1 + k0
    if k1 > md:
      return None
    if abs(h1 / k1 - x) <= tol * max(1, x):
      return (sg * h1, k1)
    f = y - a
    if f < 1e-13:
      return None
    y = 1 / f
  return None


def fs(p, q=1):
  # fraction string, reduced, sign in front
  g = gcd(p, q) or 1
  p //= g
  q //= g
  if q < 0:
    p, q = -p, -q
  return str(p) if q == 1 else "%d/%d" % (p, q)


def sqf(n):
  # split integer n>=0 into a*sqrt(b), b squarefree -> (a,b)
  a = 1
  b = n
  f = 2
  while f * f <= b:
    while b % (f * f) == 0:
      b //= f * f
      a *= f
    f += 1
  return a, b


def rad(p, q=1, sgn=1):
  # exact string for sgn*sqrt(p/q) with p,q >= 0 integers
  a, b = sqf(p * q)  # sqrt(p/q) = sqrt(pq)/q
  g = gcd(a, q)
  a //= g
  q //= g
  s = "-" if sgn < 0 else ""
  r = ("" if a == 1 and b != 1 else str(a)) + ("√" + str(b) if b != 1 else "")
  return s + r + ("" if q == 1 else "/" + str(q))


def exact(x):
  # try to write x exactly: fraction, k*sqrt(n)/m, or k*pi/m
  if isinstance(x, complex):
    return None
  f = frac(x)
  if f:
    return fs(f[0], f[1])
  if abs(x) < 1e6:
    f = frac(x * x, 10000)
    if f and 0 < f[0] < 10 ** 6:
      a, b = sqf(f[0] * f[1])
      if b < 1000 and f[1] // gcd(a, f[1]) < 100:
        return rad(f[0], f[1], 1 if x > 0 else -1)
    f = frac(x / PI, 360)
    if f:
      p, q = f
      s = "-" if p < 0 else ""
      p = abs(p)
      return s + ("" if p == 1 else str(p)) + "π" + ("" if q == 1 else "/" + str(q))
  return None


def ex(x):
  # "exact ≈ decimal" or just decimal
  d = fmt(x)
  e = exact(x)
  if e and e != d:
    return e + " ≈ " + d
  return d


def show(lbl, x):
  P(lbl + " = " + ex(x))


def ratio(a, b):
  # exact a/b when both are integers, else decimal
  if b == 0:
    raise ZeroDivisionError("division by 0")
  if isint(a) and isint(b):
    s = fs(int(round(a)), int(round(b)))
    if "/" in s:
      return s + " ≈ " + fmt(a / b)
    return s
  return ex(a / b)


def deg2rad(x):
  return x * PI / 180 if DEG else x


def rad2deg(x):
  return x * 180 / PI if DEG else x


def au():
  return "°" if DEG else " rad"


# ---------------- safe expression parser ----------------
# Functions accepted in expressions and their argument counts
FN = ("arcsin", "arccos", "arctan", "sqrt", "cbrt", "root", "asin",
      "acos", "atan", "sin", "cos", "tan", "sec", "csc", "cot",
      "exp", "abs", "log", "ln")
CO = {"pi": PI, "e": math.e}


def norm(s):
  # normalise calculator / unicode symbols
  for a, b in (("**", "^"), ("×", "*"), ("÷", "/"), ("−", "-"),
               ("√", "sqrt"), ("π", "pi"), ("²", "^2"), ("³", "^3"),
               ("[", "("), ("]", ")"), ("{", "("), ("}", ")"),
               ("≤", "<="), ("≥", ">="), ("==", "=")):
    s = s.replace(a, b)
  return s


def tok(s, uf=()):
  # tokenizer -> list of (kind, value)
  # kinds: n number, v variable, f function, o operator, ( ) ,
  s = norm(s)
  t = []
  i = 0
  n = len(s)
  bars = 0
  while i < n:
    c = s[i]
    if c == " ":
      i += 1
      continue
    if c.isdigit() or c == ".":
      j = i
      while j < n and (s[j].isdigit() or s[j] == "."):
        j += 1
      # scientific notation 1.5e3 / 2E-4 (digits must follow)
      if j < n and s[j] in "eE":
        k = j + 1
        if k < n and s[k] in "+-":
          k += 1
        if k < n and s[k].isdigit():
          while k < n and s[k].isdigit():
            k += 1
          j = k
      t.append(("n", float(s[i:j])))
      i = j
    elif c.isalpha() or c == "_":
      j = i
      while j < n and (s[j].isalpha() or s[j] == "_"):
        j += 1
      w = s[i:j]
      i = j
      while w:
        # longest known name first, else single-letter variable
        for f in FN:
          if w.startswith(f):
            t.append(("f", f))
            w = w[len(f):]
            break
        else:
          if w.startswith("pi"):
            t.append(("n", PI))
            w = w[2:]
          elif w[0] in uf and not w[1:] and i < n and s[i] == "(":
            t.append(("f", w[0]))
            w = ""
          elif w[0] == "e":
            t.append(("n", math.e))
            w = w[1:]
          else:
            t.append(("v", w[0]))
            w = w[1:]
    elif c == "|":
      # |x| absolute value bars
      opn = not t or t[-1][0] in "o(," or (bars == 0)
      if opn:
        t.append(("f", "abs"))
        t.append(("(", 0))
        bars += 1
      else:
        t.append((")", 0))
        bars -= 1
      i += 1
    elif c in "+-*/^":
      t.append(("o", c))
      i += 1
    elif c in "()":
      t.append((c, 0))
      i += 1
    elif c == ",":
      t.append((",", 0))
      i += 1
    else:
      raise ValueError("bad char " + c)
  # implicit multiplication: 2x, 3(x+1), (x+1)(x-1), x sin(x)
  out = []
  for k in t:
    if out and out[-1][0] in "nv)" and k[0] in "nvf(":
      out.append(("o", "*"))
    out.append(k)
  # auto-close missing ')'
  d = 0
  for k in out:
    if k[0] == "(":
      d += 1
    elif k[0] == ")":
      d -= 1
  while d > 0:
    out.append((")", 0))
    d -= 1
  return out


PR = {"+": 1, "-": 1, "*": 2, "/": 2, "~": 3, "^": 4}


def comp(s, uf=None):
  # compile expression string to RPN list (shunting-yard)
  if uf is None:
    uf = UF
  t = tok(s, uf)
  out = []
  st = []
  ac = []
  exp = True  # expecting an operand
  for k, v in t:
    if k in "nv":
      if not exp:
        raise ValueError("syntax")
      out.append((k, v))
      exp = False
    elif k == "f":
      st.append(("f", v))
      exp = True
    elif k == "(":
      st.append(("(", 0))
      ac.append(1)
      exp = True
    elif k == ",":
      while st and st[-1][0] != "(":
        out.append(st.pop())
      if not ac:
        raise ValueError("syntax")
      ac[-1] += 1
      exp = True
    elif k == ")":
      while st and st[-1][0] != "(":
        out.append(st.pop())
      if not st:
        raise ValueError("unbalanced )")
      st.pop()
      na = ac.pop()
      if st and st[-1][0] == "f":
        out.append(("f", st.pop()[1], na))
      elif na > 1:
        raise ValueError("syntax")
      exp = False
    else:  # operator
      if exp:
        if v == "-":
          st.append(("~", "~"))
        elif v != "+":
          raise ValueError("syntax")
        continue
      while st and st[-1][0] in "o~" and (
          PR[st[-1][1]] > PR[v] or (PR[st[-1][1]] == PR[v] and v != "^")):
        out.append(st.pop())
      st.append(("o", v))
      exp = True
  while st:
    x = st.pop()
    if x[0] == "(":
      raise ValueError("unbalanced (")
    if x[0] == "f":
      raise ValueError("use f(...)")
    out.append(x)
  # check structure
  d = 0
  for x in out:
    if x[0] in "nv":
      d += 1
    elif x[0] == "o":
      d -= 1
    elif x[0] == "f":
      d -= x[2] - 1
    if d < 1:
      raise ValueError("syntax")
  if d != 1:
    raise ValueError("syntax")
  return out


def pw(a, b):
  # real power; odd roots of negatives allowed: (-8)^(1/3) = -2
  if a < 0 and not isint(b, 1e-12):
    f = frac(b, 99)
    if f and f[1] % 2:
      r = abs(a) ** b
      return -r if f[0] % 2 else r
    raise ValueError("domain")
  if a < 0:
    return a ** int(round(b))
  if a == 0 and b < 0:
    raise ZeroDivisionError("0^neg")
  return a ** b


def fcall(n, a):
  x = a[0]
  if n in UF:
    u = UF[n]
    return ev(u[0], {u[1]: x})
  if n == "sqrt":
    return math.sqrt(x)
  if n == "abs":
    return abs(x)
  if n == "ln":
    return math.log(x)
  if n == "log":
    if len(a) == 2:
      return math.log(x) / math.log(a[1])
    return math.log(x) / math.log(10)
  if n == "exp":
    return math.exp(x)
  if n == "cbrt":
    return pw(x, 1 / 3)
  if n == "root":  # root(x,n)
    k = a[1]
    if x < 0 and isint(k) and int(round(k)) % 2:
      return -(abs(x) ** (1 / k))
    return x ** (1 / k) if x >= 0 else pw(x, 1 / k)
  if n == "sin":
    return math.sin(deg2rad(x))
  if n == "cos":
    return math.cos(deg2rad(x))
  if n == "tan":
    c = math.cos(deg2rad(x))
    if abs(c) < 1e-14:
      raise ZeroDivisionError("tan undefined")
    return math.sin(deg2rad(x)) / c
  if n == "sec":
    return 1 / math.cos(deg2rad(x))
  if n == "csc":
    return 1 / math.sin(deg2rad(x))
  if n == "cot":
    return math.cos(deg2rad(x)) / math.sin(deg2rad(x))
  if n in ("asin", "arcsin"):
    return rad2deg(math.asin(x))
  if n in ("acos", "arccos"):
    return rad2deg(math.acos(x))
  if n in ("atan", "arctan"):
    return rad2deg(math.atan(x))
  raise ValueError("unknown " + n)


def ev(r, V=None):
  # evaluate RPN with variable dict V
  s = []
  for k in r:
    t = k[0]
    if t == "n":
      s.append(k[1])
    elif t == "v":
      if V is None or k[1] not in V:
        raise ValueError("unknown " + k[1])
      s.append(V[k[1]])
    elif t == "~":
      s.append(-s.pop())
    elif t == "f":
      a = [s.pop() for i in range(k[2])]
      a.reverse()
      s.append(fcall(k[1], a))
    else:
      b = s.pop()
      a = s.pop()
      o = k[1]
      if o == "+":
        s.append(a + b)
      elif o == "-":
        s.append(a - b)
      elif o == "*":
        s.append(a * b)
      elif o == "/":
        if b == 0:
          raise ZeroDivisionError("division by 0")
        s.append(a / b)
      else:
        s.append(pw(a, b))
  y = s[0]
  if y != y or abs(y) > 1e300:
    # MicroPython returns inf/nan instead of raising
    raise OverflowError("overflow")
  return y


def val(s):
  # evaluate a constant expression string
  return ev(comp(s))


def vars_(r):
  # sorted list of variable names in an RPN
  l = []
  for k in r:
    if k[0] == "v" and k[1] not in l:
      l.append(k[1])
  l.sort()
  return l


def hasf(r, names):
  for k in r:
    if k[0] == "f" and k[1] in names:
      return True
  return False


RELS = ("<=", ">=", "<", ">", "=")


def rel(s):
  # split "a < b <= c" -> (["a","b","c"], ["<","<="])
  s = norm(s)
  parts = []
  ops = []
  cur = ""
  i = 0
  while i < len(s):
    for o in RELS:
      if s[i:i + len(o)] == o:
        parts.append(cur)
        ops.append(o)
        cur = ""
        i += len(o)
        break
    else:
      cur += s[i]
      i += 1
  parts.append(cur)
  return parts, ops


def diff(a, b):
  # RPN of (a)-(b)
  return comp("(" + a + ")-(" + b + ")")


def f1(r, v):
  # make a one-variable function from RPN; None on domain error
  def f(x):
    try:
      y = ev(r, {v: x})
      # MicroPython gives inf/nan where CPython raises errors
      if isinstance(y, complex) or y != y or abs(y) > 1e300:
        return None
      return y
    except Exception:
      return None
  return f
