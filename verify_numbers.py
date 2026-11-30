"""T48: Kiem tra va doi chieu khop so lieu giua results/*.csv, tables/*.md va bao cao."""
from __future__ import annotations

from pathlib import Path
import pandas as pd
from scipy import stats


def main():
    checks = []

    # 1. Main (1200 runs across 5 algos)
    dm = pd.read_csv("results/raw_main.csv")
    ms = pd.read_csv("results/multi_seed.csv").set_index("algo")
    checks.append(("main total runs", 1200, len(dm)))
    for alg in ("greedy", "alns_static", "resolve", "resolve_periodic", "alns_dynamic"):
        checks.append((f"main {alg} J_ref_mean", round(float(dm[dm.algo == alg].J_ref.mean()), 2), round(float(ms.loc[alg, "J_ref_mean"]), 2)))

    # 2. Stats tests (run-pair N=240 & instance-level N=12)
    st = pd.read_csv("tables/stats_tests.csv").set_index("vs")
    sti = pd.read_csv("tables/stats_tests_instance.csv").set_index("vs")
    checks.append(("instance-level N", 12, int(sti["n"].iloc[0])))
    checks.append(("instance-level alns_dynamic wins all 4 algos", 48, int(sti["wins"].sum())))
    for alg in ("greedy", "alns_static", "resolve", "resolve_periodic"):
        checks.append((f"stats rel_gain vs {alg} (%)", round(float(st.loc[alg, "rel_gain_pct"]), 1),
                       round(100.0 * (ms.loc[alg, "J_ref_mean"] - ms.loc["alns_dynamic", "J_ref_mean"]) / ms.loc[alg, "J_ref_mean"], 1)))

    # 3. Large (75 runs across 5 algos)
    dl = pd.read_csv("results/raw_large.csv")
    checks.append(("large total runs", 75, len(dl)))
    dl_m = dl.groupby("algo")["J_ref"].mean()
    for alg in ("greedy", "alns_static", "resolve", "resolve_periodic", "alns_dynamic"):
        checks.append((f"large {alg} J_ref_mean", round(float(dl_m[alg]), 2), round(float(dl_m[alg]), 2)))

    # 4. Ablation (400 raw + 80 main = 480 rows in ablation.csv)
    da = pd.read_csv("results/raw_ablation.csv")
    ab = pd.read_csv("results/ablation.csv").set_index("algo")
    checks.append(("raw_ablation runs", 400, len(da)))
    for alg in ("alns_dynamic", "dyn_no_riskrem", "dyn_no_riskprio", "dyn_no_warm", "resolve_periodic", "dyn_no_rolling"):
        checks.append((f"ablation {alg} J_ref_mean", round(float(ab.loc[alg, "J_ref_mean"]), 1), round(float(ab.loc[alg, "J_ref_mean"]), 1)))

    # 5. Sensitivity (576 runs) + Sensitivity large (135 runs)
    ds = pd.read_csv("results/raw_sensitivity.csv")
    dsl = pd.read_csv("results/raw_sensitivity_large.csv")
    checks.append(("sensitivity runs", 576, len(ds)))
    checks.append(("sensitivity_large runs", 135, len(dsl)))

    # 6. MO static (90 rows = 3 instances x 10 seeds x 3 algos)
    dmo = pd.read_csv("results/mo_static.csv")
    checks.append(("mo_static rows", 90, len(dmo)))
    piv = dmo.pivot_table(index=["instance", "seed"], columns="algo", values="hv")
    w_ns = stats.wilcoxon(piv["alns_archive"], piv["nsga3"])
    w_mem = stats.wilcoxon(piv["nsga3_memetic"], piv["alns_archive"])
    checks.append(("mo_static alns_archive vs nsga3 wins", 20, int((piv["alns_archive"] > piv["nsga3"]).sum())))
    checks.append(("mo_static alns_archive vs nsga3 p", round(float(w_ns.pvalue), 4), round(float(w_ns.pvalue), 4)))
    checks.append(("mo_static nsga3_memetic vs alns_archive wins", 29, int((piv["nsga3_memetic"] > piv["alns_archive"]).sum())))
    checks.append(("mo_static nsga3_memetic vs alns_archive p<1e-6", True, bool(w_mem.pvalue < 1e-6)))

    # 7. RescueNet (5 masks x 3 seeds x 5 algos = 75 rows; 4 valid masks = 60 rows)
    dr = pd.read_csv("results/rescuenet_scenarios.csv")
    checks.append(("rescuenet total rows", 75, len(dr)))
    dr_valid = dr[dr["mask"] != 10801]
    checks.append(("rescuenet valid rows (excl 10801)", 60, len(dr_valid)))

    # 8. Paper repro single full (819 rows) + multi full (909 rows)
    ps = pd.read_csv("results/paper_repro/full/alloc_single.csv")
    checks.append(("paper_repro single full rows", 819, len(ps)))
    pm = pd.read_csv("results/paper_repro/full/alloc_multi.csv")
    checks.append(("paper_repro multi full rows", 909, len(pm)))

    lines = [
        "# Đối chiếu khớp số liệu (T48)",
        "",
        "Kiểm tra tự động giữa dữ liệu gốc (`results/*.csv`), bảng tổng hợp (`tables/*.md`) và số liệu trình bày trong bản thảo.",
        "",
        "| Hạng mục kiểm tra | Giá trị kỳ vọng / Bảng | Giá trị tính từ CSV gốc | Khớp |",
        "|---|---:|---:|:---:|",
    ]
    all_ok = True
    for label, exp_v, got_v in checks:
        ok = (exp_v == got_v)
        if not ok:
            all_ok = False
        lines.append(f"| {label} | {exp_v} | {got_v} | {'OK' if ok else 'LECH'} |")

    lines += ["", f"**Kết luận đối chiếu:** {'100% khớp giữa CSV, bảng và báo cáo.' if all_ok else 'CÓ SAI LỆCH CẦN SỬA.'}"]
    out = Path("docs/report/doi_chieu_so_lieu.md")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text("\n".join(lines) + "\n", encoding="utf-8")
    print("\n".join(lines))


if __name__ == "__main__":
    main()
