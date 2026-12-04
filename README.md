# SAT Math Solver for NumWorks

A menu-driven Digital SAT math assistant written in pure MicroPython for
the NumWorks graphing calculator. It uses only the built-in `math` module
and core Python (no NumPy/SymPy, no `eval`). It solves problems: it detects
the equation type, shows short steps and the formula used, and gives exact
answers (fractions, radicals, multiples of π, logs) plus decimal values.

```
== SAT MATH DEG ==
1 Algebra      9 Statistics
2 Advanced     10 Probability
3 Functions    11 Percent/Ratio
4 Systems      12 Units
5 Inequalities 13 Formulas
6 Geometry     14 Eq. Solver
7 Trigonometry 15 Tools/Setup
8 Circles
0=back >
```

## 1. Files

| Folder | Purpose |
|---|---|
| `numworks/` | **Copy these to the calculator.** Comments and blank lines are stripped and indentation is 1 space, to save storage. |
| `src/` | The same program, commented and with 2-space indentation, for reading and editing. |
| `tools/build.py` | Regenerates `numworks/` from `src/`. |
| `tests/` | Automated tests that drive every menu with scripted keypresses (CPython). |

All the files together are **one program**: you run `sat.py`, and it loads
each category module only when you open that category.

| Script (exact name on calculator) | Size | Needed for |
|---|---|---|
| `sat.py` | 1.0 KB | **required** – main menu (run this) |
| `satcore.py` | 12.1 KB | **required** – input/output, formatting, safe parser |
| `satpoly.py` | 6.9 KB | polynomial/linear engine (menus 1-9, 14) |
| `satnum.py` | 7.0 KB | numeric solver, inequalities, domains (menus 1-6, 8, 14) |
| `satalg.py` | 5.6 KB | 1 Algebra |
| `satadv.py` | 8.4 KB | 2 Advanced Math |
| `satfun.py` | 8.6 KB | 3 Functions |
| `satsys.py` | 6.5 KB | 4 Systems |
| `satineq.py` | 4.8 KB | 5 Inequalities |
| `satgeo.py` | 8.8 KB | 6 Geometry |
| `sattrig.py` | 8.0 KB | 7 Trigonometry |
| `satcirc.py` | 6.2 KB | 8 Circles |
| `satstat.py` | 6.8 KB | 9 Statistics (also needs `satpoly`) |
| `satprob.py` | 4.8 KB | 10 Probability (core only) |
| `satpct.py` | 4.8 KB | 11 Percent/Ratio (core only) |
| `satunit.py` | 2.1 KB | 12 Units (core only) |
| `satref.py` | 3.2 KB | 13 Formula reference (core only) |
| `satgen.py` | 7.7 KB | 14 General solver (also used by menus 2, 3 and 7) |
| `sattool.py` | 3.9 KB | 15 Tools & settings (core only) |

Total: about 117 KB.

## 2. Transferring the program to the calculator

1. Connect the NumWorks to your computer with a USB cable. Use a browser
   that supports WebUSB, such as Chrome or Edge.
2. Go to **https://my.numworks.com/python** and sign in. Accounts are free.
3. For each file in `numworks/`, click **New script**. Give it **exactly the
   same name** (for example `satcore.py`), paste in the file's contents and
   save it.
4. Open each script and click **Send to calculator**. You can also add the
   scripts to a list and send them all at once.
5. On the calculator, open **Python**, select `sat.py` and press **EXE**.
   You can also type `from sat import *` in the shell.

**If storage is tight:** older official firmware has much less script
storage than the 117 KB the full suite needs. Install `sat.py`, `satcore.py`,
`satpoly.py` and `satnum.py` first (27 KB). Then add only the categories you
use most. A category whose file is missing shows `not installed`; the rest of
the program still works. Good small sets:

- **Algebra pack:** `satgen`, `satalg`, `satadv`, `satsys`, `satineq`
- **Geometry pack:** `satgeo`, `sattrig`, `satcirc`
- **Data pack:** `satstat`, `satprob`, `satpct`

## 3. Navigation

