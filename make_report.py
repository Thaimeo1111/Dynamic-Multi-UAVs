"""T26-T33: tong hop raw_*.csv -> multi_seed.csv, bang markdown, hinh (boxplot, hoi tu, ablation, sensitivity)."""
import os
import numpy as np, pandas as pd
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt

os.makedirs("tables", exist_ok=True); os.makedirs("figures", exist_ok=True); os.makedirs("results", exist_ok=True)
MET = ["J_ref", "dist", "risk", "late", "unserved", "ban_dist", "n_lost", "replans", "reassign", "plan_time"]
ORDER = ["greedy", "alns_static", "resolve", "resolve_periodic", "alns_dynamic"]
COL = {"greedy": "#8c8c8c", "alns_static": "#d98b2b", "resolve": "#3b78b8", "alns_dynamic": "#2a9d5c",
       "resolve_periodic": "#7a5fb0"}
LABELS = {
    "greedy": "Greedy",
    "alns_static": "Static ALNS",
    "resolve": "Re-solve",
    "resolve_periodic": "Periodic Re-solve",
    "alns_dynamic": "Dynamic ALNS",
    "dyn_no_riskrem": "No Risk-Removal",
    "dyn_no_riskprio": "No Risk-Priority",
    "dyn_no_warm": "No Warm-Start",
    "dyn_no_rolling": "No Rolling-Horizon",
}
FAC_LABELS = {
    "dt": r"Replan Period $\Delta t$",
    "intensity": "Event Intensity",
    "iters": "ALNS Iteration Scale",
    "q_hi": r"Max Removal Fraction $q_{\mathrm{hi}}$",
    "theta_ban": r"No-Fly Threshold $\theta_{\mathrm{ban}}$",
    "w_r": r"Risk Weight $w_r$",
}


def md(df, path, fmt=".4g"):
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(df.to_markdown(index=False, floatfmt=fmt) + "\n")


def _level_sort_key(val):
    s = str(val)
    order = {"low": 0, "med": 1, "high": 2}
    if s in order:
        return (0, float(order[s]), s)
    try:
        return (1, float(s), s)
    except ValueError:
        return (2, 0.0, s)


def agg(d, by):
    g = d.groupby(by)
    t = g[MET].mean().add_suffix("_mean").join(g[["J_ref"]].std().rename(columns={"J_ref": "J_ref_std"}))
    t["J_ref_best"] = g["J_ref"].min()
    t["n_runs"] = g.size()
    return t.reset_index()


