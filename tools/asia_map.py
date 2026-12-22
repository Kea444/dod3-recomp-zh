"""Map US 1.01 functions to Asia 1.02 functions.

Stage 1 of the Asia port: align the two function tables by byte content.
Writes out/asia102/mapping_101_to_102.json.
"""
import json, collections, sys, os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ELF101 = os.path.join(ROOT, "elf", "EBOOT_101.ELF")
ELF102 = os.path.join(ROOT, "elf", "EBOOT_ASIA102.ELF")
F101 = os.path.join(ROOT, "out", "v101", "EBOOT_101.functions.json")
F102 = os.path.join(ROOT, "out", "a102", "EBOOT_ASIA102.functions.json")
OUT = os.path.join(ROOT, "out", "asia102", "mapping_101_to_102.json")


def load_funcs(path):
    fs = json.load(open(path))
    out = []
    for f in fs:
        s, e = int(f["start"], 16), int(f["end"], 16)
        if e > s:
            out.append((s, e))
    out.sort()
    return out


def main():
    d101 = open(ELF101, "rb").read()
    d102 = open(ELF102, "rb").read()
    f101 = load_funcs(F101)
    f102 = load_funcs(F102)
    # Load segment: vaddr 0x10000 -> file offset 0
    BASE = 0x10000

    def b(d, s, e):
        return d[s - BASE:e - BASE]

    def key(d, s, e, n=32):
        k = b(d, s, min(e, s + n))
        return k

    idx = collections.defaultdict(list)
    for s, e in f102:
        idx[key(d102, s, e)].append((s, e))

    used = set()
    mapping = {}
    stats = collections.Counter()
    unmatched = []
    for s, e in f101:
        ln = e - s
        cands = idx.get(key(d101, s, e), [])
        if not cands:
            unmatched.append((s, e))
            stats["no_prefix32"] += 1
            continue
        # prefer identical length, then unused, then closest length
        def score(c):
            cs, ce = c
            return (0 if ce - cs == ln else 1, 1 if c in used else 0, abs((ce - cs) - ln))
        cands.sort(key=score)
        cs, ce = cands[0]
        if len(cands) > 1:
            stats["ambiguous_prefix32"] += 1
        if (cs, ce) in used:
            stats["duplicate_target"] += 1
            unmatched.append((s, e))
            continue
        used.add((cs, ce))
        mapping[s] = cs
        if ce - cs == ln:
            stats["prefix32_same_len"] += 1
        else:
            stats["prefix32_diff_len"] += 1
            stats["longer"] += (ce - cs) > ln
            stats["shorter"] += (ce - cs) < ln

    print("101 funcs", len(f101), "102 funcs", len(f102))
    print("mapped", len(mapping), "unmatched", len(unmatched))
    for k, v in sorted(stats.items()):
        print(" ", k, v)

    # Unmatched prefix8 try (subset) for a hint
    idx8 = collections.defaultdict(list)
    for s, e in f102:
        if (s, e) not in used:
            idx8[key(d102, s, e, 8)].append((s, e))
    u2 = sum(1 for s, e in unmatched if idx8.get(key(d101, s, e, 8)))
    print("unmatched with 8-byte prefix in unused 102 funcs:", u2)

    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    json.dump(
        {
            "base": BASE,
            "mapping": {hex(k): hex(v) for k, v in sorted(mapping.items())},
            "unmatched": [[hex(s), hex(e)] for s, e in unmatched],
        },
        open(OUT, "w"),
        indent=0,
    )
    print("wrote", OUT)


if __name__ == "__main__":
    main()
