# Phase 2 extended: live-cluster results

Numbers are stated as measured, shown to 4 decimals; unrounded values are in
each method's `report.json`. One run out of n moves a share by 1/n (D1 test:
n=30, one case = 0.033). Every table appears twice: all fault runs, and only
the runs the impact check flagged as reaching the user.

Methods: `dynacausal_<scaling>` is the Phase 1 model (D1 test AC@1 0.833,
MRR 0.887, n=30) with that input scaling; `baro_inject` is BARO told the
fault time; `baro_cpd` is BARO with its own change point detection;
`metric_jump` and `error_count` are the two simple baselines, computed on
the `dynacausal_causal` windows.

## Step 0.5: the first 23 runs, re-evaluated with the fixed pipeline

Runs recorded 17 Nov 2026: 5 services x 4 faults x 1 rep, 600 s runs with a
180 s fault, plus 3 no-fault runs. Changes since the 17 Nov numbers: latency
features from traces, causal scaling, impact flag, BARO, Avg@5.

Notes for reading the tables:
- `causal` skips the first 8 windows of each run (less than 120 s of
  history): 184 of 507 windows. With faults starting at 198 to 299 s and a
  300 s window, no window ends before the fault under causal scaling, so
  the pre-fault column is empty for these runs.
- `causal_raw` is causal scaling without clipping to 0..1, shown once.
- BARO's change point detection ran on all 72 metric columns (metrics.csv
  has no latency or error columns, which the package would otherwise
  select) and took a median 428 s per run on one core.
- The false-alarm thresholds apply to model scores only.

Runs: 20 fault runs, of which 11 impactful; 3 no-fault runs.

#### Subset: all fault runs (n=20)

**1. Accuracy at fault time (window starting at inject)**

| method | AC@1 | AC@3 | AC@5 | Avg@5 | MRR | n |
|---|---|---|---|---|---|---|
| baro_inject | 0.2000 | 0.7500 | 0.9500 | 0.6700 | 0.4954 | 20 |
| dynacausal_causal | 0.4000 | 0.6500 | 0.7500 | 0.6300 | 0.5748 | 20 |
| dynacausal_causal_raw | 0.2500 | 0.6500 | 0.7500 | 0.5600 | 0.4679 | 20 |
| dynacausal_d1train | 0.0500 | 0.1500 | 0.3500 | 0.1700 | 0.2157 | 20 |
| dynacausal_percase | 0.4000 | 0.4500 | 0.6500 | 0.4800 | 0.4997 | 20 |
| metric_jump | 0.0000 | 0.1500 | 0.1500 | 0.1100 | 0.1509 | 20 |
| error_count | 0.1000 | 0.6000 | 0.6000 | 0.5000 | 0.3833 | 20 |