- **Menus:** type the number and press **EXE**. Enter `0` or an **empty line**
  to go back.
- **Inside a tool:** press **EXE** on an empty input at any prompt to return
  to the menu immediately. This is how you cancel or restart a calculation.
- **Long output** stops every 10 lines with `[EXE]...`. Results end with
  `-- EXE: continue --`.
- **Number prompts** accept expressions: `3/4`, `2sqrt(3)`, `pi/6`, `1.5e3`
  (= 1500), `-2^2`.
- **List prompts** take values separated by commas, for example `2,4,4,5`.
- **Unknowns:** where a tool says "`?` for unknown", type `?` for the value you
  want to find. Examples are the formula solvers, Pythagorean theorem,
  proportions, right triangles and d = rt.
- **Settings** (menu 15) are remembered until you exit the program:
  degrees or radians, number of significant digits, and **ASCII mode**.
  Turn on ASCII mode if `√ π ≤ ∞` show as boxes on your firmware. You can
  also toggle degrees/radians in menu 7.
- The calculator's **Back** key stops the whole script. Run `sat.py` again to
  restart, which also frees memory.

### Menu map

1. **Algebra** – linear equation (with fractions or parentheses) with steps ·
   slope from 2 points · line through 2 points (slope-intercept, point-slope,
   standard form, intercepts) · point-slope · analyze a line equation ·
   parallel/perpendicular lines · midpoint & distance · linear and compound
   inequalities · find x or y on a line / is a point on it · literal equations
2. **Advanced** – quadratic analysis (D, real/complex, exact roots, vertex,
   axis, y-intercept, factored and vertex form, sum/product of roots) ·
   quadratic from a, b, c · factoring (rational roots, degree ≤ 6) ·
   completing the square with steps · polynomial roots (all real and complex
   roots) · p(a) and the remainder theorem · polynomial + − × ÷ (long
   division) · exponential models (growth/decay, compound and continuous
   interest, half-life, doubling, a·bᵗ – solves for **any** unknown) ·
   exponential/radical/rational/absolute-value equations · transformations ·
   simplify radicals ⁿ√N
3. **Functions** – define f, g, h (they may call each other) · evaluate
   expressions like `f(g(2))-3f(1)` · table of values · zeros · solve
   f(x)=k · inverse (linear, quadratic branches, exponential; numeric
   f⁻¹(y)) · composition f(g(x)) expanded · average rate of change · domain
   and range · type analysis (linear/quadratic/polynomial/exponential) · find
   a linear/exponential/quadratic function from points, and recognize a
   table's type