def main():
    if os.path.exists("results/raw_main.csv"):
        d = pd.read_csv("results/raw_main.csv")
        ms = agg(d, ["algo"]).set_index("algo").loc[[a for a in ORDER if a in set(d.algo)]].reset_index()
        ms.to_csv("results/multi_seed.csv", index=False); md(ms, "tables/multi_seed_overall.md")
        by = agg(d, ["n", "intensity", "algo"]); by.to_csv("results/multi_seed_by_size.csv", index=False)
        piv = d.pivot_table(index=["n", "intensity"], columns="algo", values="J_ref").reindex(columns=ORDER).reset_index()
        md(piv, "tables/main_J_by_size_intensity.md")
        # J nho hon la tot hon: lay do cai thien so voi resolve va static
        gains = d.pivot_table(index=["instance", "intensity", "seed"], columns="algo", values="J_ref").dropna()
        if "alns_dynamic" in gains:
            imp = pd.DataFrame({f"gain_vs_{b}_pct": 100 * (gains[b] - gains["alns_dynamic"]) / gains[b]
                                for b in ORDER[:-1] if b in gains}).reset_index()
            imp.to_csv("results/improved_vs_baseline.csv", index=False)
            md(imp.drop(columns=["seed"]).groupby("intensity").mean(numeric_only=True).reset_index(),
               "tables/improved_vs_baseline.md")
        # boxplot J_ref theo kich thuoc
        sizes = sorted(d.n.unique())
        fig, ax = plt.subplots(1, len(sizes), figsize=(4.6 * len(sizes), 4.3), squeeze=False)
        for a, n in zip(ax[0], sizes):
            sub = d[d.n == n]; algs = [x for x in ORDER if x in set(sub.algo)]
            bp = a.boxplot([sub[sub.algo == x].J_ref.values for x in algs],
                           tick_labels=[LABELS.get(x, x) for x in algs], patch_artist=True, showfliers=True)
            for p, x in zip(bp["boxes"], algs):
                p.set_facecolor(COL[x]); p.set_alpha(.82)
            a.set_title(f"$n = {n}$", fontsize=11)
            a.set_ylabel(r"Reference Cost $J_{\mathrm{ref}}$ (lower is better)", fontsize=9.5)
            a.tick_params(axis="x", rotation=25, labelsize=8.5)
            a.grid(axis="y", alpha=0.25)
        fig.tight_layout(); fig.savefig("figures/boxplot_main.png", dpi=200); plt.close(fig)
    if os.path.exists("results/raw_ablation.csv"):
        d = pd.read_csv("results/raw_ablation.csv")
        if os.path.exists("results/raw_main.csv"):  # dong 'alns_dynamic' day du lay tu lo main tren cung instance/seed
            m = pd.read_csv("results/raw_main.csv")
            m = m[(m.algo == "alns_dynamic") & m.instance.isin(set(d.instance)) & m.seed.isin(set(d.seed))]
            d = pd.concat([d, m], ignore_index=True)
        t = agg(d, ["algo"]).sort_values("J_ref_mean"); t.to_csv("results/ablation.csv", index=False)
        base = t.loc[t.algo == "alns_dynamic", "J_ref_mean"]
        if len(base):
            t["delta_vs_full_pct"] = 100 * (t.J_ref_mean - base.iloc[0]) / base.iloc[0]
        md(t[[c for c in ["algo", "J_ref_mean", "J_ref_std", "dist_mean", "risk_mean", "late_mean", "unserved_mean",
                          "replans_mean", "delta_vs_full_pct", "n_runs"] if c in t]], "tables/ablation.md")
        fig, a = plt.subplots(figsize=(7.2, 4.0)); tt = t.iloc[::-1]
        a.barh([LABELS.get(x, x) for x in tt.algo], tt.J_ref_mean,
               xerr=tt.J_ref_std / np.sqrt(tt.n_runs), capsize=3,
               color=[COL.get(x, "#666") for x in tt.algo])
        a.set_xlabel(r"Mean Reference Cost $J_{\mathrm{ref}}$ ($\pm$ SE)", fontsize=10)
        a.set_title("Component Ablation Study ($n \\leq 50$, 20 seeds)", fontsize=11)
        a.grid(axis="x", alpha=0.25)
        fig.tight_layout(); fig.savefig("figures/ablation.png", dpi=200); plt.close(fig)
    if os.path.exists("results/raw_sensitivity.csv"):
        d = pd.read_csv("results/raw_sensitivity.csv")
        t = d.groupby(["factor", "level", "algo"])[["J_ref", "dist", "risk", "late", "unserved"]].mean().reset_index()
        t = t.assign(_sk=t["level"].map(_level_sort_key)).sort_values(["factor", "_sk", "algo"]).drop(columns=["_sk"]).reset_index(drop=True)
        t.to_csv("results/sensitivity.csv", index=False); md(t, "tables/sensitivity.md")
        fs = sorted(d.factor.unique())
        fig, ax = plt.subplots(1, len(fs), figsize=(4.1 * len(fs), 3.7), squeeze=False)
        for a, f in zip(ax[0], fs):
            for alg, g in t[t.factor == f].groupby("algo"):
                g = g.assign(_sk=g["level"].map(_level_sort_key)).sort_values("_sk")
                a.plot(g.level.astype(str), g.J_ref, marker="o", label=LABELS.get(alg, alg), color=COL.get(alg))
            a.set_title(FAC_LABELS.get(f, f), fontsize=10)
            a.set_ylabel(r"Mean $J_{\mathrm{ref}}$", fontsize=9.5)
            a.grid(alpha=0.25)
        ax[0, 0].legend(fontsize=8); fig.tight_layout(); fig.savefig("figures/sensitivity.png", dpi=200); plt.close(fig)


if __name__ == "__main__":
    main()
