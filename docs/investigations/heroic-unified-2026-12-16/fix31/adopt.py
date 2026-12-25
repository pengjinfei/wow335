"""Take over a batch whose runner died while its worldservers live on (tmp_cleaner removed the read-only credentials at
midnight, lfull983). Runs the runner's own closing code: adopt.py <run_mNN.py> --plan ... --batch ... , go.sh's environment."""
import os, signal, subprocess, sys, textwrap, time

runner = sys.argv.pop(1)
source = open(runner).read()


def cut(start, end):
    assert source.count(start) == 1 and source.count(end) == 1, (start, end)
    return source[source.index(start):source.index(end)]


class Adopted:
    """Popen's poll/wait/terminate for a process that is not a child."""
    def __init__(self, pid, needle):
        self.pid, self.needle = pid, needle
        assert self.poll() is None, f"{pid} is not {needle}"

    def poll(self):  # the command as well: a pid may be taken again
        out = subprocess.run(["ps", "-o", "command=", "-p", str(self.pid)], capture_output=True, text=True).stdout
        return None if self.needle in out else 0

    def wait(self, timeout):
        end = time.monotonic() + timeout
        while self.poll() is None:
            if time.monotonic() > end:
                raise subprocess.TimeoutExpired(self.needle, timeout)
            time.sleep(1)
        return 0

    def terminate(self):
        if self.poll() is None:
            os.kill(self.pid, signal.SIGTERM)


setup = '''
    was = json.loads((OUT / "inputs.json").read_text())
    procs = json.loads((OUT / "owned-processes.json").read_text())
    runs = json.loads((OUT / "runs.json").read_text())
    assert was["plan"] == {str(n): d for n, d in PLAN.items()} and len(runs) == len(REALMS)
    assert not (OUT / "closure.json").exists()
    expected = was["sha256"]
    pmon_original = {int(n): v for n, v in was["original_pmon"].items()}
    logger = (OUT / "logger.txt").read_bytes()
    original = {n: (PRIVATE / f"{OUT.name}-realm{n}.conf").read_bytes() for n in REALMS}
    traced = {n: original[n] + b"\\n" + logger for n in REALMS}
    assert all(conf(n).read_bytes() == traced[n] for n in REALMS if not any(r["closed"] for r in runs if r["realm"] == n))
    pb_original = pb_run = PB.read_bytes()
    assert hashlib.sha256(pb_run).hexdigest() == was["playerbots_conf_sha256"]["run"]
    children = {n: (Adopted(procs["realms"][str(n)]["worldserver"], BINARY.name),
                    Adopted(procs["realms"][str(n)]["relay"], f"{OUT.name}-realm{n}.fifo")) for n in REALMS}
    caffeine = Adopted(procs["caffeinate"], "caffeinate -ims")
    began = (OUT / "inputs.json").stat().st_mtime
    save("adopted.json", dict(at=now(), runner=Path(__file__).name))
    print("ADOPTED", len(children), flush=True)
'''
helpers = cut("    def send(n, command):", "    try:\n        if shutil.which(\"caffeinate\")")
loop = cut("        last_report = 0\n", "def main():") if source.index("def main():") > source.index("        last_report = 0\n") \
    else source[source.index("        last_report = 0\n"):source.index('if __name__ == "__main__":')]
code = source[:source.index("def main():")] + "def main():\n" + setup + helpers + "    try:\n" + loop + "\nmain()\n"
exec(compile(code, runner, "exec"), {"__name__": "adopted", "__file__": os.path.abspath(runner), "Adopted": Adopted})
