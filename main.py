"""Bidirectional BFS maze solver: smaller-frontier expansion on a padded byte grid."""
import os


def solve(chunk):
    nl = chunk.find(b"\n")
    C = nl if nl >= 0 else len(chunk)
    stride = C + 1
    s = chunk.find(b"S")
    e = chunk.find(b"E")
    if b"#" not in chunk:
        return abs(s // stride - e // stride) + abs(s % stride - e % stride)
    g = bytearray(b"#" * stride + chunk + b"\n" + b"#" * stride)
    sa = s + stride
    eb = e + stride
    g[sa] = 1
    g[eb] = 2
    fa = [sa]
    fb = [eb]
    da = 0
    db = 0
    while fa and fb:
        if len(fa) <= len(fb):
            da += 1
            mark = 1
            opp = 2
            cur = fa
            a_side = True
        else:
            db += 1
            mark = 2
            opp = 1
            cur = fb
            a_side = False
        nxt = []
        ap = nxt.append
        for i in cur:
            nb = i - 1
            v = g[nb]
            if v > 35:
                g[nb] = mark
                ap(nb)
            elif v == opp:
                return da + db
            nb = i + 1
            v = g[nb]
            if v > 35:
                g[nb] = mark
                ap(nb)
            elif v == opp:
                return da + db
            nb = i - stride
            v = g[nb]
            if v > 35:
                g[nb] = mark
                ap(nb)
            elif v == opp:
                return da + db
            nb = i + stride
            v = g[nb]
            if v > 35:
                g[nb] = mark
                ap(nb)
            elif v == opp:
                return da + db
        if a_side:
            fa = nxt
        else:
            fb = nxt
    return -1


def main():
    inp = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    outp = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    name = os.listdir(inp)[0]
    data = open(os.path.join(inp, name), "rb").read()
    chunks = data.split(b"\n\n")
    res = [str(solve(c.rstrip(b"\n"))) for c in chunks]
    os.makedirs(outp, exist_ok=True)
    base = name[:-3] if name.endswith(".in") else name
    with open(os.path.join(outp, base + ".out"), "wb") as f:
        f.write(("\n".join(res) + "\n").encode())


main()
