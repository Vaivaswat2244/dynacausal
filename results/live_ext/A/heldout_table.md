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
