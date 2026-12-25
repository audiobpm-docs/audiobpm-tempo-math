#!/usr/bin/env python3
"""Calculate delay times (ms), LFO Hz, and pre-delay subdivisions from BPM."""
import argparse, json

def tempo_table(bpm: float) -> dict:
    quarter_ms = 60000.0 / bpm
    divs = {
        "1/1": 4.0, "1/2": 2.0, "1/4": 1.0, "1/4D": 1.5, "1/4T": 2.0 / 3.0,
        "1/8": 0.5, "1/8D": 0.75, "1/8T": 1.0 / 3.0, "1/16": 0.25, "1/16D": 0.375, "1/32": 0.125
    }
    return {
        "bpm": bpm,
        "subdivisions": {k: {"ms": round(quarter_ms * m, 2), "hz": round(1000.0 / (quarter_ms * m), 3)} for k, m in divs.items()}
    }

if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--bpm", type=float, default=120.0)
    a = ap.parse_args()
    print(json.dumps(tempo_table(a.bpm), indent=2))
