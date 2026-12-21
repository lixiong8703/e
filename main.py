# Sum of squares of even integers; odd tokens skipped by last-digit parity.
import os

inp = os.getenv("MAKEFUN_INPUT_DIR", "/input")
out = os.getenv("MAKEFUN_OUTPUT_DIR", "/output")
name = os.listdir(inp)[0]
data = open(os.path.join(inp, name), "rb").read()
total = 0
for tok in data.split():
    if tok[-1] & 1 == 0:
        x = int(tok)
        total += x * x
os.makedirs(out, exist_ok=True)
with open(os.path.join(out, name[:-3] + ".out"), "w") as fh:
    fh.write(str(total) + "\n")
