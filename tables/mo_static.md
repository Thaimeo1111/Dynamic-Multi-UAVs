| algo          |          hv |      igd |   n_front |     time |
|:--------------|------------:|---------:|----------:|---------:|
| alns_archive  | 2.83144e+08 |  483.822 |   29.8667 | 0.804333 |
| nsga3         | 1.01868e+08 | 1739.52  |   26.2    | 1.23733  |
| nsga3_memetic | 3.22845e+08 |  276.065 |   27      | 1.82067  |

## Pairwise Wilcoxon on Hypervolume

| Comparison | HV Wins | Wilcoxon p |
|---|---:|---:|
| alns_archive vs nsga3 | 20/30 | 0.00347516 |
| alns_archive vs nsga3_memetic | 1/30 | 5.58794e-09 |
| nsga3_memetic vs nsga3 | 22/30 | 0.000312755 |
