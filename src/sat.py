# sat.py - SAT MATH SOLVER for NumWorks (run this file)
# Each category lives in its own small module, loaded only
# when chosen, so the program fits in the calculator's heap.
import satcore as C

MODS = (("Algebra", "satalg"), ("Advanced", "satadv"),
        ("Functions", "satfun"), ("Systems", "satsys"),
        ("Inequalities", "satineq"), ("Geometry", "satgeo"),
        ("Trigonometry", "sattrig"), ("Circles", "satcirc"),
        ("Statistics", "satstat"), ("Probability", "satprob"),
        ("Percent/Ratio", "satpct"), ("Units", "satunit"),
        ("Formulas", "satref"), ("Eq. Solver", "satgen"),
        ("Tools/Setup", "sattool"))


def unload(n):
  # free a module's memory where the firmware allows it
  try:
    import sys
    del sys.modules[n]
  except Exception:
    pass
  try:
    import gc
    gc.collect()
  except Exception:
    pass


def main():
  while True:
    k = C.menu("SAT MATH " + ("DEG" if C.DEG else "RAD"),
               [m[0] for m in MODS])
    if k == 0:
      print("Bye! Good luck on the SAT")
      return
    n = MODS[k - 1][1]
    try:
      m = __import__(n)
      m.run()
    except ImportError:
      print("! " + n + ".py not installed")
      input("-- EXE --")
    except C.Back:
      pass
    except MemoryError:
      print("! Memory full.")
      print("Re-run sat.py")
      input("-- EXE --")
    m = None
    unload(n)


main()