**2. Accuracy without fault time (method's own choice of when)**

| method | AC@1 | AC@3 | AC@5 | Avg@5 | MRR | n |
|---|---|---|---|---|---|---|
| baro_cpd | 0.2000 | 0.7000 | 0.9000 | 0.6400 | 0.4772 | 20 |
| dynacausal_causal | 0.5000 | 0.6500 | 0.7500 | 0.6500 | 0.6368 | 20 |
| dynacausal_causal_raw | 0.3000 | 0.6500 | 0.9000 | 0.6500 | 0.5329 | 20 |
| dynacausal_d1train | 0.1500 | 0.2000 | 0.5000 | 0.2800 | 0.3044 | 20 |
| dynacausal_percase | 0.3000 | 0.5000 | 0.5500 | 0.4500 | 0.4520 | 20 |
| metric_jump | 0.0500 | 0.1500 | 0.2500 | 0.1400 | 0.1864 | 20 |
| error_count | 0.1000 | 0.6000 | 0.6000 | 0.5000 | 0.3833 | 20 |

**3. Time to diagnosis**

| method | median s (diagnosed runs) | diagnosed | never within fault | share never | n |
|---|---|---|---|---|---|
| dynacausal_causal | 0 | 9 | 11 | 0.5500 | 20 |
| dynacausal_causal_raw | 15 | 11 | 9 | 0.4500 | 20 |
| dynacausal_d1train | 7.5000 | 2 | 18 | 0.9000 | 20 |
| dynacausal_percase | 0 | 9 | 11 | 0.5500 | 20 |
| metric_jump | n/a | 0 | 20 | 1.0000 | 20 |
| error_count | 0.0000 | 2 | 18 | 0.9000 | 20 |

**4. Share of windows with top score above threshold**

| method | threshold | no-fault runs | n win | pre-fault | n win | during fault | n win |
|---|---|---|---|---|---|---|---|
| dynacausal_causal | 0.5 | 0.4762 | 42 | n/a | 0 | 0.5684 | 95 |
| dynacausal_causal | 0.7 | 0.3571 | 42 | n/a | 0 | 0.4842 | 95 |
| dynacausal_causal | 0.9 | 0.2619 | 42 | n/a | 0 | 0.4105 | 95 |
| dynacausal_causal_raw | 0.5 | 0.8810 | 42 | n/a | 0 | 0.7474 | 95 |
| dynacausal_causal_raw | 0.7 | 0.8810 | 42 | n/a | 0 | 0.7158 | 95 |
| dynacausal_causal_raw | 0.9 | 0.8333 | 42 | n/a | 0 | 0.6632 | 95 |
| dynacausal_d1train | 0.5 | 1.0000 | 66 | 1.0000 | 6 | 1.0000 | 95 |
| dynacausal_d1train | 0.7 | 1.0000 | 66 | 1.0000 | 6 | 0.8421 | 95 |
| dynacausal_d1train | 0.9 | 0.0000 | 66 | 0.0000 | 6 | 0.0000 | 95 |
| dynacausal_percase | 0.5 | 0.3939 | 66 | 0.0000 | 6 | 0.4000 | 95 |
| dynacausal_percase | 0.7 | 0.3333 | 66 | 0.0000 | 6 | 0.3579 | 95 |
| dynacausal_percase | 0.9 | 0.1818 | 66 | 0.0000 | 6 | 0.2421 | 95 |

**5a. Per fault type** (at = at fault time, free = without fault time; baro_inject has only at, baro_cpd only free, the other side counts every run as last)

| method | group | n | at AC@1 | at AC@3 | at AC@5 | at MRR | free AC@1 | free AC@3 | free AC@5 | free MRR |
|---|---|---|---|---|---|---|---|---|---|---|
| baro_cpd | cpu | 5 | 0.0000 | 0.0000 | 0.0000 | 0.0833 | 0.4000 | 0.8000 | 1.0000 | 0.6167 |
| baro_cpd | delay | 5 | 0.0000 | 0.0000 | 0.0000 | 0.0833 | 0.0000 | 0.8000 | 0.8000 | 0.3556 |
| baro_cpd | loss | 5 | 0.0000 | 0.0000 | 0.0000 | 0.0833 | 0.2000 | 0.4000 | 0.8000 | 0.4200 |
| baro_cpd | mem | 5 | 0.0000 | 0.0000 | 0.0000 | 0.0833 | 0.2000 | 0.8000 | 1.0000 | 0.5167 |
| baro_inject | cpu | 5 | 0.4000 | 0.8000 | 1.0000 | 0.6167 | 0.0000 | 0.0000 | 0.0000 | 0.0833 |
| baro_inject | delay | 5 | 0.2000 | 0.8000 | 1.0000 | 0.4833 | 0.0000 | 0.0000 | 0.0000 | 0.0833 |
| baro_inject | loss | 5 | 0.2000 | 0.6000 | 0.8000 | 0.4650 | 0.0000 | 0.0000 | 0.0000 | 0.0833 |
| baro_inject | mem | 5 | 0.0000 | 0.8000 | 1.0000 | 0.4167 | 0.0000 | 0.0000 | 0.0000 | 0.0833 |
| dynacausal_causal | cpu | 5 | 1.0000 | 1.0000 | 1.0000 | 1.0000 | 1.0000 | 1.0000 | 1.0000 | 1.0000 |
| dynacausal_causal | delay | 5 | 0.2000 | 1.0000 | 1.0000 | 0.6000 | 0.6000 | 0.8000 | 1.0000 | 0.7400 |
| dynacausal_causal | loss | 5 | 0.2000 | 0.4000 | 0.6000 | 0.3786 | 0.2000 | 0.4000 | 0.4000 | 0.3952 |
| dynacausal_causal | mem | 5 | 0.2000 | 0.2000 | 0.4000 | 0.3208 | 0.2000 | 0.4000 | 0.6000 | 0.4119 |
| dynacausal_causal_raw | cpu | 5 | 0.4000 | 0.8000 | 0.8000 | 0.5619 | 0.8000 | 0.8000 | 1.0000 | 0.8500 |
| dynacausal_causal_raw | delay | 5 | 0.2000 | 0.6000 | 1.0000 | 0.4333 | 0.4000 | 0.8000 | 0.8000 | 0.5583 |
| dynacausal_causal_raw | loss | 5 | 0.4000 | 0.8000 | 0.8000 | 0.5917 | 0.0000 | 0.6000 | 1.0000 | 0.3900 |
| dynacausal_causal_raw | mem | 5 | 0.0000 | 0.4000 | 0.4000 | 0.2848 | 0.0000 | 0.4000 | 0.8000 | 0.3333 |
| dynacausal_d1train | cpu | 5 | 0.2000 | 0.2000 | 0.6000 | 0.3519 | 0.2000 | 0.2000 | 0.6000 | 0.3519 |
| dynacausal_d1train | delay | 5 | 0.0000 | 0.0000 | 0.0000 | 0.1313 | 0.0000 | 0.2000 | 0.6000 | 0.2011 |
| dynacausal_d1train | loss | 5 | 0.0000 | 0.2000 | 0.4000 | 0.1925 | 0.2000 | 0.2000 | 0.4000 | 0.3278 |
| dynacausal_d1train | mem | 5 | 0.0000 | 0.2000 | 0.4000 | 0.1872 | 0.2000 | 0.2000 | 0.4000 | 0.3369 |
| dynacausal_percase | cpu | 5 | 1.0000 | 1.0000 | 1.0000 | 1.0000 | 1.0000 | 1.0000 | 1.0000 | 1.0000 |
| dynacausal_percase | delay | 5 | 0.2000 | 0.4000 | 0.8000 | 0.3667 | 0.0000 | 0.2000 | 0.2000 | 0.2139 |
| dynacausal_percase | loss | 5 | 0.4000 | 0.4000 | 0.4000 | 0.4756 | 0.2000 | 0.4000 | 0.4000 | 0.3700 |
| dynacausal_percase | mem | 5 | 0.0000 | 0.0000 | 0.4000 | 0.1567 | 0.0000 | 0.4000 | 0.6000 | 0.2241 |
| metric_jump | cpu | 5 | 0.0000 | 0.0000 | 0.0000 | 0.0867 | 0.0000 | 0.0000 | 0.2000 | 0.1186 |
| metric_jump | delay | 5 | 0.0000 | 0.0000 | 0.0000 | 0.1071 | 0.0000 | 0.2000 | 0.2000 | 0.1786 |
| metric_jump | loss | 5 | 0.0000 | 0.2000 | 0.2000 | 0.1841 | 0.0000 | 0.0000 | 0.2000 | 0.1186 |
| metric_jump | mem | 5 | 0.0000 | 0.4000 | 0.4000 | 0.2256 | 0.2000 | 0.4000 | 0.4000 | 0.3298 |
| error_count | cpu | 5 | 0.0000 | 0.0000 | 0.0000 | 0.0833 | 0.0000 | 0.0000 | 0.0000 | 0.0833 |
| error_count | delay | 5 | 0.0000 | 1.0000 | 1.0000 | 0.5000 | 0.0000 | 1.0000 | 1.0000 | 0.5000 |
| error_count | loss | 5 | 0.2000 | 0.6000 | 0.6000 | 0.4333 | 0.2000 | 0.6000 | 0.6000 | 0.4333 |
| error_count | mem | 5 | 0.2000 | 0.8000 | 0.8000 | 0.5167 | 0.2000 | 0.8000 | 0.8000 | 0.5167 |

**5b. Per service** (at = at fault time, free = without fault time; baro_inject has only at, baro_cpd only free, the other side counts every run as last)

| method | group | n | at AC@1 | at AC@3 | at AC@5 | at MRR | free AC@1 | free AC@3 | free AC@5 | free MRR |
|---|---|---|---|---|---|---|---|---|---|---|
| baro_cpd | checkoutservice | 4 | 0.0000 | 0.0000 | 0.0000 | 0.0833 | 0.2500 | 0.7500 | 1.0000 | 0.5208 |
| baro_cpd | currencyservice | 4 | 0.0000 | 0.0000 | 0.0000 | 0.0833 | 0.0000 | 0.7500 | 0.7500 | 0.4000 |
| baro_cpd | emailservice | 4 | 0.0000 | 0.0000 | 0.0000 | 0.0833 | 0.7500 | 1.0000 | 1.0000 | 0.8750 |
| baro_cpd | productcatalogservice | 4 | 0.0000 | 0.0000 | 0.0000 | 0.0833 | 0.0000 | 0.5000 | 0.7500 | 0.2569 |
| baro_cpd | recommendationservice | 4 | 0.0000 | 0.0000 | 0.0000 | 0.0833 | 0.0000 | 0.5000 | 1.0000 | 0.3333 |
| baro_inject | checkoutservice | 4 | 0.2500 | 0.7500 | 1.0000 | 0.5208 | 0.0000 | 0.0000 | 0.0000 | 0.0833 |
| baro_inject | currencyservice | 4 | 0.0000 | 0.7500 | 0.7500 | 0.4062 | 0.0000 | 0.0000 | 0.0000 | 0.0833 |
| baro_inject | emailservice | 4 | 0.7500 | 1.0000 | 1.0000 | 0.8750 | 0.0000 | 0.0000 | 0.0000 | 0.0833 |
| baro_inject | productcatalogservice | 4 | 0.0000 | 0.7500 | 1.0000 | 0.3542 | 0.0000 | 0.0000 | 0.0000 | 0.0833 |
| baro_inject | recommendationservice | 4 | 0.0000 | 0.5000 | 1.0000 | 0.3208 | 0.0000 | 0.0000 | 0.0000 | 0.0833 |
| dynacausal_causal | checkoutservice | 4 | 0.5000 | 0.7500 | 1.0000 | 0.6875 | 0.2500 | 0.5000 | 0.7500 | 0.4792 |
| dynacausal_causal | currencyservice | 4 | 0.7500 | 1.0000 | 1.0000 | 0.8333 | 0.5000 | 0.7500 | 0.7500 | 0.6667 |
| dynacausal_causal | emailservice | 4 | 0.2500 | 0.5000 | 0.5000 | 0.4357 | 0.5000 | 0.5000 | 0.7500 | 0.5857 |
| dynacausal_causal | productcatalogservice | 4 | 0.2500 | 0.5000 | 0.7500 | 0.4653 | 0.5000 | 0.7500 | 0.7500 | 0.6667 |
| dynacausal_causal | recommendationservice | 4 | 0.2500 | 0.5000 | 0.5000 | 0.4524 | 0.7500 | 0.7500 | 0.7500 | 0.7857 |
| dynacausal_causal_raw | checkoutservice | 4 | 0.2500 | 0.5000 | 0.7500 | 0.4792 | 0.2500 | 0.7500 | 0.7500 | 0.5000 |
| dynacausal_causal_raw | currencyservice | 4 | 0.5000 | 1.0000 | 1.0000 | 0.7083 | 0.5000 | 0.7500 | 1.0000 | 0.6875 |
| dynacausal_causal_raw | emailservice | 4 | 0.5000 | 0.7500 | 0.7500 | 0.6250 | 0.2500 | 0.7500 | 1.0000 | 0.5208 |
| dynacausal_causal_raw | productcatalogservice | 4 | 0.0000 | 0.7500 | 0.7500 | 0.2727 | 0.0000 | 0.0000 | 0.7500 | 0.2062 |
| dynacausal_causal_raw | recommendationservice | 4 | 0.0000 | 0.2500 | 0.5000 | 0.2545 | 0.5000 | 1.0000 | 1.0000 | 0.7500 |
| dynacausal_d1train | checkoutservice | 4 | 0.0000 | 0.0000 | 0.2500 | 0.1437 | 0.0000 | 0.0000 | 0.5000 | 0.1590 |
| dynacausal_d1train | currencyservice | 4 | 0.0000 | 0.0000 | 0.7500 | 0.2107 | 0.0000 | 0.0000 | 1.0000 | 0.2500 |
| dynacausal_d1train | emailservice | 4 | 0.0000 | 0.0000 | 0.0000 | 0.1270 | 0.0000 | 0.0000 | 0.0000 | 0.1409 |
| dynacausal_d1train | productcatalogservice | 4 | 0.2500 | 0.7500 | 0.7500 | 0.4583 | 0.7500 | 1.0000 | 1.0000 | 0.8333 |
| dynacausal_d1train | recommendationservice | 4 | 0.0000 | 0.0000 | 0.0000 | 0.1389 | 0.0000 | 0.0000 | 0.0000 | 0.1389 |
| dynacausal_percase | checkoutservice | 4 | 0.5000 | 0.7500 | 1.0000 | 0.6458 | 0.2500 | 0.7500 | 0.7500 | 0.5000 |
| dynacausal_percase | currencyservice | 4 | 0.7500 | 0.7500 | 0.7500 | 0.7812 | 0.2500 | 0.5000 | 0.7500 | 0.4562 |
| dynacausal_percase | emailservice | 4 | 0.2500 | 0.2500 | 0.5000 | 0.3458 | 0.2500 | 0.2500 | 0.2500 | 0.3444 |
| dynacausal_percase | productcatalogservice | 4 | 0.2500 | 0.2500 | 0.5000 | 0.3729 | 0.2500 | 0.2500 | 0.2500 | 0.3447 |
| dynacausal_percase | recommendationservice | 4 | 0.2500 | 0.2500 | 0.5000 | 0.3528 | 0.5000 | 0.7500 | 0.7500 | 0.6146 |
| metric_jump | checkoutservice | 4 | 0.0000 | 0.2500 | 0.2500 | 0.1944 | 0.2500 | 0.2500 | 0.2500 | 0.3213 |
| metric_jump | currencyservice | 4 | 0.0000 | 0.0000 | 0.0000 | 0.1042 | 0.0000 | 0.0000 | 0.0000 | 0.0958 |
| metric_jump | emailservice | 4 | 0.0000 | 0.0000 | 0.0000 | 0.0972 | 0.0000 | 0.0000 | 0.0000 | 0.0941 |
| metric_jump | productcatalogservice | 4 | 0.0000 | 0.2500 | 0.2500 | 0.1649 | 0.0000 | 0.5000 | 0.5000 | 0.2668 |
| metric_jump | recommendationservice | 4 | 0.0000 | 0.2500 | 0.2500 | 0.1936 | 0.0000 | 0.0000 | 0.5000 | 0.1540 |
| error_count | checkoutservice | 4 | 0.5000 | 0.7500 | 0.7500 | 0.6458 | 0.5000 | 0.7500 | 0.7500 | 0.6458 |
| error_count | currencyservice | 4 | 0.0000 | 0.5000 | 0.5000 | 0.2917 | 0.0000 | 0.5000 | 0.5000 | 0.2917 |
| error_count | emailservice | 4 | 0.0000 | 0.5000 | 0.5000 | 0.2917 | 0.0000 | 0.5000 | 0.5000 | 0.2917 |
| error_count | productcatalogservice | 4 | 0.0000 | 0.7500 | 0.7500 | 0.3958 | 0.0000 | 0.7500 | 0.7500 | 0.3958 |
| error_count | recommendationservice | 4 | 0.0000 | 0.5000 | 0.5000 | 0.2917 | 0.0000 | 0.5000 | 0.5000 | 0.2917 |

#### Subset: impactful fault runs (n=11)

**1. Accuracy at fault time (window starting at inject)**

| method | AC@1 | AC@3 | AC@5 | Avg@5 | MRR | n |
|---|---|---|---|---|---|---|
| baro_inject | 0.0000 | 0.6364 | 0.9091 | 0.5455 | 0.3477 | 11 |
| dynacausal_causal | 0.4545 | 0.7273 | 0.8182 | 0.6909 | 0.6237 | 11 |
| dynacausal_causal_raw | 0.1818 | 0.6364 | 0.7273 | 0.5091 | 0.4038 | 11 |
| dynacausal_d1train | 0.0909 | 0.2727 | 0.5455 | 0.2909 | 0.2786 | 11 |
| dynacausal_percase | 0.4545 | 0.4545 | 0.5455 | 0.4727 | 0.5298 | 11 |
| metric_jump | 0.0000 | 0.1818 | 0.1818 | 0.1273 | 0.1591 | 11 |
| error_count | 0.0000 | 0.6364 | 0.6364 | 0.5091 | 0.3485 | 11 |

**2. Accuracy without fault time (method's own choice of when)**

| method | AC@1 | AC@3 | AC@5 | Avg@5 | MRR | n |
|---|---|---|---|---|---|---|
| baro_cpd | 0.0000 | 0.5455 | 0.8182 | 0.4909 | 0.3146 | 11 |
| dynacausal_causal | 0.6364 | 0.8182 | 0.8182 | 0.7818 | 0.7576 | 11 |
| dynacausal_causal_raw | 0.3636 | 0.5455 | 0.9091 | 0.6364 | 0.5523 | 11 |
| dynacausal_d1train | 0.2727 | 0.3636 | 0.7273 | 0.4727 | 0.4293 | 11 |
| dynacausal_percase | 0.3636 | 0.4545 | 0.5455 | 0.4545 | 0.4845 | 11 |
| metric_jump | 0.0000 | 0.1818 | 0.3636 | 0.1636 | 0.1765 | 11 |
| error_count | 0.0000 | 0.6364 | 0.6364 | 0.5091 | 0.3485 | 11 |

**3. Time to diagnosis**

| method | median s (diagnosed runs) | diagnosed | never within fault | share never | n |
|---|---|---|---|---|---|
| dynacausal_causal | 0 | 5 | 6 | 0.5455 | 11 |
| dynacausal_causal_raw | 15 | 7 | 4 | 0.3636 | 11 |
| dynacausal_d1train | 7.5000 | 2 | 9 | 0.8182 | 11 |
| dynacausal_percase | 0 | 5 | 6 | 0.5455 | 11 |
| metric_jump | n/a | 0 | 11 | 1.0000 | 11 |
| error_count | n/a | 0 | 11 | 1.0000 | 11 |

**4. Share of windows with top score above threshold**

| method | threshold | no-fault runs | n win | pre-fault | n win | during fault | n win |
|---|---|---|---|---|---|---|---|
| dynacausal_causal | 0.5 | 0.4762 | 42 | n/a | 0 | 0.5577 | 52 |
| dynacausal_causal | 0.7 | 0.3571 | 42 | n/a | 0 | 0.4423 | 52 |
| dynacausal_causal | 0.9 | 0.2619 | 42 | n/a | 0 | 0.3077 | 52 |
| dynacausal_causal_raw | 0.5 | 0.8810 | 42 | n/a | 0 | 0.7115 | 52 |
| dynacausal_causal_raw | 0.7 | 0.8810 | 42 | n/a | 0 | 0.6731 | 52 |
| dynacausal_causal_raw | 0.9 | 0.8333 | 42 | n/a | 0 | 0.6154 | 52 |
| dynacausal_d1train | 0.5 | 1.0000 | 66 | 1.0000 | 3 | 1.0000 | 52 |
| dynacausal_d1train | 0.7 | 1.0000 | 66 | 1.0000 | 3 | 0.8077 | 52 |
| dynacausal_d1train | 0.9 | 0.0000 | 66 | 0.0000 | 3 | 0.0000 | 52 |
| dynacausal_percase | 0.5 | 0.3939 | 66 | 0.0000 | 3 | 0.4038 | 52 |
| dynacausal_percase | 0.7 | 0.3333 | 66 | 0.0000 | 3 | 0.3654 | 52 |
| dynacausal_percase | 0.9 | 0.1818 | 66 | 0.0000 | 3 | 0.2308 | 52 |

**5a. Per fault type** (at = at fault time, free = without fault time; baro_inject has only at, baro_cpd only free, the other side counts every run as last)

| method | group | n | at AC@1 | at AC@3 | at AC@5 | at MRR | free AC@1 | free AC@3 | free AC@5 | free MRR |
|---|---|---|---|---|---|---|---|---|---|---|
| baro_cpd | cpu | 3 | 0.0000 | 0.0000 | 0.0000 | 0.0833 | 0.0000 | 0.6667 | 1.0000 | 0.3611 |
| baro_cpd | delay | 3 | 0.0000 | 0.0000 | 0.0000 | 0.0833 | 0.0000 | 0.6667 | 0.6667 | 0.3148 |
| baro_cpd | loss | 3 | 0.0000 | 0.0000 | 0.0000 | 0.0833 | 0.0000 | 0.0000 | 0.6667 | 0.2000 |
| baro_cpd | mem | 2 | 0.0000 | 0.0000 | 0.0000 | 0.0833 | 0.0000 | 1.0000 | 1.0000 | 0.4167 |
| baro_inject | cpu | 3 | 0.0000 | 0.6667 | 1.0000 | 0.3611 | 0.0000 | 0.0000 | 0.0000 | 0.0833 |
| baro_inject | delay | 3 | 0.0000 | 0.6667 | 1.0000 | 0.3611 | 0.0000 | 0.0000 | 0.0000 | 0.0833 |
| baro_inject | loss | 3 | 0.0000 | 0.3333 | 0.6667 | 0.2750 | 0.0000 | 0.0000 | 0.0000 | 0.0833 |
| baro_inject | mem | 2 | 0.0000 | 1.0000 | 1.0000 | 0.4167 | 0.0000 | 0.0000 | 0.0000 | 0.0833 |
| dynacausal_causal | cpu | 3 | 1.0000 | 1.0000 | 1.0000 | 1.0000 | 1.0000 | 1.0000 | 1.0000 | 1.0000 |
| dynacausal_causal | delay | 3 | 0.3333 | 1.0000 | 1.0000 | 0.6667 | 1.0000 | 1.0000 | 1.0000 | 1.0000 |
| dynacausal_causal | loss | 3 | 0.0000 | 0.3333 | 0.6667 | 0.2500 | 0.3333 | 0.6667 | 0.6667 | 0.5556 |
| dynacausal_causal | mem | 2 | 0.5000 | 0.5000 | 0.5000 | 0.5556 | 0.0000 | 0.5000 | 0.5000 | 0.3333 |
| dynacausal_causal_raw | cpu | 3 | 0.0000 | 0.6667 | 0.6667 | 0.2698 | 0.6667 | 0.6667 | 1.0000 | 0.7500 |
| dynacausal_causal_raw | delay | 3 | 0.3333 | 0.6667 | 1.0000 | 0.5278 | 0.6667 | 0.6667 | 0.6667 | 0.7083 |
| dynacausal_causal_raw | loss | 3 | 0.3333 | 0.6667 | 0.6667 | 0.4861 | 0.0000 | 0.3333 | 1.0000 | 0.3167 |
| dynacausal_causal_raw | mem | 2 | 0.0000 | 0.5000 | 0.5000 | 0.2955 | 0.0000 | 0.5000 | 1.0000 | 0.3750 |
| dynacausal_d1train | cpu | 3 | 0.3333 | 0.3333 | 0.6667 | 0.4722 | 0.3333 | 0.3333 | 0.6667 | 0.4722 |
| dynacausal_d1train | delay | 3 | 0.0000 | 0.0000 | 0.0000 | 0.1402 | 0.0000 | 0.3333 | 0.6667 | 0.2315 |
| dynacausal_d1train | loss | 3 | 0.0000 | 0.3333 | 0.6667 | 0.2315 | 0.3333 | 0.3333 | 0.6667 | 0.4537 |
| dynacausal_d1train | mem | 2 | 0.0000 | 0.5000 | 1.0000 | 0.2667 | 0.5000 | 0.5000 | 1.0000 | 0.6250 |
| dynacausal_percase | cpu | 3 | 1.0000 | 1.0000 | 1.0000 | 1.0000 | 1.0000 | 1.0000 | 1.0000 | 1.0000 |
| dynacausal_percase | delay | 3 | 0.3333 | 0.3333 | 0.6667 | 0.4333 | 0.0000 | 0.3333 | 0.3333 | 0.2454 |
| dynacausal_percase | loss | 3 | 0.3333 | 0.3333 | 0.3333 | 0.4259 | 0.3333 | 0.3333 | 0.3333 | 0.4167 |
| dynacausal_percase | mem | 2 | 0.0000 | 0.0000 | 0.0000 | 0.1250 | 0.0000 | 0.0000 | 0.5000 | 0.1714 |
| metric_jump | cpu | 3 | 0.0000 | 0.0000 | 0.0000 | 0.0889 | 0.0000 | 0.0000 | 0.3333 | 0.1421 |
| metric_jump | delay | 3 | 0.0000 | 0.0000 | 0.0000 | 0.1136 | 0.0000 | 0.3333 | 0.3333 | 0.2303 |
| metric_jump | loss | 3 | 0.0000 | 0.3333 | 0.3333 | 0.2421 | 0.0000 | 0.0000 | 0.3333 | 0.1303 |
| metric_jump | mem | 2 | 0.0000 | 0.5000 | 0.5000 | 0.2083 | 0.0000 | 0.5000 | 0.5000 | 0.2167 |
| error_count | cpu | 3 | 0.0000 | 0.0000 | 0.0000 | 0.0833 | 0.0000 | 0.0000 | 0.0000 | 0.0833 |
| error_count | delay | 3 | 0.0000 | 1.0000 | 1.0000 | 0.5000 | 0.0000 | 1.0000 | 1.0000 | 0.5000 |
| error_count | loss | 3 | 0.0000 | 0.6667 | 0.6667 | 0.3611 | 0.0000 | 0.6667 | 0.6667 | 0.3611 |
| error_count | mem | 2 | 0.0000 | 1.0000 | 1.0000 | 0.5000 | 0.0000 | 1.0000 | 1.0000 | 0.5000 |

**5b. Per service** (at = at fault time, free = without fault time; baro_inject has only at, baro_cpd only free, the other side counts every run as last)

| method | group | n | at AC@1 | at AC@3 | at AC@5 | at MRR | free AC@1 | free AC@3 | free AC@5 | free MRR |
|---|---|---|---|---|---|---|---|---|---|---|
| baro_cpd | currencyservice | 4 | 0.0000 | 0.0000 | 0.0000 | 0.0833 | 0.0000 | 0.7500 | 0.7500 | 0.4000 |
| baro_cpd | productcatalogservice | 4 | 0.0000 | 0.0000 | 0.0000 | 0.0833 | 0.0000 | 0.5000 | 0.7500 | 0.2569 |
| baro_cpd | recommendationservice | 3 | 0.0000 | 0.0000 | 0.0000 | 0.0833 | 0.0000 | 0.3333 | 1.0000 | 0.2778 |
| baro_inject | currencyservice | 4 | 0.0000 | 0.7500 | 0.7500 | 0.4062 | 0.0000 | 0.0000 | 0.0000 | 0.0833 |
| baro_inject | productcatalogservice | 4 | 0.0000 | 0.7500 | 1.0000 | 0.3542 | 0.0000 | 0.0000 | 0.0000 | 0.0833 |
| baro_inject | recommendationservice | 3 | 0.0000 | 0.3333 | 1.0000 | 0.2611 | 0.0000 | 0.0000 | 0.0000 | 0.0833 |
| dynacausal_causal | currencyservice | 4 | 0.7500 | 1.0000 | 1.0000 | 0.8333 | 0.5000 | 0.7500 | 0.7500 | 0.6667 |
| dynacausal_causal | productcatalogservice | 4 | 0.2500 | 0.5000 | 0.7500 | 0.4653 | 0.5000 | 0.7500 | 0.7500 | 0.6667 |
| dynacausal_causal | recommendationservice | 3 | 0.3333 | 0.6667 | 0.6667 | 0.5556 | 1.0000 | 1.0000 | 1.0000 | 1.0000 |
| dynacausal_causal_raw | currencyservice | 4 | 0.5000 | 1.0000 | 1.0000 | 0.7083 | 0.5000 | 0.7500 | 1.0000 | 0.6875 |
| dynacausal_causal_raw | productcatalogservice | 4 | 0.0000 | 0.7500 | 0.7500 | 0.2727 | 0.0000 | 0.0000 | 0.7500 | 0.2062 |
| dynacausal_causal_raw | recommendationservice | 3 | 0.0000 | 0.0000 | 0.3333 | 0.1726 | 0.6667 | 1.0000 | 1.0000 | 0.8333 |
| dynacausal_d1train | currencyservice | 4 | 0.0000 | 0.0000 | 0.7500 | 0.2107 | 0.0000 | 0.0000 | 1.0000 | 0.2500 |
| dynacausal_d1train | productcatalogservice | 4 | 0.2500 | 0.7500 | 0.7500 | 0.4583 | 0.7500 | 1.0000 | 1.0000 | 0.8333 |
| dynacausal_d1train | recommendationservice | 3 | 0.0000 | 0.0000 | 0.0000 | 0.1296 | 0.0000 | 0.0000 | 0.0000 | 0.1296 |
| dynacausal_percase | currencyservice | 4 | 0.7500 | 0.7500 | 0.7500 | 0.7812 | 0.2500 | 0.5000 | 0.7500 | 0.4562 |
| dynacausal_percase | productcatalogservice | 4 | 0.2500 | 0.2500 | 0.5000 | 0.3729 | 0.2500 | 0.2500 | 0.2500 | 0.3447 |
| dynacausal_percase | recommendationservice | 3 | 0.3333 | 0.3333 | 0.3333 | 0.4037 | 0.6667 | 0.6667 | 0.6667 | 0.7083 |
| metric_jump | currencyservice | 4 | 0.0000 | 0.0000 | 0.0000 | 0.1042 | 0.0000 | 0.0000 | 0.0000 | 0.0958 |
| metric_jump | productcatalogservice | 4 | 0.0000 | 0.2500 | 0.2500 | 0.1649 | 0.0000 | 0.5000 | 0.5000 | 0.2668 |
| metric_jump | recommendationservice | 3 | 0.0000 | 0.3333 | 0.3333 | 0.2247 | 0.0000 | 0.0000 | 0.6667 | 0.1636 |
| error_count | currencyservice | 4 | 0.0000 | 0.5000 | 0.5000 | 0.2917 | 0.0000 | 0.5000 | 0.5000 | 0.2917 |
| error_count | productcatalogservice | 4 | 0.0000 | 0.7500 | 0.7500 | 0.3958 | 0.0000 | 0.7500 | 0.7500 | 0.3958 |
| error_count | recommendationservice | 3 | 0.0000 | 0.6667 | 0.6667 | 0.3611 | 0.0000 | 0.6667 | 0.6667 | 0.3611 |

**9. Pipeline** (per window = scaling + graph + forward pass; load = reading and bucketing one run's files; for BARO the load column is its whole run time in s)

| method | ms/window median | ms/window p95 | load s/run median | windows scored | windows skipped | peak RSS MB | share of inputs outside 0..1 |
|---|---|---|---|---|---|---|---|
| baro_cpd | n/a | n/a | 427.5065 | n/a | n/a | n/a | n/a |
| baro_inject | n/a | n/a | 0.2202 | n/a | n/a | n/a | n/a |
| dynacausal_causal | 5.4891 | 9.2047 | 0.8147 | 323 | 184 | 428.9961 | 0.0000 |
| dynacausal_causal_raw | 5.6054 | 11.0951 | 0.8281 | 323 | 184 | 432.2617 | 0.1100 |
| dynacausal_d1train | 5.6401 | 8.5966 | 0.8062 | 507 | 0 | 431.9492 | 0.0897 |
| dynacausal_percase | 5.3347 | 9.4124 | 0.8062 | 507 | 0 | 432.1562 | 0.0000 |


## Step 0.6: windows under the new run settings

RUN_S=900, FAULT_S=300, MIN_PRE=330, MIN_POST=120, window 300 s, grid 15 s
(computed over every possible fault offset and grid alignment):

| Quantity | Min | Median | Mean | Max |
|---|---|---|---|---|
| Windows per run | 42 | 42 | 42.00 | 42 |
| Windows scored with causal scaling | 34 | 34 | 34.00 | 34 |
| Pre-fault windows, any scaling | 3 | 8 | 8.00 | 13 |
| Pre-fault windows, causal scaling | 0 | 0 | 1.26 | 5 |
| Windows starting during the fault, causal | 9 | 14 | 14.07 | 20 |

With causal scaling 55.0% of fault offsets give zero pre-fault windows: a
window needs 120 s of history and must end before the fault, so the fault
has to start at 420 s or later, and MIN_PRE is 330. A no-fault run gives 34
scored windows.

## Step 3, batch A: 162 fault runs (9 services x 6 faults x 3 reps), recorded 23 to 25 Nov 2026

Per-run rankings: `results/live_ext/A/<method>/`. Runs are 900 s with a 300 s
fault starting 420 to 480 s in. 97 of the 162 runs are impactful, 65 are not.
Methods: `dynacausal_causal` is the Phase 1 model with causal scaling;
`dynacausal_heldout_<service>` is the same model retrained on D1 without that
root-cause service; `baro_inject` and `baro_cpd` are BARO on all six exported
metric families; `baro_inject_used` is BARO on only the three families the
model also gets (cpu, memory, network receive); `baro_cpd_used` is BARO's
own change-point mode (no fault time given) on the same three families.
Without the fault time `baro_cpd_used` scores AC@1 0.3395 (all, n=162) and
0.3918 (impactful, n=97) against `dynacausal_causal` 0.3025 and 0.3814; it
takes a median of 486.6 s per run on the laptop against 6.6 ms per window for
the model.

**Something that looked wrong, and what it was.** BARO on all six families
ranked cartservice first in 78 of 162 runs. Its top-ranked columns were the
disk-write series: they are 0 for most of the pre-fault period, so their
spread is 0, the package's RobustScaler leaves them unscaled, and a single
write burst in raw bytes outranks every real change. The package code was not
changed; `--families used` only removes those input columns. Both variants
are reported. The same applies to the BARO rows of the first 23 runs above:
with the three used families BARO given the fault time scores AC@1 0.5500,
AC@3 0.9000, AC@5 0.9500, Avg@5 0.8200, MRR 0.7188 on all 20 fault runs and
0.4545 / 0.9091 / 0.9091 / 0.7818 / 0.6629 on the 11 impactful ones
(`results/live_ext/first23/baro_inject_used/`).

Runs: 162 fault runs, of which 97 impactful; 0 no-fault runs.

#### Subset: all fault runs (n=162)

**1. Accuracy at fault time (window starting at inject)**

| method | AC@1 | AC@3 | AC@5 | Avg@5 | MRR | n |
|---|---|---|---|---|---|---|
| baro_inject | 0.1049 | 0.4198 | 0.5741 | 0.3815 | 0.3330 | 162 |
| baro_inject_used | 0.4198 | 0.6790 | 0.7901 | 0.6432 | 0.5846 | 162 |
| dynacausal_causal | 0.4074 | 0.6111 | 0.7160 | 0.5815 | 0.5499 | 162 |
| dynacausal_heldout_checkoutservice | 0.2531 | 0.3951 | 0.5741 | 0.4086 | 0.4065 | 162 |
| dynacausal_heldout_currencyservice | 0.2407 | 0.4198 | 0.5988 | 0.4235 | 0.4075 | 162 |
| dynacausal_heldout_emailservice | 0.2346 | 0.4074 | 0.5679 | 0.4111 | 0.4062 | 162 |
| dynacausal_heldout_productcatalogservice | 0.2346 | 0.4012 | 0.5741 | 0.4049 | 0.3995 | 162 |
| dynacausal_heldout_recommendationservice | 0.2469 | 0.4012 | 0.5864 | 0.4198 | 0.4107 | 162 |
| metric_jump | 0.0432 | 0.1358 | 0.2407 | 0.1383 | 0.1863 | 162 |
| error_count | 0.0247 | 0.4877 | 0.4877 | 0.3802 | 0.2865 | 162 |

**2. Accuracy without fault time (method's own choice of when)**

| method | AC@1 | AC@3 | AC@5 | Avg@5 | MRR | n |
|---|---|---|---|---|---|---|
| baro_cpd | 0.0864 | 0.3395 | 0.4877 | 0.3148 | 0.2865 | 162 |
| baro_cpd_used | 0.3395 | 0.6235 | 0.7469 | 0.5864 | 0.5208 | 162 |
| dynacausal_causal | 0.3025 | 0.5432 | 0.6728 | 0.5136 | 0.4775 | 162 |
| dynacausal_heldout_checkoutservice | 0.2778 | 0.4877 | 0.6543 | 0.4778 | 0.4511 | 162 |
| dynacausal_heldout_currencyservice | 0.2160 | 0.4630 | 0.6790 | 0.4617 | 0.4175 | 162 |
| dynacausal_heldout_emailservice | 0.2531 | 0.4630 | 0.6358 | 0.4593 | 0.4337 | 162 |
| dynacausal_heldout_productcatalogservice | 0.2037 | 0.4198 | 0.6728 | 0.4407 | 0.4016 | 162 |
| dynacausal_heldout_recommendationservice | 0.2469 | 0.4815 | 0.6852 | 0.4679 | 0.4326 | 162 |
| metric_jump | 0.0679 | 0.2716 | 0.4012 | 0.2444 | 0.2497 | 162 |
| error_count | 0.0370 | 0.5185 | 0.5185 | 0.4049 | 0.3035 | 162 |

**3. Time to diagnosis**

| method | median s (diagnosed runs) | diagnosed | never within fault | share never | n |
|---|---|---|---|---|---|
| dynacausal_causal | 0 | 91 | 71 | 0.4383 | 162 |
| dynacausal_heldout_checkoutservice | 0.0000 | 48 | 114 | 0.7037 | 162 |
| dynacausal_heldout_currencyservice | 0.0000 | 56 | 106 | 0.6543 | 162 |
| dynacausal_heldout_emailservice | 0.0000 | 58 | 104 | 0.6420 | 162 |
| dynacausal_heldout_productcatalogservice | 0 | 49 | 113 | 0.6975 | 162 |
| dynacausal_heldout_recommendationservice | 0 | 53 | 109 | 0.6728 | 162 |
| metric_jump | 0 | 13 | 149 | 0.9198 | 162 |
| error_count | 67.5000 | 10 | 152 | 0.9383 | 162 |

**4. Share of windows with top score above threshold**

| method | threshold | no-fault runs | n win | pre-fault | n win | during fault | n win |
|---|---|---|---|---|---|---|---|
| dynacausal_causal | 0.5 | n/a | 0 | 0.4815 | 621 | 0.2893 | 1815 |
| dynacausal_causal | 0.7 | n/a | 0 | 0.4219 | 621 | 0.2171 | 1815 |
| dynacausal_causal | 0.9 | n/a | 0 | 0.3543 | 621 | 0.1675 | 1815 |
| dynacausal_heldout_checkoutservice | 0.5 | n/a | 0 | 0.2110 | 621 | 0.0871 | 1815 |
| dynacausal_heldout_checkoutservice | 0.7 | n/a | 0 | 0.1787 | 621 | 0.0843 | 1815 |
| dynacausal_heldout_checkoutservice | 0.9 | n/a | 0 | 0.1433 | 621 | 0.0760 | 1815 |
| dynacausal_heldout_currencyservice | 0.5 | n/a | 0 | 0.7069 | 621 | 0.2926 | 1815 |
| dynacausal_heldout_currencyservice | 0.7 | n/a | 0 | 0.6908 | 621 | 0.2821 | 1815 |
| dynacausal_heldout_currencyservice | 0.9 | n/a | 0 | 0.6586 | 621 | 0.2573 | 1815 |
| dynacausal_heldout_emailservice | 0.5 | n/a | 0 | 0.2399 | 621 | 0.0854 | 1815 |
| dynacausal_heldout_emailservice | 0.7 | n/a | 0 | 0.2093 | 621 | 0.0760 | 1815 |
| dynacausal_heldout_emailservice | 0.9 | n/a | 0 | 0.1723 | 621 | 0.0672 | 1815 |
| dynacausal_heldout_productcatalogservice | 0.5 | n/a | 0 | 0.4670 | 621 | 0.1614 | 1815 |
| dynacausal_heldout_productcatalogservice | 0.7 | n/a | 0 | 0.4364 | 621 | 0.1477 | 1815 |
| dynacausal_heldout_productcatalogservice | 0.9 | n/a | 0 | 0.3688 | 621 | 0.1107 | 1815 |
| dynacausal_heldout_recommendationservice | 0.5 | n/a | 0 | 0.3945 | 621 | 0.1609 | 1815 |
| dynacausal_heldout_recommendationservice | 0.7 | n/a | 0 | 0.3655 | 621 | 0.1433 | 1815 |
| dynacausal_heldout_recommendationservice | 0.9 | n/a | 0 | 0.3269 | 621 | 0.1240 | 1815 |

**5a. Per fault type** (at = at fault time, free = without fault time; baro_inject has only at, baro_cpd only free, the other side counts every run as last)

| method | group | n | at AC@1 | at AC@3 | at AC@5 | at MRR | free AC@1 | free AC@3 | free AC@5 | free MRR |
|---|---|---|---|---|---|---|---|---|---|---|
| baro_cpd | cpu | 27 | 0.0000 | 0.0000 | 0.0000 | 0.0833 | 0.1481 | 0.5185 | 0.6667 | 0.3836 |
| baro_cpd | delay | 27 | 0.0000 | 0.0000 | 0.0000 | 0.0833 | 0.1111 | 0.3704 | 0.5556 | 0.3265 |
| baro_cpd | disk | 27 | 0.0000 | 0.0000 | 0.0000 | 0.0833 | 0.0000 | 0.1481 | 0.2593 | 0.1737 |
| baro_cpd | loss | 27 | 0.0000 | 0.0000 | 0.0000 | 0.0833 | 0.1481 | 0.4444 | 0.6667 | 0.3734 |
| baro_cpd | mem | 27 | 0.0000 | 0.0000 | 0.0000 | 0.0833 | 0.1111 | 0.4815 | 0.5926 | 0.3319 |
| baro_cpd | socket | 27 | 0.0000 | 0.0000 | 0.0000 | 0.0833 | 0.0000 | 0.0741 | 0.1852 | 0.1302 |
| baro_cpd_used | cpu | 27 | 0.0000 | 0.0000 | 0.0000 | 0.0833 | 0.8519 | 1.0000 | 1.0000 | 0.9259 |
| baro_cpd_used | delay | 27 | 0.0000 | 0.0000 | 0.0000 | 0.0833 | 0.5185 | 0.7778 | 0.8519 | 0.6661 |
| baro_cpd_used | disk | 27 | 0.0000 | 0.0000 | 0.0000 | 0.0833 | 0.0370 | 0.2963 | 0.5185 | 0.2620 |
| baro_cpd_used | loss | 27 | 0.0000 | 0.0000 | 0.0000 | 0.0833 | 0.1111 | 0.5926 | 0.7778 | 0.3782 |
| baro_cpd_used | mem | 27 | 0.0000 | 0.0000 | 0.0000 | 0.0833 | 0.4444 | 0.7407 | 0.8519 | 0.6149 |
| baro_cpd_used | socket | 27 | 0.0000 | 0.0000 | 0.0000 | 0.0833 | 0.0741 | 0.3333 | 0.4815 | 0.2778 |
| baro_inject | cpu | 27 | 0.1481 | 0.4815 | 0.7037 | 0.3866 | 0.0000 | 0.0000 | 0.0000 | 0.0833 |
| baro_inject | delay | 27 | 0.1481 | 0.5185 | 0.6667 | 0.4005 | 0.0000 | 0.0000 | 0.0000 | 0.0833 |
| baro_inject | disk | 27 | 0.0370 | 0.3333 | 0.4444 | 0.2622 | 0.0000 | 0.0000 | 0.0000 | 0.0833 |
| baro_inject | loss | 27 | 0.1481 | 0.4444 | 0.6667 | 0.3888 | 0.0000 | 0.0000 | 0.0000 | 0.0833 |
| baro_inject | mem | 27 | 0.0741 | 0.4074 | 0.5556 | 0.2962 | 0.0000 | 0.0000 | 0.0000 | 0.0833 |
| baro_inject | socket | 27 | 0.0741 | 0.3333 | 0.4074 | 0.2636 | 0.0000 | 0.0000 | 0.0000 | 0.0833 |
| baro_inject_used | cpu | 27 | 0.9259 | 1.0000 | 1.0000 | 0.9568 | 0.0000 | 0.0000 | 0.0000 | 0.0833 |
| baro_inject_used | delay | 27 | 0.5556 | 0.7778 | 0.9259 | 0.7071 | 0.0000 | 0.0000 | 0.0000 | 0.0833 |
| baro_inject_used | disk | 27 | 0.1111 | 0.3704 | 0.5556 | 0.3000 | 0.0000 | 0.0000 | 0.0000 | 0.0833 |
| baro_inject_used | loss | 27 | 0.3704 | 0.7407 | 0.8889 | 0.5861 | 0.0000 | 0.0000 | 0.0000 | 0.0833 |
| baro_inject_used | mem | 27 | 0.5185 | 0.8148 | 0.8148 | 0.6869 | 0.0000 | 0.0000 | 0.0000 | 0.0833 |
| baro_inject_used | socket | 27 | 0.0370 | 0.3704 | 0.5556 | 0.2704 | 0.0000 | 0.0000 | 0.0000 | 0.0833 |
| dynacausal_causal | cpu | 27 | 0.9630 | 0.9630 | 0.9630 | 0.9683 | 0.6667 | 0.7778 | 0.8889 | 0.7649 |
| dynacausal_causal | delay | 27 | 0.5926 | 0.8148 | 0.9630 | 0.7404 | 0.3333 | 0.7407 | 0.7407 | 0.5331 |
| dynacausal_causal | disk | 27 | 0.0370 | 0.2222 | 0.5185 | 0.2364 | 0.0741 | 0.3333 | 0.4815 | 0.2814 |
| dynacausal_causal | loss | 27 | 0.2963 | 0.6296 | 0.7407 | 0.4868 | 0.2963 | 0.4815 | 0.5556 | 0.4521 |
| dynacausal_causal | mem | 27 | 0.3333 | 0.6296 | 0.6296 | 0.4848 | 0.3333 | 0.6296 | 0.7407 | 0.5154 |
| dynacausal_causal | socket | 27 | 0.2222 | 0.4074 | 0.4815 | 0.3827 | 0.1111 | 0.2963 | 0.6296 | 0.3182 |
| dynacausal_heldout_checkoutservice | cpu | 27 | 0.7407 | 0.8148 | 0.9630 | 0.8029 | 0.7037 | 0.8889 | 0.8889 | 0.8007 |
| dynacausal_heldout_checkoutservice | delay | 27 | 0.0000 | 0.0000 | 0.0370 | 0.1270 | 0.1111 | 0.2963 | 0.5556 | 0.3111 |
| dynacausal_heldout_checkoutservice | disk | 27 | 0.2593 | 0.4444 | 0.6296 | 0.4216 | 0.1852 | 0.3333 | 0.5556 | 0.3544 |
| dynacausal_heldout_checkoutservice | loss | 27 | 0.2963 | 0.4444 | 0.7037 | 0.4488 | 0.2593 | 0.5185 | 0.7037 | 0.4625 |
| dynacausal_heldout_checkoutservice | mem | 27 | 0.1111 | 0.2222 | 0.5926 | 0.3017 | 0.2593 | 0.4815 | 0.6667 | 0.4408 |
| dynacausal_heldout_checkoutservice | socket | 27 | 0.1111 | 0.4444 | 0.5185 | 0.3368 | 0.1481 | 0.4074 | 0.5556 | 0.3372 |
| dynacausal_heldout_currencyservice | cpu | 27 | 0.4444 | 0.6667 | 0.9259 | 0.6158 | 0.3333 | 0.6667 | 0.9259 | 0.5469 |
| dynacausal_heldout_currencyservice | delay | 27 | 0.0370 | 0.0370 | 0.2222 | 0.1736 | 0.1111 | 0.3333 | 0.5185 | 0.3275 |
| dynacausal_heldout_currencyservice | disk | 27 | 0.2222 | 0.4444 | 0.5926 | 0.4102 | 0.1852 | 0.4444 | 0.5185 | 0.3709 |
| dynacausal_heldout_currencyservice | loss | 27 | 0.2222 | 0.5185 | 0.7407 | 0.4366 | 0.1852 | 0.4074 | 0.7037 | 0.3842 |
| dynacausal_heldout_currencyservice | mem | 27 | 0.2963 | 0.4074 | 0.5926 | 0.4261 | 0.2963 | 0.5556 | 0.8148 | 0.4984 |
| dynacausal_heldout_currencyservice | socket | 27 | 0.2222 | 0.4444 | 0.5185 | 0.3829 | 0.1852 | 0.3704 | 0.5926 | 0.3769 |
| dynacausal_heldout_emailservice | cpu | 27 | 0.7037 | 0.8148 | 0.9259 | 0.7985 | 0.6296 | 0.8519 | 0.8889 | 0.7475 |
| dynacausal_heldout_emailservice | delay | 27 | 0.0000 | 0.0741 | 0.2593 | 0.1669 | 0.0741 | 0.4074 | 0.5926 | 0.3221 |
| dynacausal_heldout_emailservice | disk | 27 | 0.1481 | 0.3333 | 0.6296 | 0.3473 | 0.1111 | 0.2593 | 0.5556 | 0.3052 |
| dynacausal_heldout_emailservice | loss | 27 | 0.2593 | 0.4444 | 0.5185 | 0.4232 | 0.1852 | 0.4074 | 0.5185 | 0.3820 |
| dynacausal_heldout_emailservice | mem | 27 | 0.1852 | 0.3333 | 0.5185 | 0.3587 | 0.3704 | 0.5926 | 0.7407 | 0.5292 |
| dynacausal_heldout_emailservice | socket | 27 | 0.1111 | 0.4444 | 0.5556 | 0.3425 | 0.1481 | 0.2593 | 0.5185 | 0.3160 |
| dynacausal_heldout_productcatalogservice | cpu | 27 | 0.4444 | 0.7407 | 1.0000 | 0.6210 | 0.4074 | 0.6296 | 0.9259 | 0.5812 |
| dynacausal_heldout_productcatalogservice | delay | 27 | 0.0000 | 0.0000 | 0.0741 | 0.1311 | 0.0370 | 0.2963 | 0.4815 | 0.2673 |
| dynacausal_heldout_productcatalogservice | disk | 27 | 0.2222 | 0.4074 | 0.5926 | 0.3978 | 0.1852 | 0.4074 | 0.5556 | 0.3695 |
| dynacausal_heldout_productcatalogservice | loss | 27 | 0.2222 | 0.4074 | 0.5926 | 0.4080 | 0.1481 | 0.4074 | 0.7037 | 0.3799 |
| dynacausal_heldout_productcatalogservice | mem | 27 | 0.2593 | 0.4074 | 0.6296 | 0.4189 | 0.2963 | 0.4815 | 0.7407 | 0.4647 |
| dynacausal_heldout_productcatalogservice | socket | 27 | 0.2593 | 0.4444 | 0.5556 | 0.4200 | 0.1481 | 0.2963 | 0.6296 | 0.3467 |
| dynacausal_heldout_recommendationservice | cpu | 27 | 0.7407 | 0.8519 | 0.9630 | 0.8179 | 0.6296 | 0.8519 | 0.9259 | 0.7611 |
| dynacausal_heldout_recommendationservice | delay | 27 | 0.0000 | 0.0370 | 0.2222 | 0.1569 | 0.0370 | 0.2963 | 0.5185 | 0.2641 |
| dynacausal_heldout_recommendationservice | disk | 27 | 0.1481 | 0.2963 | 0.6667 | 0.3417 | 0.1852 | 0.4074 | 0.6296 | 0.3762 |
| dynacausal_heldout_recommendationservice | loss | 27 | 0.1852 | 0.4815 | 0.5926 | 0.3904 | 0.2222 | 0.4815 | 0.6667 | 0.4156 |
| dynacausal_heldout_recommendationservice | mem | 27 | 0.2222 | 0.3704 | 0.5926 | 0.3868 | 0.2963 | 0.5926 | 0.7407 | 0.4816 |
| dynacausal_heldout_recommendationservice | socket | 27 | 0.1852 | 0.3704 | 0.4815 | 0.3708 | 0.1111 | 0.2593 | 0.6296 | 0.2968 |
| metric_jump | cpu | 27 | 0.0000 | 0.0000 | 0.0000 | 0.0913 | 0.1481 | 0.3333 | 0.3704 | 0.2992 |
| metric_jump | delay | 27 | 0.0741 | 0.0741 | 0.1481 | 0.1713 | 0.0370 | 0.3704 | 0.4444 | 0.2684 |
| metric_jump | disk | 27 | 0.0370 | 0.1852 | 0.4444 | 0.2226 | 0.1111 | 0.2593 | 0.4444 | 0.2736 |
| metric_jump | loss | 27 | 0.0741 | 0.1852 | 0.3333 | 0.2217 | 0.0000 | 0.0370 | 0.1481 | 0.1331 |
| metric_jump | mem | 27 | 0.0000 | 0.0370 | 0.1111 | 0.1327 | 0.0370 | 0.3704 | 0.5185 | 0.2661 |
| metric_jump | socket | 27 | 0.0741 | 0.3333 | 0.4074 | 0.2782 | 0.0741 | 0.2593 | 0.4815 | 0.2576 |
| error_count | cpu | 27 | 0.0370 | 0.3333 | 0.3333 | 0.2407 | 0.0370 | 0.3333 | 0.3333 | 0.2407 |
| error_count | delay | 27 | 0.0000 | 1.0000 | 1.0000 | 0.4815 | 0.0000 | 1.0000 | 1.0000 | 0.4815 |
| error_count | disk | 27 | 0.0370 | 0.0741 | 0.0741 | 0.1265 | 0.0741 | 0.1481 | 0.1481 | 0.1698 |
| error_count | loss | 27 | 0.0741 | 0.8889 | 0.8889 | 0.4722 | 0.1111 | 0.9259 | 0.9259 | 0.5062 |
| error_count | mem | 27 | 0.0000 | 0.5556 | 0.5556 | 0.2963 | 0.0000 | 0.6296 | 0.6296 | 0.3210 |
| error_count | socket | 27 | 0.0000 | 0.0741 | 0.0741 | 0.1019 | 0.0000 | 0.0741 | 0.0741 | 0.1019 |

**5b. Per service** (at = at fault time, free = without fault time; baro_inject has only at, baro_cpd only free, the other side counts every run as last)

| method | group | n | at AC@1 | at AC@3 | at AC@5 | at MRR | free AC@1 | free AC@3 | free AC@5 | free MRR |
|---|---|---|---|---|---|---|---|---|---|---|
| baro_cpd | cartservice | 18 | 0.0000 | 0.0000 | 0.0000 | 0.0833 | 0.6111 | 0.7778 | 0.7778 | 0.7154 |
| baro_cpd | checkoutservice | 18 | 0.0000 | 0.0000 | 0.0000 | 0.0833 | 0.1667 | 0.5000 | 0.5556 | 0.3618 |
| baro_cpd | currencyservice | 18 | 0.0000 | 0.0000 | 0.0000 | 0.0833 | 0.0000 | 0.7778 | 0.7778 | 0.3569 |
| baro_cpd | emailservice | 18 | 0.0000 | 0.0000 | 0.0000 | 0.0833 | 0.0000 | 0.5000 | 0.5556 | 0.2832 |
| baro_cpd | frontend | 18 | 0.0000 | 0.0000 | 0.0000 | 0.0833 | 0.0000 | 0.2778 | 0.4444 | 0.2261 |
| baro_cpd | paymentservice | 18 | 0.0000 | 0.0000 | 0.0000 | 0.0833 | 0.0000 | 0.1111 | 0.6111 | 0.2048 |
| baro_cpd | productcatalogservice | 18 | 0.0000 | 0.0000 | 0.0000 | 0.0833 | 0.0000 | 0.0000 | 0.1667 | 0.1380 |
| baro_cpd | recommendationservice | 18 | 0.0000 | 0.0000 | 0.0000 | 0.0833 | 0.0000 | 0.0000 | 0.2222 | 0.1444 |
| baro_cpd | shippingservice | 18 | 0.0000 | 0.0000 | 0.0000 | 0.0833 | 0.0000 | 0.1111 | 0.2778 | 0.1482 |
| baro_cpd_used | cartservice | 18 | 0.0000 | 0.0000 | 0.0000 | 0.0833 | 0.3333 | 0.7778 | 0.8889 | 0.5704 |
| baro_cpd_used | checkoutservice | 18 | 0.0000 | 0.0000 | 0.0000 | 0.0833 | 0.5556 | 0.8333 | 0.9444 | 0.6972 |
| baro_cpd_used | currencyservice | 18 | 0.0000 | 0.0000 | 0.0000 | 0.0833 | 0.2222 | 0.6111 | 0.8889 | 0.4640 |
| baro_cpd_used | emailservice | 18 | 0.0000 | 0.0000 | 0.0000 | 0.0833 | 0.5556 | 0.6667 | 0.7222 | 0.6444 |
| baro_cpd_used | frontend | 18 | 0.0000 | 0.0000 | 0.0000 | 0.0833 | 0.1111 | 0.3333 | 0.4444 | 0.3055 |
| baro_cpd_used | paymentservice | 18 | 0.0000 | 0.0000 | 0.0000 | 0.0833 | 0.5000 | 0.9444 | 1.0000 | 0.7083 |
| baro_cpd_used | productcatalogservice | 18 | 0.0000 | 0.0000 | 0.0000 | 0.0833 | 0.1111 | 0.3333 | 0.4444 | 0.2972 |
| baro_cpd_used | recommendationservice | 18 | 0.0000 | 0.0000 | 0.0000 | 0.0833 | 0.3333 | 0.6667 | 0.7778 | 0.5318 |
| baro_cpd_used | shippingservice | 18 | 0.0000 | 0.0000 | 0.0000 | 0.0833 | 0.3333 | 0.4444 | 0.6111 | 0.4686 |
| baro_inject | cartservice | 18 | 0.7222 | 0.8889 | 0.8889 | 0.8187 | 0.0000 | 0.0000 | 0.0000 | 0.0833 |
| baro_inject | checkoutservice | 18 | 0.2222 | 0.7222 | 0.7778 | 0.4666 | 0.0000 | 0.0000 | 0.0000 | 0.0833 |
| baro_inject | currencyservice | 18 | 0.0000 | 0.7778 | 0.8333 | 0.3995 | 0.0000 | 0.0000 | 0.0000 | 0.0833 |
| baro_inject | emailservice | 18 | 0.0000 | 0.7778 | 0.8889 | 0.4082 | 0.0000 | 0.0000 | 0.0000 | 0.0833 |
| baro_inject | frontend | 18 | 0.0000 | 0.3333 | 0.5556 | 0.2398 | 0.0000 | 0.0000 | 0.0000 | 0.0833 |
| baro_inject | paymentservice | 18 | 0.0000 | 0.1667 | 0.5556 | 0.2159 | 0.0000 | 0.0000 | 0.0000 | 0.0833 |
| baro_inject | productcatalogservice | 18 | 0.0000 | 0.0000 | 0.1667 | 0.1442 | 0.0000 | 0.0000 | 0.0000 | 0.0833 |
| baro_inject | recommendationservice | 18 | 0.0000 | 0.0000 | 0.2222 | 0.1468 | 0.0000 | 0.0000 | 0.0000 | 0.0833 |
| baro_inject | shippingservice | 18 | 0.0000 | 0.1111 | 0.2778 | 0.1572 | 0.0000 | 0.0000 | 0.0000 | 0.0833 |
| baro_inject_used | cartservice | 18 | 0.5000 | 0.6667 | 0.7222 | 0.6303 | 0.0000 | 0.0000 | 0.0000 | 0.0833 |
| baro_inject_used | checkoutservice | 18 | 0.5000 | 0.8889 | 0.9444 | 0.6824 | 0.0000 | 0.0000 | 0.0000 | 0.0833 |
| baro_inject_used | currencyservice | 18 | 0.5000 | 0.7222 | 0.8333 | 0.6535 | 0.0000 | 0.0000 | 0.0000 | 0.0833 |
| baro_inject_used | emailservice | 18 | 0.5000 | 0.7778 | 0.7778 | 0.6393 | 0.0000 | 0.0000 | 0.0000 | 0.0833 |
| baro_inject_used | frontend | 18 | 0.1111 | 0.2778 | 0.7222 | 0.3070 | 0.0000 | 0.0000 | 0.0000 | 0.0833 |
| baro_inject_used | paymentservice | 18 | 0.5000 | 0.9444 | 0.9444 | 0.7116 | 0.0000 | 0.0000 | 0.0000 | 0.0833 |
| baro_inject_used | productcatalogservice | 18 | 0.2778 | 0.3889 | 0.6111 | 0.4169 | 0.0000 | 0.0000 | 0.0000 | 0.0833 |
| baro_inject_used | recommendationservice | 18 | 0.4444 | 0.7222 | 0.7222 | 0.5866 | 0.0000 | 0.0000 | 0.0000 | 0.0833 |
| baro_inject_used | shippingservice | 18 | 0.4444 | 0.7222 | 0.8333 | 0.6335 | 0.0000 | 0.0000 | 0.0000 | 0.0833 |
| dynacausal_causal | cartservice | 18 | 0.1667 | 0.4444 | 0.6667 | 0.3742 | 0.0556 | 0.1667 | 0.2222 | 0.2203 |
| dynacausal_causal | checkoutservice | 18 | 0.3333 | 0.6667 | 0.7222 | 0.5132 | 0.3333 | 0.8333 | 0.9444 | 0.5682 |
| dynacausal_causal | currencyservice | 18 | 0.2222 | 0.5556 | 0.6667 | 0.4291 | 0.2778 | 0.4444 | 0.5556 | 0.4261 |
| dynacausal_causal | emailservice | 18 | 0.5000 | 0.7778 | 0.8333 | 0.6559 | 0.5556 | 0.8333 | 0.8889 | 0.7134 |
| dynacausal_causal | frontend | 18 | 0.7778 | 0.8889 | 0.9444 | 0.8444 | 0.1111 | 0.3889 | 0.6111 | 0.3382 |
| dynacausal_causal | paymentservice | 18 | 0.5000 | 0.6111 | 0.6111 | 0.5869 | 0.5000 | 0.7778 | 0.8333 | 0.6566 |
| dynacausal_causal | productcatalogservice | 18 | 0.4444 | 0.7778 | 0.9444 | 0.6237 | 0.2778 | 0.6111 | 0.8333 | 0.4890 |
| dynacausal_causal | recommendationservice | 18 | 0.5556 | 0.6111 | 0.6667 | 0.6314 | 0.4444 | 0.6667 | 0.8889 | 0.6069 |
| dynacausal_causal | shippingservice | 18 | 0.1667 | 0.1667 | 0.3889 | 0.2902 | 0.1667 | 0.1667 | 0.2778 | 0.2788 |
| dynacausal_heldout_checkoutservice | cartservice | 18 | 0.1111 | 0.5000 | 0.7222 | 0.3491 | 0.1111 | 0.3333 | 0.8333 | 0.3361 |
| dynacausal_heldout_checkoutservice | checkoutservice | 18 | 0.1111 | 0.2222 | 0.2778 | 0.2541 | 0.1111 | 0.3333 | 0.5556 | 0.3081 |
| dynacausal_heldout_checkoutservice | currencyservice | 18 | 0.1111 | 0.1111 | 0.6667 | 0.2872 | 0.1667 | 0.2222 | 0.5556 | 0.3423 |
| dynacausal_heldout_checkoutservice | emailservice | 18 | 0.4444 | 0.5556 | 0.6667 | 0.5651 | 0.5000 | 0.7222 | 0.7222 | 0.6461 |
| dynacausal_heldout_checkoutservice | frontend | 18 | 0.1667 | 0.1667 | 0.2222 | 0.2616 | 0.1667 | 0.2222 | 0.2222 | 0.2684 |
| dynacausal_heldout_checkoutservice | paymentservice | 18 | 0.4444 | 0.5000 | 0.5556 | 0.5343 | 0.4444 | 0.5556 | 0.6667 | 0.5725 |
| dynacausal_heldout_checkoutservice | productcatalogservice | 18 | 0.5000 | 0.6667 | 0.8333 | 0.6394 | 0.5000 | 0.9444 | 1.0000 | 0.7083 |
| dynacausal_heldout_checkoutservice | recommendationservice | 18 | 0.2222 | 0.2778 | 0.4444 | 0.3497 | 0.2778 | 0.5556 | 0.6111 | 0.4617 |
| dynacausal_heldout_checkoutservice | shippingservice | 18 | 0.1667 | 0.5556 | 0.7778 | 0.4177 | 0.2222 | 0.5000 | 0.7222 | 0.4164 |
| dynacausal_heldout_currencyservice | cartservice | 18 | 0.1111 | 0.2778 | 0.6667 | 0.3182 | 0.0000 | 0.2778 | 0.5556 | 0.2548 |
| dynacausal_heldout_currencyservice | checkoutservice | 18 | 0.2222 | 0.3889 | 0.4444 | 0.3753 | 0.3889 | 0.5000 | 0.7778 | 0.5410 |
| dynacausal_heldout_currencyservice | currencyservice | 18 | 0.1667 | 0.2778 | 0.4444 | 0.3239 | 0.0556 | 0.2778 | 0.5556 | 0.2762 |
| dynacausal_heldout_currencyservice | emailservice | 18 | 0.4444 | 0.6111 | 0.6667 | 0.5799 | 0.1667 | 0.6111 | 0.6667 | 0.4161 |
| dynacausal_heldout_currencyservice | frontend | 18 | 0.2222 | 0.2778 | 0.4444 | 0.3332 | 0.2222 | 0.3333 | 0.4444 | 0.3472 |
| dynacausal_heldout_currencyservice | paymentservice | 18 | 0.3889 | 0.6111 | 0.6667 | 0.5353 | 0.4444 | 0.6667 | 0.7778 | 0.6005 |
| dynacausal_heldout_currencyservice | productcatalogservice | 18 | 0.1111 | 0.5000 | 0.7778 | 0.3733 | 0.0556 | 0.5556 | 0.9444 | 0.3690 |
| dynacausal_heldout_currencyservice | recommendationservice | 18 | 0.5000 | 0.5556 | 0.5556 | 0.5795 | 0.6111 | 0.8333 | 0.8889 | 0.7500 |
| dynacausal_heldout_currencyservice | shippingservice | 18 | 0.0000 | 0.2778 | 0.7222 | 0.2491 | 0.0000 | 0.1111 | 0.5000 | 0.2023 |
| dynacausal_heldout_emailservice | cartservice | 18 | 0.1667 | 0.3889 | 0.6667 | 0.3817 | 0.0556 | 0.1111 | 0.5556 | 0.2455 |
| dynacausal_heldout_emailservice | checkoutservice | 18 | 0.1667 | 0.2778 | 0.3333 | 0.3233 | 0.3889 | 0.7222 | 0.8889 | 0.5603 |
| dynacausal_heldout_emailservice | currencyservice | 18 | 0.1111 | 0.2222 | 0.6111 | 0.3021 | 0.1111 | 0.3889 | 0.5000 | 0.3238 |
| dynacausal_heldout_emailservice | emailservice | 18 | 0.2222 | 0.4444 | 0.5000 | 0.3982 | 0.4444 | 0.6667 | 0.6667 | 0.5860 |
| dynacausal_heldout_emailservice | frontend | 18 | 0.0556 | 0.2222 | 0.3333 | 0.2349 | 0.1111 | 0.3889 | 0.5556 | 0.3291 |
| dynacausal_heldout_emailservice | paymentservice | 18 | 0.2778 | 0.4444 | 0.5556 | 0.4182 | 0.3889 | 0.5000 | 0.5556 | 0.4984 |
| dynacausal_heldout_emailservice | productcatalogservice | 18 | 0.5000 | 0.7222 | 0.8889 | 0.6579 | 0.1111 | 0.6111 | 0.8889 | 0.4265 |
| dynacausal_heldout_emailservice | recommendationservice | 18 | 0.4444 | 0.5000 | 0.5556 | 0.5470 | 0.5000 | 0.6111 | 0.6667 | 0.6159 |
| dynacausal_heldout_emailservice | shippingservice | 18 | 0.1667 | 0.4444 | 0.6667 | 0.3922 | 0.1667 | 0.1667 | 0.4444 | 0.3178 |
| dynacausal_heldout_productcatalogservice | cartservice | 18 | 0.1111 | 0.3889 | 0.7222 | 0.3486 | 0.0000 | 0.2778 | 0.7222 | 0.2603 |
| dynacausal_heldout_productcatalogservice | checkoutservice | 18 | 0.0556 | 0.2778 | 0.3333 | 0.2381 | 0.1111 | 0.6111 | 0.8333 | 0.3687 |
| dynacausal_heldout_productcatalogservice | currencyservice | 18 | 0.1111 | 0.1667 | 0.5556 | 0.2820 | 0.0556 | 0.1111 | 0.3889 | 0.2299 |
| dynacausal_heldout_productcatalogservice | emailservice | 18 | 0.5556 | 0.6111 | 0.6111 | 0.6314 | 0.3333 | 0.6667 | 0.6667 | 0.5382 |
| dynacausal_heldout_productcatalogservice | frontend | 18 | 0.1667 | 0.1667 | 0.2222 | 0.2645 | 0.2222 | 0.2778 | 0.5000 | 0.3553 |
| dynacausal_heldout_productcatalogservice | paymentservice | 18 | 0.5000 | 0.5556 | 0.5556 | 0.5923 | 0.5556 | 0.6111 | 0.6667 | 0.6455 |
| dynacausal_heldout_productcatalogservice | productcatalogservice | 18 | 0.2222 | 0.6111 | 0.8889 | 0.4672 | 0.0556 | 0.5556 | 1.0000 | 0.3833 |
| dynacausal_heldout_productcatalogservice | recommendationservice | 18 | 0.3889 | 0.5000 | 0.5556 | 0.5057 | 0.5000 | 0.6111 | 0.7778 | 0.6241 |
| dynacausal_heldout_productcatalogservice | shippingservice | 18 | 0.0000 | 0.3333 | 0.7222 | 0.2653 | 0.0000 | 0.0556 | 0.5000 | 0.2086 |
| dynacausal_heldout_recommendationservice | cartservice | 18 | 0.1667 | 0.5556 | 0.8333 | 0.4378 | 0.1111 | 0.2778 | 0.7778 | 0.3061 |
| dynacausal_heldout_recommendationservice | checkoutservice | 18 | 0.1667 | 0.2778 | 0.3889 | 0.3169 | 0.3333 | 0.5000 | 0.8333 | 0.4908 |
| dynacausal_heldout_recommendationservice | currencyservice | 18 | 0.1111 | 0.1667 | 0.5556 | 0.2942 | 0.0000 | 0.3333 | 0.6111 | 0.2667 |
| dynacausal_heldout_recommendationservice | emailservice | 18 | 0.4444 | 0.5556 | 0.6667 | 0.5618 | 0.5000 | 0.7222 | 0.7778 | 0.6461 |
| dynacausal_heldout_recommendationservice | frontend | 18 | 0.0556 | 0.1111 | 0.1667 | 0.1824 | 0.1111 | 0.3333 | 0.4444 | 0.2830 |
| dynacausal_heldout_recommendationservice | paymentservice | 18 | 0.2222 | 0.3889 | 0.6111 | 0.3923 | 0.3333 | 0.5000 | 0.6667 | 0.4908 |
| dynacausal_heldout_recommendationservice | productcatalogservice | 18 | 0.4444 | 0.6667 | 0.7778 | 0.5992 | 0.2222 | 0.7778 | 0.8889 | 0.5131 |
| dynacausal_heldout_recommendationservice | recommendationservice | 18 | 0.4444 | 0.5000 | 0.5556 | 0.5380 | 0.4444 | 0.6667 | 0.7222 | 0.5823 |
| dynacausal_heldout_recommendationservice | shippingservice | 18 | 0.1667 | 0.3889 | 0.7222 | 0.3741 | 0.1667 | 0.2222 | 0.4444 | 0.3143 |
| metric_jump | cartservice | 18 | 0.0000 | 0.0556 | 0.0556 | 0.1326 | 0.1111 | 0.4444 | 0.5556 | 0.3408 |
| metric_jump | checkoutservice | 18 | 0.0556 | 0.1111 | 0.2222 | 0.1858 | 0.0556 | 0.1111 | 0.1111 | 0.1884 |
| metric_jump | currencyservice | 18 | 0.0000 | 0.2222 | 0.3333 | 0.2052 | 0.1111 | 0.3333 | 0.6111 | 0.3123 |
| metric_jump | emailservice | 18 | 0.0000 | 0.0000 | 0.1111 | 0.1121 | 0.0000 | 0.1111 | 0.1667 | 0.1444 |
| metric_jump | frontend | 18 | 0.1111 | 0.2778 | 0.3889 | 0.2716 | 0.1111 | 0.2778 | 0.5000 | 0.2856 |
| metric_jump | paymentservice | 18 | 0.0556 | 0.0556 | 0.0556 | 0.1461 | 0.0000 | 0.0556 | 0.0556 | 0.1186 |
| metric_jump | productcatalogservice | 18 | 0.1111 | 0.1667 | 0.4444 | 0.2497 | 0.0556 | 0.4444 | 0.6667 | 0.3212 |
| metric_jump | recommendationservice | 18 | 0.0556 | 0.2778 | 0.3333 | 0.2360 | 0.1667 | 0.5000 | 0.7222 | 0.3734 |
| metric_jump | shippingservice | 18 | 0.0000 | 0.0556 | 0.2222 | 0.1376 | 0.0000 | 0.1667 | 0.2222 | 0.1624 |
| error_count | cartservice | 18 | 0.0000 | 0.5556 | 0.5556 | 0.3148 | 0.0000 | 0.5556 | 0.5556 | 0.3148 |
| error_count | checkoutservice | 18 | 0.1111 | 0.3333 | 0.3333 | 0.2778 | 0.2222 | 0.4444 | 0.4444 | 0.3796 |
| error_count | currencyservice | 18 | 0.0000 | 0.6667 | 0.6667 | 0.3611 | 0.0000 | 0.6667 | 0.6667 | 0.3611 |
| error_count | emailservice | 18 | 0.0000 | 0.3889 | 0.3889 | 0.2454 | 0.0000 | 0.4444 | 0.4444 | 0.2685 |
| error_count | frontend | 18 | 0.1111 | 0.6111 | 0.6111 | 0.3750 | 0.1111 | 0.6667 | 0.6667 | 0.3889 |
| error_count | paymentservice | 18 | 0.0000 | 0.5556 | 0.5556 | 0.2222 | 0.0000 | 0.6111 | 0.6111 | 0.2361 |
| error_count | productcatalogservice | 18 | 0.0000 | 0.5000 | 0.5000 | 0.2917 | 0.0000 | 0.5000 | 0.5000 | 0.2917 |
| error_count | recommendationservice | 18 | 0.0000 | 0.4444 | 0.4444 | 0.2685 | 0.0000 | 0.4444 | 0.4444 | 0.2685 |
| error_count | shippingservice | 18 | 0.0000 | 0.3333 | 0.3333 | 0.2222 | 0.0000 | 0.3333 | 0.3333 | 0.2222 |

#### Subset: impactful fault runs (n=97)

**1. Accuracy at fault time (window starting at inject)**

| method | AC@1 | AC@3 | AC@5 | Avg@5 | MRR | n |
|---|---|---|---|---|---|---|
| baro_inject | 0.1340 | 0.4536 | 0.6082 | 0.4186 | 0.3660 | 97 |
| baro_inject_used | 0.5052 | 0.7629 | 0.8660 | 0.7278 | 0.6599 | 97 |
| dynacausal_causal | 0.5361 | 0.7113 | 0.8144 | 0.6907 | 0.6561 | 97 |
| dynacausal_heldout_checkoutservice | 0.3402 | 0.4021 | 0.5670 | 0.4330 | 0.4568 | 97 |
| dynacausal_heldout_currencyservice | 0.2474 | 0.4124 | 0.6289 | 0.4309 | 0.4149 | 97 |
| dynacausal_heldout_emailservice | 0.2990 | 0.4227 | 0.5773 | 0.4474 | 0.4526 | 97 |
| dynacausal_heldout_productcatalogservice | 0.2371 | 0.3814 | 0.5876 | 0.4021 | 0.3994 | 97 |
| dynacausal_heldout_recommendationservice | 0.2887 | 0.4124 | 0.6186 | 0.4454 | 0.4402 | 97 |
| metric_jump | 0.0309 | 0.1134 | 0.2165 | 0.1175 | 0.1667 | 97 |
| error_count | 0.0206 | 0.6392 | 0.6392 | 0.5010 | 0.3479 | 97 |

**2. Accuracy without fault time (method's own choice of when)**

| method | AC@1 | AC@3 | AC@5 | Avg@5 | MRR | n |
|---|---|---|---|---|---|---|
| baro_cpd | 0.1340 | 0.4227 | 0.5773 | 0.3938 | 0.3469 | 97 |
| baro_cpd_used | 0.3918 | 0.6701 | 0.8041 | 0.6392 | 0.5672 | 97 |
| dynacausal_causal | 0.3814 | 0.6186 | 0.7113 | 0.5753 | 0.5402 | 97 |
| dynacausal_heldout_checkoutservice | 0.3505 | 0.5773 | 0.7010 | 0.5546 | 0.5203 | 97 |
| dynacausal_heldout_currencyservice | 0.2062 | 0.4536 | 0.6804 | 0.4577 | 0.4142 | 97 |
| dynacausal_heldout_emailservice | 0.2887 | 0.5258 | 0.6701 | 0.5113 | 0.4768 | 97 |
| dynacausal_heldout_productcatalogservice | 0.2062 | 0.4433 | 0.6804 | 0.4577 | 0.4096 | 97 |
| dynacausal_heldout_recommendationservice | 0.2887 | 0.5361 | 0.7216 | 0.5237 | 0.4770 | 97 |
| metric_jump | 0.0515 | 0.2577 | 0.3711 | 0.2268 | 0.2346 | 97 |
| error_count | 0.0309 | 0.6495 | 0.6495 | 0.5113 | 0.3574 | 97 |

**3. Time to diagnosis**

| method | median s (diagnosed runs) | diagnosed | never within fault | share never | n |
|---|---|---|---|---|---|
| dynacausal_causal | 0.0000 | 64 | 33 | 0.3402 | 97 |
| dynacausal_heldout_checkoutservice | 0 | 37 | 60 | 0.6186 | 97 |
| dynacausal_heldout_currencyservice | 0.0000 | 36 | 61 | 0.6289 | 97 |
| dynacausal_heldout_emailservice | 0.0000 | 38 | 59 | 0.6082 | 97 |
| dynacausal_heldout_productcatalogservice | 0 | 31 | 66 | 0.6804 | 97 |
| dynacausal_heldout_recommendationservice | 0 | 37 | 60 | 0.6186 | 97 |
| metric_jump | 15 | 7 | 90 | 0.9278 | 97 |
| error_count | 90.0000 | 6 | 91 | 0.9381 | 97 |

**4. Share of windows with top score above threshold**

| method | threshold | no-fault runs | n win | pre-fault | n win | during fault | n win |
|---|---|---|---|---|---|---|---|
| dynacausal_causal | 0.5 | n/a | 0 | 0.4670 | 379 | 0.3707 | 1079 |
| dynacausal_causal | 0.7 | n/a | 0 | 0.4063 | 379 | 0.2808 | 1079 |
| dynacausal_causal | 0.9 | n/a | 0 | 0.3430 | 379 | 0.2289 | 1079 |
| dynacausal_heldout_checkoutservice | 0.5 | n/a | 0 | 0.1821 | 379 | 0.1362 | 1079 |
| dynacausal_heldout_checkoutservice | 0.7 | n/a | 0 | 0.1451 | 379 | 0.1335 | 1079 |
| dynacausal_heldout_checkoutservice | 0.9 | n/a | 0 | 0.1055 | 379 | 0.1214 | 1079 |
| dynacausal_heldout_currencyservice | 0.5 | n/a | 0 | 0.6913 | 379 | 0.3624 | 1079 |
| dynacausal_heldout_currencyservice | 0.7 | n/a | 0 | 0.6807 | 379 | 0.3513 | 1079 |
| dynacausal_heldout_currencyservice | 0.9 | n/a | 0 | 0.6544 | 379 | 0.3272 | 1079 |
| dynacausal_heldout_emailservice | 0.5 | n/a | 0 | 0.2243 | 379 | 0.1344 | 1079 |
| dynacausal_heldout_emailservice | 0.7 | n/a | 0 | 0.2005 | 379 | 0.1196 | 1079 |
| dynacausal_heldout_emailservice | 0.9 | n/a | 0 | 0.1689 | 379 | 0.1084 | 1079 |
| dynacausal_heldout_productcatalogservice | 0.5 | n/a | 0 | 0.4670 | 379 | 0.2271 | 1079 |
| dynacausal_heldout_productcatalogservice | 0.7 | n/a | 0 | 0.4380 | 379 | 0.2085 | 1079 |
| dynacausal_heldout_productcatalogservice | 0.9 | n/a | 0 | 0.3668 | 379 | 0.1668 | 1079 |
| dynacausal_heldout_recommendationservice | 0.5 | n/a | 0 | 0.3773 | 379 | 0.2224 | 1079 |
| dynacausal_heldout_recommendationservice | 0.7 | n/a | 0 | 0.3536 | 379 | 0.1946 | 1079 |
| dynacausal_heldout_recommendationservice | 0.9 | n/a | 0 | 0.3219 | 379 | 0.1733 | 1079 |

**5a. Per fault type** (at = at fault time, free = without fault time; baro_inject has only at, baro_cpd only free, the other side counts every run as last)

| method | group | n | at AC@1 | at AC@3 | at AC@5 | at MRR | free AC@1 | free AC@3 | free AC@5 | free MRR |
|---|---|---|---|---|---|---|---|---|---|---|
| baro_cpd | cpu | 26 | 0.0000 | 0.0000 | 0.0000 | 0.0833 | 0.1538 | 0.5000 | 0.6538 | 0.3855 |
| baro_cpd | delay | 21 | 0.0000 | 0.0000 | 0.0000 | 0.0833 | 0.1429 | 0.3810 | 0.5714 | 0.3491 |
| baro_cpd | disk | 8 | 0.0000 | 0.0000 | 0.0000 | 0.0833 | 0.0000 | 0.2500 | 0.3750 | 0.2206 |
| baro_cpd | loss | 23 | 0.0000 | 0.0000 | 0.0000 | 0.0833 | 0.1739 | 0.4348 | 0.6522 | 0.3840 |
| baro_cpd | mem | 12 | 0.0000 | 0.0000 | 0.0000 | 0.0833 | 0.1667 | 0.6667 | 0.7500 | 0.4118 |
| baro_cpd | socket | 7 | 0.0000 | 0.0000 | 0.0000 | 0.0833 | 0.0000 | 0.0000 | 0.0000 | 0.1077 |
| baro_cpd_used | cpu | 26 | 0.0000 | 0.0000 | 0.0000 | 0.0833 | 0.8846 | 1.0000 | 1.0000 | 0.9423 |
| baro_cpd_used | delay | 21 | 0.0000 | 0.0000 | 0.0000 | 0.0833 | 0.4762 | 0.7143 | 0.8095 | 0.6263 |
| baro_cpd_used | disk | 8 | 0.0000 | 0.0000 | 0.0000 | 0.0833 | 0.0000 | 0.1250 | 0.3750 | 0.1906 |
| baro_cpd_used | loss | 23 | 0.0000 | 0.0000 | 0.0000 | 0.0833 | 0.0435 | 0.5217 | 0.7391 | 0.3207 |
| baro_cpd_used | mem | 12 | 0.0000 | 0.0000 | 0.0000 | 0.0833 | 0.2500 | 0.7500 | 0.9167 | 0.5181 |
| baro_cpd_used | socket | 7 | 0.0000 | 0.0000 | 0.0000 | 0.0833 | 0.1429 | 0.2857 | 0.5714 | 0.3206 |
| baro_inject | cpu | 26 | 0.1538 | 0.4615 | 0.6923 | 0.3886 | 0.0000 | 0.0000 | 0.0000 | 0.0833 |
| baro_inject | delay | 21 | 0.1429 | 0.4286 | 0.5714 | 0.3626 | 0.0000 | 0.0000 | 0.0000 | 0.0833 |
| baro_inject | disk | 8 | 0.0000 | 0.5000 | 0.5000 | 0.2644 | 0.0000 | 0.0000 | 0.0000 | 0.0833 |
| baro_inject | loss | 23 | 0.1739 | 0.4348 | 0.6522 | 0.4031 | 0.0000 | 0.0000 | 0.0000 | 0.0833 |
| baro_inject | mem | 12 | 0.1667 | 0.6667 | 0.7500 | 0.4292 | 0.0000 | 0.0000 | 0.0000 | 0.0833 |
| baro_inject | socket | 7 | 0.0000 | 0.1429 | 0.1429 | 0.1777 | 0.0000 | 0.0000 | 0.0000 | 0.0833 |
| baro_inject_used | cpu | 26 | 0.9231 | 1.0000 | 1.0000 | 0.9551 | 0.0000 | 0.0000 | 0.0000 | 0.0833 |
| baro_inject_used | delay | 21 | 0.5238 | 0.7143 | 0.9048 | 0.6711 | 0.0000 | 0.0000 | 0.0000 | 0.0833 |
| baro_inject_used | disk | 8 | 0.0000 | 0.3750 | 0.5000 | 0.2312 | 0.0000 | 0.0000 | 0.0000 | 0.0833 |
| baro_inject_used | loss | 23 | 0.3478 | 0.6957 | 0.8696 | 0.5576 | 0.0000 | 0.0000 | 0.0000 | 0.0833 |
| baro_inject_used | mem | 12 | 0.5000 | 0.9167 | 0.9167 | 0.7202 | 0.0000 | 0.0000 | 0.0000 | 0.0833 |
| baro_inject_used | socket | 7 | 0.0000 | 0.4286 | 0.5714 | 0.2520 | 0.0000 | 0.0000 | 0.0000 | 0.0833 |
| dynacausal_causal | cpu | 26 | 0.9615 | 0.9615 | 0.9615 | 0.9670 | 0.6538 | 0.7692 | 0.8846 | 0.7559 |
| dynacausal_causal | delay | 21 | 0.5714 | 0.7619 | 0.9524 | 0.7139 | 0.2381 | 0.7143 | 0.7143 | 0.4747 |
| dynacausal_causal | disk | 8 | 0.1250 | 0.3750 | 0.6250 | 0.3260 | 0.1250 | 0.3750 | 0.5000 | 0.2952 |
| dynacausal_causal | loss | 23 | 0.3478 | 0.6087 | 0.7391 | 0.5208 | 0.3043 | 0.4783 | 0.5652 | 0.4583 |
| dynacausal_causal | mem | 12 | 0.3333 | 0.7500 | 0.7500 | 0.5152 | 0.4167 | 0.6667 | 0.7500 | 0.5491 |
| dynacausal_causal | socket | 7 | 0.2857 | 0.2857 | 0.4286 | 0.3921 | 0.2857 | 0.4286 | 0.7143 | 0.4690 |
| dynacausal_heldout_checkoutservice | cpu | 26 | 0.7308 | 0.8077 | 0.9615 | 0.7953 | 0.6923 | 0.8846 | 0.8846 | 0.7930 |
| dynacausal_heldout_checkoutservice | delay | 21 | 0.0000 | 0.0000 | 0.0476 | 0.1316 | 0.1429 | 0.3333 | 0.5714 | 0.3397 |
| dynacausal_heldout_checkoutservice | disk | 8 | 0.2500 | 0.2500 | 0.3750 | 0.3597 | 0.1250 | 0.1250 | 0.1250 | 0.2419 |
| dynacausal_heldout_checkoutservice | loss | 23 | 0.3478 | 0.4783 | 0.6957 | 0.4873 | 0.3043 | 0.6087 | 0.7391 | 0.5110 |
| dynacausal_heldout_checkoutservice | mem | 12 | 0.1667 | 0.1667 | 0.5833 | 0.3190 | 0.3333 | 0.5833 | 0.8333 | 0.5292 |
| dynacausal_heldout_checkoutservice | socket | 7 | 0.2857 | 0.4286 | 0.4286 | 0.4226 | 0.1429 | 0.5714 | 0.7143 | 0.3823 |
| dynacausal_heldout_currencyservice | cpu | 26 | 0.4231 | 0.6538 | 0.9231 | 0.6010 | 0.3462 | 0.6538 | 0.9231 | 0.5487 |
| dynacausal_heldout_currencyservice | delay | 21 | 0.0476 | 0.0476 | 0.2857 | 0.1925 | 0.1429 | 0.3333 | 0.4762 | 0.3438 |
| dynacausal_heldout_currencyservice | disk | 8 | 0.1250 | 0.3750 | 0.5000 | 0.3323 | 0.0000 | 0.1250 | 0.1250 | 0.1771 |
| dynacausal_heldout_currencyservice | loss | 23 | 0.2609 | 0.4783 | 0.6957 | 0.4437 | 0.1739 | 0.3478 | 0.6957 | 0.3659 |
| dynacausal_heldout_currencyservice | mem | 12 | 0.2500 | 0.4167 | 0.5833 | 0.3969 | 0.1667 | 0.5833 | 0.8333 | 0.4433 |
| dynacausal_heldout_currencyservice | socket | 7 | 0.2857 | 0.4286 | 0.5714 | 0.4214 | 0.2857 | 0.5714 | 0.7143 | 0.5051 |
| dynacausal_heldout_emailservice | cpu | 26 | 0.6923 | 0.8077 | 0.9231 | 0.7908 | 0.6154 | 0.8462 | 0.8846 | 0.7378 |
| dynacausal_heldout_emailservice | delay | 21 | 0.0000 | 0.0952 | 0.2857 | 0.1751 | 0.0952 | 0.3810 | 0.5714 | 0.3372 |
| dynacausal_heldout_emailservice | disk | 8 | 0.2500 | 0.2500 | 0.5000 | 0.3812 | 0.0000 | 0.2500 | 0.5000 | 0.2431 |
| dynacausal_heldout_emailservice | loss | 23 | 0.3043 | 0.4348 | 0.5217 | 0.4561 | 0.2174 | 0.4348 | 0.5217 | 0.4150 |
| dynacausal_heldout_emailservice | mem | 12 | 0.1667 | 0.3333 | 0.5833 | 0.3580 | 0.3333 | 0.5833 | 0.8333 | 0.5169 |
| dynacausal_heldout_emailservice | socket | 7 | 0.0000 | 0.2857 | 0.4286 | 0.2607 | 0.1429 | 0.2857 | 0.5714 | 0.3276 |
| dynacausal_heldout_productcatalogservice | cpu | 26 | 0.4231 | 0.7308 | 1.0000 | 0.6064 | 0.3846 | 0.6154 | 0.9231 | 0.5651 |
| dynacausal_heldout_productcatalogservice | delay | 21 | 0.0000 | 0.0000 | 0.0952 | 0.1368 | 0.0476 | 0.2857 | 0.4762 | 0.2745 |
| dynacausal_heldout_productcatalogservice | disk | 8 | 0.1250 | 0.2500 | 0.3750 | 0.2993 | 0.0000 | 0.2500 | 0.2500 | 0.2073 |
| dynacausal_heldout_productcatalogservice | loss | 23 | 0.2609 | 0.3913 | 0.6087 | 0.4293 | 0.1739 | 0.3913 | 0.7391 | 0.3952 |
| dynacausal_heldout_productcatalogservice | mem | 12 | 0.2500 | 0.3333 | 0.6667 | 0.3947 | 0.2500 | 0.5000 | 0.6667 | 0.4281 |
| dynacausal_heldout_productcatalogservice | socket | 7 | 0.2857 | 0.4286 | 0.5714 | 0.4433 | 0.2857 | 0.5714 | 0.7143 | 0.4847 |
| dynacausal_heldout_recommendationservice | cpu | 26 | 0.7308 | 0.8462 | 0.9615 | 0.8109 | 0.6154 | 0.8462 | 0.9231 | 0.7519 |
| dynacausal_heldout_recommendationservice | delay | 21 | 0.0000 | 0.0476 | 0.2857 | 0.1666 | 0.0476 | 0.3333 | 0.5238 | 0.2823 |
| dynacausal_heldout_recommendationservice | disk | 8 | 0.1250 | 0.1250 | 0.6250 | 0.2764 | 0.1250 | 0.1250 | 0.3750 | 0.2580 |
| dynacausal_heldout_recommendationservice | loss | 23 | 0.2174 | 0.4783 | 0.6087 | 0.4177 | 0.2609 | 0.5217 | 0.6957 | 0.4530 |
| dynacausal_heldout_recommendationservice | mem | 12 | 0.1667 | 0.2500 | 0.5833 | 0.3281 | 0.2500 | 0.6667 | 0.8333 | 0.4917 |
| dynacausal_heldout_recommendationservice | socket | 7 | 0.1429 | 0.2857 | 0.4286 | 0.3373 | 0.1429 | 0.2857 | 0.8571 | 0.3440 |
| metric_jump | cpu | 26 | 0.0000 | 0.0000 | 0.0000 | 0.0917 | 0.1538 | 0.3462 | 0.3846 | 0.3068 |
| metric_jump | delay | 21 | 0.0952 | 0.0952 | 0.1905 | 0.1946 | 0.0476 | 0.3810 | 0.4762 | 0.2807 |
| metric_jump | disk | 8 | 0.0000 | 0.3750 | 0.7500 | 0.2526 | 0.0000 | 0.2500 | 0.5000 | 0.1982 |
| metric_jump | loss | 23 | 0.0435 | 0.1739 | 0.3043 | 0.1958 | 0.0000 | 0.0000 | 0.1304 | 0.1291 |
| metric_jump | mem | 12 | 0.0000 | 0.0000 | 0.0833 | 0.1221 | 0.0000 | 0.3333 | 0.5000 | 0.2328 |
| metric_jump | socket | 7 | 0.0000 | 0.2857 | 0.4286 | 0.2444 | 0.0000 | 0.2857 | 0.4286 | 0.2196 |
| error_count | cpu | 26 | 0.0385 | 0.3462 | 0.3462 | 0.2468 | 0.0385 | 0.3462 | 0.3462 | 0.2468 |
| error_count | delay | 21 | 0.0000 | 1.0000 | 1.0000 | 0.4762 | 0.0000 | 1.0000 | 1.0000 | 0.4762 |
| error_count | disk | 8 | 0.0000 | 0.0000 | 0.0000 | 0.0833 | 0.0000 | 0.0000 | 0.0000 | 0.0833 |
| error_count | loss | 23 | 0.0435 | 0.8696 | 0.8696 | 0.4601 | 0.0870 | 0.9130 | 0.9130 | 0.5000 |
| error_count | mem | 12 | 0.0000 | 0.9167 | 0.9167 | 0.4375 | 0.0000 | 0.9167 | 0.9167 | 0.4375 |
| error_count | socket | 7 | 0.0000 | 0.1429 | 0.1429 | 0.1190 | 0.0000 | 0.1429 | 0.1429 | 0.1190 |

**5b. Per service** (at = at fault time, free = without fault time; baro_inject has only at, baro_cpd only free, the other side counts every run as last)

| method | group | n | at AC@1 | at AC@3 | at AC@5 | at MRR | free AC@1 | free AC@3 | free AC@5 | free MRR |
|---|---|---|---|---|---|---|---|---|---|---|
| baro_cpd | cartservice | 13 | 0.0000 | 0.0000 | 0.0000 | 0.0833 | 0.8462 | 0.9231 | 0.9231 | 0.8932 |
| baro_cpd | checkoutservice | 7 | 0.0000 | 0.0000 | 0.0000 | 0.0833 | 0.2857 | 0.5714 | 0.7143 | 0.4728 |
| baro_cpd | currencyservice | 14 | 0.0000 | 0.0000 | 0.0000 | 0.0833 | 0.0000 | 0.9286 | 0.9286 | 0.4048 |
| baro_cpd | emailservice | 10 | 0.0000 | 0.0000 | 0.0000 | 0.0833 | 0.0000 | 0.6000 | 0.7000 | 0.3174 |
| baro_cpd | frontend | 12 | 0.0000 | 0.0000 | 0.0000 | 0.0833 | 0.0000 | 0.4167 | 0.5833 | 0.2827 |
| baro_cpd | paymentservice | 9 | 0.0000 | 0.0000 | 0.0000 | 0.0833 | 0.0000 | 0.0000 | 0.4444 | 0.1762 |
| baro_cpd | productcatalogservice | 12 | 0.0000 | 0.0000 | 0.0000 | 0.0833 | 0.0000 | 0.0000 | 0.2500 | 0.1581 |
| baro_cpd | recommendationservice | 10 | 0.0000 | 0.0000 | 0.0000 | 0.0833 | 0.0000 | 0.0000 | 0.2000 | 0.1438 |
| baro_cpd | shippingservice | 10 | 0.0000 | 0.0000 | 0.0000 | 0.0833 | 0.0000 | 0.1000 | 0.3000 | 0.1571 |
| baro_cpd_used | cartservice | 13 | 0.0000 | 0.0000 | 0.0000 | 0.0833 | 0.4615 | 0.9231 | 1.0000 | 0.6859 |
| baro_cpd_used | checkoutservice | 7 | 0.0000 | 0.0000 | 0.0000 | 0.0833 | 0.4286 | 0.5714 | 0.8571 | 0.5548 |
| baro_cpd_used | currencyservice | 14 | 0.0000 | 0.0000 | 0.0000 | 0.0833 | 0.2857 | 0.7143 | 1.0000 | 0.5238 |
| baro_cpd_used | emailservice | 10 | 0.0000 | 0.0000 | 0.0000 | 0.0833 | 0.6000 | 0.6000 | 0.6000 | 0.6424 |
| baro_cpd_used | frontend | 12 | 0.0000 | 0.0000 | 0.0000 | 0.0833 | 0.1667 | 0.5000 | 0.5000 | 0.3807 |
| baro_cpd_used | paymentservice | 9 | 0.0000 | 0.0000 | 0.0000 | 0.0833 | 0.8889 | 1.0000 | 1.0000 | 0.9444 |
| baro_cpd_used | productcatalogservice | 12 | 0.0000 | 0.0000 | 0.0000 | 0.0833 | 0.1667 | 0.5000 | 0.6667 | 0.3871 |
| baro_cpd_used | recommendationservice | 10 | 0.0000 | 0.0000 | 0.0000 | 0.0833 | 0.4000 | 0.7000 | 0.8000 | 0.5817 |
| baro_cpd_used | shippingservice | 10 | 0.0000 | 0.0000 | 0.0000 | 0.0833 | 0.3000 | 0.5000 | 0.8000 | 0.4926 |
| baro_inject | cartservice | 13 | 0.8462 | 0.9231 | 0.9231 | 0.8932 | 0.0000 | 0.0000 | 0.0000 | 0.0833 |
| baro_inject | checkoutservice | 7 | 0.2857 | 0.7143 | 0.7143 | 0.4966 | 0.0000 | 0.0000 | 0.0000 | 0.0833 |
| baro_inject | currencyservice | 14 | 0.0000 | 0.8571 | 0.9286 | 0.4291 | 0.0000 | 0.0000 | 0.0000 | 0.0833 |
| baro_inject | emailservice | 10 | 0.0000 | 0.8000 | 0.9000 | 0.4174 | 0.0000 | 0.0000 | 0.0000 | 0.0833 |
| baro_inject | frontend | 12 | 0.0000 | 0.4167 | 0.6667 | 0.2792 | 0.0000 | 0.0000 | 0.0000 | 0.0833 |
| baro_inject | paymentservice | 9 | 0.0000 | 0.1111 | 0.5556 | 0.2085 | 0.0000 | 0.0000 | 0.0000 | 0.0833 |
| baro_inject | productcatalogservice | 12 | 0.0000 | 0.0000 | 0.2500 | 0.1636 | 0.0000 | 0.0000 | 0.0000 | 0.0833 |
| baro_inject | recommendationservice | 10 | 0.0000 | 0.0000 | 0.2000 | 0.1462 | 0.0000 | 0.0000 | 0.0000 | 0.0833 |
| baro_inject | shippingservice | 10 | 0.0000 | 0.1000 | 0.2000 | 0.1579 | 0.0000 | 0.0000 | 0.0000 | 0.0833 |
| baro_inject_used | cartservice | 13 | 0.6923 | 0.9231 | 0.9231 | 0.8162 | 0.0000 | 0.0000 | 0.0000 | 0.0833 |
| baro_inject_used | checkoutservice | 7 | 0.5714 | 1.0000 | 1.0000 | 0.7143 | 0.0000 | 0.0000 | 0.0000 | 0.0833 |
| baro_inject_used | currencyservice | 14 | 0.5714 | 0.8571 | 0.9286 | 0.7401 | 0.0000 | 0.0000 | 0.0000 | 0.0833 |
| baro_inject_used | emailservice | 10 | 0.6000 | 0.7000 | 0.7000 | 0.6716 | 0.0000 | 0.0000 | 0.0000 | 0.0833 |
| baro_inject_used | frontend | 12 | 0.1667 | 0.4167 | 0.8333 | 0.3806 | 0.0000 | 0.0000 | 0.0000 | 0.0833 |
| baro_inject_used | paymentservice | 9 | 0.6667 | 1.0000 | 1.0000 | 0.8333 | 0.0000 | 0.0000 | 0.0000 | 0.0833 |
| baro_inject_used | productcatalogservice | 12 | 0.4167 | 0.5833 | 0.7500 | 0.5613 | 0.0000 | 0.0000 | 0.0000 | 0.0833 |
| baro_inject_used | recommendationservice | 10 | 0.4000 | 0.8000 | 0.8000 | 0.5892 | 0.0000 | 0.0000 | 0.0000 | 0.0833 |
| baro_inject_used | shippingservice | 10 | 0.5000 | 0.7000 | 0.9000 | 0.6625 | 0.0000 | 0.0000 | 0.0000 | 0.0833 |
| dynacausal_causal | cartservice | 13 | 0.2308 | 0.4615 | 0.6154 | 0.4226 | 0.0769 | 0.1538 | 0.2308 | 0.2356 |
| dynacausal_causal | checkoutservice | 7 | 0.5714 | 0.7143 | 0.8571 | 0.6706 | 0.5714 | 0.8571 | 1.0000 | 0.7024 |
| dynacausal_causal | currencyservice | 14 | 0.2857 | 0.7143 | 0.8571 | 0.5185 | 0.3571 | 0.5714 | 0.6429 | 0.5060 |
| dynacausal_causal | emailservice | 10 | 0.6000 | 0.8000 | 0.8000 | 0.7182 | 0.7000 | 0.9000 | 0.9000 | 0.7924 |
| dynacausal_causal | frontend | 12 | 0.9167 | 0.9167 | 1.0000 | 0.9333 | 0.1667 | 0.5000 | 0.7500 | 0.4016 |
| dynacausal_causal | paymentservice | 9 | 0.7778 | 0.8889 | 0.8889 | 0.8249 | 0.5556 | 0.8889 | 0.8889 | 0.7176 |
| dynacausal_causal | productcatalogservice | 12 | 0.6667 | 0.9167 | 1.0000 | 0.7847 | 0.4167 | 0.8333 | 0.9167 | 0.6231 |
| dynacausal_causal | recommendationservice | 10 | 0.6000 | 0.7000 | 0.7000 | 0.6791 | 0.5000 | 0.8000 | 0.9000 | 0.6683 |
| dynacausal_causal | shippingservice | 10 | 0.3000 | 0.3000 | 0.6000 | 0.4185 | 0.3000 | 0.3000 | 0.4000 | 0.3969 |
| dynacausal_heldout_checkoutservice | cartservice | 13 | 0.1538 | 0.3077 | 0.6154 | 0.3295 | 0.1538 | 0.3846 | 0.8462 | 0.3603 |
| dynacausal_heldout_checkoutservice | checkoutservice | 7 | 0.2857 | 0.5714 | 0.5714 | 0.4444 | 0.2857 | 0.5714 | 0.7143 | 0.4741 |
| dynacausal_heldout_checkoutservice | currencyservice | 14 | 0.1429 | 0.1429 | 0.6429 | 0.3038 | 0.2143 | 0.2857 | 0.5714 | 0.3895 |
| dynacausal_heldout_checkoutservice | emailservice | 10 | 0.7000 | 0.7000 | 0.7000 | 0.7389 | 0.5000 | 0.7000 | 0.7000 | 0.6393 |
| dynacausal_heldout_checkoutservice | frontend | 12 | 0.2500 | 0.2500 | 0.3333 | 0.3452 | 0.2500 | 0.3333 | 0.3333 | 0.3549 |
| dynacausal_heldout_checkoutservice | paymentservice | 9 | 0.4444 | 0.4444 | 0.4444 | 0.5139 | 0.4444 | 0.6667 | 0.6667 | 0.6019 |
| dynacausal_heldout_checkoutservice | productcatalogservice | 12 | 0.5000 | 0.5833 | 0.7500 | 0.6188 | 0.5833 | 1.0000 | 1.0000 | 0.7917 |
| dynacausal_heldout_checkoutservice | recommendationservice | 10 | 0.4000 | 0.4000 | 0.4000 | 0.4681 | 0.5000 | 0.8000 | 0.8000 | 0.6625 |
| dynacausal_heldout_checkoutservice | shippingservice | 10 | 0.3000 | 0.4000 | 0.6000 | 0.4402 | 0.3000 | 0.6000 | 0.7000 | 0.4819 |
| dynacausal_heldout_currencyservice | cartservice | 13 | 0.0769 | 0.1538 | 0.5385 | 0.2611 | 0.0000 | 0.2308 | 0.5385 | 0.2471 |
| dynacausal_heldout_currencyservice | checkoutservice | 7 | 0.5714 | 0.8571 | 1.0000 | 0.7190 | 0.4286 | 0.5714 | 0.7143 | 0.5833 |
| dynacausal_heldout_currencyservice | currencyservice | 14 | 0.2143 | 0.3571 | 0.5000 | 0.3646 | 0.0714 | 0.2857 | 0.6429 | 0.3020 |
| dynacausal_heldout_currencyservice | emailservice | 10 | 0.4000 | 0.7000 | 0.7000 | 0.5854 | 0.2000 | 0.5000 | 0.6000 | 0.4087 |
| dynacausal_heldout_currencyservice | frontend | 12 | 0.3333 | 0.4167 | 0.6667 | 0.4520 | 0.3333 | 0.5000 | 0.5833 | 0.4536 |
| dynacausal_heldout_currencyservice | paymentservice | 9 | 0.3333 | 0.5556 | 0.6667 | 0.4867 | 0.3333 | 0.5556 | 0.7778 | 0.5269 |
| dynacausal_heldout_currencyservice | productcatalogservice | 12 | 0.0000 | 0.3333 | 0.6667 | 0.2794 | 0.0000 | 0.5000 | 0.9167 | 0.3355 |
| dynacausal_heldout_currencyservice | recommendationservice | 10 | 0.5000 | 0.5000 | 0.5000 | 0.5583 | 0.7000 | 0.9000 | 0.9000 | 0.8125 |
| dynacausal_heldout_currencyservice | shippingservice | 10 | 0.0000 | 0.1000 | 0.6000 | 0.2118 | 0.0000 | 0.2000 | 0.5000 | 0.2227 |
| dynacausal_heldout_emailservice | cartservice | 13 | 0.1538 | 0.2308 | 0.5385 | 0.3298 | 0.0769 | 0.0769 | 0.5385 | 0.2559 |
| dynacausal_heldout_emailservice | checkoutservice | 7 | 0.4286 | 0.5714 | 0.5714 | 0.5655 | 0.5714 | 0.7143 | 0.8571 | 0.6893 |
| dynacausal_heldout_emailservice | currencyservice | 14 | 0.1429 | 0.2143 | 0.5714 | 0.3241 | 0.1429 | 0.5000 | 0.6429 | 0.3764 |
| dynacausal_heldout_emailservice | emailservice | 10 | 0.4000 | 0.6000 | 0.7000 | 0.5578 | 0.6000 | 0.7000 | 0.7000 | 0.6903 |
| dynacausal_heldout_emailservice | frontend | 12 | 0.0833 | 0.3333 | 0.4167 | 0.2920 | 0.0833 | 0.5000 | 0.5833 | 0.3433 |
| dynacausal_heldout_emailservice | paymentservice | 9 | 0.3333 | 0.5556 | 0.5556 | 0.4818 | 0.3333 | 0.5556 | 0.5556 | 0.4791 |
| dynacausal_heldout_emailservice | productcatalogservice | 12 | 0.5000 | 0.6667 | 0.8333 | 0.6466 | 0.1667 | 0.8333 | 1.0000 | 0.5278 |
| dynacausal_heldout_emailservice | recommendationservice | 10 | 0.5000 | 0.5000 | 0.5000 | 0.5712 | 0.6000 | 0.7000 | 0.7000 | 0.6958 |
| dynacausal_heldout_emailservice | shippingservice | 10 | 0.3000 | 0.3000 | 0.5000 | 0.4226 | 0.3000 | 0.3000 | 0.5000 | 0.4202 |
| dynacausal_heldout_productcatalogservice | cartservice | 13 | 0.0769 | 0.2308 | 0.6154 | 0.2968 | 0.0000 | 0.2308 | 0.6923 | 0.2469 |
| dynacausal_heldout_productcatalogservice | checkoutservice | 7 | 0.1429 | 0.5714 | 0.7143 | 0.3823 | 0.1429 | 0.8571 | 1.0000 | 0.4405 |
| dynacausal_heldout_productcatalogservice | currencyservice | 14 | 0.1429 | 0.2143 | 0.5714 | 0.3066 | 0.0714 | 0.1429 | 0.4286 | 0.2450 |
| dynacausal_heldout_productcatalogservice | emailservice | 10 | 0.6000 | 0.7000 | 0.7000 | 0.6889 | 0.4000 | 0.6000 | 0.6000 | 0.5546 |
| dynacausal_heldout_productcatalogservice | frontend | 12 | 0.2500 | 0.2500 | 0.3333 | 0.3476 | 0.2500 | 0.3333 | 0.5000 | 0.3856 |
| dynacausal_heldout_productcatalogservice | paymentservice | 9 | 0.5556 | 0.5556 | 0.5556 | 0.6131 | 0.5556 | 0.5556 | 0.6667 | 0.6290 |
| dynacausal_heldout_productcatalogservice | productcatalogservice | 12 | 0.0000 | 0.5000 | 0.8333 | 0.3050 | 0.0000 | 0.6667 | 1.0000 | 0.3847 |
| dynacausal_heldout_productcatalogservice | recommendationservice | 10 | 0.5000 | 0.5000 | 0.5000 | 0.5556 | 0.6000 | 0.8000 | 0.8000 | 0.7292 |
| dynacausal_heldout_productcatalogservice | shippingservice | 10 | 0.0000 | 0.1000 | 0.5000 | 0.2126 | 0.0000 | 0.1000 | 0.6000 | 0.2269 |
| dynacausal_heldout_recommendationservice | cartservice | 13 | 0.1538 | 0.3846 | 0.7692 | 0.3754 | 0.1538 | 0.2308 | 0.7692 | 0.3283 |
| dynacausal_heldout_recommendationservice | checkoutservice | 7 | 0.4286 | 0.5714 | 0.7143 | 0.5799 | 0.5714 | 0.5714 | 0.8571 | 0.6667 |
| dynacausal_heldout_recommendationservice | currencyservice | 14 | 0.1429 | 0.2143 | 0.6429 | 0.3247 | 0.0000 | 0.4286 | 0.6429 | 0.2935 |
| dynacausal_heldout_recommendationservice | emailservice | 10 | 0.5000 | 0.6000 | 0.8000 | 0.6136 | 0.5000 | 0.7000 | 0.8000 | 0.6486 |
| dynacausal_heldout_recommendationservice | frontend | 12 | 0.0833 | 0.1667 | 0.2500 | 0.2244 | 0.0833 | 0.4167 | 0.4167 | 0.2819 |
| dynacausal_heldout_recommendationservice | paymentservice | 9 | 0.2222 | 0.4444 | 0.5556 | 0.3992 | 0.3333 | 0.5556 | 0.7778 | 0.5103 |
| dynacausal_heldout_recommendationservice | productcatalogservice | 12 | 0.4167 | 0.6667 | 0.7500 | 0.5863 | 0.3333 | 0.9167 | 1.0000 | 0.6319 |
| dynacausal_heldout_recommendationservice | recommendationservice | 10 | 0.5000 | 0.5000 | 0.5000 | 0.5556 | 0.6000 | 0.8000 | 0.8000 | 0.7069 |
| dynacausal_heldout_recommendationservice | shippingservice | 10 | 0.3000 | 0.3000 | 0.6000 | 0.4201 | 0.3000 | 0.3000 | 0.5000 | 0.4112 |
| metric_jump | cartservice | 13 | 0.0000 | 0.0769 | 0.0769 | 0.1286 | 0.0769 | 0.5385 | 0.6154 | 0.3472 |
| metric_jump | checkoutservice | 7 | 0.0000 | 0.0000 | 0.2857 | 0.1302 | 0.0000 | 0.0000 | 0.0000 | 0.1064 |
| metric_jump | currencyservice | 14 | 0.0000 | 0.2143 | 0.2857 | 0.1912 | 0.1429 | 0.2857 | 0.5714 | 0.3163 |
| metric_jump | emailservice | 10 | 0.0000 | 0.0000 | 0.1000 | 0.1087 | 0.0000 | 0.0000 | 0.0000 | 0.1227 |
| metric_jump | frontend | 12 | 0.1667 | 0.3333 | 0.4167 | 0.3204 | 0.0833 | 0.1667 | 0.3333 | 0.2469 |
| metric_jump | paymentservice | 9 | 0.0000 | 0.0000 | 0.0000 | 0.0947 | 0.0000 | 0.0000 | 0.0000 | 0.0924 |
| metric_jump | productcatalogservice | 12 | 0.0833 | 0.0833 | 0.3333 | 0.1982 | 0.0000 | 0.4167 | 0.5833 | 0.2796 |
| metric_jump | recommendationservice | 10 | 0.0000 | 0.2000 | 0.3000 | 0.1699 | 0.1000 | 0.6000 | 0.7000 | 0.3236 |
| metric_jump | shippingservice | 10 | 0.0000 | 0.0000 | 0.1000 | 0.1048 | 0.0000 | 0.1000 | 0.2000 | 0.1459 |
| error_count | cartservice | 13 | 0.0000 | 0.7692 | 0.7692 | 0.4038 | 0.0000 | 0.7692 | 0.7692 | 0.4038 |
| error_count | checkoutservice | 7 | 0.0000 | 0.1429 | 0.1429 | 0.1429 | 0.1429 | 0.2857 | 0.2857 | 0.2738 |
| error_count | currencyservice | 14 | 0.0000 | 0.8571 | 0.8571 | 0.4405 | 0.0000 | 0.8571 | 0.8571 | 0.4405 |
| error_count | emailservice | 10 | 0.0000 | 0.3000 | 0.3000 | 0.2083 | 0.0000 | 0.3000 | 0.3000 | 0.2083 |
| error_count | frontend | 12 | 0.1667 | 0.7500 | 0.7500 | 0.4792 | 0.1667 | 0.7500 | 0.7500 | 0.4792 |
| error_count | paymentservice | 9 | 0.0000 | 0.7778 | 0.7778 | 0.2778 | 0.0000 | 0.7778 | 0.7778 | 0.2778 |
| error_count | productcatalogservice | 12 | 0.0000 | 0.6667 | 0.6667 | 0.3611 | 0.0000 | 0.6667 | 0.6667 | 0.3611 |
| error_count | recommendationservice | 10 | 0.0000 | 0.7000 | 0.7000 | 0.3750 | 0.0000 | 0.7000 | 0.7000 | 0.3750 |
| error_count | shippingservice | 10 | 0.0000 | 0.5000 | 0.5000 | 0.2917 | 0.0000 | 0.5000 | 0.5000 | 0.2917 |

**9. Pipeline** (per window = scaling + graph + forward pass; load = reading and bucketing one run's files; for BARO the load column is its whole run time in s)

| method | ms/window median | ms/window p95 | load s/run median | windows scored | windows skipped | peak RSS MB | share of inputs outside 0..1 |
|---|---|---|---|---|---|---|---|
| baro_cpd | n/a | n/a | 805.2162 | n/a | n/a | n/a | n/a |
| baro_cpd_used | n/a | n/a | 486.6097 | n/a | n/a | n/a | n/a |
| baro_inject | n/a | n/a | 0.2347 | n/a | n/a | n/a | n/a |
| baro_inject_used | n/a | n/a | 0.0901 | n/a | n/a | n/a | n/a |
| dynacausal_causal | 6.6220 | 9.5810 | 1.0867 | 5514 | 1296 | 475.4648 | 0.0000 |
| dynacausal_heldout_checkoutservice | 6.5280 | 9.5374 | 1.0760 | 5514 | 1296 | 473.0117 | 0.0000 |
| dynacausal_heldout_currencyservice | 6.6493 | 9.9493 | 1.0625 | 5514 | 1296 | 474.0117 | 0.0000 |
| dynacausal_heldout_emailservice | 6.3557 | 9.1808 | 1.0572 | 5514 | 1296 | 474.4453 | 0.0000 |
| dynacausal_heldout_productcatalogservice | 5.9323 | 9.1899 | 1.0859 | 5514 | 1296 | 471.1562 | 0.0000 |
| dynacausal_heldout_recommendationservice | 6.1146 | 8.9298 | 1.0954 | 5514 | 1296 | 474.6172 | 0.0000 |

**8. Held-out service (model retrained on D1 without one root-cause service; batch A, at fault time and without fault time)**

| held-out service | subset | runs with that service faulted: n | held-out model AC@1 at fault | full model AC@1 at fault | held-out model AC@1 no fault time | full model AC@1 no fault time | other runs: n | held-out model AC@1 at fault | full model AC@1 at fault |
|---|---|---|---|---|---|---|---|---|---|
| checkoutservice | all | 18 | 0.1111 | 0.3333 | 0.1111 | 0.3333 | 144 | 0.2708 | 0.4167 |
| checkoutservice | impactful | 7 | 0.2857 | 0.5714 | 0.2857 | 0.5714 | 90 | 0.3444 | 0.5333 |
| currencyservice | all | 18 | 0.1667 | 0.2222 | 0.0556 | 0.2778 | 144 | 0.2500 | 0.4306 |
| currencyservice | impactful | 14 | 0.2143 | 0.2857 | 0.0714 | 0.3571 | 83 | 0.2530 | 0.5783 |
| emailservice | all | 18 | 0.2222 | 0.5000 | 0.4444 | 0.5556 | 144 | 0.2361 | 0.3958 |
| emailservice | impactful | 10 | 0.4000 | 0.6000 | 0.6000 | 0.7000 | 87 | 0.2874 | 0.5287 |
| productcatalogservice | all | 18 | 0.2222 | 0.4444 | 0.0556 | 0.2778 | 144 | 0.2361 | 0.4028 |
| productcatalogservice | impactful | 12 | 0.0000 | 0.6667 | 0.0000 | 0.4167 | 85 | 0.2706 | 0.5176 |
| recommendationservice | all | 18 | 0.4444 | 0.5556 | 0.4444 | 0.4444 | 144 | 0.2222 | 0.3889 |
| recommendationservice | impactful | 10 | 0.5000 | 0.6000 | 0.6000 | 0.5000 | 87 | 0.2644 | 0.5287 |


### Batch A0: 20 no-fault runs (recorded 25 Nov and 1 Dec 2026)

680 windows scored by `dynacausal_causal`. Share of windows whose top score
is above the threshold: 0.5: 0.20147058823529412; 0.7: 0.17058823529411765;
0.9: 0.1338235294117647. Service on top (windows): recommendationservice 166,
frontend 117, emailservice 112, productcatalogservice 100, paymentservice 93,
cartservice 29, checkoutservice 25, loadgenerator 19, adservice 7, redis 5,
currencyservice 5, shippingservice 2. Rankings: `results/live_ext/A0/`.

### Batch B, trace sampling: built on the laptop from batch A (deviation from the task)

The services ignore the sampler setting, so sampling is applied at export by
trace id. The 10% and 1% settings were therefore not recorded separately:
`scripts/sample_traces.py` applies the same rule to the 60 batch A runs of
the 5 D1 services with cpu, mem, delay and loss (3 reps). Spans kept:
294778 of 2944480 (0.10011207411835027) and 29141 (0.009896823887409662).
43 of the 60 runs are impactful. BARO reads only metrics, so its results do
not change with the sampling rate.

| sampling | method | subset | n | AC@1 at fault | MRR at fault | AC@1 no fault time | MRR no fault time |
|---|---|---|---|---|---|---|---|
| 100% | dynacausal_causal | all | 60 | 0.5667 | 0.7037 | 0.5000 | 0.6646 |
| 100% | dynacausal_causal | impactful | 43 | 0.6279 | 0.7564 | 0.5349 | 0.6907 |
| 10% | dynacausal_causal | all | 60 | 0.3500 | 0.5699 | 0.2833 | 0.4676 |
| 10% | dynacausal_causal | impactful | 43 | 0.4186 | 0.6225 | 0.3023 | 0.4712 |
| 1% | dynacausal_causal | all | 60 | 0.3500 | 0.4915 | 0.3000 | 0.4511 |
| 1% | dynacausal_causal | impactful | 43 | 0.4419 | 0.5695 | 0.3023 | 0.4743 |
| 100% | error_count | all | 60 | 0.0167 | 0.3764 | 0.0333 | 0.3986 |
| 100% | error_count | impactful | 43 | 0.0000 | 0.3837 | 0.0233 | 0.4050 |
| 10% | error_count | all | 60 | 0.0500 | 0.3528 | 0.0500 | 0.3458 |
| 10% | error_count | impactful | 43 | 0.0698 | 0.3818 | 0.0698 | 0.3818 |
| 1% | error_count | all | 60 | 0.0000 | 0.1778 | 0.0000 | 0.1917 |
| 1% | error_count | impactful | 43 | 0.0000 | 0.1996 | 0.0000 | 0.2093 |
| 100% | metric_jump | all | 60 | 0.0167 | 0.1399 | 0.0667 | 0.2580 |
| 100% | metric_jump | impactful | 43 | 0.0233 | 0.1474 | 0.0698 | 0.2491 |
| 10% | metric_jump | all | 60 | 0.0500 | 0.1797 | 0.0333 | 0.2257 |
| 10% | metric_jump | impactful | 43 | 0.0698 | 0.2073 | 0.0233 | 0.2425 |
| 1% | metric_jump | all | 60 | 0.0167 | 0.1381 | 0.0667 | 0.2256 |
| 1% | metric_jump | impactful | 43 | 0.0233 | 0.1555 | 0.0233 | 0.1974 |

### Batch B, scrape interval: 5, 30 and 60 s (recorded 1 to 2 Dec 2026)

20 runs per setting: the 5 D1 services with cpu, mem, delay and loss, one
repetition. Impactful: 17 of 20 at 5 s, 16 at 30 s, 13 at 60 s. The 15 s rows
are the 60 batch A runs of the same services and faults (3 repetitions,
recorded a week earlier), so that row has three times the runs. The exported
metrics file has one row per second at every setting; the scrape interval
changes how often the values in it change. With 20 runs one run is
0.05 of AC@1. Per-run rankings: `results/live_ext/B_scrape<5s|30s|60s>/`.

| setting | method | subset | n | AC@1 at fault | MRR at fault | AC@1 no fault time | MRR no fault time |
|---|---|---|---|---|---|---|---|
| 5s | dynacausal_causal | all | 20 | 0.5000 | 0.6892 | 0.3500 | 0.5489 |
| 5s | dynacausal_causal | impactful | 17 | 0.5294 | 0.7078 | 0.3529 | 0.5693 |
| 5s | baro_inject_used | all | 20 | 0.5500 | 0.6981 | n/a | n/a |
| 5s | baro_inject_used | impactful | 17 | 0.5294 | 0.6742 | n/a | n/a |
| 5s | baro_cpd_used | all | 20 | n/a | n/a | 0.3500 | 0.5644 |
| 5s | baro_cpd_used | impactful | 17 | n/a | n/a | 0.3529 | 0.5640 |
| 15s | dynacausal_causal | all | 60 | 0.5667 | 0.7037 | 0.5000 | 0.6646 |
| 15s | dynacausal_causal | impactful | 43 | 0.6279 | 0.7564 | 0.5349 | 0.6907 |
| 15s | baro_inject_used | all | 60 | 0.6333 | 0.7620 | n/a | n/a |
| 15s | baro_inject_used | impactful | 43 | 0.6279 | 0.7555 | n/a | n/a |
| 15s | baro_cpd_used | all | 60 | n/a | n/a | 0.5000 | 0.6568 |
| 15s | baro_cpd_used | impactful | 43 | n/a | n/a | 0.4419 | 0.6138 |
| 30s | dynacausal_causal | all | 20 | 0.3500 | 0.5767 | 0.2500 | 0.4705 |
| 30s | dynacausal_causal | impactful | 16 | 0.3125 | 0.5687 | 0.2500 | 0.4762 |
| 30s | baro_inject_used | all | 20 | 0.5000 | 0.6856 | n/a | n/a |
| 30s | baro_inject_used | impactful | 16 | 0.5000 | 0.6694 | n/a | n/a |
| 30s | baro_cpd_used | all | 20 | n/a | n/a | 0.4000 | 0.6031 |
| 30s | baro_cpd_used | impactful | 16 | n/a | n/a | 0.4375 | 0.6268 |
| 60s | dynacausal_causal | all | 20 | 0.4500 | 0.6350 | 0.4000 | 0.5848 |
| 60s | dynacausal_causal | impactful | 13 | 0.3846 | 0.5974 | 0.3077 | 0.5356 |
| 60s | baro_inject_used | all | 20 | 0.6500 | 0.7460 | n/a | n/a |
| 60s | baro_inject_used | impactful | 13 | 0.5385 | 0.6606 | n/a | n/a |
| 60s | baro_cpd_used | all | 20 | n/a | n/a | 0.4000 | 0.6062 |
| 60s | baro_cpd_used | impactful | 13 | n/a | n/a | 0.3846 | 0.5801 |

### Batch C, unseen fault types: dns, time, restart, podkill (recorded 2 Dec 2026)

40 runs: the 5 D1 services x 4 fault types x 2 repetitions. None of these
fault types is in the model's training data. 13 of the 40 runs are impactful:
dns 2 of 10, time 2 of 10, restart 4 of 10, podkill 5 of 10. With 40 runs one
run is 0.025 of AC@1; with 13 it is 0.0769. Table 5a below is the per unseen
fault type table (table 7 of the task). Per-run rankings: `results/live_ext/C/<method>/`.

Runs: 40 fault runs, of which 13 impactful; 0 no-fault runs.

#### Subset: all fault runs (n=40)

**1. Accuracy at fault time (window starting at inject)**

| method | AC@1 | AC@3 | AC@5 | Avg@5 | MRR | n |
|---|---|---|---|---|---|---|
| baro_inject | 0.0000 | 0.4000 | 0.4500 | 0.3000 | 0.2484 | 40 |
| baro_inject_used | 0.2750 | 0.5000 | 0.6500 | 0.4950 | 0.4557 | 40 |
| dynacausal_causal | 0.0500 | 0.2250 | 0.4250 | 0.2200 | 0.2384 | 40 |
| metric_jump | 0.1750 | 0.3500 | 0.4000 | 0.3250 | 0.3285 | 40 |
| error_count | 0.0000 | 0.4250 | 0.4500 | 0.3500 | 0.2646 | 40 |

**2. Accuracy without fault time (method's own choice of when)**

| method | AC@1 | AC@3 | AC@5 | Avg@5 | MRR | n |
|---|---|---|---|---|---|---|
| baro_cpd_used | 0.2500 | 0.4500 | 0.5750 | 0.4250 | 0.4096 | 40 |
| dynacausal_causal | 0.1250 | 0.3000 | 0.5750 | 0.3200 | 0.3100 | 40 |
| metric_jump | 0.0750 | 0.2750 | 0.4500 | 0.2650 | 0.2635 | 40 |
| error_count | 0.0250 | 0.4750 | 0.4750 | 0.3850 | 0.2938 | 40 |

**3. Time to diagnosis**

| method | median s (diagnosed runs) | diagnosed | never within fault | share never | n |
|---|---|---|---|---|---|
| dynacausal_causal | 60 | 15 | 25 | 0.6250 | 40 |
| metric_jump | 0.0000 | 8 | 32 | 0.8000 | 40 |
| error_count | 30 | 1 | 39 | 0.9750 | 40 |

**4. Share of windows with top score above threshold**

| method | threshold | no-fault runs | n win | pre-fault | n win | during fault | n win |
|---|---|---|---|---|---|---|---|
| dynacausal_causal | 0.5 | n/a | 0 | 0.4393 | 173 | 0.1392 | 431 |
| dynacausal_causal | 0.7 | n/a | 0 | 0.3873 | 173 | 0.1021 | 431 |
| dynacausal_causal | 0.9 | n/a | 0 | 0.3179 | 173 | 0.0766 | 431 |

**5a. Per fault type** (at = at fault time, free = without fault time; baro_inject has only at, baro_cpd only free, the other side counts every run as last)

| method | group | n | at AC@1 | at AC@3 | at AC@5 | at MRR | free AC@1 | free AC@3 | free AC@5 | free MRR |
|---|---|---|---|---|---|---|---|---|---|---|
| baro_cpd_used | dns | 10 | 0.0000 | 0.0000 | 0.0000 | 0.0833 | 0.3000 | 0.3000 | 0.3000 | 0.3760 |
| baro_cpd_used | podkill | 10 | 0.0000 | 0.0000 | 0.0000 | 0.0833 | 0.4000 | 0.7000 | 0.7000 | 0.5524 |
| baro_cpd_used | restart | 10 | 0.0000 | 0.0000 | 0.0000 | 0.0833 | 0.3000 | 0.8000 | 1.0000 | 0.5617 |
| baro_cpd_used | time | 10 | 0.0000 | 0.0000 | 0.0000 | 0.0833 | 0.0000 | 0.0000 | 0.3000 | 0.1484 |
| baro_inject | dns | 10 | 0.0000 | 0.4000 | 0.4000 | 0.2360 | 0.0000 | 0.0000 | 0.0000 | 0.0833 |
| baro_inject | podkill | 10 | 0.0000 | 0.4000 | 0.5000 | 0.2661 | 0.0000 | 0.0000 | 0.0000 | 0.0833 |
| baro_inject | restart | 10 | 0.0000 | 0.4000 | 0.5000 | 0.2554 | 0.0000 | 0.0000 | 0.0000 | 0.0833 |
| baro_inject | time | 10 | 0.0000 | 0.4000 | 0.4000 | 0.2362 | 0.0000 | 0.0000 | 0.0000 | 0.0833 |
| baro_inject_used | dns | 10 | 0.2000 | 0.2000 | 0.4000 | 0.3227 | 0.0000 | 0.0000 | 0.0000 | 0.0833 |
| baro_inject_used | podkill | 10 | 0.4000 | 0.8000 | 0.8000 | 0.6008 | 0.0000 | 0.0000 | 0.0000 | 0.0833 |
| baro_inject_used | restart | 10 | 0.5000 | 0.8000 | 0.9000 | 0.6850 | 0.0000 | 0.0000 | 0.0000 | 0.0833 |
| baro_inject_used | time | 10 | 0.0000 | 0.2000 | 0.5000 | 0.2143 | 0.0000 | 0.0000 | 0.0000 | 0.0833 |
| dynacausal_causal | dns | 10 | 0.1000 | 0.3000 | 0.5000 | 0.2719 | 0.2000 | 0.4000 | 0.8000 | 0.3961 |
| dynacausal_causal | podkill | 10 | 0.0000 | 0.2000 | 0.4000 | 0.2162 | 0.1000 | 0.2000 | 0.4000 | 0.2545 |
| dynacausal_causal | restart | 10 | 0.1000 | 0.3000 | 0.5000 | 0.3035 | 0.0000 | 0.3000 | 0.6000 | 0.2287 |
| dynacausal_causal | time | 10 | 0.0000 | 0.1000 | 0.3000 | 0.1620 | 0.2000 | 0.3000 | 0.5000 | 0.3608 |
| metric_jump | dns | 10 | 0.4000 | 0.6000 | 0.6000 | 0.5244 | 0.0000 | 0.4000 | 0.6000 | 0.2453 |
| metric_jump | podkill | 10 | 0.2000 | 0.2000 | 0.2000 | 0.2698 | 0.0000 | 0.0000 | 0.3000 | 0.1677 |
| metric_jump | restart | 10 | 0.0000 | 0.3000 | 0.3000 | 0.2060 | 0.1000 | 0.4000 | 0.4000 | 0.3094 |
| metric_jump | time | 10 | 0.1000 | 0.3000 | 0.5000 | 0.3137 | 0.2000 | 0.3000 | 0.5000 | 0.3318 |
| error_count | dns | 10 | 0.0000 | 0.0000 | 0.0000 | 0.0833 | 0.0000 | 0.0000 | 0.0000 | 0.0833 |
| error_count | podkill | 10 | 0.0000 | 1.0000 | 1.0000 | 0.5000 | 0.0000 | 1.0000 | 1.0000 | 0.5000 |
| error_count | restart | 10 | 0.0000 | 0.7000 | 0.8000 | 0.3917 | 0.1000 | 0.9000 | 0.9000 | 0.5083 |
| error_count | time | 10 | 0.0000 | 0.0000 | 0.0000 | 0.0833 | 0.0000 | 0.0000 | 0.0000 | 0.0833 |

**5b. Per service** (at = at fault time, free = without fault time; baro_inject has only at, baro_cpd only free, the other side counts every run as last)

| method | group | n | at AC@1 | at AC@3 | at AC@5 | at MRR | free AC@1 | free AC@3 | free AC@5 | free MRR |
|---|---|---|---|---|---|---|---|---|---|---|
| baro_cpd_used | checkoutservice | 8 | 0.0000 | 0.0000 | 0.0000 | 0.0833 | 0.2500 | 0.5000 | 0.6250 | 0.4118 |
| baro_cpd_used | currencyservice | 8 | 0.0000 | 0.0000 | 0.0000 | 0.0833 | 0.0000 | 0.5000 | 0.5000 | 0.2626 |
| baro_cpd_used | emailservice | 8 | 0.0000 | 0.0000 | 0.0000 | 0.0833 | 0.6250 | 0.7500 | 0.7500 | 0.7232 |
| baro_cpd_used | productcatalogservice | 8 | 0.0000 | 0.0000 | 0.0000 | 0.0833 | 0.0000 | 0.0000 | 0.3750 | 0.1523 |
| baro_cpd_used | recommendationservice | 8 | 0.0000 | 0.0000 | 0.0000 | 0.0833 | 0.3750 | 0.5000 | 0.6250 | 0.4982 |
| baro_inject | checkoutservice | 8 | 0.0000 | 1.0000 | 1.0000 | 0.5000 | 0.0000 | 0.0000 | 0.0000 | 0.0833 |
| baro_inject | currencyservice | 8 | 0.0000 | 0.0000 | 0.2500 | 0.1415 | 0.0000 | 0.0000 | 0.0000 | 0.0833 |
| baro_inject | emailservice | 8 | 0.0000 | 1.0000 | 1.0000 | 0.3333 | 0.0000 | 0.0000 | 0.0000 | 0.0833 |
| baro_inject | productcatalogservice | 8 | 0.0000 | 0.0000 | 0.0000 | 0.1350 | 0.0000 | 0.0000 | 0.0000 | 0.0833 |
| baro_inject | recommendationservice | 8 | 0.0000 | 0.0000 | 0.0000 | 0.1322 | 0.0000 | 0.0000 | 0.0000 | 0.0833 |
| baro_inject_used | checkoutservice | 8 | 0.2500 | 0.6250 | 0.8750 | 0.5179 | 0.0000 | 0.0000 | 0.0000 | 0.0833 |
| baro_inject_used | currencyservice | 8 | 0.1250 | 0.5000 | 0.5000 | 0.3490 | 0.0000 | 0.0000 | 0.0000 | 0.0833 |
| baro_inject_used | emailservice | 8 | 0.7500 | 0.7500 | 1.0000 | 0.8063 | 0.0000 | 0.0000 | 0.0000 | 0.0833 |
| baro_inject_used | productcatalogservice | 8 | 0.0000 | 0.1250 | 0.3750 | 0.1655 | 0.0000 | 0.0000 | 0.0000 | 0.0833 |
| baro_inject_used | recommendationservice | 8 | 0.2500 | 0.5000 | 0.5000 | 0.4397 | 0.0000 | 0.0000 | 0.0000 | 0.0833 |
| dynacausal_causal | checkoutservice | 8 | 0.0000 | 0.2500 | 0.2500 | 0.1894 | 0.0000 | 0.1250 | 0.5000 | 0.2169 |
| dynacausal_causal | currencyservice | 8 | 0.1250 | 0.3750 | 0.6250 | 0.3588 | 0.0000 | 0.3750 | 0.6250 | 0.2514 |
| dynacausal_causal | emailservice | 8 | 0.1250 | 0.3750 | 0.5000 | 0.3015 | 0.3750 | 0.5000 | 0.6250 | 0.4920 |
| dynacausal_causal | productcatalogservice | 8 | 0.0000 | 0.1250 | 0.5000 | 0.1871 | 0.1250 | 0.2500 | 0.6250 | 0.3116 |
| dynacausal_causal | recommendationservice | 8 | 0.0000 | 0.0000 | 0.2500 | 0.1551 | 0.1250 | 0.2500 | 0.5000 | 0.2781 |
| metric_jump | checkoutservice | 8 | 0.0000 | 0.2500 | 0.2500 | 0.1564 | 0.0000 | 0.2500 | 0.3750 | 0.1764 |
| metric_jump | currencyservice | 8 | 0.0000 | 0.2500 | 0.2500 | 0.1999 | 0.0000 | 0.1250 | 0.2500 | 0.2059 |
| metric_jump | emailservice | 8 | 0.0000 | 0.0000 | 0.1250 | 0.1193 | 0.0000 | 0.0000 | 0.0000 | 0.1134 |
| metric_jump | productcatalogservice | 8 | 0.5000 | 0.7500 | 0.8750 | 0.6771 | 0.2500 | 0.5000 | 0.7500 | 0.4491 |
| metric_jump | recommendationservice | 8 | 0.3750 | 0.5000 | 0.5000 | 0.4896 | 0.1250 | 0.5000 | 0.8750 | 0.3729 |
| error_count | checkoutservice | 8 | 0.0000 | 0.2500 | 0.2500 | 0.1875 | 0.1250 | 0.3750 | 0.3750 | 0.3021 |
| error_count | currencyservice | 8 | 0.0000 | 0.5000 | 0.5000 | 0.2917 | 0.0000 | 0.5000 | 0.5000 | 0.2917 |
| error_count | emailservice | 8 | 0.0000 | 0.3750 | 0.5000 | 0.2604 | 0.0000 | 0.5000 | 0.5000 | 0.2917 |
| error_count | productcatalogservice | 8 | 0.0000 | 0.5000 | 0.5000 | 0.2917 | 0.0000 | 0.5000 | 0.5000 | 0.2917 |
| error_count | recommendationservice | 8 | 0.0000 | 0.5000 | 0.5000 | 0.2917 | 0.0000 | 0.5000 | 0.5000 | 0.2917 |

#### Subset: impactful fault runs (n=13)

**1. Accuracy at fault time (window starting at inject)**

| method | AC@1 | AC@3 | AC@5 | Avg@5 | MRR | n |
|---|---|---|---|---|---|---|
| baro_inject | 0.0000 | 0.1538 | 0.3077 | 0.1846 | 0.2049 | 13 |
| baro_inject_used | 0.0769 | 0.4615 | 0.5385 | 0.4000 | 0.3210 | 13 |
| dynacausal_causal | 0.0000 | 0.2308 | 0.4615 | 0.2154 | 0.2153 | 13 |
| metric_jump | 0.3077 | 0.4615 | 0.4615 | 0.4308 | 0.4357 | 13 |
| error_count | 0.0000 | 0.6923 | 0.6923 | 0.5538 | 0.3718 | 13 |

**2. Accuracy without fault time (method's own choice of when)**

| method | AC@1 | AC@3 | AC@5 | Avg@5 | MRR | n |
|---|---|---|---|---|---|---|
| baro_cpd_used | 0.0000 | 0.3077 | 0.5385 | 0.2923 | 0.2363 | 13 |
| dynacausal_causal | 0.0000 | 0.1538 | 0.4615 | 0.2154 | 0.2086 | 13 |
| metric_jump | 0.0769 | 0.3846 | 0.4615 | 0.3231 | 0.3010 | 13 |
| error_count | 0.0000 | 0.6923 | 0.6923 | 0.5538 | 0.3718 | 13 |

**3. Time to diagnosis**

| method | median s (diagnosed runs) | diagnosed | never within fault | share never | n |
|---|---|---|---|---|---|
| dynacausal_causal | 75 | 5 | 8 | 0.6154 | 13 |
| metric_jump | 0.0000 | 4 | 9 | 0.6923 | 13 |
| error_count | n/a | 0 | 13 | 1.0000 | 13 |

**4. Share of windows with top score above threshold**

| method | threshold | no-fault runs | n win | pre-fault | n win | during fault | n win |
|---|---|---|---|---|---|---|---|
| dynacausal_causal | 0.5 | n/a | 0 | 0.5690 | 58 | 0.1511 | 139 |
| dynacausal_causal | 0.7 | n/a | 0 | 0.5517 | 58 | 0.1151 | 139 |
| dynacausal_causal | 0.9 | n/a | 0 | 0.4483 | 58 | 0.1007 | 139 |

**5a. Per fault type** (at = at fault time, free = without fault time; baro_inject has only at, baro_cpd only free, the other side counts every run as last)

| method | group | n | at AC@1 | at AC@3 | at AC@5 | at MRR | free AC@1 | free AC@3 | free AC@5 | free MRR |
|---|---|---|---|---|---|---|---|---|---|---|
| baro_cpd_used | dns | 2 | 0.0000 | 0.0000 | 0.0000 | 0.0833 | 0.0000 | 0.0000 | 0.0000 | 0.1181 |
| baro_cpd_used | podkill | 5 | 0.0000 | 0.0000 | 0.0000 | 0.0833 | 0.0000 | 0.4000 | 0.4000 | 0.2382 |
| baro_cpd_used | restart | 4 | 0.0000 | 0.0000 | 0.0000 | 0.0833 | 0.0000 | 0.5000 | 1.0000 | 0.3208 |
| baro_cpd_used | time | 2 | 0.0000 | 0.0000 | 0.0000 | 0.0833 | 0.0000 | 0.0000 | 0.5000 | 0.1806 |
| baro_inject | dns | 2 | 0.0000 | 0.0000 | 0.0000 | 0.1214 | 0.0000 | 0.0000 | 0.0000 | 0.0833 |
| baro_inject | podkill | 5 | 0.0000 | 0.2000 | 0.4000 | 0.2417 | 0.0000 | 0.0000 | 0.0000 | 0.0833 |
| baro_inject | restart | 4 | 0.0000 | 0.0000 | 0.2500 | 0.1503 | 0.0000 | 0.0000 | 0.0000 | 0.0833 |
| baro_inject | time | 2 | 0.0000 | 0.5000 | 0.5000 | 0.3056 | 0.0000 | 0.0000 | 0.0000 | 0.0833 |
| baro_inject_used | dns | 2 | 0.0000 | 0.0000 | 0.0000 | 0.0955 | 0.0000 | 0.0000 | 0.0000 | 0.0833 |
| baro_inject_used | podkill | 5 | 0.2000 | 0.6000 | 0.6000 | 0.4015 | 0.0000 | 0.0000 | 0.0000 | 0.0833 |
| baro_inject_used | restart | 4 | 0.0000 | 0.5000 | 0.7500 | 0.3375 | 0.0000 | 0.0000 | 0.0000 | 0.0833 |
| baro_inject_used | time | 2 | 0.0000 | 0.5000 | 0.5000 | 0.3125 | 0.0000 | 0.0000 | 0.0000 | 0.0833 |
| dynacausal_causal | dns | 2 | 0.0000 | 0.0000 | 0.0000 | 0.1270 | 0.0000 | 0.5000 | 0.5000 | 0.3056 |
| dynacausal_causal | podkill | 5 | 0.0000 | 0.4000 | 0.6000 | 0.2686 | 0.0000 | 0.0000 | 0.2000 | 0.1551 |
| dynacausal_causal | restart | 4 | 0.0000 | 0.2500 | 0.7500 | 0.2528 | 0.0000 | 0.2500 | 0.7500 | 0.2271 |
| dynacausal_causal | time | 2 | 0.0000 | 0.0000 | 0.0000 | 0.0955 | 0.0000 | 0.0000 | 0.5000 | 0.2083 |
| metric_jump | dns | 2 | 0.5000 | 0.5000 | 0.5000 | 0.5455 | 0.0000 | 1.0000 | 1.0000 | 0.4167 |
| metric_jump | podkill | 5 | 0.4000 | 0.4000 | 0.4000 | 0.4533 | 0.0000 | 0.0000 | 0.2000 | 0.1738 |
| metric_jump | restart | 4 | 0.0000 | 0.5000 | 0.5000 | 0.2955 | 0.2500 | 0.5000 | 0.5000 | 0.4444 |
| metric_jump | time | 2 | 0.5000 | 0.5000 | 0.5000 | 0.5625 | 0.0000 | 0.5000 | 0.5000 | 0.2167 |
| error_count | dns | 2 | 0.0000 | 0.0000 | 0.0000 | 0.0833 | 0.0000 | 0.0000 | 0.0000 | 0.0833 |
| error_count | podkill | 5 | 0.0000 | 1.0000 | 1.0000 | 0.5000 | 0.0000 | 1.0000 | 1.0000 | 0.5000 |
| error_count | restart | 4 | 0.0000 | 1.0000 | 1.0000 | 0.5000 | 0.0000 | 1.0000 | 1.0000 | 0.5000 |
| error_count | time | 2 | 0.0000 | 0.0000 | 0.0000 | 0.0833 | 0.0000 | 0.0000 | 0.0000 | 0.0833 |

**5b. Per service** (at = at fault time, free = without fault time; baro_inject has only at, baro_cpd only free, the other side counts every run as last)

| method | group | n | at AC@1 | at AC@3 | at AC@5 | at MRR | free AC@1 | free AC@3 | free AC@5 | free MRR |
|---|---|---|---|---|---|---|---|---|---|---|
| baro_cpd_used | checkoutservice | 2 | 0.0000 | 0.0000 | 0.0000 | 0.0833 | 0.0000 | 0.0000 | 0.5000 | 0.2083 |
| baro_cpd_used | currencyservice | 5 | 0.0000 | 0.0000 | 0.0000 | 0.0833 | 0.0000 | 0.8000 | 0.8000 | 0.3583 |
| baro_cpd_used | productcatalogservice | 5 | 0.0000 | 0.0000 | 0.0000 | 0.0833 | 0.0000 | 0.0000 | 0.4000 | 0.1504 |
| baro_cpd_used | recommendationservice | 1 | 0.0000 | 0.0000 | 0.0000 | 0.0833 | 0.0000 | 0.0000 | 0.0000 | 0.1111 |
| baro_inject | checkoutservice | 2 | 0.0000 | 1.0000 | 1.0000 | 0.5000 | 0.0000 | 0.0000 | 0.0000 | 0.0833 |
| baro_inject | currencyservice | 5 | 0.0000 | 0.0000 | 0.4000 | 0.1700 | 0.0000 | 0.0000 | 0.0000 | 0.0833 |
| baro_inject | productcatalogservice | 5 | 0.0000 | 0.0000 | 0.0000 | 0.1405 | 0.0000 | 0.0000 | 0.0000 | 0.0833 |
| baro_inject | recommendationservice | 1 | 0.0000 | 0.0000 | 0.0000 | 0.1111 | 0.0000 | 0.0000 | 0.0000 | 0.0833 |
| baro_inject_used | checkoutservice | 2 | 0.0000 | 1.0000 | 1.0000 | 0.5000 | 0.0000 | 0.0000 | 0.0000 | 0.0833 |
| baro_inject_used | currencyservice | 5 | 0.2000 | 0.8000 | 0.8000 | 0.4848 | 0.0000 | 0.0000 | 0.0000 | 0.0833 |
| baro_inject_used | productcatalogservice | 5 | 0.0000 | 0.0000 | 0.2000 | 0.1248 | 0.0000 | 0.0000 | 0.0000 | 0.0833 |
| baro_inject_used | recommendationservice | 1 | 0.0000 | 0.0000 | 0.0000 | 0.1250 | 0.0000 | 0.0000 | 0.0000 | 0.0833 |
| dynacausal_causal | checkoutservice | 2 | 0.0000 | 0.5000 | 0.5000 | 0.2121 | 0.0000 | 0.0000 | 0.5000 | 0.2083 |
| dynacausal_causal | currencyservice | 5 | 0.0000 | 0.4000 | 0.6000 | 0.2908 | 0.0000 | 0.2000 | 0.6000 | 0.2071 |
| dynacausal_causal | productcatalogservice | 5 | 0.0000 | 0.0000 | 0.4000 | 0.1641 | 0.0000 | 0.2000 | 0.4000 | 0.2186 |
| dynacausal_causal | recommendationservice | 1 | 0.0000 | 0.0000 | 0.0000 | 0.1000 | 0.0000 | 0.0000 | 0.0000 | 0.1667 |
| metric_jump | checkoutservice | 2 | 0.0000 | 0.0000 | 0.0000 | 0.1042 | 0.0000 | 0.0000 | 0.5000 | 0.1750 |
| metric_jump | currencyservice | 5 | 0.0000 | 0.0000 | 0.0000 | 0.0912 | 0.0000 | 0.2000 | 0.2000 | 0.2175 |
| metric_jump | productcatalogservice | 5 | 0.6000 | 1.0000 | 1.0000 | 0.8000 | 0.2000 | 0.6000 | 0.6000 | 0.4286 |
| metric_jump | recommendationservice | 1 | 1.0000 | 1.0000 | 1.0000 | 1.0000 | 0.0000 | 1.0000 | 1.0000 | 0.3333 |
| error_count | checkoutservice | 2 | 0.0000 | 0.5000 | 0.5000 | 0.2917 | 0.0000 | 0.5000 | 0.5000 | 0.2917 |
| error_count | currencyservice | 5 | 0.0000 | 0.8000 | 0.8000 | 0.4167 | 0.0000 | 0.8000 | 0.8000 | 0.4167 |
| error_count | productcatalogservice | 5 | 0.0000 | 0.8000 | 0.8000 | 0.4167 | 0.0000 | 0.8000 | 0.8000 | 0.4167 |
| error_count | recommendationservice | 1 | 0.0000 | 0.0000 | 0.0000 | 0.0833 | 0.0000 | 0.0000 | 0.0000 | 0.0833 |

**9. Pipeline** (per window = scaling + graph + forward pass; load = reading and bucketing one run's files; for BARO the load column is its whole run time in s)

| method | ms/window median | ms/window p95 | load s/run median | windows scored | windows skipped | peak RSS MB | share of inputs outside 0..1 |
|---|---|---|---|---|---|---|---|
| baro_cpd_used | n/a | n/a | 415.8730 | n/a | n/a | n/a | n/a |
| baro_inject | n/a | n/a | 0.2108 | n/a | n/a | n/a | n/a |
| baro_inject_used | n/a | n/a | 0.1397 | n/a | n/a | n/a | n/a |
| dynacausal_causal | 7.4750 | 9.1303 | 0.9229 | 1364 | 320 | 458.1250 | 0.0000 |


## What the batch A numbers say about the model (interpretation)

This section is interpretation, not measurement. Every number in it is copied
from the tables above. Batches B scrape, C and D are not recorded yet, so
nothing here covers them.

**1. The model drops by about half when it leaves the benchmark.** On the D1
test split it scores AC@1 0.833. On the live cluster, given the fault time,
it scores 0.4074 on all 162 fault runs and 0.5361 on the 97 impactful ones.

**2. A method with no training does as well.** BARO on the same three metric
families scores AC@1 0.4198 (all) and 0.5052 (impactful) given the fault
time, and 0.3395 and 0.3918 without it, against the model's 0.3025 and
0.3814. BARO uses no traces, no logs and no call graph. With 162 runs a
difference of 0.03 is about 5 runs, so the two are level, not ranked. What
this shows: on this test bed the trained parts of the model (Transformer,
graph attention, logs, traces) add nothing measurable over "how far has each
service moved from its own normal".

**3. It depends on which fault it is.** AC@1 at fault time per fault type:
cpu 0.9630, delay 0.5926, mem 0.3333, loss 0.2963, socket 0.2222, disk
0.0370. BARO has the same profile (0.9259, 0.5556, 0.5185, 0.3704, 0.0370,
0.1111) and is better on mem. Disk and socket faults were impactful in only
8 and 7 of 27 runs and are barely visible in any recorded metric, so those
two rows are a limit of the test bed more than of the model. Mem and loss
are a model gap: the signal is there (BARO finds mem in 0.5185 of runs) and
the model misses it.

**4. It depends on which service it is.** Per service: frontend 0.7778,
recommendation 0.5556, email 0.5, payment 0.5, productcatalog 0.4444,
checkout 0.3333, currency 0.2222, cart 0.1667, shipping 0.1667. Cart and
shipping were never root causes in the training data. The held-out
experiment points the same way: a model trained without a service scores
lower on that service's faults for all five services (for example email
0.2222 against 0.5000). Those models also score lower on every other run
(about 0.22 to 0.27 against 0.39 to 0.43), so part of that drop is simply
less training data.

**5. When wrong, it often blames a service that calls many others.** Of 96
wrong top picks, frontend has 23 and checkoutservice 20. A fault lower down
slows its callers, and the model does not separate "slow because of me"
from "slow because of something I call". Paymentservice has 18 wrong picks
and is not a caller, so this does not explain everything.

**6. It raises alarms when nothing is wrong.** In the 20 no-fault runs the
top score is above 0.9 in 13.4% of 680 windows. In the pre-fault part of
fault runs it is above 0.9 in 35.4% of windows. The model always produces a
ranking and has no way to say "no fault".

**7. It needs to be told when the fault started.** AC@1 falls from 0.4074 to
0.3025 without the fault time, and in 43.8% of runs the true service is
never ranked first in any window during the fault.

**8. It is sensitive to trace sampling.** On the same 60 runs AC@1 at fault
time is 0.5667 with all traces, 0.3500 at 10% and 0.3500 at 1%. Latency and
the three trace inputs all come from spans, so thinning the spans changes 5
of the 13 inputs at once.

### What could fix each gap (proposals, none tested yet)

| Gap | Proposed change |
|---|---|
| Benchmark-to-live drop, unseen services (1, 4) | Feed every input as deviation from the service's own recent normal (median and spread) and remove anything that lets the model learn service identity |
| No better than BARO (2) | Make BARO on three families the bar. Any learned part is kept only if it beats that bar on runs it was not tuned on |
| Mem and loss missed (3) | Choose which inputs to trust on design runs, then freeze the choice; compare against equal weights |
| Caller blame (5) | Discount the part of a caller's anomaly that its callees explain; keep it only if it beats the same discount on a randomly rewired graph |
| False alarms, needs fault time (6, 7) | Put an onset detector in front that answers "no fault" or a start interval; score against a reference that ends before the onset |
| Trace sampling (8) | Add an availability mask so a thinned input is marked as thin instead of read as a change |
| Disk and socket (3) | No model change. Needs disk and socket metrics exported by the test bed |

## Superseded, pipeline bug: the 17 Nov 2026 numbers for the first 23 runs

Kept so the history is visible. Do not quote these. Commit b313228, files in
`results/live/` (d1train) and `results/live_percase/`.

What was wrong with that pipeline:
- latency-50 and latency-90 were all zeros (2 of the model's 13 inputs).
- `d1train` scaling put 8.9% of input values outside 0..1 and the model named
  productcatalogservice or shippingservice in every window of every run.
- `percase` scaling used the min and max of the whole run, including the
  part after each window, which a live system cannot know.
- No check of whether a fault actually reached the user.

Accuracy at fault time, n=20:

| Scaling | Method | AC@1 | AC@3 | AC@5 | MRR |
|---|---|---|---|---|---|
| d1train | Model | 0.05 | 0.10 | 0.35 | 0.2116 |
| d1train | Metric-jump | 0.20 | 0.45 | 0.60 | 0.3749 |
| d1train | Error-count | 0.10 | 0.60 | 0.60 | 0.3833 |
| percase | Model | 0.10 | 0.20 | 0.40 | 0.2613 |
| percase | Metric-jump | 0.00 | 0.00 | 0.00 | 0.0928 |
| percase | Error-count | 0.10 | 0.60 | 0.60 | 0.3833 |

Accuracy without fault time, n=20:

| Scaling | Method | AC@1 | AC@3 | AC@5 | MRR |
|---|---|---|---|---|---|
| d1train | Model | 0.15 | 0.20 | 0.50 | 0.3044 |
| d1train | Metric-jump | 0.20 | 0.35 | 0.60 | 0.3601 |
| d1train | Error-count | 0.10 | 0.60 | 0.60 | 0.3833 |
| percase | Model | 0.25 | 0.45 | 0.65 | 0.4241 |
| percase | Metric-jump | 0.00 | 0.00 | 0.00 | 0.0872 |
| percase | Error-count | 0.10 | 0.60 | 0.60 | 0.3833 |

Time to diagnosis: 2 of 20 runs diagnosed within the fault under both
scalings (d1train 0 s and 15 s; percase 0 s and 0 s); 18 of 20 never.

Share of windows with top score above threshold (no-fault 66 windows,
pre-fault 6, during fault 95):

| Scaling | Threshold | No-fault | Pre-fault | During fault |
|---|---|---|---|---|
| d1train | 0.5 | 1.000 | 1.000 | 1.000 |
| d1train | 0.7 | 1.000 | 1.000 | 0.853 |
| d1train | 0.9 | 0.000 | 0.000 | 0.000 |
| percase | 0.5 | 0.258 | 0.000 | 0.084 |
| percase | 0.7 | 0.242 | 0.000 | 0.053 |
| percase | 0.9 | 0.227 | 0.000 | 0.011 |