4. **Systems** – 2×2 (Cramer's rule with D, Dx, Dy) · 3×3 · systems typed as
   equations (`2x+3y=12; x-y=1`) · no-solution / infinitely-many detection
   with a parametric answer · nonlinear 2-variable systems (substitution,
   elimination, or multi-start Newton) · "find k for no/infinitely many
   solutions"
5. **Inequalities** – any one-variable inequality (linear, compound,
   quadratic, rational, radical, absolute value) in interval notation, with
   boundary points and open/closed dots · linear steps (sign flip) ·
   quadratic sign chart · |ax+b| rules · two-variable inequalities (boundary
   line, dashed/solid, shade above/below) · check whether a point satisfies a
   system
6. **Geometry** – triangles (base·height, SSS with Heron's formula, angles
   and type, SAS, equilateral) · rectangle · square · parallelogram ·
   trapezoid · rhombus · polygon angles (and n from an angle) · circle ·
   cube · rectangular prism · cylinder · cone · sphere · pyramid ·
   Pythagorean theorem (+ triples) · similar figures (k, k², k³) · angle
   facts · **Find unknown**, a formula solver for 14 area/volume formulas
7. **Trigonometry** – deg/rad mode · all six ratios with exact values,
   quadrant and reference angle · inverse trig · right-triangle solver
   (SOH-CAH-TOA from any 2 values) · 30-60-90 and 45-45-90 · all ratios from
   one given ratio · complementary angles · degree/radian conversion · law of
   sines/cosines (SSS, SAS, ASA, AAS, SSA) · unit circle · trig equations
8. **Circles** – r/d/C/A from any one · arc length & sector area · central,
   inscribed, chord-chord and secant angles · tangent lengths · equation from
   center and radius · **center & radius from any equation** (completing the
   square) · circle from center + point or diameter endpoints · inside/on/
   outside · chord length · arc/sector formula solver
9. **Statistics** – mean, median, mode, range, min/max, Q1/Q3, IQR,
   outliers, population and sample variance/SD, skew · frequency tables ·
   weighted mean · add/remove/change a value (effect on mean/median) ·
   missing value for a target mean · z-score · compare two data sets ·
   margin of error · linear, exponential and quadratic regression with r, r²,
   predictions and residuals
10. **Probability** – basic (exact fractions), complement, independent
    events, P(A or B), dependent draws (sequence and hypergeometric),
    conditional, **two-way tables**, nPr/nCr/n!, expected value, binomial
11. **Percent/Ratio** – p% of x, what percent, % change, increase/decrease,
    original value, discount + tax, successive changes, ratios (simplify,
    split a total), proportions, unit rate, d = rt, direct/inverse/quadratic/
    joint variation, simple interest
12. **Units** – length, area, volume, mass, time, speed, temperature, and a
    dimensional-analysis chain
13. **Formulas** – 12 reference pages covering all common SAT formulas
14. **Eq. Solver** – type anything; see section 4
15. **Tools** – deg/rad, digits, calculator, fraction→decimal, decimal→fraction
    (including repeating decimals like `0.(3)`), rounding, scientific notation,
    significant figures, constants, GCF/LCM/prime factors, ASCII mode

## 4. Supported expressions

Expressions are parsed by a safe tokenizer and shunting-yard parser. Nothing
is passed to `eval`.

| You type | Meaning |
|---|---|
| `+ - * /` , `^` or `**` | arithmetic and powers (`-x^2` = −(x²), `2^-3` works) |
| `2x`, `3(x+1)`, `(x+1)(x-1)`, `xy`, `2pi` | implicit multiplication |
| `sqrt(x)`, `cbrt(x)`, `root(x,n)`, `√` | square root, cube root, n-th root (`(-8)^(1/3)` = −2) |
| `abs(x)` or `|x|` | absolute value |
| `ln(x)`, `log(x)`, `log(x,b)`, `exp(x)`, `e^x` | natural log, base 10, base b, exponential |
| `sin cos tan sec csc cot`, `asin acos atan` | trig, in the current deg/rad mode |
| `pi`, `π`, `e` | constants (`2e` = 2·e, but `1.5e3` = 1500) |
| `x^2`, `x²`, `x³`, `[ ]`, `{ }`, `×`, `÷` | calculator symbols are accepted |

Variables are single letters. Missing `)` at the end are added automatically.

**General solver (menu 14) input examples**

| Input | What happens |
|---|---|
| `2x+5=15`, `(x+2)/3=(x-1)/2` | linear: steps and exact answer |
| `x^2-5x+6=0`, `2x^2=3x+1` | quadratic: discriminant, exact roots `(3±√17)/4`, decimals |
| `x^3-6x^2+11x-6=0` | polynomial up to degree 6: factored form, exact rational roots, all complex roots |
| `2^x=8`, `3^x=10`, `100(1.05)^t=200` | exponential: x = 3, x = log_3(10) ≈ 2.0959, t ≈ 14.2067 |
| `log(x,2)=5`, `ln(x)=2` | logarithmic: x = 32, x = e^2 |
| `sqrt(x+3)=x-3` | radical: x = 6, with the extraneous root 1 shown as rejected |
| `1/x+1/(x-1)=1` | rational: multiplied by the LCD → `(3±√5)/2`; values that make a denominator 0 are rejected |
| `abs(2x-1)=5` | absolute value |
| `2sin(x)=1` | trig: solutions in [0°,360°) or [0,2π) plus the period |
| `3x+2y=12` | a line: slope, intercepts, y = mx + b |
| `x^2+y^2-6x+4y-12=0` | a circle: center and radius |
| `x+y=5; x-y=1`, `y=x^2-4; y=2x-1` | systems (separate the equations with `;`) |
| `1<=3x+1<10`, `x^2>=4`, `5x/(x-1)>=0` | inequalities in interval notation |
| `y > 2x - 3` | two-variable inequality: boundary line and shading |
| `A=1/2bh` | literal equation: choose the variable to solve for and enter the others |
| `(x+1)(x-1)^2` | expression: expanded and factored, optionally evaluated |
| `2+3*4` | plain calculation |

When the solver can't solve something exactly, it says so. Numeric answers
are labelled "Numeric solve; each root checked in original eq.", and "NO real
solution found (searched |x| < 10^6)" is reported instead of a guess.

## 5. How it works (brief)

- **Polynomial detection:** an equation is sampled at 7 points and fitted
  exactly, then checked at 8 more points, including far-away ones. If it
  matches, its coefficients are known, so linear, quadratic and polynomial
  equations get exact closed-form answers. Rational roots are confirmed with
  integer arithmetic.
- **Non-polynomial equations:** the solver scans about 1,400 points from
  −10⁶ to 10⁶, densest near 0. It uses bisection on sign changes and
  minimum-search for touching (double) roots. Each candidate root is
  verified, and answers are snapped to exact fractions, √ forms, π multiples
  or logarithms when they match to about 11 digits.
- **Domain:** the parser's expression tree finds denominators, even roots
  and log arguments. Inequalities and domains use these to place the
  interval boundaries correctly.

## 6. Limitations

**Calculator hardware and firmware**

- **Storage:** the full suite is about 117 KB. Many official NumWorks
  firmware versions keep much less space for scripts. Install the core and
  the categories you need (see section 2). Upsilon or Omega firmware gives
  more room.
- **Python heap (memory):** the official firmware reportedly gives Python
  only about 32 KB of heap. That's why each category is a separate module,
  loaded only when opened, and why the numeric solver evaluates points one
  at a time. If you open many categories in one session, memory can still
  fill up. You'll see `Memory full - re-run sat.py`; restarting frees it.
  The program tries to unload modules with `sys`/`gc` where the firmware
  allows.
- **Speed:** numeric solving and inequalities with roots or logs can take a
  few seconds on the calculator.
- **Screen:** output is wrapped at 30 characters, so long polynomials wrap
  across lines.
- **Fonts:** if your firmware lacks a glyph (√, π, ≤, ∞, ², ±), turn on
  menu 15 › ASCII mode.

**Mathematics (no computer algebra system)**

- No symbolic algebra: answers are numbers or exact forms recognized from
  numbers. Literal equations ask for the values of the other variables
  instead of rearranging symbolically.
- Polynomial detection goes up to degree 6. Higher-degree equations use the
  numeric solver (real roots only).
- Exact forms recognized: fractions with denominator ≤ 1000, k√n/m, kπ/m,
  log_b(N), e^(p/q), and `(a±b√c)/d` for quadratics. Others are shown as
  decimals with the chosen number of significant digits.
- The numeric solver can miss roots beyond |x| > 10⁶, roots closer together
  than about 10⁻³, or behaviour that oscillates very fast. Trig equations
  are solved in one period.
- Nonlinear systems: only 2 equations in 2 unknowns. Three-variable systems
  must be linear.
- Statistics with frequency tables: at most 1,000 total values.
- The program was tested with CPython (86 automated scenarios) and every
  file compiles with MicroPython 1.17's `mpy-cross`, the version NumWorks
  uses. It avoids f-strings, step slices and non-standard modules. It has
  **not** been run on a physical calculator or the official simulator.

## 7. Development

```sh
python3 tools/build.py          # src/ -> numworks/ (minified)
python3 tests/run_all.py src    # regression tests on the source
python3 tests/run_all.py numworks
python3 tests/harness.py satgen "x^2-5x+6=0|"   # try any module with inputs
```

Each module has a `run()` function and registers its tools with
`satcore.loop(title, names, functions)`. To add a tool, write a function that
reads input with `num`/`nums`/`ask` and prints with `P`/`show`, then add it
to that module's list.
