import os

name = [n for n in os.listdir('/input') if n.endswith('.in')][0]
with open('/input/' + name, 'rb') as f:
    data = f.read()
lines = data.split(b'\n')
if not lines[-1]:
    lines.pop()
# Whole pipeline runs in C: split words, dedupe, count, format.
out = '\n'.join(map(str, map(len, map(set, map(bytes.split, lines)))))
try:
    os.mkdir('/output')
except FileExistsError:
    pass
with open('/output/' + name[:-3] + '.out', 'wb') as f:
    f.write(out.encode() + b'\n' if lines else b'')
