import gc
gc.disable()
import os

name = os.listdir('/input')[0]
with open('/input/' + name, 'rb') as f:
    data = f.read()

lines = data.split(b'\n')
lines.pop()  # every line ends with LF -> last piece is always empty
n = len(lines)


def short(l):
    w = l.split()
    k = len(w)
    if k < 2:
        return k
    if k == 2:
        return 1 if w[0] == w[1] else 2
    if k == 3:
        a, b, c = w
        if a == b:
            return 1 if b == c else 2
        return 2 if (c == a or c == b) else 3
    return len(set(w))


if n and len(data) < 16 * n:
    sample = lines[:2000]
    if len(set(sample)) * 2 <= len(sample):
        # Many repeated lines: memoise line -> count.
        cache = {}
        get = cache.get
        counts = []
        ap = counts.append
        for l in lines:
            v = get(l)
            if v is None:
                v = cache[l] = short(l)
            ap(v)
    else:
        counts = list(map(short, lines))
else:
    counts = list(map(len, map(set, map(bytes.split, lines))))

m = max(counts) if n else 0
if m >= 8192:
    out = '\n'.join(map(str, counts))
else:
    out = '\n'.join(map(list(map(str, range(m + 1))).__getitem__, counts))
out = (out + '\n').encode() if n else b''

oname = '/output/' + name[:-3] + '.out'
try:
    f = open(oname, 'wb')
except FileNotFoundError:
    os.mkdir('/output')
    f = open(oname, 'wb')
f.write(out)
f.close()
