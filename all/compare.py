"""Every program of this repository that has versions in several languages, measured in one go.

Usage: python benchmark/all/compare.py build OUT        builds everything into the folder OUT, one at a time, and notes times and sizes
       python benchmark/all/compare.py measure OUT [ROUNDS [SLOW_ROUNDS]]     checks and measures it, in random order
       python benchmark/all/compare.py report OUT       the averages, as text

Languages that are not on PATH: RUSTC=... GO=... LUA=... OLD_KURZ=... (another Kurz to compare with, beside kurz.exe).
Memory needs Windows, tokens need tiktoken. Do nothing else on the computer meanwhile.
"""
import ctypes, json, os, random, shutil, subprocess, sys, time
from ctypes import wintypes
from math import exp, log
from pathlib import Path
from statistics import median

HERE = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(HERE / "projects"))
from compare import KURZ, without_comments

ENDINGS = {"c": "c", "rust": "rs", "go": "go", "js": "js", "python": "py", "lua": "lua", "kurz": "kurz"}
BUILT = ("c", "rust", "go", "kurz", "low", "old")
TOOLS = {"rust": os.environ.get("RUSTC", "rustc"), "go": os.environ.get("GO", "go"), "lua": os.environ.get("LUA", "lua")}
OLD = os.environ.get("OLD_KURZ")


def programs():
    """(set, task, language, author, source, expected or None, arguments)"""
    found = []
    for group in ("nine", "fresh_ten", "projects", "drawn"):
        for folder in sorted((HERE / group).iterdir()):
            if not (folder / "main.kurz").exists(): continue
            args = ["input.txt"] if (folder / "input.txt").exists() else []
            for lang, ending in ENDINGS.items():
                if (folder / f"main.{ending}").exists():
                    found.append((group, folder.name, lang, "", folder / f"main.{ending}", folder / "expected.txt", args))
            if (folder / "low.kurz").exists():
                found.append((group, folder.name, "low", "", folder / "low.kurz", folder / "expected.txt", args))
    for source in sorted((HERE / "speed").glob("*.kurz")):
        for lang in ("c", "js", "python", "kurz"):
            found.append(("speed", source.stem, lang, "", source.with_suffix("." + ENDINGS[lang]), None, []))
    for group in ("sealed_ten", "strange_ten"):
        for lang in ("kurz", "python", "rust"):
            for author in ("first", "second", "third"):
                for source in sorted((HERE / group / f"{lang}_{author}").glob("*." + ENDINGS[lang])):
                    if source.stem == "check": continue
                    found.append((group, source.stem, lang, author, source, HERE / group / "expected" / f"{source.stem}.txt", []))
    if OLD: found += [(g, t, "old", *rest) for g, t, lang, *rest in found if lang == "kurz"]
    return found


def key(p): return "-".join(x for x in p[:4] if x)


def move(source, target):
    for turn in range(40):  # a virus scanner can hold a new program for a moment
        try: return shutil.move(source, target)
        except PermissionError: time.sleep(0.25)
    shutil.move(source, target)


def build(out):
    out.mkdir(parents=True, exist_ok=True)
    try:
        import tiktoken
        count = lambda text: len(tiktoken.get_encoding("o200k_base").encode(text))
    except ImportError: count = lambda text: 0
    notes, wrong = {}, []
    for p in programs():
        group, task, lang, author, source = p[:5]
        text = without_comments(source.read_text(encoding="utf-8"), {"low": "kurz", "old": "kurz", "go": "js"}.get(lang, lang))
        note = notes[key(p)] = dict(tokens=count(text), lines=sum(1 for x in text.splitlines() if x.strip()))
        if lang not in BUILT: continue
        exe = out / (key(p) + ".exe")
        edition = "2024" if author else "2021"
        line = {"c": ["gcc", "-O2", "-s", "-o", exe, source, "-lm"],
                "rust": [TOOLS["rust"], "--edition", edition, "-C", "opt-level=2", "-C", "strip=symbols", "-o", exe, source],
                "go": [TOOLS["go"], "build", "-ldflags", "-s -w", "-o", exe, source],
                "old": [OLD, "build", source]}.get(lang, [str(KURZ), "build", source])
        start = time.perf_counter()
        done = subprocess.run([str(x) for x in line], capture_output=True, text=True, encoding="utf-8", errors="replace")
        note["build"] = time.perf_counter() - start
        if done.returncode:
            wrong.append(key(p)); print("NOT BUILT", key(p), (done.stdout + done.stderr)[-600:], flush=True); continue
        if lang in ("kurz", "low", "old"): move(source.with_suffix(".exe"), exe)
        note["kb"] = exe.stat().st_size / 1024
    (out / "notes.json").write_text(json.dumps(notes))
    print(len(notes), "programs,", len(wrong), "not built")


