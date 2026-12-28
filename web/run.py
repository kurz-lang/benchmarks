"""The same shop in four languages, on Linux: first whether all give the same answers, then how many requests a second
they answer. Needs wrk, and the programs built as in .github/workflows/web.yml. python run.py [seconds] [rounds]"""
import json, os, re, statistics, subprocess, sys, time, urllib.error, urllib.request

SECONDS, ROUNDS = (int(x) for x in (sys.argv[1:] + ["5", "3"][len(sys.argv) - 1:]))
BASE = "http://127.0.0.1:8000"
PROGRAMS = {"Kurz": ["./shop_kurz"], "Go": ["./shop_go"], "Node": ["node", "shop.js"],
            "Python": ["python3", "-m", "uvicorn", "shop:app", "--port", "8000", "--no-access-log", "--log-level", "warning"]}
PATHS = {"hello": "/hello", "list": "/list", "page": "/page", "product": "/products/4321", "cheap": "/cheap?max=50", "order": "/orders"}
open("order.lua", "w").write('wrk.method = "POST"\nwrk.body = \'{"product_id": 7, "count": 2}\'\nwrk.headers["Content-Type"] = "application/json"\n')


def ask(path, body=None):
    request = urllib.request.Request(BASE + path, body and json.dumps(body).encode(), {"Content-Type": "application/json"} if body else {})
    try:
        with urllib.request.urlopen(request, timeout=5) as answer:
            text, kind, status = answer.read().decode(), answer.headers["Content-Type"], answer.status
    except urllib.error.HTTPError as problem:
        return problem.code
    return status, json.loads(text) if "json" in kind else text.replace("&#x27;", "&#39;").replace("&#34;", "&quot;")


def start(name, cores):
    program = subprocess.Popen(["taskset", "-c", cores] + PROGRAMS[name], stdout=subprocess.DEVNULL)
    for _ in range(200):
        try:
            ask("/hello")
            return program
        except OSError:
            time.sleep(0.05)
    sys.exit(f"{name} does not start")


def load(path):
    script = ["-s", "order.lua"] if path == "/orders" else []
    out = subprocess.run(["taskset", "-c", "2,3", "wrk", "-t2", "-c64", f"-d{SECONDS}s", "--latency"] + script + [BASE + path],
                         capture_output=True, text=True).stdout
    wrong = re.search(r"Non-2xx.*?(\d+)|Socket errors.*", out)
    units = {"us": 0.001, "ms": 1, "s": 1000}
    slow = re.search(r"99%\s+([\d.]+)(us|ms|s)", out)
    return float(re.search(r"Requests/sec:\s+([\d.]+)", out)[1]), float(slow[1]) * units[slow[2]], wrong and wrong[0]


for file in ("kurz.db", "go.db", "node.db", "python.db"):
    if os.path.exists(file):
        os.remove(file)
answers = {}
for name in PROGRAMS:
    program = start(name, "0")
    answers[name] = [ask(p) for k, p in PATHS.items() if k != "order"] + [ask("/orders", {"product_id": 3, "count": 4}),
                    ask("/orders", {"product_id": 3, "count": 0}), ask("/products/99999"), ask("/nothing")]
    program.kill(), program.wait()
for name, given in answers.items():
    for i, (one, two) in enumerate(zip(given, answers["Go"])):
        if one != two:
            sys.exit(f"{name} answers question {i} differently: {str(one)[:300]} and Go: {str(two)[:300]}")
print("All four give the same answers\n")

for cores, title in (("0", "One processor"), ("0,1", "Two processors")):
    speeds, delays, memory, problems = {}, {}, {}, []
    for turn in range(ROUNDS):
        names = list(PROGRAMS)
        for name in names[turn % 4:] + names[:turn % 4]:
            program = start(name, cores)
            load("/list")  # to warm up, for Node and its compiler
            for kind, path in PATHS.items():
                speed, slow, wrong = load(path)
                speeds.setdefault((name, kind), []).append(speed)
                delays.setdefault((name, kind), []).append(slow)
                if wrong:
                    problems.append(f"{name} {kind}: {wrong}")
            status = open(f"/proc/{program.pid}/status").read()
            memory.setdefault(name, []).append(int(re.search(r"VmHWM:\s+(\d+)", status)[1]) / 1024)
            program.kill(), program.wait()
    for what, values, form in (("Requests a second", speeds, "{:,.0f}"), ("The slowest 1 of 100, in milliseconds", delays, "{:.1f}")):
        print(f"### {title}: {what.lower()}\n\n| | {' | '.join(PATHS)} |\n|---|{'---:|' * len(PATHS)}")
        for name in PROGRAMS:
            print(f"| {name} | " + " | ".join(form.format(statistics.median(values[name, kind])) for kind in PATHS) + " |")
        print()
    print("Highest memory in MB:", ", ".join(f"{name} {statistics.median(m):.0f}" for name, m in memory.items()))
    print("Least and most:", {f"{n} {k}": f"{min(v):.0f}-{max(v):.0f}" for (n, k), v in speeds.items()})
    print("Problems:", problems or "none", "\n", flush=True)
