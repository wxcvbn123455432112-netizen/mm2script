# satref.py - 13. SAT FORMULA REFERENCE (read-only pages)
import satcore as C
from satcore import P

T = (("Lines",
      "m=(y2-y1)/(x2-x1)\ny=mx+b  b=y-int\ny-y1=m(x-x1)\nAx+By=C: m=-A/B\n"
      "parallel: same m\nperp: m1*m2=-1\nmid=((x1+x2)/2,(y1+y2)/2)\n"
      "d=√((x2-x1)²+(y2-y1)²)\nx-int: set y=0\ny-int: set x=0"),
     ("Quadratics",
      "ax²+bx+c=0\nx=(-b±√(b²-4ac))/(2a)\nD=b²-4ac: >0 two,\n =0 one, <0 none real\n"
      "vertex h=-b/(2a), k=f(h)\nvertex form a(x-h)²+k\nsum roots=-b/a\nproduct=c/a\n"
      "(a+b)²=a²+2ab+b²\n(a-b)²=a²-2ab+b²\na²-b²=(a+b)(a-b)"),
     ("Exponents",
      "a^m·a^n=a^(m+n)\na^m/a^n=a^(m-n)\n(a^m)^n=a^(mn)\n(ab)^n=a^n·b^n\n"
      "a^0=1, a^-n=1/a^n\na^(m/n)=ⁿ√(a^m)\n√(ab)=√a√b\n√(a/b)=√a/√b\n"
      "rationalize: ×√b/√b\nlog_b(x)=y <=> b^y=x"),
     ("Exp. models",
      "y=a·b^x: a initial\nb>1 growth, 0<b<1 decay\n"
      "growth r%: a(1+r)^t\ndecay r%: a(1-r)^t\ncompound: P(1+r/n)^(nt)\n"
      "continuous: Pe^(rt)\nhalf-life: a(1/2)^(t/h)\nlinear: +same amount\n"
      "exponential: ×same factor"),
     ("Plane geom.",
      "rect A=lw P=2l+2w\ntriangle A=bh/2\nparallelogram A=bh\n"
      "trapezoid A=(b1+b2)h/2\nrhombus A=d1d2/2\ncircle A=πr² C=2πr\n"
      "polygon sum=(n-2)180°\nregular each=(n-2)180/n\nexterior sum=360°"),
     ("Solids",
      "box V=lwh SA=2(lw+lh+wh)\ncube V=s³ SA=6s²\ncylinder V=πr²h\n"
      " SA=2πr²+2πrh\ncone V=πr²h/3\nsphere V=4πr³/3 SA=4πr²\n"
      "pyramid V=lwh/3\nsimilar: L×k A×k² V×k³"),
     ("Triangles",
      "angles sum 180°\na²+b²=c² (right)\ntriples 3-4-5 5-12-13\n 8-15-17 7-24-25\n"
      "30-60-90: x, x√3, 2x\n45-45-90: x, x, x√2\nexterior = sum of 2\n remote interior\n"
      "triangle ineq: a+b>c\nsimilar: AA, ratios =\nequilat. A=(√3/4)s²"),
     ("Trig",
      "SOH sin=opp/hyp\nCAH cos=adj/hyp\nTOA tan=opp/adj\nsin x=cos(90°-x)\n"
      "sin²x+cos²x=1\ntan=sin/cos\nπ rad=180°\nrad=deg·π/180\n"
      "sin30=1/2 cos30=√3/2\nsin45=cos45=√2/2\nsin60=√3/2 cos60=1/2\n"
      "law sines a/sinA=b/sinB\nlaw cos c²=a²+b²-2ab cosC"),
     ("Circles",
      "C=2πr=πd  A=πr²\narc=(θ/360)2πr = rθ\nsector=(θ/360)πr²=r²θ/2\n"
      "inscribed=½ central\nangle in semicircle=90°\ntangent ⊥ radius\n"
      "(x-h)²+(y-k)²=r²\nx²+y²+Dx+Ey+F=0:\n center (-D/2,-E/2)\n"
      " r²=D²/4+E²/4-F\n360°=2π rad"),
     ("Statistics",
      "mean=sum/n\nmedian=middle (sorted)\nmode=most frequent\nrange=max-min\n"
      "IQR=Q3-Q1\nSD: spread from mean\noutlier pulls mean, not\n median\n"
      "skew right: mean>median\nMOE: est ± margin\nlarger n -> smaller MOE\n"
      "random sample -> generalize\nrandom assignment -> cause"),
     ("Probability",
      "P=favorable/total\nP(not A)=1-P(A)\nP(A and B)=P(A)P(B) indep\n"
      "P(A or B)=P(A)+P(B)-P(AB)\nP(A|B)=P(A and B)/P(B)\nnPr=n!/(n-r)!\n"
      "nCr=n!/(r!(n-r)!)\nE(X)=Σx·P(x)"),
     ("Percent",
      "p% of x = p/100·x\n% change=(new-old)/old\nincrease p%: ×(1+p/100)\n"
      "decrease p%: ×(1-p/100)\noriginal=new/multiplier\nsuccessive: multiply\n"
      "a/b=c/d -> ad=bc\nd=rt  rate=amount/unit\ny=kx direct, y=k/x inv."))


def run():
  while True:
    k = C.menu("FORMULAS", [t[0] for t in T])
    if k == 0:
      return
    C.hdr(T[k - 1][0])
    P(T[k - 1][1])
    C.done()
