import subprocess, tempfile, pathlib

cases = [
    "1 1 1 1 ON 10|Status: ON",
    "0 1 1 1 ON 10|Disconnected",
    "1 0 1 1 ON 10|Unauthorized",
    "1 1 1 1 ON 5001|Expired"
]
with tempfile.TemporaryDirectory() as folder:
    exe = pathlib.Path(folder) / "check"
    subprocess.run(["gcc", "-std=c11", "-Wall", "-Wextra", "-Werror", "-pedantic", "src/esp.c", "-o", exe], check=True)
    for case in cases:
        values, expected = case.split("|")
        run = subprocess.run([exe], input=values+"\n", text=True, capture_output=True, timeout=3)
        if expected not in run.stdout or run.returncode not in (0, 1):
            raise RuntimeError((values, run.stdout))
    print(len(cases), "checks passed")
