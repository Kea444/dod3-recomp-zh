"""Generate the DOD3_EBOOT == 102 column of src/cpu/eboot.h from the 101 block.

  asia_gen_eboot.py            -> writes out/asia102/eboot_102_block.txt + report
Reads the 101 block, maps func_ names with asia_resolve and DOD3_A_* addresses
(code via asia_resolve, data via the data_map findings below).
"""
import os, re, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "tools"))
import asia_resolve as R  # noqa: E402

# tools/data_map.py 101 -> 102 (sites agree)
DATA = {
    0x008EDBCC: 0x008EDC5C, 0x01999164: 0x01999164, 0x01A0C2A0: 0x01A0C4A0,
    0x01991234: 0x01991234, 0x019AD000: 0x019AD000, 0x019AD480: 0x019AD680,
    0x019BF2F0: 0x019BF4F0, 0x0199B880: 0x0199B880, 0x019C81E8: 0x019C83E8,
    0x01A0C234: 0x01A0C434, 0x01A0C2BC: 0x01A0C4BC, 0x019C80EC: 0x019C82EC,
    0x019907CC: 0x019907CC, 0x019907D0: 0x019907D0, 0x0197FFA0: 0x0197FFA0,
    0x0197FF84: 0x0197FF84, 0x01639D0C: 0x0163758C, 0x01A12D8C: 0x01A12F8C,
    0x0173DCC8: 0x0173B530, 0x0173ADA0: 0x01738608, 0x016E8C34: 0x016E64B4,
    0x0197FFB4: 0x0197FFB4, 0x0197FFD4: 0x0197FFD4,
}
GC_SHIFT = (0xEE55B8 - 0xEE6538) & 0xFFFFFFFF  # 1.00 -> 1.02, 0xFFFFF080


def main():
    path = os.path.join(ROOT, "src", "cpu", "eboot.h")
    src = open(path, encoding="utf-8").read()
    head, rest = src.split("#if DOD3_EBOOT == 101", 1)
    block, tail = rest.split("\n#else", 1)
    block = "#elif DOD3_EBOOT == 102" + block
    r = R.Resolver()
    warn = []

    def map_func(m):
        name, suf = m.group(1), m.group(2) or ""
        a = int(name, 16)
        t, st, _, _ = r.resolve(a)
        if t is None:
            warn.append("func_%s: %s" % (name, st))
            return m.group(0)
        if st == "code-differs":
            warn.append("func_%s -> func_%08X: code differs" % (name, t))
        return "func_%08X%s" % (t, suf)

    block = re.sub(r"func_([0-9A-Fa-f]{8})(_lifted)?", map_func, block)
    block = block.replace('"1.01"', '"1.02"')

    def map_a_line(m):
        name, hexs, suf = m.group(1), m.group(2), m.group(3)
        a = int(hexs, 16)
        if a < 0x10000:
            return m.group(0)
        if a in DATA:
            t = DATA[a]
        else:
            t, st, _, _ = r.resolve(a)
            if t is None:
                warn.append("%s 0x%08X: not mapped (%s)" % (name, a, st))
                return m.group(0)
            if st == "code-differs":
                warn.append("%s 0x%08X -> 0x%08X: code differs" % (name, a, t))
        return "#define %s 0x%08Xu%s" % (name, t, suf)

    out_lines = []
    for line in block.splitlines():
        m = re.match(r"#define (DOD3_A_\w+)\s+(0x[0-9A-Fa-f]+)u?(.*)$", line)
        if m:
            line = map_a_line(m)
        if line.startswith("#define DOD3_GC_CODE_SHIFT"):
            line = "#define DOD3_GC_CODE_SHIFT             0x%08Xu" % GC_SHIFT
        out_lines.append(line)
    out = "\n".join(out_lines)

    outp = os.path.join(ROOT, "out", "asia102", "eboot_102_block.txt")
    open(outp, "w", encoding="utf-8").write(out + "\n")
    print("wrote", outp, "warnings", len(warn))
    for w in warn:
        print("  !", w)


if __name__ == "__main__":
    main()
