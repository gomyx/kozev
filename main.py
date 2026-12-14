"""kozev - lonlat order for geographic coordinates, in Python"""
import sys

def run(args: list[str]) -> int:
    print("kozev: lonlat-order ok", len(args))
    return 0

if __name__ == "__main__":
    raise SystemExit(run(sys.argv[1:]))
