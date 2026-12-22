"""Resolve 1.01 code addresses in the 1.02 ELF.

Uses the eboot_diff function map and, for an address inside a function, the
same offset; checks the masked instruction words around the address (and the
whole function when the address is its start).

  asia_resolve.py ADDR...          -> one line each
  asia_resolve.py --imports        -> map of every 1.01 function the port's
                                      src/ or decomp/ refers to
"""
import bisect, json, os, re, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "tools"))
import eboot_diff as d  # noqa: E402

E101 = os.path.join(ROOT, "elf", "EBOOT_101.ELF")
E102 = os.path.join(ROOT, "elf", "EBOOT_ASIA102.ELF")
F101 = os.path.join(ROOT, "out", "v101", "EBOOT_101.functions.json")
F102 = os.path.join(ROOT, "out", "a102", "EBOOT_ASIA102.functions.json")
MAP = os.path.join(ROOT, "out", "asia102", "mapping_eboot_diff.json")


class Resolver:
    def __init__(self):
        self.m = {int(k, 16): int(v, 16) for k, v in json.load(open(MAP)).items()}
        self.a = d.load(E101, F101)
        self.b = d.load(E102, F102)
        self.wa = {s: w for s, _, w in self.a}
        self.wb = {s: w for s, _, w in self.b}
        self.starts = [s for s, _, _ in self.a]

    def resolve(self, addr):
        """-> (addr102 or None, status, func101, func102)"""
        i = bisect.bisect_right(self.starts, addr) - 1
        if i < 0 or not (self.starts[i] <= addr < self.a[i][1]):
            return None, "not-in-function", None, None
        s = self.starts[i]
        if s not in self.m:
            return None, "function-unmapped", s, None
        t = self.m[s]
        off = addr - s
        wa, wb = self.wa[s], self.wb[t]
        k = off // 4
        lo, hi = max(0, k - 8), k + 8
        same = len(wa) == len(wb) and d.norm(wa[lo:hi]) == d.norm(wb[lo:hi])
        whole = len(wa) == len(wb) and d.norm(wa) == d.norm(wb)
        if same and whole:
            st = "same"
        elif same:
            st = "same-around-changed-func"
        else:
            st = "code-differs"
        return t + off, st, s, t


def collect_refs():
    addrs = set()
    for base in ("src", "decomp/lists", "decomp/src"):
        for root, _, files in os.walk(os.path.join(ROOT, base)):
            for fn in files:
                if not fn.endswith((".c", ".cpp", ".h", ".hpp", ".txt", ".inc")):
                    continue
                try:
                    txt = open(os.path.join(root, fn), encoding="utf-8", errors="ignore").read()
                except OSError:
                    continue
                addrs.update(int(x, 16) for x in re.findall(r"(?<!spu_)func_([0-9A-Fa-f]{8})", txt))
                if fn.endswith(".txt") and "hooks" in fn:
                    for line in txt.splitlines():
                        w = line.split("#")[0].strip()
                        if w:
                            try:
                                addrs.add(int(w.split("_")[0], 16))
                            except ValueError:
                                pass
    return sorted(addrs)


def main():
    r = Resolver()
    if len(sys.argv) > 1 and sys.argv[1] == "--imports":
        addrs = collect_refs()
        out = {}
        stats = {}
        bad = []
        for a in addrs:
            t, st, s, ts = r.resolve(a)
            stats[st] = stats.get(st, 0) + 1
            out["%08X" % a] = ("%08X" % t) if t else None
            if t is None or st not in ("same", "same-around-changed-func"):
                bad.append((a, st, t))
        print("refs", len(addrs))
        for k, v in sorted(stats.items()):
            print(" ", k, v)
        print("not cleanly mapped:")
        for a, st, t in bad:
            print("  %08X %s -> %s" % (a, st, ("%08X" % t) if t else "-"))
        p = os.path.join(ROOT, "out", "asia102", "addr_map_101_to_102.json")
        json.dump(out, open(p, "w"), indent=0)
        print("wrote", p)
    else:
        for x in sys.argv[1:]:
            a = int(x, 16)
            t, st, s, ts = r.resolve(a)
            print("%08X -> %s  %s  (in %s -> %s)" % (
                a, ("%08X" % t) if t else "--------", st,
                ("%08X" % s) if s else "-", ("%08X" % ts) if ts else "-"))


if __name__ == "__main__":
    main()
