"""Anchor-based 101->102 function mapping.

Unique 16-byte windows of the 1.01 text found once in the 1.02 text are
anchors; an anchor at p with 102 position q gives delta=q-p. A function
starts at s; an anchor inside [s, e) with delta maps it to s+delta.
"""
import json, os, sys
from collections import defaultdict

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ELF101 = os.path.join(ROOT, "elf", "EBOOT_101.ELF")
ELF102 = os.path.join(ROOT, "elf", "EBOOT_ASIA102.ELF")
OUT = os.path.join(ROOT, "out", "asia102", "mapping_101_to_102.json")
B = 0x10000
W = int(sys.argv[1]) if len(sys.argv) > 1 else 16
STEP = int(sys.argv[2]) if len(sys.argv) > 2 else 8
T101 = (0x10000, 0x157FC00)
T102 = (0x10000, 0x157D6E0)


def load_funcs(path):
    out = []
    for f in json.load(open(path)):
        s, e = int(f["start"], 16), int(f["end"], 16)
        if e > s:
            out.append((s, e))
    out.sort()
    return out


def main():
    d101 = open(ELF101, "rb").read()
    d102 = open(ELF102, "rb").read()
    f101 = load_funcs(os.path.join(ROOT, "out", "v101", "EBOOT_101.functions.json"))
    f102 = load_funcs(os.path.join(ROOT, "out", "a102", "EBOOT_ASIA102.functions.json"))
    s102 = {s for s, _ in f102}
    a0, a1 = T101
    b0, b1 = T102
    x0 = d101[a0 - B:a1 - B]
    x1 = d102[b0 - B:b1 - B]

    # count 16-byte windows in 102 (step 8)
    counts = defaultdict(int)
    pos = {}
    for off in range(0, len(x1) - W + 1, STEP):
        k = x1[off:off + W]
        counts[k] += 1
        pos[k] = off
    print("distinct 102 windows", len(counts))
    anchors = []
    for off in range(0, len(x1) - W + 1, STEP):
        pass
    for off in range(0, len(x0) - W + 1, STEP):
        k = x0[off:off + W]
        c = counts.get(k)
        if c == 1:
            qoff = pos[k]
            anchors.append((a0 + off, b0 + qoff))
    print("anchors", len(anchors))
    # dedupe by p and require delta consistency among anchors inside the same function later

    import bisect
    ap = [p for p, _ in anchors]
    ad = [q - p for p, q in anchors]

    mapped = {}
    nomatch = 0
    stats_before = 0
    conflict = 0
    notstart = 0
    for s, e in f101:
        i = bisect.bisect_left(ap, s)
        if i >= len(ap) or ap[i] >= e:
            # no anchor inside: use the nearest anchor before s
            j = i - 1
            if j >= 0 and s - ap[j] < 4096 and (s + ad[j]) in s102:
                mapped[s] = s + ad[j]
                stats_before += 1
            else:
                nomatch += 1
            continue
        d = ad[i]
        t = s + d
        if t in s102:
            mapped[s] = t
        else:
            # try other anchors inside the function
            j = i
            found = None
            while j < len(ap) and ap[j] < e:
                t2 = s + ad[j]
                if t2 in s102:
                    found = t2
                    break
                j += 1
            if found is not None:
                mapped[s] = found
            else:
                notstart += 1
    print("mapped", len(mapped), "nomatch", nomatch, "notstart", notstart, "before", stats_before)

    # compare with previous prefix32 mapping
    prev = json.load(open(OUT))["mapping"]
    prev = {int(k, 16): int(v, 16) for k, v in prev.items()}
    agree = sum(1 for k, v in mapped.items() if prev.get(k) == v)
    disagree = sum(1 for k, v in mapped.items() if k in prev and prev[k] != v)
    print("agree with prefix32", agree, "disagree", disagree)

    json.dump(
        {"base": B, "method": "anchor16",
         "mapping": {hex(k): hex(v) for k, v in sorted(mapped.items())}},
        open(os.path.join(ROOT, "out", "asia102", "mapping_anchor16.json"), "w"), indent=0)
    print("wrote out/asia102/mapping_anchor16.json")


if __name__ == "__main__":
    main()
