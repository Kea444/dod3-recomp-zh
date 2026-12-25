"""Make decomp_asia102/ from decomp/: the native bodies with their 1.01
addresses moved to the Asia 1.02 build.

  .venv/Scripts/python.exe tools/make_decomp_asia102.py

Uses out/asia102/mapping_eboot_diff.json (function starts), asia_resolve for
addresses inside functions, and tools/asia102_datamap.txt (data/rodata
addresses from tools/data_map.py; regenerate it when decomp gains new data
addresses). src/gen/ is not copied: tools/gen.py writes it at configure time.
"""
import json, os, re, sys, shutil

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "tools"))
import asia_resolve as R  # noqa: E402

SRC = os.path.join(ROOT, "decomp")
DST = os.path.join(ROOT, "decomp_asia102")
DATAMAP = os.path.join(ROOT, "tools", "asia102_datamap.txt")      # tracked: data_map.py output
DATAMAP2 = os.path.join(ROOT, "out", "asia102", "datamap_decomp2.txt")
MAP = os.path.join(ROOT, "out", "asia102", "mapping_eboot_diff.json")
PORT = {"000C1E50": "000C1E50", "00EE7728": "00EE55B8", "00272E58": "00272F58"}

TOKEN = re.compile(r"(?<![0-9A-Fa-fxX_])[0-9A-F]{8}(?![0-9A-Fa-f])")
SKIP_DIRS = {os.path.join("src", "gen"), ".git", "work", "db"}


VOTES = os.path.join(ROOT, "tools", "asia102_votes.txt")
OPDMAP = os.path.join(ROOT, "tools", "asia102_opdmap.txt")
# The .toc data blob (constants and pointers addressed off r2) after the OPD
# table: the 1.02 build moved it 0x38 down (r2 = 0x1981078 -> 0x1981040).
TOC1 = (0x1979078, 0x1990000)
TOC_DELTA = -0x38
# The functions the unmodified 1.01 lift has: an address in that list is a
# function start, not a constant that happens to lie in the code range.
LIFT101 = os.path.join(ROOT, "recompiled_101", "ppu_recomp.h")


EXTRA = os.path.join(ROOT, "tools", "asia102_extra_map.txt")


def load_maps():
    fmap = {int(k, 16): int(v, 16) for k, v in json.load(open(MAP)).items()}
    if os.path.exists(EXTRA):
        for line in open(EXTRA, encoding="utf-8", errors="ignore"):
            m = re.match(r"\s*([0-9A-Fa-f]{8})\s*->\s*([0-9A-Fa-f]{8})", line)
            if m:
                fmap.setdefault(int(m.group(1), 16), int(m.group(2), 16))
    dmap = {}
    for path in (DATAMAP, DATAMAP2):
        if os.path.exists(path):
            for line in open(path, encoding="utf-8", errors="ignore"):
                m = re.match(r"\s*([0-9A-Fa-f]{6,8})\s*->\s*(0[0-9A-Fa-f]{6,8})\b", line)
                if m:
                    dmap[int(m.group(1), 16)] = int(m.group(2), 16)
    return fmap, dmap


def load_votes():
    v = {}
    if os.path.exists(VOTES):
        for line in open(VOTES, encoding="utf-8", errors="ignore"):
            m = re.match(r"\s*([0-9A-Fa-f]{8})\s*->\s*([0-9A-Fa-f]{8})", line)
            if m:
                v[int(m.group(1), 16)] = int(m.group(2), 16)
    return v


def load_opdmap():
    v = {}
    if os.path.exists(OPDMAP):
        for line in open(OPDMAP, encoding="utf-8", errors="ignore"):
            m = re.match(r"\s*([0-9A-Fa-f]{8})\s*->\s*([0-9A-Fa-f]{8})", line)
            if m:
                v[int(m.group(1), 16)] = int(m.group(2), 16)
    return v


def lift_functions(path):
    if not os.path.exists(path):
        return set()
    return set(int(x, 16) for x in re.findall(r"\bfunc_([0-9A-F]{8})\(", open(path, encoding="utf-8", errors="ignore").read()))


