"""T39: Case study RescueNet — truc quan hoa lo trinh truoc va sau khi risk map thay doi."""
from __future__ import annotations

import argparse
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

from src.algorithms import make_planner
from src.event_generator import load_scenario
from src.experiments import algo_options, load_config, params_from
from src.instance_loader import load_instance
from src.rolling_horizon import Sim, run_episode


def _snapshot_state(sim, t_val, use_truth=False):
    field = sim.truth if use_truth else sim.truth.belief(t_val)
    return {
        "t": t_val,
        "R": field.snapshot(t_val),
        "centers": field.centers(t_val),
        "uav_pos": [(u["x"], u["y"]) for u in sim.u],
        "routes": [list(u["seq"]) for u in sim.u],
        "served": set(sim.served.keys()),
        "known": set(sim.known),
    }


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--inst", default="data/solomon_small/RC101_050.txt")
    ap.add_argument("--scn", default="scenarios/rescuenet/RC101_050_10917_s1.json/RC101_050_s1_med.json")
    ap.add_argument("--seed", type=int, default=1)
    ap.add_argument("--out", default="figures/case_study.png")
    a = ap.parse_args()

    cfg = load_config()
    P = params_from(cfg, {})
    inst = load_instance(a.inst)
    scn = load_scenario(a.scn)

    # Chay day du de lay chi so doi chung
    m_static = run_episode(inst, scn, P, make_planner("alns_static", inst.n, a.seed, algo_options(cfg, inst.n)))
    m_res = run_episode(inst, scn, P, make_planner("resolve", inst.n, a.seed, algo_options(cfg, inst.n)))
    m_per = run_episode(inst, scn, P, make_planner("resolve_periodic", inst.n, a.seed, algo_options(cfg, inst.n)))
    m_dyn = run_episode(inst, scn, P, make_planner("alns_dynamic", inst.n, a.seed, algo_options(cfg, inst.n)))

    # Tim su kien risk_change quan trong nhat (uu tien hotspot moi xuat hien)
    risk_evs = [e for e in scn["events"] if e["type"] == "risk_change"]
    new_evs = [e for e in risk_evs if e.get("kind") == "new"]
    chosen_ev = new_evs[0] if new_evs else risk_evs[0]
    t_ev = float(chosen_ev["t"])

    # Mo phong tung buoc de chup trang thai ngay TRUOC va ngay SAU khi ALNS dong phan ung voi su kien
    sim = Sim(inst, scn, P)
    pl = make_planner("alns_dynamic", inst.n, a.seed, algo_options(cfg, inst.n))
    trig = pl.triggers(scn, sim.Tend)

    snap_before = None
    snap_after = None
    for idx, t in enumerate(trig):
        if snap_before is None and t >= t_ev - 1e-9:
            # Tien sat ngay truoc moc su kien (giu ke hoach cu, chua thay hotspot moi)
            sim.advance_to(max(0.0, t_ev - 0.05))
            snap_before = _snapshot_state(sim, max(0.0, t_ev - 0.05), use_truth=False)
        sim.advance_to(t)
        pl.plan(sim, t, idx)
        if snap_before is not None and snap_after is None and t >= t_ev - 1e-9:
            snap_after = _snapshot_state(sim, t, use_truth=False)

    if snap_before is None:
        snap_before = _snapshot_state(sim, 0.0, use_truth=False)
    if snap_after is None:
        snap_after = _snapshot_state(sim, t_ev, use_truth=False)

    # Ve hinh 2 khung: Truoc vs Sau su kien risk_change
    fig, axes = plt.subplots(1, 2, figsize=(13.2, 5.8), constrained_layout=True)
    gx = np.linspace(1.0, 99.0, snap_before["R"].shape[1])
    gy = np.linspace(1.0, 99.0, snap_before["R"].shape[0])
    cmap_uav = plt.cm.tab10(np.linspace(0, 0.9, len(sim.u)))
    im = None

    panels = [
        (axes[0], snap_before, f"Before risk_change Event (t = {snap_before['t']:.1f})\nActive plan prior to new hotspot detection"),
        (axes[1], snap_after, f"After Dynamic ALNS Replanning (t = {snap_after['t']:.1f})\nRerouted around expanded no-fly zone (R > {P['theta_ban']})"),
    ]
    for ax, snap, title in panels:
        im = ax.imshow(snap["R"], origin="lower", extent=(0, 100, 0, 100), vmin=0, vmax=1, cmap="YlOrRd", alpha=0.88)
        ax.contour(gx, gy, snap["R"], levels=[P["theta_ban"]], colors="#111111", linewidths=1.3, linestyles="--")

        served_idx = sorted(snap["served"])
        unserved_known = sorted(snap["known"] - snap["served"])
        future_idx = sorted(set(range(1, inst.n + 1)) - snap["known"])
        if served_idx:
            ax.scatter(inst.xy[served_idx, 0], inst.xy[served_idx, 1], s=20, c="#4d4d4d", marker="o", alpha=0.65, label="Served", zorder=3)
        if unserved_known:
            ax.scatter(inst.xy[unserved_known, 0], inst.xy[unserved_known, 1], s=26, c="#1f77b4", edgecolors="white", linewidths=0.5, label="Pending", zorder=4)
        if future_idx:
            ax.scatter(inst.xy[future_idx, 0], inst.xy[future_idx, 1], s=14, c="#8c8c8c", marker="^", alpha=0.45, label="Unrevealed", zorder=2)

        ax.scatter([inst.xy[0, 0]], [inst.xy[0, 1]], s=95, c="#2ca02c", marker="s", edgecolors="black", label="Depot", zorder=6)

        for _, hx, hy, amp in snap["centers"]:
            if 0 <= hx <= 100 and 0 <= hy <= 100 and amp > 0.05:
                ax.scatter([hx], [hy], s=70, c="black", marker="x", linewidths=1.6, zorder=6)

        for k, seq in enumerate(snap["routes"]):
            if not seq:
                continue
            pts = np.vstack([snap["uav_pos"][k], inst.xy[seq], inst.xy[0]])
            ax.plot(pts[:, 0], pts[:, 1], "-", lw=1.4, color=cmap_uav[k], alpha=0.9, zorder=5)
            ax.scatter([snap["uav_pos"][k][0]], [snap["uav_pos"][k][1]], s=48, color=cmap_uav[k], marker="D", edgecolors="black", linewidths=0.6, zorder=6)

        ax.set_title(title, fontsize=10.5)
        ax.set_xlabel("X"); ax.set_ylabel("Y")
        ax.set_xlim(0, 100); ax.set_ylim(0, 100); ax.set_aspect("equal")
        ax.legend(loc="lower right", fontsize=7.5, framealpha=0.88)

    cb = fig.colorbar(im, ax=axes, shrink=0.84, pad=0.02)
    cb.set_label(r"Risk Level $R(x, y, t)$")
    fig.suptitle(
        f"RescueNet Case Study (Mask {scn.get('rescuenet_mask', '?')}, {inst.name}, seed={a.seed}) — "
        f"Static ALNS: J={m_static['J']:.1f}, unserved={m_static['unserved']}, ban_dist={m_static['ban_dist']:.1f}  |  "
        f"Dynamic ALNS: J={m_dyn['J']:.1f}, unserved={m_dyn['unserved']}, ban_dist={m_dyn['ban_dist']:.1f}",
        fontsize=10.2,
    )
    out_p = Path(a.out)
    out_p.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(out_p, dpi=200)
    plt.close(fig)
    print(f"Saved {out_p}")
    print("Static metrics:", {k: round(v, 2) if isinstance(v, float) else v for k, v in m_static.items()})
    print("Resolve metrics:", {k: round(v, 2) if isinstance(v, float) else v for k, v in m_res.items()})
    print("Periodic metrics:", {k: round(v, 2) if isinstance(v, float) else v for k, v in m_per.items()})
    print("Dynamic metrics:", {k: round(v, 2) if isinstance(v, float) else v for k, v in m_dyn.items()})
    print(f"Risk event t_ev={t_ev}, before={snap_before['t']:.2f}, after={snap_after['t']:.2f}")


if __name__ == "__main__":
    main()
