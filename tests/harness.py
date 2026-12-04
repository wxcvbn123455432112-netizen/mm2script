# Test harness: run a module's menu with scripted inputs (CPython).
# usage: python3 harness.py module "in1|in2|..."
import sys, builtins
import os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), os.environ.get("SATDIR", "src")))
mod = sys.argv[1]
feed = sys.argv[2].split("|") if len(sys.argv) > 2 else []
feed += [""] * 8  # trailing blanks = back out of everything


def fake(p=""):
    if not feed:
        raise SystemExit("input exhausted")
    v = feed.pop(0)
    print(p + v)
    return v


builtins.input = fake
import satcore
satcore.H = 10**9
satcore.pause = lambda: None
if mod == "sat":
    import sat
else:
    m = __import__(mod)
    m.run()
