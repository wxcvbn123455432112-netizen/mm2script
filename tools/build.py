#!/usr/bin/env python3
"""Build calculator copies of the scripts.

src/*.py (commented, 2-space indent, easy to edit)
  -> numworks/*.py (comments & blank lines removed, 1-space
     indent) to save NumWorks storage and parse memory.

The code itself is not changed, only whitespace/comments.
Usage: python3 tools/build.py
"""
import io
import os
import py_compile
import tokenize

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = os.path.join(ROOT, "src")
OUT = os.path.join(ROOT, "numworks")


def minify(text):
    # collect comment positions with the tokenizer (safe for '#'
    # inside strings)
    cut = {}
    for tok in tokenize.generate_tokens(io.StringIO(text).readline):
        if tok.type == tokenize.COMMENT:
            cut[tok.start[0]] = tok.start[1]
    out = []
    for n, line in enumerate(text.split("\n"), 1):
        if n in cut:
            line = line[:cut[n]]
        line = line.rstrip()
        if not line.strip():
            continue
        ind = len(line) - len(line.lstrip(" "))
        out.append(" " * (ind // 2) + line.lstrip(" "))
    return "\n".join(out) + "\n"


def main():
    os.makedirs(OUT, exist_ok=True)
    total = 0
    for f in sorted(os.listdir(SRC)):
        if not f.endswith(".py"):
            continue
        src = open(os.path.join(SRC, f), encoding="utf-8").read()
        m = minify(src)
        dst = os.path.join(OUT, f)
        with open(dst, "w", encoding="utf-8", newline="\n") as fh:
            fh.write(m)
        py_compile.compile(dst, doraise=True)  # syntax check
        n = len(m.encode("utf-8"))
        total += n
        print("%-12s %6d bytes (src %6d)" % (f, n, len(src.encode("utf-8"))))
    print("TOTAL        %6d bytes" % total)


if __name__ == "__main__":
    main()
