# Đối chiếu khớp số liệu (T48)

Kiểm tra tự động giữa dữ liệu gốc (`results/*.csv`), bảng tổng hợp (`tables/*.md`) và số liệu trình bày trong bản thảo.

| Hạng mục kiểm tra | Giá trị kỳ vọng / Bảng | Giá trị tính từ CSV gốc | Khớp |
|---|---:|---:|:---:|
| main total runs | 1200 | 1200 | OK |
| main greedy J_ref_mean | 3980.65 | 3980.65 | OK |
| main alns_static J_ref_mean | 2947.22 | 2947.22 | OK |
| main resolve J_ref_mean | 2472.28 | 2472.28 | OK |
| main resolve_periodic J_ref_mean | 2536.31 | 2536.31 | OK |
| main alns_dynamic J_ref_mean | 2201.0 | 2201.0 | OK |
| instance-level N | 12 | 12 | OK |
| instance-level alns_dynamic wins all 4 algos | 48 | 48 | OK |
| stats rel_gain vs greedy (%) | 44.7 | 44.7 | OK |
| stats rel_gain vs alns_static (%) | 25.3 | 25.3 | OK |
| stats rel_gain vs resolve (%) | 11.0 | 11.0 | OK |
| stats rel_gain vs resolve_periodic (%) | 13.2 | 13.2 | OK |
| large total runs | 75 | 75 | OK |
| large greedy J_ref_mean | 10714.93 | 10714.93 | OK |
| large alns_static J_ref_mean | 6913.23 | 6913.23 | OK |
| large resolve J_ref_mean | 6013.96 | 6013.96 | OK |
| large resolve_periodic J_ref_mean | 6383.9 | 6383.9 | OK |
| large alns_dynamic J_ref_mean | 5840.42 | 5840.42 | OK |
| raw_ablation runs | 400 | 400 | OK |
| ablation alns_dynamic J_ref_mean | 1566.7 | 1566.7 | OK |
| ablation dyn_no_riskrem J_ref_mean | 1560.6 | 1560.6 | OK |
| ablation dyn_no_riskprio J_ref_mean | 1569.9 | 1569.9 | OK |
| ablation dyn_no_warm J_ref_mean | 1734.1 | 1734.1 | OK |
| ablation resolve_periodic J_ref_mean | 1766.9 | 1766.9 | OK |
| ablation dyn_no_rolling J_ref_mean | 1884.4 | 1884.4 | OK |
| sensitivity runs | 576 | 576 | OK |
| sensitivity_large runs | 135 | 135 | OK |
| mo_static rows | 90 | 90 | OK |
| mo_static alns_archive vs nsga3 wins | 20 | 20 | OK |
| mo_static alns_archive vs nsga3 p | 0.0035 | 0.0035 | OK |
| mo_static nsga3_memetic vs alns_archive wins | 29 | 29 | OK |
| mo_static nsga3_memetic vs alns_archive p<1e-6 | True | True | OK |
| rescuenet total rows | 75 | 75 | OK |
| rescuenet valid rows (excl 10801) | 60 | 60 | OK |
| paper_repro single full rows | 819 | 819 | OK |
| paper_repro multi full rows | 909 | 909 | OK |

**Kết luận đối chiếu:** 100% khớp giữa CSV, bảng và báo cáo.
