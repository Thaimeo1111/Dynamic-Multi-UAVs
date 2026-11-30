# Kiem dinh thong ke (J_ref, 240 khoi ghep cap day du)
## 1. Muc luot chay ghep cap (Run-pair level, N = 240)

Friedman: chi2=557.60, p=2.33e-119

Rang trung binh (thap = tot): alns_dynamic=1.50, resolve=2.49, resolve_periodic=2.81, alns_static=3.46, greedy=4.73

Wilcoxon `alns_dynamic` vs con lai (hieu chinh Holm); A12>0.5: `alns_dynamic` co chi phi thap hon; Cliff delta<0: `alns_dynamic` tot hon.

| vs               |   mean_ref |   mean_other |   rel_gain_pct |    p_raw |   A12 |   cliffs_delta |   rank_biserial |   wins |   n |   p_holm | signif_0.05   |
|:-----------------|-----------:|-------------:|---------------:|---------:|------:|---------------:|----------------:|-------:|----:|---------:|:--------------|
| alns_static      |    2.2e+03 |     2.95e+03 |           25.3 | 9.93e-35 | 0.6   |         -0.2   |           0.808 |    217 | 240 | 2.98e-34 | True          |
| greedy           |    2.2e+03 |     3.98e+03 |           44.7 | 2.06e-40 | 0.703 |         -0.405 |           0.95  |    234 | 240 | 8.24e-40 | True          |
| resolve          |    2.2e+03 |     2.47e+03 |           11   | 6.92e-23 | 0.554 |         -0.108 |           0.571 |    183 | 240 | 6.92e-23 | True          |
| resolve_periodic |    2.2e+03 |     2.54e+03 |           13.2 | 8.27e-28 | 0.569 |         -0.138 |           0.718 |    195 | 240 | 1.65e-27 | True          |

## 2. Muc the hien doc lap theo Demsar (2006) (Instance-level, N = 12)

Friedman: chi2=42.67, p=1.21e-08

Rang trung binh (thap = tot): alns_dynamic=1.00, resolve=2.33, resolve_periodic=3.00, alns_static=3.67, greedy=5.00

Wilcoxon `alns_dynamic` vs con lai (hieu chinh Holm) tren trung binh moi the hien:

| vs               |   mean_ref |   mean_other |   rel_gain_pct |    p_raw |   A12 |   cliffs_delta |   rank_biserial |   wins |   n |   p_holm | signif_0.05   |
|:-----------------|-----------:|-------------:|---------------:|---------:|------:|---------------:|----------------:|-------:|----:|---------:|:--------------|
| alns_static      |    2.2e+03 |     2.95e+03 |           25.3 | 0.000488 | 0.618 |         -0.236 |               1 |     12 |  12 |  0.00195 | True          |
| greedy           |    2.2e+03 |     3.98e+03 |           44.7 | 0.000488 | 0.708 |         -0.417 |               1 |     12 |  12 |  0.00195 | True          |
| resolve          |    2.2e+03 |     2.47e+03 |           11   | 0.000488 | 0.59  |         -0.181 |               1 |     12 |  12 |  0.00195 | True          |
| resolve_periodic |    2.2e+03 |     2.54e+03 |           13.2 | 0.000488 | 0.604 |         -0.208 |               1 |     12 |  12 |  0.00195 | True          |
