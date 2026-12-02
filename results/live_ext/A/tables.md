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
