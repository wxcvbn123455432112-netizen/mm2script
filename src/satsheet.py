# satsheet.py - SAT MATH CHEAT SHEET for NumWorks
# One self-contained script: every SAT formula with WHEN to
# use it. Pick a topic, or search a keyword (e.g. vertex).

# Topics are added one at a time (small statements) so the
# calculator never has to parse one huge expression.
# Entries are separated by "~", parts of an entry by "|".
T = []


def a(name, s):
  T.append((name, s))


a("Lines",
  "Two points, need slope|m=(y2-y1)/(x2-x1)~"
  "Slope + y-intercept|y=mx+b~"
  "Word problem line|m=rate per unit|b=start value / fixed fee~"
  "Slope + one point|y-y1=m(x-x1)~"
  "Ax+By=C form|slope=-A/B|y-int=C/B  x-int=C/A~"
  "Find x-int / y-int|x-int: set y=0|y-int: set x=0~"
  "Parallel lines|same slope~"
  "Perpendicular lines|m1*m2=-1|(negative reciprocal)~"
  "Midpoint of segment|((x1+x2)/2 , (y1+y2)/2)~"
  "Distance 2 points|sqrt((x2-x1)^2+(y2-y1)^2)~"
  "Lin. eq. NO solution|same x-coef, diff. const|e.g. 2x+1=2x+5~"
  "Lin. eq. INFINITE sol.|both sides identical|e.g. 2(x+1)=2x+2")
a("Systems",
  "One var already alone|SUBSTITUTION~"
  "Coefs line up|ELIMINATION: add/subtract~"
  "Asked for x+y, 2x-y..|add/subtract equations|directly, skip solving~"
  "ONE solution|different slopes|a1/a2 != b1/b2~"
  "NO solution|same slope, diff. int.|a1/a2=b1/b2 != c1/c2~"
  "INFINITE solutions|same line|a1/a2=b1/b2=c1/c2~"
  "Find k: no solution|set slopes equal:|a1*b2=a2*b1, check consts~"
  "Line + parabola|substitute -> quadratic|# solutions = sign of D")
a("Inequality",
  "Multiply/divide by neg.|FLIP the sign~"
  "abs(x-a) < b|a-b < x < a+b~"
  "abs(x-a) > b|x < a-b  OR  x > a+b~"
  "y > line (graph)|dashed line, shade above|>= or <= : solid line~"
  "Is a point a solution?|plug in, check EVERY ineq~"
  "Quadratic inequality|find roots, test intervals|a>0: f<0 BETWEEN roots")
a("Quadratics",
  "Need roots, any quad|x=(-b+-sqrt(b^2-4ac))/(2a)~"
  "How many real sol.?|D=b^2-4ac|D>0:2  D=0:1  D<0:0~"
  "'Exactly one solution'|set D=0~"
  "Vertex from ax^2+bx+c|h=-b/(2a), k=f(h)|axis of symmetry x=h~"
  "Vertex form|y=a(x-h)^2+k|vertex (h,k)~"
  "Max / min value|it is k, the vertex y~"
  "Max height, min cost|use the VERTEX~"
  "Factored form|y=a(x-p)(x-q)|x-ints p,q; h=(p+q)/2~"
  "y-intercept|c (value at x=0)~"
  "Sum / product roots|sum=-b/a  product=c/a~"
  "a>0 or a<0|a>0 opens up (min)|a<0 opens down (max)~"
  "Special products|(a+b)^2=a^2+2ab+b^2|(a-b)^2=a^2-2ab+b^2|a^2-b^2=(a+b)(a-b)~"
  "Complete the square|x^2+bx=(x+b/2)^2-(b/2)^2")
a("Exponents",
  "Multiply same base|a^m*a^n=a^(m+n)~"
  "Divide same base|a^m/a^n=a^(m-n)~"
  "Power of power|(a^m)^n=a^(mn)~"
  "Zero / negative exp.|a^0=1   a^-n=1/a^n~"
  "Fraction exponent|a^(m/n)=nth root of a^m|a^(1/2)=sqrt(a)~"
  "Simplify sqrt|sqrt(ab)=sqrt(a)sqrt(b)|sqrt(72)=6sqrt(2)~"
  "Root in denominator|times sqrt(b)/sqrt(b)~"
  "b^x = b^y (same base)|then x=y|rewrite: 8=2^3, 9=3^2~"
  "Radical equation|square both sides,|CHECK answers (extraneous)~"
  "Rational equation|multiply by LCD,|reject x making denom.=0")
