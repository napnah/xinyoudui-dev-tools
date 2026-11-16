#!/usr/bin/env python3
"""Differential tester; standard I/O by default, optional legacy filenames."""

import argparse
import os
import shlex
import subprocess
import tempfile
from pathlib import Path


def run(executable: Path, case: bytes, input_name: str, output_name: str, timeout: float) -> bytes:
    if not input_name and not output_name:
        result = subprocess.run([str(executable)], input=case, capture_output=True, check=True, timeout=timeout)
        return b" ".join(result.stdout.split())
    with tempfile.TemporaryDirectory(prefix="oi_stress_") as tmp:
        folder = Path(tmp)
        (folder / input_name).write_bytes(case)
        subprocess.run([str(executable)], cwd=folder, check=True, timeout=timeout)
        return b" ".join((folder / output_name).read_bytes().split())


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--generator", required=True, help="command containing {seed}")
    parser.add_argument("--program", action="append", required=True, type=Path)
    parser.add_argument("--input-name")
    parser.add_argument("--output-name")
    parser.add_argument("--rounds", type=int, default=1000)
    parser.add_argument("--start-seed", type=int, default=1)
    parser.add_argument("--timeout", type=float, default=3.0)
    parser.add_argument("--failure", type=Path, default=Path("stress_failure.in"))
    args = parser.parse_args()
    if bool(args.input_name) != bool(args.output_name):
        parser.error("legacy file I/O requires both --input-name and --output-name")
    for offset in range(args.rounds):
        seed = args.start_seed + offset
        command = shlex.split(args.generator.format(seed=seed), posix=(os.name != "nt"))
        case = subprocess.run(command, check=True, capture_output=True).stdout
        outputs = [run(p.resolve(), case, args.input_name, args.output_name, args.timeout) for p in args.program]
        if len(set(outputs)) != 1:
            args.failure.write_bytes(case)
            raise SystemExit(f"mismatch at seed {seed}; saved {args.failure}")
    print(f"passed {args.rounds} cases")


if __name__ == "__main__":
    main()

