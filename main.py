"""mojun: compact log utility for latency p99 (python)"""
import sys

def run(args: list[str]) -> int:
    print("mojun: latency-p99 ok", len(args))
    return 0

if __name__ == "__main__":
    raise SystemExit(run(sys.argv[1:]))