a("Exponential",
  "y=a*b^x|a=initial value|b>1 growth, 0<b<1 decay~"
  "Grows r% per period|y=a(1+r)^t  (r decimal)~"
  "Decays r% per period|y=a(1-r)^t~"
  "Doubles every d yrs|y=a*2^(t/d)~"
  "Half-life h|y=a(1/2)^(t/h)~"
  "Compound n times/yr|A=P(1+r/n)^(nt)~"
  "Simple interest|I=Prt, total P(1+rt)~"
  "Linear or exponential?|same DIFFERENCE: linear|same RATIO: exponential~"
  "Rate from b|b=1.06: +6%|b=0.85: -15%")
a("Functions",
  "Find f(a)|replace every x by a~"
  "f(g(x)) or f(g(2))|do the INSIDE first~"
  "f(x)=k, find x|set expression = k, solve~"
  "Shift graph|f(x)+k: up k|f(x-h): RIGHT h|f(x+h): LEFT h~"
  "Reflect graph|-f(x): over x-axis|f(-x): over y-axis~"
  "Stretch|a*f(x): vertical by a~"
  "Remainder p(x)/(x-a)|remainder = p(a)~"
  "Is (x-a) a factor?|yes if p(a)=0~"
  "Zeros / x-ints|zero x=a <-> factor (x-a)~"
  "Avg rate of change|(f(b)-f(a))/(b-a)~"
  "Inverse function|swap x and y, solve for y~"
  "Domain restriction|denominator != 0|inside sqrt >= 0~"
  "Equivalent expr.?|expand both, or test x=2~"
  "Table -> function|const. diff: linear|const. ratio: exponential")
a("Percent",
  "p% of x|(p/100)*x~"
  "What % is a of b|a/b*100~"
  "Percent change|(new-old)/old*100~"
  "Increase by p%|new = old*(1+p/100)~"
  "Decrease by p%|new = old*(1-p/100)~"
  "Find ORIGINAL value|original=new/multiplier|90 after -25%: 90/0.75~"
  "Several % changes|MULTIPLY multipliers|+20% then -20%=0.96~"
  "p% of q% of x|(p/100)(q/100)x~"
  "a/b=c/d proportion|cross multiply ad=bc~"
  "Ratio a:b, total T|part a = T*a/(a+b)~"
  "Speed problems|d=r*t|avg speed=total d/total t~"
  "y varies directly|y=kx (k=y/x)~"
  "y varies inversely|y=k/x (k=xy)~"
  "Unit conversion|multiply by fractions=1|e.g. *(12 in/1 ft)")
a("Statistics",
  "Mean|sum/n~"
  "Missing value / total|sum = mean*n~"
  "Median|middle of SORTED list|even n: avg of 2 middle~"
  "Mode / range|most frequent / max-min~"
  "Add/remove outlier|mean changes a lot,|median barely changes~"
  "Add C to all values|mean +C, median +C,|SD and range SAME~"
  "Multiply all by k|mean, median, SD all *k~"
  "Compare spread|larger SD = more spread~"
  "Combine 2 groups|(n1*m1+n2*m2)/(n1+n2)~"
  "Box plot|IQR=Q3-Q1~"
  "Margin of error|estimate +- MOE|bigger sample: smaller MOE~"
  "Generalize to pop.?|only if RANDOM sample|from that population~"
  "Cause and effect?|only if RANDOM assignment~"
  "Line of best fit|slope=change in y per x|residual=actual-predicted")
a("Probability",
  "Basic probability|favorable/total~"
  "Two-way: P(A given B)|count(A and B)/count(B)|denominator=GIVEN group~"
  "NOT A|1-P(A)~"
  "A AND B independent|P(A)*P(B)~"
  "A OR B|P(A)+P(B)-P(A and B)~"
  "At least one|1 - P(none)~"
  "No replacement|reduce total each draw|4/10 * 3/9~"
  "Order matters|nPr=n!/(n-r)!~"
  "Order doesn't matter|nCr=n!/(r!(n-r)!)~"
  "Expected value|sum of value*probability")
a("Angles/Tri",
  "Straight line|angles sum 180~"
  "Around a point|angles sum 360~"
  "Two lines cross|vertical angles equal~"
  "Parallel + transversal|corresp./alternate EQUAL|same-side interior: 180~"
  "Triangle angles|sum 180~"
  "Exterior angle|= sum of 2 far interior~"
  "Isosceles|equal sides<->equal angles~"
  "Possible side lengths|a+b > c for every side~"
  "Similar triangles (AA)|sides proportional (k)|area *k^2, volume *k^3~"
  "Polygon n sides|interior sum (n-2)*180|each (regular) (n-2)180/n~"
  "Exterior angles|sum 360, each 360/n")