def main():
    fmap, dmap = load_maps()
    votes = load_votes()
    opdmap = load_opdmap()
    func101 = lift_functions(LIFT101)
    res = R.Resolver()
    cache = {}
    stats = {"fn": 0, "opd": 0, "data": 0, "vote": 0, "toc": 0, "resolve": 0, "same": 0, "unres": 0}
    unresolved = {}

    def conv(m):
        s = m.group(0)
        a = int(s, 16)
        if a in cache:
            return cache[a]
        out = s
        if a in fmap:
            out = "%08X" % fmap[a]
            stats["fn"] += 1
        elif a in opdmap:
            out = "%08X" % opdmap[a]
            stats["opd"] += 1
        elif a in dmap:
            out = "%08X" % dmap[a]
            stats["data"] += 1
        elif a in func101 and 0x10000 <= a < 0x157FC00:
            # a function start of the 1.01 lift: the function map (offset in
            # its OPD function) is what finds it in the 102 lift
            t, st, _, _ = res.resolve(a)
            if t is not None and st in ("same", "same-around-changed-func", "code-differs"):
                out = "%08X" % t
                stats["resolve"] += 1
                if st == "code-differs":
                    stats["diff"] = stats.get("diff", 0) + 1
            elif t is None and st == "not-in-function":
                stats["same"] += 1
            else:
                stats["unres"] += 1
                unresolved["%08X" % a] = st
        elif a in votes:
            # a code-range constant or in-function address: the paired
            # instructions decide whether the 102 build kept or moved it
            out = "%08X" % votes[a]
            stats["vote"] += 1
        elif TOC1[0] <= a < TOC1[1]:
            # the .toc data blob moved as a whole by TOC_DELTA
            out = "%08X" % (a + TOC_DELTA)
            stats["toc"] += 1
        else:
            stats["same"] += 1
        cache[a] = out
        return out

    if os.path.exists(DST):
        shutil.rmtree(DST)
    os.makedirs(DST)
    for dirpath, dirs, files in os.walk(SRC):
        rel = os.path.relpath(dirpath, SRC)
        dirs[:] = [d for d in dirs if os.path.join(rel, d) not in SKIP_DIRS]
        outdir = DST if rel == "." else os.path.join(DST, rel)
        os.makedirs(outdir, exist_ok=True)
        for fn in files:
            sp = os.path.join(dirpath, fn)
            outname = fn
            if rel == os.path.join("src", "fn"):
                mm = re.match(r"([0-9A-Fa-f]{8})_(.*)", fn)
                if mm:
                    a = int(mm.group(1), 16)
                    t = fmap.get(a)
                    if t is None:
                        tt, st, _, _ = res.resolve(a)
                        t = tt if (tt is not None and st in ("same", "same-around-changed-func", "code-differs")) else None
                    if t is not None:
                        outname = "%08X_%s" % (t, mm.group(2))
                    else:
                        unresolved["%08X" % a] = "file-unmapped"
            if fn.endswith((".cpp", ".h", ".hpp", ".c", ".txt", ".py", ".md", ".json")):
                t = open(sp, encoding="utf-8", errors="ignore").read()
                # func_<addr> identifiers refer to the lift's symbols: move them too
                t = re.sub(r"func_([0-9A-Fa-f]{8})", lambda m: "func_" + conv(re.match(r"[0-9A-Fa-f]{8}", m.group(1))), t)
                t = TOKEN.sub(conv, t)
                # 0xNNNNNNNN C literals (data tables, code pointers in headers)
                # a C suffix (u/U/l/L) after the digits is still the end of the
                # address: \b does not match between a digit and 'u'
                t = re.sub(r"0x([0-9A-Fa-f]{6,8})(?![0-9A-Fa-f])",
                           lambda m: "0x" + conv(re.match(r"[0-9A-Fa-f]{8}", m.group(1).upper().zfill(8))), t)
                if rel == "tools" and fn == "gen.py":
                    t = t.replace('PORT = {"000C1E50", "00EE7728", "00272E58"}',
                                  'PORT = {"000C1E50", "00EE55B8", "00272F58"}')
                outp = os.path.join(outdir, outname)
                if not (os.path.exists(outp) and open(outp, encoding="utf-8", errors="ignore").read() == t):
                    open(outp, "w", encoding="utf-8", newline="").write(t)
            else:
                shutil.copy2(sp, os.path.join(outdir, outname))
    # any native body that still holds an unresolved (changed or missing)
    # function address falls back to the lifted code
    dropped = []
    fndir = os.path.join(DST, "src", "fn")
    for fn in sorted(os.listdir(fndir)):
        t = open(os.path.join(fndir, fn), encoding="utf-8", errors="ignore").read()
        if any(k in t for k in unresolved):
            os.remove(os.path.join(fndir, fn))
            dropped.append(fn)
    # a body whose D3FN address is not a lifted function of the 102 lift
    # (its 1.01 function moved onto code the 102 lifter merged elsewhere)
    lh = os.path.join(ROOT, "recompiled_asia102", "ppu_recomp.h")
    if os.path.exists(lh):
        names = set(re.findall(r"func_([0-9A-F]{8})", open(lh, encoding="utf-8", errors="ignore").read()))
        for fn in sorted(os.listdir(fndir)):
            m = re.search(r"//\s*D3FN\s+([0-9A-Fa-f]{8})", open(os.path.join(fndir, fn), encoding="utf-8",
                                                                  errors="ignore").read(4096))
            if m and m.group(1).upper() not in names:
                os.remove(os.path.join(fndir, fn))
                dropped.append(fn + " (not in lift)")
    print("dropped (fallback to lift):", dropped)
    # Places where 102's own machine code changed beyond relocated addresses
    # (found by in-game bisection / check). Each entry: function start,
    # [(old text in the generated body, new text)].
    overrides = {
        "0097B188": [("vcall(M::r32(p + 0x460), 0x50C, -1)", "vcall(M::r32(p + 0x460), 0x508, -1)")],
    }
    for addr, edits in overrides.items():
        for fn in sorted(os.listdir(fndir)):
            if not fn.startswith(addr):
                continue
            p = os.path.join(fndir, fn)
            t = open(p, encoding="utf-8", errors="ignore").read()
            for a, b in edits:
                assert a in t, (fn, a)
                t = t.replace(a, b)
            open(p, "w", encoding="utf-8", newline="").write(t)
            print("override:", fn, len(edits), "edit(s)")
    # Bodies whose 102 behaviour still differs from the lift under
    # DOD3_DECOMP=check. They keep their hook (so the function is still
    # covered and counted) but run the lifted body until the port is fixed.
    fallback = {}
    if not os.environ.get("DOD3_DECOMP_LIGHT_ENV_NATIVE"):
        fallback = {
            "001BDF40": "102 check: state+0x440 differs (3D075590 vs 3C2580D1) in 4 of 112 calls",
            "001C3170": "102 check: same state+0x440 difference (likely light_env.h shared logic)",
        }
    for addr, why in fallback.items():
        for fn in sorted(os.listdir(fndir)):
            p = os.path.join(fndir, fn)
            t = open(p, encoding="utf-8", errors="ignore").read()
            if ("D3FN " + addr) not in t[:2000]:
                continue
            m = re.search(r"//\s*D3FN\s+" + addr + r"\s+(\w+)", t)
            if not m:
                continue
            name = m.group(1)
            head = "\n".join(l for l in t.splitlines() if l.startswith("// D3FN "))
            body = (head + "\n// Fallback to the lifted body: " + why + "\n"
                    '#include "cpu/decomp.h"\n#include "d3/gcm.h"\n'
                    "D3_LIFTED_DECL(" + addr + ");\n"
                    "template <class M> void d3_" + name + "(ppu_context* ctx)\n{\n"
                    "    D3_LIFTED(M, ctx, " + addr + ");\n}\n"
                    "template void d3_" + name + "<MemDirect>(ppu_context*);\n"
                    "template void d3_" + name + "<MemOverlay>(ppu_context*);\n")
            open(p, "w", encoding="utf-8", newline="").write(body)
            print("fallback body:", fn, "-", why)
    print(stats)
    print("unresolved %d distinct:" % len(unresolved))
    for k, v in sorted(unresolved.items(), key=lambda x: -1):
        print("  ", k, v)
    # .gitignore for the generated directory
    gi = os.path.join(DST, ".gitignore")
    if not os.path.exists(gi):
        open(gi, "w").write(open(os.path.join(SRC, ".gitignore")).read())
    print("wrote", DST)


if __name__ == "__main__":
    main()
