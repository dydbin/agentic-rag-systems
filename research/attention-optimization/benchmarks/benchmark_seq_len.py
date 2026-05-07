from __future__ import annotations

import subprocess
import sys


def main() -> None:
    seq_lengths = [128, 256, 512, 1024]
    for seq_len in seq_lengths:
        subprocess.run(
            [
                sys.executable,
                "benchmarks/benchmark_attention.py",
                "--seq-len",
                str(seq_len),
                "--runs",
                "5",
            ],
            check=True,
        )


if __name__ == "__main__":
    main()

