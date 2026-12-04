#!/usr/bin/env python3
"""Regression tests: drive every menu with scripted keypresses
(CPython) and check expected text appears and no error occurs.
Usage: python3 tests/run_all.py [src|numworks]
"""
import os
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
DIR = sys.argv[1] if len(sys.argv) > 1 else "src"

# (module, inputs separated by |, [expected substrings])
CASES = [
    ("satalg", "1|3(x-2)+x/2 = 5 - x|", ["x = 22/9"]),
    ("satalg", "1|2x+1=2x+3|", ["NO solution"]),
    ("satalg", "3|1,2|4,8|", ["y = 2x", "3√5"]),
    ("satalg", "5|3x+2y=12|", ["Slope m = -3/2", "x-int: (4, 0)"]),
    ("satalg", "6|y=3x+1|2,5|", ["y = 3x - 1", "17/3"]),
    ("satalg", "8|1<2x+3<=9|", ["-1 < x ≤ 3"]),
    ("satalg", "10|A=1/2bh|h|10|4|", ["h = 5"]),
    ("satadv", "1|2x^2-3x-5|", ["-1, 5/2", "(x + 1)(2x - 5)", "(3/4, -49/8)"]),
    ("satadv", "2|1,2,5|", ["-1±2i"]),
    ("satadv", "3|x^3-6x^2+11x-6|", ["(x - 1)(x - 2)(x -"]),
    ("satadv", "4|2x^2+8x+3|", ["2(x + 2)² - 5"]),
    ("satadv", "5|x^3-2x^2+x-2|", ["(x - 2)(x^2 + 1)", "x = 2"]),
    ("satadv", "7|x^3+2x-1|x-1|", ["quotient x^2 + x + 3", "remainder 2"]),
    ("satadv", "8|5|?|80|6|3|", ["y = 20"]),
    ("satadv", "8|1|?|100|5|10|", ["162.889"]),
    ("satadv", "11|72|2|", ["6√2"]),
    ("satfun", "1|f(x)=2x^2+3x-5||1|g(x)=x-1||7|f,g|2|", ["2x^2 - x - 6", "f(1) = 0"]),
    ("satfun", "1|f(x)=3x+2||6|f|11|", ["(1/3)x - 2/3", "= 3"]),
    ("satfun", "1|h(x)=sqrt(x-2)/(x-5)||9|", ["[2, 5) ∪ (5, ∞)"]),
    ("satfun", "1|p(x)=3*2^x+1||10|", ["GROWTH 100%", "asymptote y = 1"]),
    ("satfun", "11|3|0,1|1,3|2,7|", ["x^2 + x + 1"]),
    ("satsys", "1|2,3,12|1,-1,1|", ["x = 3", "y = 2"]),
    ("satsys", "1|1,2,3|2,4,7|", ["NO solution"]),
    ("satsys", "1|1,2,3|2,4,6|", ["INFINITELY"]),
    ("satsys", "2|1,1,1,6|0,2,5,-4|2,5,-1,27|", ["x = 5", "z = -2"]),
    ("satsys", "3|y=x^2-4;y=2x-1|", ["(-1, -3)", "(3, 5)"]),
    ("satsys", "3|x^2+y^2=25;(x-1)^2+y^2=16|", ["(5, 0)"]),
    ("satsys", "5|kx+3y=5;4x+6y=7|", ["k = 2: NO solution"]),
    ("satineq", "1|x^2>=4|", ["x ≤ -2 or x ≥ 2"]),
    ("satineq", "1|1/x>2|", ["0 < x < 1/2"]),
    ("satineq", "1|sqrt(x+2)<x|", ["x > 2"]),
    ("satineq", "2|5-2x>=3x+20|", ["FLIP", "x ≤ -3"]),
    ("satineq", "4|2,-1,5|<|", ["-2 < x < 3"]),
    ("satineq", "5|3x+2y<=6|", ["Shade BELOW", "Solid"]),
    ("satineq", "6|y>2x-1;y<=-x+5|1,3|", ["Point IS a solution"]),
    ("satgeo", "1|2|5,12,13|", ["A = 30", "RIGHT"]),
    ("satgeo", "7|0|1|140|", ["n = 9"]),
    ("satgeo", "11|3|5|", ["45π"]),
    ("satgeo", "15|?|6|10|", ["a = 8", "3-4-5"]),
    ("satgeo", "18|9|36pi|?|", ["r = 3"]),
    ("sattrig", "2|150|", ["sin = 1/2", "-√3/2"]),
    ("sattrig", "4|?|?|10|30|?|", ["b = 5√3"]),
    ("sattrig", "6|1|3/5|", ["cos A = 4/5"]),
    ("sattrig", "9|10|?|?|40|60|?|", ["15.3209"]),
    ("sattrig", "11|2sin(x)=1|", ["x = 30", "x = 150"]),
    ("satcirc", "6|x^2+y^2-6x+4y-12=0|", ["(3, -2)", "r = 5"]),
    ("satcirc", "2|6|60|", ["Arc length = 2π"]),
    ("satcirc", "7|2|1,2|7,10|", ["(x - 4)² + (y - 6)² = 25"]),
    ("satstat", "1|2,4,4,4,5,5,7,9|", ["Mean = sum/n = 5", "σ = 2", "Q1 = 4"]),
    ("satstat", "6|80,90,70|85|1|", ["x = 100"]),
    ("satstat", "10|1|1,2,3,4,5|2,4,5,4,5|", ["y = 0.6x + 2.2"]),
    ("satstat", "10|3|0,1,2,3|1,2,5,10|", ["y = x^2 + 1"]),
    ("satprob", "1|3|12|", ["1/4"]),
    ("satprob", "5|10|4|2|1|", ["2/15", "8/15"]),
    ("satprob", "7|2|2|20,30|25,25|1,2|", ["P(row|col) = 6/11"]),
    ("satprob", "8|10|3|", ["nCr = 120", "nPr = 720"]),
    ("satpct", "3|80|100|", ["Increase % = 25"]),
    ("satpct", "5|90|-25|", ["Original = 120"]),
    ("satpct", "7|20,-20|", ["Net decrease % = 4"]),
    ("satpct", "9|3|4|?|10|", ["15/2"]),
    ("satunit", "1|mi|km|26.2|", ["42.1648"]),
    ("satunit", "7|2|212|", ["C = 100"]),
    ("satref", "2|", ["vertex"]),
    ("sattool", "5|0.(3)|", ["Fraction = 1/3"]),
    ("sattool", "5|1.2(45)|", ["137/110"]),
    ("sattool", "10|12,18|", ["GCF = 6", "LCM = 36"]),
    ("sattool", "8|0.004560|3|", ["Sig figs in 0.004560: 4"]),
    ("satgen", "2x+5=15|", ["x = 5"]),
    ("satgen", "x^2-5x+6=0|", ["x = 2", "x = 3"]),
    ("satgen", "3^x=10|", ["log_3(10)"]),
    ("satgen", "ln(x)=2|", ["e^2"]),
    ("satgen", "sqrt(x+3)=x-3|", ["x = 6", "Rejected"]),
    ("satgen", "1/x+1/(x-1)=1|", ["(3±√5)/2"]),
    ("satgen", "(x+2)(x-3)^2(x+1)^3=0|", ["x = -1", "x = 3"]),
    ("satgen", "100(1.05)^t=200|", ["14.2067"]),
    ("satgen", "x+y=5;x-y=1|", ["x = 3", "y = 2"]),
    ("satgen", "abs(x-1)<3|", ["-2 < x < 4"]),
    ("satgen", "2x-1>5 or|", []),
    ("satgen", "2(x+1)=2x+2|", ["infinitely many"]),
    ("satgen", "x^2=-4|", ["±2i", "NO real"]),
    ("satgen", "(x+1)(x-1)||", ["x^2 - 1"]),
    ("satgen", "x^2+y^2-4x=0|", ["Center (h,k) = (2, 0)"]),
    ("satgen", "a+b+c=10|c|2|3|", ["c = 5"]),
    ("satgen", "5x/(x-1)>=0|", ["x ≤ 0 or x > 1"]),
    ("sat", "14|2x=8||", ["x = 4"]),
    ("sat", "15|1|||7|11|2sin(x)=1|", ["RADIANS", "x = π/6"]),
]


def main():
    fail = 0
    for mod, feed, exp in CASES:
        env = dict(os.environ, SATDIR=DIR)
        p = subprocess.run([sys.executable, os.path.join(HERE, "harness.py"), mod, feed],
                           capture_output=True, text=True, env=env, timeout=120)
        out = p.stdout + p.stderr
        bad = [e for e in exp if e not in out]
        err = "! Error" in out or "Traceback" in out
        if bad or err:
            fail += 1
            print("FAIL", mod, feed, "missing:", bad, "error" if err else "")
            print("\n".join(out.splitlines()[-25:]))
    print("%d/%d passed" % (len(CASES) - fail, len(CASES)))
    sys.exit(1 if fail else 0)


if __name__ == "__main__":
    main()
