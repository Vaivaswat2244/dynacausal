#!/usr/bin/env python3
"""Build the two trace-sampling settings of batch B from batch A recordings.

The cluster cannot sample traces itself (the services ignore the sampler
setting), so sampling was always going to be applied when traces are
exported. That makes a separate recording unnecessary: the same rule is
applied here to batch A runs. For every chosen run a new run folder is made
under <out>/B_sample<ratio>/ with
  traces.csv       spans of the traces kept at this ratio
  traces_full.csv  link to the original, unsampled traces
  metrics.csv, logs.csv   links to the originals (sampling does not touch them)
  run.json, inject_time.txt  copies (the impact flag was computed on full traces)

Usage: python scripts/sample_traces.py data/live/A data/live --ratios 0.1 0.01
"""
from __future__ import annotations

import argparse
import json
import os
import shutil
import sys
from pathlib import Path

import pandas as pd

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "phase2"))
from export_telemetry import keep_trace  # the rule the export uses

D1_SERVICES = ["checkoutservice", "currencyservice", "emailservice",
               "productcatalogservice", "recommendationservice"]
FAULTS = ["cpu", "mem", "delay", "loss"]


def sample_run(src: Path, dst: Path, ratio: float) -> tuple[int, int]:
    """Write the sampled copy of one run; returns (spans kept, spans total)."""
    dst.mkdir(parents=True, exist_ok=True)
    tr = pd.read_csv(src / "traces.csv", dtype={"traceID": str, "spanID": str, "parentSpanID": str})
    kept = tr[tr["traceID"].map(lambda t: keep_trace(t, ratio))]
    kept.to_csv(dst / "traces.csv", index=False)
    for name, target in (("traces_full.csv", "traces.csv"), ("metrics.csv", "metrics.csv"), ("logs.csv", "logs.csv")):
        link = dst / name
        if link.is_symlink() or link.exists():
            link.unlink()
        os.symlink((src / target).resolve(), link)
    for name in ("run.json", "inject_time.txt"):
        shutil.copy(src / name, dst / name)
    return len(kept), len(tr)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("batch_a"); ap.add_argument("out_root")
    ap.add_argument("--ratios", type=float, nargs="+", default=[0.1, 0.01])
    a = ap.parse_args()
    for ratio in a.ratios:
        out = Path(a.out_root) / f"B_sample{ratio:g}"
        kept = total = n = 0
        for svc in D1_SERVICES:
            for fault in FAULTS:
                for src in sorted((Path(a.batch_a) / f"{svc}_{fault}").glob("*/")):
                    k, t = sample_run(src, out / f"{svc}_{fault}" / src.name, ratio)
                    kept += k; total += t; n += 1
        (out / "settings.json").write_text(json.dumps(
            {"source": str(a.batch_a), "TRACE_SAMPLE_applied_on_laptop": ratio, "runs": n,
             "spans_kept": kept, "spans_total": total, "share_kept": kept / total}, indent=1))
        print(f"{out}: {n} runs, {kept} of {total} spans kept ({kept / total})")


if __name__ == "__main__":
    main()
