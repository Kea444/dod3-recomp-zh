"""Combine the candidate mappings with a weighted monotone chain.

Inputs:
  out/asia102/mapping_101_to_102.json   (prefix32 candidates)
  out/asia102/mapping_anchor16.json     (anchor candidates)
Output:
  out/asia102/mapping_101_to_102_final.json
"""
import json, os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
O = os.path.join(ROOT, "out", "asia102")
B = 0x10000


def load(path):
    d = json.load(open(path))["mapping"]
    return {int(k, 16): int(v, 16) for k, v in d.items()}


def main():
    f101 = {}
    for f in json.load(open(os.path.join(ROOT, "out", "v101", "EBOOT_101.functions.json"))):
        f101[int(f["start"], 16)] = int(f["end"], 16)
    f102 = {}
    for f in json.load(open(os.path.join(ROOT, "out", "a102", "EBOOT_ASIA102.functions.json"))):
        f102[int(f["start"], 16)] = int(f["end"], 16)

    p32 = load(os.path.join(O, "mapping_101_to_102.json"))
    anc = load(os.path.join(O, "mapping_anchor16.json"))

    cands = {}
    for s in f101:
        c = []
        if s in anc and anc[s] in f102:
            c.append((anc[s], 3, "anchor16"))
        if s in p32 and p32[s] in f102:
            same = (f102[p32[s]] - p32[s]) == (f101[s] - s)
            c.append((p32[s], 3 if same else 1, "prefix32"))
        if c:
            # merge duplicates
            m = {}
            for t, w, mth in c:
                if t not in m or w > m[t][0]:
                    m[t] = (w, mth)
            cands[s] = [(t, w, mth) for t, (w, mth) in m.items()]

    # weighted monotone chain: candidates (s,t) ordered by s; chain strictly increasing in both
    items = []
    for s in sorted(cands):
        for t, w, mth in cands[s]:
            items.append((s, t, w, mth))
    # coordinate compress t
    ts = sorted({t for _, t, _, _ in items})
    rank = {t: i + 1 for i, t in enumerate(ts)}
    n = len(ts)

    def feat(i):
        return i & -i

    bit = [0] * (n + 1)          # max dp
    bitidx = [-1] * (n + 1)      # index of item achieving it

    def query(i):
        best, bi = 0, -1
        while i > 0:
            if bit[i] > best:
                best, bi = bit[i], bitidx[i]
            i -= i & -i
        return best, bi

    def update(i, v, idx):
        while i <= n:
            if v > bit[i]:
                bit[i] = v
                bitidx[i] = idx
            i += i & -i

    dp = [0] * len(items)
    par = [-1] * len(items)
    groups = {}
    for i, (s, t, w, mth) in enumerate(items):
        groups.setdefault(s, []).append(i)

    for s in sorted(groups):
        pending = []
        for i in groups[s]:
            _, t, w, _ = items[i]
            best, bi = query(rank[t] - 1)   # strictly increasing target
            dp[i] = best + w
            par[i] = bi
            pending.append(i)
        for i in pending:
            update(rank[items[i][1]], dp[i], i)

    # best end
    ei = max(range(len(items)), key=lambda i: dp[i])
    chain = {}
    while ei >= 0:
        s, t, w, mth = items[ei]
        chain[s] = (t, mth)
        ei = par[ei]

    print("candidates", len(cands), "chain", len(chain))

    # fill gaps between chain members with a candidate inside the interval
    cs = sorted(chain)
    filled = dict(chain)
    prev_s, prev_t = None, -1
    bounds = []
    for s in cs:
        bounds.append((s, chain[s][0]))
    for (s0, t0), (s1, t1) in zip([(-1, -1)] + bounds, bounds + [(1 << 62, 1 << 62)]):
        for s in sorted(cands):
            if s0 < s < s1 and s not in filled:
                for t, w, mth in sorted(cands[s], key=lambda x: -x[1]):
                    if t0 < t < t1:
                        filled[s] = (t, mth)
                        break
    print("filled", len(filled))

    # stats vs inputs
    agree_p = sum(1 for s, (t, _) in filled.items() if p32.get(s) == t)
    agree_a = sum(1 for s, (t, _) in filled.items() if anc.get(s) == t)
    print("agree prefix32", agree_p, "anchor16", agree_a, "of", len(filled))

    out = os.path.join(O, "mapping_101_to_102_final.json")
    json.dump({"base": B,
               "mapping": {hex(s): hex(t) for s, (t, _) in sorted(filled.items())},
               "method": {hex(s): m for s, (_, m) in sorted(filled.items())}},
              open(out, "w"), indent=0)
    print("wrote", out)


if __name__ == "__main__":
    main()
