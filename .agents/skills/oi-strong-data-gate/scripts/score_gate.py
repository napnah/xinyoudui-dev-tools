#!/usr/bin/env python3
"""Score standard-I/O programs using a JSON manifest (optional legacy filenames).

Manifest fields: optional inputName/outputName, timeout, standardProgram, cases[{id, points, input,
answer}], programs[{name, executable, expectedScore, optional requiredSamples}]. Paths are relative to
the manifest file.
"""

import argparse
import contextlib
import json
import subprocess
import tempfile
import time
from pathlib import Path

MAX_TEST_FILE_BYTES = 128 * 1024 * 1024


def check_case_file_sizes(root, cases):
    """Reject oversized uncompressed inputs/answers before launching programs."""
    sizes = {}
    for case in cases:
        for field in ("input", "answer"):
            path = (root / case[field]).resolve()
            size = path.stat().st_size
            if size > MAX_TEST_FILE_BYTES:
                raise ValueError(f"{case['id']} {field} exceeds {MAX_TEST_FILE_BYTES} bytes: {path} ({size})")
            sizes[str(path)] = size
    if not sizes:
        raise ValueError("no test inputs/answers")
    largest = max(sizes, key=sizes.get)
    print(f"file size gate: PASS; files={len(sizes)}; largest={largest}; bytes={sizes[largest]}; limit={MAX_TEST_FILE_BYTES}")
    return sizes


def normalized(path: Path) -> bytes:
    return b" ".join(path.read_bytes().split())


def run_case(config, root, executable, case):
    with (tempfile.TemporaryDirectory(prefix="oi_gate_") if config.get("inputName") else contextlib.nullcontext(str(root))) as tmp:
        folder = Path(tmp)
        elapsed = float("inf")
        try:
            if config.get("inputName"):
                (folder / config["inputName"]).write_bytes((root / case["input"]).read_bytes())
                start = time.perf_counter()
                subprocess.run([str(executable)], cwd=folder, timeout=config["timeout"], check=True)
                elapsed = time.perf_counter() - start
                actual = normalized(folder / config["outputName"])
            else:
                with (root / case["input"]).open("rb") as source:
                    start = time.perf_counter()
                    result = subprocess.run([str(executable)], stdin=source, capture_output=True, cwd=folder, timeout=config["timeout"], check=True)
                    elapsed = time.perf_counter() - start
                actual = b" ".join(result.stdout.split())
            ok = actual == normalized(root / case["answer"])
        except (subprocess.SubprocessError, FileNotFoundError):
            ok = False
        return ok, elapsed


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("manifest", type=Path)
    args = parser.parse_args()
    manifest_path = args.manifest.resolve()
    root = manifest_path.parent
    config = json.loads(manifest_path.read_text(encoding="utf-8"))
    standard = config.get("standardProgram")
    if not standard or sum(p["name"] == standard for p in config["programs"]) != 1:
        raise ValueError("standardProgram must name exactly one program")
    if config["timeout"] <= 0:
        raise ValueError("timeout must be positive")
    if bool(config.get("inputName")) != bool(config.get("outputName")):
        raise ValueError("legacy I/O requires both inputName and outputName")
    known = {(root / x["input"]).resolve() for x in config["cases"]}
    folders = {path.parent for path in known}
    for folder in sorted(folders):
        for sample in sorted(folder.glob("sample*.in")):
            if sample.resolve() not in known:
                answer = sample.with_suffix(".ans")
                if not answer.exists():
                    raise ValueError(f"missing sample answer: {answer}")
                config["cases"].append({"id":sample.stem,"points":0,"input":str(sample),"answer":str(answer)})
    check_case_file_sizes(root, config["cases"])
    failed = False
    for program in config["programs"]:
        executable = (root / program["executable"]).resolve()
        score = 0
        passed = []
        measurements = []
        require_all_samples = program["expectedScore"] == sum(case["points"] for case in config["cases"])
        required_samples = set(program.get("requiredSamples", []))
        for case in config["cases"]:
            ok, elapsed = run_case(config, root, executable, case)
            measurements.append((case, elapsed))
            if ok:
                score += case["points"]
                passed.append(case["id"])
            elif program["name"] == standard or (case["points"] == 0 and (require_all_samples or case["id"] in required_samples)):
                failed = True
            print(f"  {case['id']}: {'AC' if ok else 'FAIL'}; {elapsed:.6f}s" + (" (unscored)" if case["points"] == 0 else ""))
        print(f"{program['name']}: {score} points; passed {passed}")
        if score != program["expectedScore"]:
            failed = True
        if program["name"] == standard:
            if not measurements:
                raise ValueError("standard program has no measurements")
            worst = max(elapsed for _, elapsed in measurements)
            for case, elapsed in list(measurements):
                if elapsed >= 0.9 * worst:
                    for repeat in range(2):
                        ok, extra = run_case(config, root, executable, case)
                        measurements.append((case, extra))
                        failed |= not ok
                        print(f"  standard repeat {repeat + 2}, {case['id']}: {'AC' if ok else 'FAIL'}; {extra:.6f}s")
            slowest, maximum = max(measurements, key=lambda item: item[1])
            margin_ok = config["timeout"] >= 4 * maximum
            ratio = config["timeout"] / maximum if maximum else float("inf")
            print(f"standard runtime margin: {'PASS' if margin_ok else 'FAIL'}; slowest={slowest['id']}; max={maximum:.6f}s; limit={config['timeout']}s; ratio={ratio:.3f}; required>=4")
            failed |= not margin_ok
    raise SystemExit(1 if failed else 0)


if __name__ == "__main__":
    main()