a("Trig",
  "Right tri, 2 sides|a^2+b^2=c^2 (c hyp.)~"
  "Common triples|3-4-5 5-12-13 8-15-17|7-24-25 and multiples~"
  "30-60-90 triangle|x, x*sqrt(3), 2x~"
  "45-45-90 triangle|x, x, x*sqrt(2)~"
  "Side/angle ratios|SOH sin=opp/hyp|CAH cos=adj/hyp|TOA tan=opp/adj~"
  "sin A = cos B ?|then A+B=90~"
  "Complementary|sin x = cos(90-x)~"
  "Similar right tri.|same trig ratios~"
  "Degrees -> radians|*pi/180~"
  "Radians -> degrees|*180/pi~"
  "Key values|sin30=cos60=1/2|sin45=cos45=sqrt(2)/2|sin60=cos30=sqrt(3)/2~"
  "Identity|sin^2 x + cos^2 x = 1|tan x = sin x / cos x")
a("Circles",
  "Circumference / area|C=2*pi*r=pi*d|A=pi*r^2~"
  "Arc length|(angle/360)*2*pi*r|radians: s=r*angle~"
  "Sector area|(angle/360)*pi*r^2~"
  "Arc / circle fraction|angle/360 = arc/C|= sector/area~"
  "Central vs inscribed|inscribed = 1/2 central|(same arc)~"
  "Inscribed on diameter|angle = 90~"
  "Tangent line|tangent PERPENDICULAR|to radius -> right tri~"
  "Circle equation|(x-h)^2+(y-k)^2=r^2|center (h,k), radius r~"
  "x^2+y^2+Dx+Ey+F=0|complete square in x AND y|center (-D/2,-E/2)|r^2=(D/2)^2+(E/2)^2-F~"
  "Full circle|360 deg = 2*pi rad")
a("Area/Volume",
  "Rectangle|A=lw  P=2l+2w~"
  "Triangle|A=bh/2~"
  "Parallelogram|A=bh~"
  "Trapezoid|A=(b1+b2)h/2~"
  "Box|V=lwh|SA=2(lw+lh+wh)~"
  "Cube|V=s^3  SA=6s^2~"
  "Cylinder|V=pi*r^2*h|SA=2*pi*r^2+2*pi*r*h~"
  "Cone|V=(1/3)pi*r^2*h~"
  "Sphere|V=(4/3)pi*r^3|SA=4*pi*r^2~"
  "Pyramid|V=(1/3)*l*w*h~"
  "Prism / cylinder|V = base area*height~"
  "Scale lengths by k|area *k^2, volume *k^3")
a("Test tips",
  "Answer choices given|plug them back in~"
  "Variables in choices|pick easy numbers (x=2)~"
  "Long word problem|underline what is ASKED~"
  "Grid-in answer|fractions/decimals OK|up to 5 chars (6 if neg)~"
  "Graph question|Desmos is built into|the Digital SAT app~"
  "Units in question|convert BEFORE computing")

H = 9    # lines per screen page
W = 28   # characters per line (screen shows ~29)
# short names for the 3-column menu (max 6 letters)
SN = ("Lines", "System", "Ineq", "Quad", "Expon", "Growth",
      "Funct", "Pct", "Stats", "Prob", "Angle", "Trig",
      "Circle", "Volume", "Tips")


def out(blocks):
  # show blocks of lines a page at a time, never splitting
  # one formula across two pages
  n = 0
  for b in blocks:
    if n and n + len(b) > H:
      if input("EXE=more 0=stop ").strip() == "0":
        return
      n = 0
    for t in b:
      while len(t) > W:
        # wrap at a space when possible
        k = t.rfind(" ", 4, W + 1)
        if k < 0:
          k = W
        print(t[:k])
        t = "    " + t[k:].lstrip()
        n += 1
      print(t)
      n += 1
  input("-- end, EXE --")


def lines(entries):
  # "when|f1|f2" -> [">when", "  f1", "  f2"] per entry
  r = []
  for e in entries:
    p = e.split("|")
    r.append([">" + p[0]] + ["  " + f for f in p[1:]])
  return r


def search():
  k = input("Keyword: ").strip().lower()
  if not k:
    return
  hit = []
  for name, es in T:
    for e in es.split("~"):
      if k in e.lower():
        hit.append(e)
  if not hit:
    print("Not found. Try: slope,")
    print("vertex, percent, circle")
    input("-- EXE --")
    return
  out([["%d found:" % len(hit)]] + lines(hit))


def main():
  while True:
    print("== SAT MATH SHEET ==")
    n = len(T)
    for i in range(0, n, 3):
      a = ""
      for j in range(i, min(i + 3, n)):
        c = "%d %s" % (j + 1, SN[j])
        a += c + " " * (10 - len(c))
      print(a.rstrip())
    s = input("S=search 0=quit> ").strip().upper()
    if s == "0":
      return
    if s == "S":
      search()
      continue
    try:
      k = int(s)
    except ValueError:
      continue
    if 1 <= k <= n:
      out([["== " + T[k - 1][0] + " =="]] + lines(T[k - 1][1].split("~")))


main()
