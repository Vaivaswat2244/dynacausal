#!/usr/bin/env python3
"""One table comparing a method across recording settings (scrape interval,
traffic level): AC@1 and MRR at fault time and without it, for all fault runs
and for impactful ones.

Each argument is LABEL=RESULTS_DIR. A results dir may be followed by
:SERVICES_FAULTS to keep only runs of the 5 D1 services with cpu, mem, delay
and loss, which is what the settings batches recorded; that is how batch A
is used as the 15 s / 1x reference row.

Usage: python scripts/setting_table.py 5s=results/live_ext/B_scrape5s \
           15s=results/live_ext/A:d1x4 30s=results/live_ext/B_scrape30s
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from src.live_report import full_report, load_method, fault_of, service_of  # noqa: E402

D1 = {"checkoutservice", "currencyservice", "emailservice",
      "productcatalogservice", "recommendationservice"}
FAULTS = {"cpu", "mem", "delay", "loss"}
# folder -> (vector key, windowed)
METHODS = {"dynacausal_causal": ("scores", True), "baro_inject_used": ("scores", False),
           "baro_cpd_used": ("scores", False)}


def f(v):
    return "n/a" if v is None else (f"{v:.4f}" if isinstance(v, float) else str(v))


rows = []
for arg in sys.argv[1:]:
    label, path = arg.split("=", 1)
    path, _, filt = path.partition(":")
    for meth, (vec, windowed) in METHODS.items():
        d = Path(path) / meth
        if not d.is_dir():
            continue
        recs = load_method(d)
        if filt == "d1x4":
            recs = [r for r in recs if service_of(r) in D1 and fault_of(r) in FAULTS]
        if not recs:  # method folder exists but nothing finished yet
            continue
        rep = full_report(recs, vec, windowed=windowed, scores_are_probabilities=windowed)
        for sub in ("all", "impactful"):
            acc = rep[sub]["accuracy"]
            # BARO given the fault time has no "without" number and the
            # change-point mode has no "at fault time" number.
            at = acc["at_fault_time"] if meth != "baro_cpd_used" else {}
            no = acc["no_fault_time"] if meth != "baro_inject_used" else {}
            rows.append([label, meth, sub, rep[sub]["n_fault_runs"], at.get("AC@1"), at.get("MRR"),
                         no.get("AC@1"), no.get("MRR")])
print("| setting | method | subset | n | AC@1 at fault | MRR at fault | AC@1 no fault time | MRR no fault time |")
print("|---|---|---|---|---|---|---|---|")
for r in rows:
    print("| " + " | ".join(f(x) for x in r) + " |")
