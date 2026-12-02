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