class Counters(ctypes.Structure):
    _fields_ = [("size", wintypes.DWORD), ("faults", wintypes.DWORD), ("peak", ctypes.c_size_t), ("others", ctypes.c_size_t * 7)]


def run(line, folder):
    start = time.perf_counter()
    process = subprocess.Popen(line, cwd=folder, stdout=subprocess.PIPE, stderr=subprocess.DEVNULL)
    shown = process.stdout.read(); process.wait()
    seconds = time.perf_counter() - start
    counters = Counters(); counters.size = ctypes.sizeof(counters)
    ctypes.windll.psapi.GetProcessMemoryInfo(int(process._handle), ctypes.byref(counters), counters.size)
    times = [wintypes.FILETIME() for _ in range(4)]
    ctypes.windll.kernel32.GetProcessTimes(int(process._handle), *map(ctypes.byref, times))
    cpu = sum(t.dwHighDateTime * 2**32 + t.dwLowDateTime for t in times[2:]) / 1e7
    return seconds, cpu, counters.peak / 2**20, shown.replace(b"\r", b""), process.returncode


def measure(out, rounds=9, slow_rounds=3):
    jobs, runs, wrong, first = [], {}, set(), {}
    for p in programs():
        group, task, lang, author, source, expected, args = p
        start = {"js": ["node", str(source)], "python": [sys.executable, str(source)], "lua": [TOOLS["lua"], str(source)]}
        exe = out / (key(p) + ".exe")
        if lang in BUILT and not exe.exists(): continue
        jobs.append((p, start.get(lang, [str(exe)]) + args))
    random.seed()
    for turn in range(rounds):
        random.shuffle(jobs)
        for p, line in jobs:
            if p[2] in ("python", "lua", "js") and turn >= slow_rounds: continue
            seconds, cpu, mb, shown, code = run(line, p[4].parent)
            want = p[5].read_bytes().replace(b"\r", b"") if p[5] else first.setdefault(p[:2], shown)
            if code or shown != want: wrong.add(key(p))
            runs.setdefault(key(p), []).append((seconds, cpu, mb))
        (out / "runs.json").write_text(json.dumps(dict(runs=runs, wrong=sorted(wrong))))
        print("round", turn + 1, time.strftime("%H:%M:%S"), "wrong:", sorted(wrong) or "none", flush=True)


def average(numbers): return exp(sum(map(log, numbers)) / len(numbers)) if numbers else float("nan")


def table(out):
    """{(set, task): {language: numbers}}, the authors of one language averaged"""
    notes = json.loads((out / "notes.json").read_text()); runs = json.loads((out / "runs.json").read_text())["runs"]
    parts = {}
    for p in programs():
        if key(p) not in runs: continue
        r = runs[key(p)]; n = notes[key(p)]
        parts.setdefault(p[:2], {}).setdefault(p[2], []).append(dict(ms=median(x[0] for x in r) * 1000, best=min(x[0] for x in r) * 1000,
            cpu=median(x[1] for x in r) * 1000, mb=max(x[2] for x in r), tokens=n["tokens"], lines=n["lines"], build=n.get("build"), kb=n.get("kb")))
    return {task: {lang: {k: (average([x[k] for x in xs]) if xs[0][k] else None) for k in xs[0]} for lang, xs in langs.items()} for task, langs in parts.items()}


def report(out):
    t = table(out)
    for (group, task), langs in t.items():
        print(f"{group:<12}{task:<16}" + " ".join(f"{l}={r['best']:.0f}/{r['ms']:.0f}ms,{r['mb']:.0f}MB,{r['tokens']:.0f}" for l, r in langs.items()))
    groups = list(dict.fromkeys(g for g, _ in t))
    for what in ("best", "ms", "mb", "tokens", "build", "kb"):
        print(f"\n{what}: Kurz against each language, over the programs that both have (below 1: Kurz needs less)")
        for other in ("c", "rust", "go", "js", "lua", "python", "low", "old"):
            cells = []
            for g in groups + ["all"]:
                r = [l["kurz"][what] / l[other][what] for (gg, _), l in t.items() if g in (gg, "all") and other in l and l[other][what]]
                cells.append(f"{g} {average(r):.2f} ({len(r)})" if r else f"{g} -")
            print(f"  {other:<7}" + "  ".join(cells))


if __name__ == "__main__":
    out = Path(sys.argv[2]).resolve()
    {"build": build, "measure": lambda o: measure(o, *map(int, sys.argv[3:])), "report": report}[sys.argv[1]](out)
