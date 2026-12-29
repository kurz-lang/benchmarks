"""Nine programs that chance chose (draw.py) in seven ways: C, Rust, Go, JavaScript, Python, Kurz, and Kurz with unsafe:.

Usage: python benchmark/nine/compare.py [matrix tree ...]
Checks that all show the same, then measures one at a time, in random order: the middle time and the most memory of nine runs
(three of Python), tokens without comments, the time to build (the middle of three) and the size of the program. Rust and Go
that are not on PATH: RUSTC=... GO=... Memory needs Windows. Do nothing else on the computer meanwhile.
"""
import json
import os
import random
import shutil
import subprocess
import sys
import tempfile
import time
from pathlib import Path
from statistics import median

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "projects"))
from compare import EXE, KURZ, run, without_comments

ORDER = ["tournament", "anagrams", "calendar", "packing", "tree", "matrix", "breakout", "raycaster", "sprites"]
SOURCES = {"c": "main.c", "rust": "main.rs", "go": "main.go", "js": "main.js", "python": "main.py", "kurz": "main.kurz", "low": "low.kurz"}
RUSTC, GO = os.environ.get("RUSTC", "rustc"), os.environ.get("GO", "go")
build = Path(tempfile.mkdtemp())


def move(source, target):
    # A virus scanner can hold a new program for a moment
    for turn in range(20):
        try: return shutil.move(source, target)
        except PermissionError: time.sleep(0.5)
    shutil.move(source, target)


def make(folder, lang):
    source, program = folder / SOURCES[lang], build / f"{folder.name}-{lang}{EXE}"
    if lang in ("js", "python"): return [shutil.which("node") if lang == "js" else sys.executable, source.name], 0, 0
    line = {
        "c": ["gcc", "-O2", "-s", "-o", program, source, "-lm"],
        "rust": [RUSTC, "--edition", "2021", "-C", "opt-level=2", "-C", "strip=symbols", "-o", program, source],
        "go": [GO, "build", "-ldflags", "-s -w", "-o", program, source],
    }.get(lang, [KURZ, "build", source])
    times = []
    for turn in range(3):
        start = time.perf_counter()
        subprocess.run(line, check=True, stdout=subprocess.DEVNULL)
        times.append(time.perf_counter() - start)
        if lang in ("kurz", "low"): move(source.with_suffix(EXE), program)
    return [str(program)], median(times), program.stat().st_size / 1024


try:
    import tiktoken
    count = lambda text: len(tiktoken.get_encoding("o200k_base").encode(text))
except ImportError:
    count = lambda text: 0

results = {}
jobs = []
for name in sys.argv[1:] or ORDER:
    for lang, source in SOURCES.items():
        if not (HERE / name / source).exists(): continue
        line, seconds, size = make(HERE / name, lang)
        text = without_comments((HERE / name / source).read_text(encoding="utf-8"), "kurz" if lang == "low" else "js" if lang == "go" else lang)
        results[name, lang] = dict(tokens=count(text), build=seconds, kb=size, times=[], mb=[])
        jobs.append((name, lang, line))
for turn in range(9):
    random.shuffle(jobs)
    for name, lang, line in jobs:
        if lang == "python" and turn >= 3: continue
        seconds, memory = run(line, HERE / name)[:2]
        results[name, lang]["times"].append(seconds)
        results[name, lang]["mb"].append(memory)
for (name, lang), r in results.items():
    r.update(ms=median(r["times"]) * 1000, least=min(r["times"]) * 1000, most=max(r["times"]) * 1000, mb=max(r["mb"]))
    print(f"{name:<11}{lang:<7}{r['ms']:>9.1f} ms ({r['least']:.0f} to {r['most']:.0f}){r['mb']:>8.1f} MB{r['tokens']:>7} tokens{r['build']:>7.2f} s to build{r['kb']:>7.0f} KB")
Path(sys.argv[0]).with_name("results.json").write_text(json.dumps([dict(r, name=n, lang=l) for (n, l), r in results.items()], indent=1))
shutil.rmtree(build)
