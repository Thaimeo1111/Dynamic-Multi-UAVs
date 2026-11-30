# Risk-Aware Dynamic Multi-UAV Routing via Warm-Start Rolling-Horizon ALNS

*Scientific Research Report — Technical Branch `uav-risk`*

---

# Abstract

This study addresses the dynamic risk-aware multi-UAV vehicle routing problem with time windows (dVRPTW) in disaster response, characterized by online target arrivals, abrupt deadline shifts, abnormal battery depletion, and moving hazard zones. We formulate a mathematical model that explicitly decouples the ground-truth spatio-temporal risk field (*truth*) from the planner's causal linear extrapolation (*belief*), subject to payload capacity, battery endurance, and dynamic no-fly zone constraints. To solve the resulting online problem, we propose a **Warm-Start Rolling-Horizon Adaptive Large Neighborhood Search (ALNS)** framework combining hybrid event–periodic triggering, causal commitment freezing, and feasible-tail reuse. Across 1,200 Solomon runs ($N=12$ instances), the proposed algorithm achieves a mean reference cost $J_{\text{ref}} = 2201.00$, ranking first on all $12/12$ instances and reducing cost by **44.7%** over greedy insertion, **25.3%** over static ALNS, **11.0%** over event-triggered cold re-solving, and **13.2%** over periodic cold re-solving under an identical replanning schedule ($p_{\text{Holm}} = 0.00195$). Extended evaluations on 200-customer Homberger instances, a 480-run ablation study, a fair 3-way memetic NSGA-III comparison, RescueNet disaster masks, and a full reproduction of Pu et al. (2026) validate our findings.

**Keywords:** Dynamic multi-UAV routing; dVRPTW; risk-aware planning; Truth–Belief decoupling; Rolling-Horizon ALNS; warm-start; RescueNet.

---

# 1. Introduction

## 1.1. Disaster Response Context and Multi-UAV Coordination
Unmanned Aerial Vehicles (UAVs) play a central role in post-disaster relief operations—including floods, earthquakes, landslides, and wildfires—by providing rapid aerial mobility, traversing damaged ground infrastructure, and conducting simultaneous reconnaissance, damage assessment, and emergency supply delivery [1, 2]. Unlike conventional commercial parcel delivery, coordinating a heterogeneous mission profile across a multi-UAV fleet in disaster environments faces four coupled sources of uncertainty:

1. **Dynamic target arrivals:** Service or reconnaissance requests emerge continuously during execution rather than being fully revealed prior to takeoff at $t = 0$ [3, 4].
2. **Urgency and time-window shifts:** Service deadlines at critical locations may tighten or relax unexpectedly as field conditions evolve [5].
3. **Abnormal battery depletion:** Adverse wind gusts, payload drag, or localized hardware faults accelerate battery consumption beyond nominal rates.
4. **Spatio-temporal hazard evolution:** Moving hazards such as spreading fires, severe turbulence, or structural collapses accumulate flight risk exposure and generate dynamic no-fly zones whenever hazard intensity exceeds safety thresholds [6].

## 1.2. Research Gaps
Existing multi-UAV routing formulations predominantly address static Vehicle Routing Problems with Time Windows (VRPTW) [7] or conflate the planner's state estimate with true hazard evolution when hazard centers redirect unexpectedly. Standard baseline policies exhibit complementary weaknesses: greedy insertion reacts instantaneously but yields poor global routes; one-shot static optimization degrades severely under dynamic events; and cold re-solving from scratch at each event discards intact route structure, induces excessive UAV-to-target reassignments, and wastes limited search budgets even when invoked periodically.

Meanwhile, the recent two-level allocation framework of Pu et al. (2026) [8]—combining 3D-SOM clustering, secondary auctioning, hierarchical TSP routing, and RBF-MKELM–AOO demand forecasting—demonstrates strong results on open-route task allocation, yet omits soft–hard time windows, continuous spatio-temporal no-fly zones, and publicly released source code for direct verification.

## 1.3. Main Contributions
To bridge these gaps, this study proposes and rigorously evaluates a **Warm-Start Rolling-Horizon ALNS** framework with three primary contributions:

1. **Risk-Aware dVRPTW Formulation with Truth–Belief Decoupling:** We establish an exact mathematical model incorporating payload capacity, single-flight battery limits, soft time windows, dynamic no-fly zones ($\hat{R} > \theta_{\text{ban}}$), and four online event classes, explicitly separating the true hazard field (*truth*) from the planner's causal linear extrapolation (*belief*) at each decision epoch.
2. **Warm-Start Rolling-Horizon ALNS with Schedule-Controlled Verification:** We design a hybrid replanning trigger combining critical events, spaced new-target batches, and fixed periodic updates $\Delta t$, paired with causal trajectory freezing and feasible-tail reuse in Adaptive Large Neighborhood Search [9]. Across 1,200 Solomon runs ($n=25$–$100$), our method reduces mean reference cost $J_{\text{ref}}$ by **44.7%** over greedy insertion, **25.3%** over static ALNS, **11.0%** over event-driven cold re-solving, and **13.2%** over periodic cold re-solving sharing the exact same replanning schedule ($p_{\text{Holm}} = 0.00195$ at the independent instance level $N=12$), while cutting mid-mission target reassignments by **56.9%**.
3. **Scalability, Fair Multi-Objective Memetic Benchmarking, Disaster Validation, and SOTA Reproduction:** We evaluate scaling on 200-customer Gehring–Homberger benchmarks [10], conduct a 480-run component ablation and a 711-run sensitivity analysis, construct a domain-matched **route-based memetic NSGA-III** [11, 12] benchmark against naive permutation NSGA-III and single-weight ALNS archiving, validate performance on real segmentation masks from RescueNet [13], and perform a complete full-scale reproduction of Pu et al. (2026) [8] with an open reproducibility package.

## 1.4. Organization
Section 2 reviews related literature and contrasts existing frameworks. Section 3 details the mathematical formulation, warm-start rolling-horizon architecture, destroy/repair operators, complexity analysis, and memetic multi-objective extension. Section 4 reports all empirical findings, two-level statistical tests, ablation and sensitivity analyses, multi-objective trade-offs, Pu et al. (2026) reproduction results, the RescueNet case study, and reproducibility details. Section 5 discusses practical implications, negative/unexpected findings, and threats to validity, followed by conclusions in Section 6.

---

# 2. Related Work

## 2.1. Dynamic Vehicle Routing with Time Windows
Solomon (1987) [7] established standard clustered, random, and mixed (C/R/RC) VRPTW benchmarks, later scaled to 200–1,000 customers by Homberger and Gehring (1999) [10]. Because VRPTW generalizes the Traveling Salesman Problem, it is strongly NP-hard [14, 15], motivating metaheuristics for tractable decision making. Under dynamic settings (dVRP), operational inputs unfold progressively over the horizon. Pillac et al. (2013) [3] classify dynamic routing problems across information evolution and stochasticity dimensions, while Psaraftis et al. (2016) [16] and Ritzinger et al. (2016) [17] survey event-driven, periodic rolling-horizon, and anticipatory replanning paradigms. To quantify dynamic intensity, Larsen et al. (2002) [4] formalized the *degree of dynamism* as the ratio of online requests to total demand—directly motivating the online reveal fraction used in our scenario generator.

## 2.2. Dynamic Multi-UAV Routing in Disaster Response
Ghauri et al. (2024) [1] and Alqefari and Menai (2025) [2] categorize dynamic multi-UAV task allocation into distributed auctions, hybrid metaheuristics, and reinforcement learning. Wang et al. (2022) [5] study multiperiod UAV path planning under shifting geohazard emergency priorities, whereas Borges et al. (2024) [6] combine dynamic risk maps with battery constraints in aid delivery. Nevertheless, few studies explicitly decouple ground-truth hazard dynamics from the planner's causal forecast (*truth* vs. *belief*) or verify algorithmic components via systematic ablations across both small/medium and 200-target benchmarks.

## 2.3. ALNS and Multi-Objective NSGA-III
Shaw (1998) [18] introduced Large Neighborhood Search with relatedness-based removal, which Ropke and Pisinger (2006) [9] extended into **Adaptive Large Neighborhood Search (ALNS)** via roulette-wheel operator weight adaptation and simulated annealing acceptance. Because ALNS naturally preserves valid partial routes (*warm-start*) before locally repairing affected customers, it is exceptionally well suited for online replanning.

In many-objective optimization, Deb et al. (2002) [19] introduced NSGA-II using non-dominated sorting and crowding distance, and Deb and Jain (2014) [11, 20] proposed **NSGA-III** with Das–Dennis reference directions (widely available in `pymoo` [21]). Pareto set quality is standardly measured via **Hypervolume (HV)** [12, 22] and **Inverted Generational Distance (IGD)** [23]. To avoid unfair *strawman* comparisons between naive permutation encodings and domain-tuned local search, we implement a **route-based memetic NSGA-III** integrating route crossover with VRPTW destroy/repair operators.

## 2.4. Independent SOTA Reproduction, Disaster Datasets, and Statistical Rigor
Pu et al. (2026) [8] proposed a two-level allocation pipeline combining 3D-SOM clustering, secondary auctions, hierarchical TSP, and RBF-MKELM–AOO demand forecasting. Beyond contrasting constraint models, we independently reproduce all major experiments of [8] across full task scales to examine $\alpha$-sensitivity, hyperparameter overfitting, and fleet battery synchronization. For real-world disaster terrain modeling, we derive static background risk layers from 10-class semantic segmentation masks in **RescueNet** [13] (complementing victim-detection benchmarks such as C2A [24]). Statistical inference follows Demšar (2006) [28], pairing Friedman omnibus tests [25] with Holm-adjusted Wilcoxon signed-rank post-hoc tests [26, 27] at both the run-pair and independent instance levels alongside non-parametric effect sizes ($A_{12}$, Cliff's $\delta$, and rank-biserial correlation) [29].

**Table 1.** Qualitative comparison of representative studies and the proposed framework.

| Study | Online Events | Dynamic Risk Map | Truth–Belief Split | Time Windows | Battery & No-Fly Zones | Ablation & Stats | Disaster Data & Code |
|---|:---:|:---:|:---:|:---:|:---:|:---:|:---:|
| Solomon (1987) [7] | — | — | — | Hard | — | Foundational | C/R/RC benchmarks |
| Pillac et al. (2013) [3] | Yes | — | — | Yes | Variant-dependent | Taxonomy | dVRP survey |
| Wang et al. (2022) [5] | Periodic | Dynamic priority | — | Multiperiod | Range limit | Empirical | Geohazard case |
| Borges et al. (2024) [6] | — | Yes | — | — | Battery + risk | Empirical | Aid scenarios |
| Pu et al. (2026) [8] | Forecast-driven | — | — | — | Dynamic battery (no ban) | No deep ablation | Closed source |
| **Proposed (This Work)** | **Yes (4 event types)** | **Yes (Noisy-OR)** | **Yes (causal)** | **Soft (penalized)** | **Hard battery + dynamic ban** | **480-run ablation + Demšar** | **RescueNet + open code** |

---

# 3. Proposed Method

## 3.1. Mathematical Formulation of Risk-Aware dVRPTW

### 3.1.1. Sets, Parameters, and Decision State
Consider a homogeneous fleet $\mathcal{K} = \{1, \dots, K\}$ of UAVs departing from and returning to a central depot $0$ at coordinates $p_0 \in \mathbb{R}^2$ before the planning horizon $H$. The service set $\mathcal{N} = \{1, \dots, n\}$ assigns each target $i \in \mathcal{N}$ coordinates $p_i$, payload demand $q_i$, time window $[e_i, \ell_i]$, service duration $s_i$, and reveal time $r_i \ge 0$ ($r_i = 0$ if known prior to takeoff). Each UAV flies at nominal speed $v$ (default $1.0$) with payload capacity $Q$ and energy capacity $E$ at consumption rate $\varepsilon$ per unit distance (equivalently maximum range $B = E/\varepsilon$, set to $B=300$ for Solomon and $B=450$ for 200-customer Homberger instances). The Euclidean distance between nodes $u$ and $w$ is $d_{uw} = \lVert p_u - p_w \rVert_2$.

### 3.1.2. Spatio-Temporal Risk Field: Decoupling Truth and Belief
A normalized hazard field $R(x, t) \in [0, 1]$ over the 2D domain $\Omega = [x_0, x_1] \times [y_0, y_1]$ (discretized into $2.0 \times 2.0$ grid cells) fuses a static terrain risk layer $R_{\text{static}}(x)$ (if present, e.g., from disaster imagery) with dynamic Gaussian hazard centers $\mathcal{H}(t)$ via noisy-OR aggregation:
$$r_h(x, t) = a_h(t)\,\exp\!\left(-\frac{\lVert x - c_h(t)\rVert_2^2}{2\sigma_h^2}\right), \qquad R(x, t) = 1 - \big(1 - R_{\text{static}}(x)\big)\prod_{h \in \mathcal{H}(t)}\big(1 - r_h(x, t)\big).$$
To model online uncertainty faithfully, the simulator strictly separates two hazard views:
- **Ground-truth field (*truth*, $R(x,t)$):** The true piecewise-linear trajectories of all hotspots, including newly spawned hazards or sudden heading changes; used solely to advance physical UAV flight and compute final executed metrics.
- **Planner belief field (*belief*, $\hat{R}_\tau(x,t)$):** The causal estimate available to the planner at epoch $\tau$. Only active hotspots ($t_{\text{start},h} \le \tau < t_{\text{end},h}$) are observed, and their future positions are linearly extrapolated using instantaneous velocities at $\tau$, with zero foreknowledge of future turns or hazard disappearances.

Risk exposure along a leg $u \to w$ departing at $t_0$ is approximated via $S = 6$ uniform midpoint samples:
$$\rho(u, w, t_0) = \int_0^{d_{uw}} \hat{R}_\tau\!\left(p_u + \frac{s}{d_{uw}}(p_w - p_u),\; t_0 + \frac{s}{v}\right) ds.$$
At each replanning epoch, departure times are quantized into buckets of width $d_B = 20$ to precompute an exposure lookup tensor $X_{b,u,w}$ and a no-fly leg mask $\mathrm{BAN}_{b,u,w}$ ($\mathrm{BAN}_{b,u,w} = 1$ whenever any sample outside a depot safety radius $r_{\text{safe}} = 8.0$ satisfies $\hat{R}_\tau > \theta_{\text{ban}}$, default $\theta_{\text{ban}} = 0.8$).

### 3.1.3. Objective $J(\pi)$, Reference Cost $J_{\text{ref}}$, and Constraints
At decision epoch $\tau$, all started services and committed in-flight legs are frozen; UAV $k$ begins from its state node $x_k$ (available at $t_k \ge \tau$) with remaining range $B_k$ and payload $Q_k$. Along a residual route $\pi_k = (i_1, \dots, i_L)$, arrival times $a_j$, service starts $\sigma_j = \max(a_j, e_{i_j}, r_{i_j})$, departures $\text{dep}_j = \sigma_j + s_{i_j}$, and soft lateness $\theta_j = \max(0, \sigma_j - \ell_{i_j})$ are propagated sequentially. Denoting unserved targets as $\mathcal{U}$, each planning subproblem minimizes:
$$\min_{\pi}\; J(\pi) = w_d \sum_{k=1}^{K} D_k + w_r \sum_{k=1}^{K} \sum_{(u,w)\in\pi_k} \rho(u,w,t_{\text{dep}}) + w_\ell \sum_{k=1}^{K} \sum_{j\in\pi_k} \theta_j + w_u |\mathcal{U}|,$$
with default weights $(w_d, w_r, w_\ell, w_u) = (1.0,\; 5.0,\; 1.0,\; 300.0)$, subject to hard constraints: **(C1)** residual route distance to depot $D_k \le B_k$; **(C2)** residual demand $\sum_{i\in\pi_k} q_i \le Q_k$; **(C3)** no banned legs $\mathrm{BAN}_{b,u,w} = 0$; **(C4)** depot return time $t_k^{\text{ret}} \le H$; and **(C5)** at most one visit per target.

To ensure fair cross-parameter comparisons (especially in sensitivity runs varying internal $w_r$), end-of-episode execution quality is reported via **reference cost $J_{\text{ref}}$**, evaluated on the ground-truth trajectory using fixed weights $(1.0,\; 5.0,\; 1.0,\; 300.0)$:
$$J_{\text{ref}} = \sum_{k=1}^{K} D_k^{\text{real}} + 5.0 \sum \rho^{\text{real}} + \sum \theta_j^{\text{real}} + 300.0\,|\mathcal{U}^{\text{real}}|.$$
Auxiliary operational metrics include actual distance flown inside unexpectedly shifting no-fly zones ($\text{ban\_dist}$), mid-air battery losses ($n_{\text{lost}}$), replanning count ($\text{replans}$), and target-to-UAV reassignments ($\text{reassign}$). A uniform minimal safety reflex applied across all methods drops the next stop whenever actual remaining energy cannot cover travel to that target plus depot return.

## 3.2. Rolling-Horizon Architecture and Warm-Start Mechanism
The dynamic coordinator executes a closed-loop rolling-horizon cycle over three mechanisms:
1. **Hybrid Trigger Schedule:** Replanning is invoked at (i) all critical dynamic events (`risk_change`, `battery_drop`, `deadline_change`), (ii) `new_target` arrivals batched by a minimum separation $\Delta_{\text{gap}} = 40.0$ to prevent disruptive rapid-fire restarts, and (iii) fixed periodic epochs $\Delta t = 100.0$ to refresh linear hazard extrapolations under nonlinear hotspot motion.
2. **Causal Freezing:** Before each trigger $\tau$, the simulator advances UAVs along the *truth* field to $\tau$. Targets already served or currently undergoing service remain locked; in-flight UAVs stay committed to their current next stop, and only unexecuted route tails enter the snapshot subproblem.
3. **Warm-Start Repair:** Instead of initializing from empty routes, remaining planned sequences are extracted into the new snapshot. Whenever a battery drop or newly expanded no-fly zone renders a route tail infeasible, tail trimming iteratively removes trailing stops until all hard constraints (C1)–(C5) hold, pushing trimmed and newly revealed targets into $\mathcal{U}$ for regret-2 reinsertion.

## 3.3. Dynamic ALNS Design and Destroy/Repair Operators
At each trigger epoch, ALNS performs $N_{\text{iter}}$ iterations ($150/250/400/600$ for $n = 25/50/100/200$):
- **Four Destroy Operators:** (1) `random` (uniform removal of $q$ targets); (2) `worst` (probabilistic removal weighted by marginal cost savings with randomization power $p=3$); (3) `related` (Shaw removal [18] clustering targets by proximity, time-window overlap, and demand); and (4) `risk` (scoring targets by local risk $+ 2\times$ risk surge over the next 3 time buckets $+ 0.02\times$ adjacent leg exposure).
- **Three Repair Operators:** Guided by an $\mathcal{O}(L)$ incremental surrogate scan (including downstream lateness propagation) followed by exact route verification: (1) `greedy` (minimum marginal insertion cost $< w_u$); (2) `regret2` (second-best vs. best insertion regret); and (3) `riskprio` (ordering unassigned targets by $\text{urgency}\times(0.05 + R_{\text{now}} + 2\cdot\text{trend})$ with $\text{urgency} = (1 + \text{slack}/50)^{-1}$).
- **Adaptation & Acceptance:** Roulette-wheel operator weights update every `segment = 50` iterations with reaction factor $\rho = 0.1$ and score tiers $\sigma = (33, 9, 3)$ [9]. Candidate acceptance uses simulated annealing cooling exponentially from $T_0 = \frac{0.05\max(\text{cost}_0, 1)}{\ln 2}$ to $0.002\,T_0$.

## 3.4. Pseudocode

### Algorithm 1: Rolling-Horizon Simulation & Replanning Loop
```text
Input:  Instance I, Scenario S (events E, truth RiskField R_truth), Parameters P, Horizon Tend, min_gap, dt
Output: Executed metrics (J_ref, dist, risk, late, unserved, ban_dist, replans, reassign)

1:  Initialize Sim(I, S, P) with all K UAVs at depot p_0, t_k = 0, bat_k = B_0, seq_k = []
2:  Triggers <- BuildHybridTriggers(E, Tend, min_gap, dt)        // includes t_0 = 0.0
3:  prev_assign <- {}
4:  for idx, tau in enumerate(Triggers) do
5:      Sim.AdvanceTruth(tau)                                    // execute flight & freeze committed legs
6:      pb <- BuildSnapshotProblem(Sim, tau, R_truth.Belief(tau))
7:      init_routes <- ExtractWarmRoutes(Sim, pb)
8:      sol <- WarmStartALNS(pb, init_routes, iters=N_iter(n), seed=seed*7919 + idx)
9:      Sim.SetPlan(sol.routes)
10:     Update reassignment counter against prev_assign; prev_assign <- current assignment
11: end for
12: Sim.AdvanceTruth(Tend + 1.0)
13: return Sim.Metrics()
```

### Algorithm 2: Warm-Start Adaptive Large Neighborhood Search
```text
Input:  Snapshot Problem pb, warm init_routes, budget N_iter, cfg=(DESTROY, REPAIR, sigma, rho, q_lo, q_hi)
Output: Best feasible Solution best

1:  if cfg.warm and init_routes is not None then
2:      cur <- BuildAndTrimInfeasibleTails(pb, init_routes)
3:  else
4:      cur <- EmptySolution(pb)
5:  end if
6:  cur <- RepairRegret2(pb, cur);   best <- cur.Copy()
7:  Initialize uniform operator weights w_d = 1, w_r = 1; scores s_d = 0, s_r = 0
8:  T <- max(1e-9, 0.05 * max(cur.cost, 1.0) / ln(2));   cool <- (0.002)^(1 / N_iter)
9:  for it = 1 to N_iter do
10:     Sample d_i ~ Roulette(w_d), r_j ~ Roulette(w_r)
11:     q <- clamp(round(Uniform(q_lo, q_hi) * |assigned(cur)|), 1, q_max)
12:     cand <- cur.Copy();   Apply d_i(pb, cand, q) then r_j(pb, cand)
13:     delta <- cand.cost - cur.cost
14:     if cand.cost < best.cost then best <- cand.Copy(); cur <- cand; sc <- sigma_1
15:     else if delta < 0 then cur <- cand; sc <- sigma_2
16:     else if delta > 0 and Rand() < exp(-delta / T) then cur <- cand; sc <- sigma_3
17:     else if abs(delta) <= 1e-9 then cur <- cand; sc <- 0 end if
18:     s_d[d_i] += sc; s_r[r_j] += sc; T <- T * cool
19:     if it mod segment == 0 then update w_d, w_r with reaction factor rho; reset scores end if
20: end for
21: return best
```

## 3.5. Complexity Analysis and Memetic NSGA-III Extension
Because classical static VRPTW arises as a special case ($\mathcal{H} = \emptyset$, $B \to \infty$, $r_i = 0\;\forall i$), the problem is strongly **NP-hard** [7, 14]. Per replanning epoch, constructing the risk and no-fly tables takes $\mathcal{O}((n+K)^2 \cdot S)$, exact single-route evaluation requires $\mathcal{O}(L)$, and route-wide insertion scanning takes $\mathcal{O}(n)$, giving $\mathcal{O}(q \cdot n)$ per ALNS iteration ($\mathcal{O}(q^2 n)$ under `regret2`) and $\mathcal{O}(N_{\text{iter}} \cdot q \cdot n)$ per replan.

For static 3-objective optimization $(\sum D_k,\; \sum \rho,\; \sum \theta_j + \tfrac{w_u}{w_\ell}|\mathcal{U}|)$, alongside naive permutation NSGA-III and single-weight ALNS archiving, we design a **route-based memetic NSGA-III**. In each generation, offspring inherit half of one parent's UAV routes (with duplicate removals from the second parent), undergo an ALNS destroy/repair perturbation under Dirichlet-sampled weight profiles $(w_d, w_r, w_\ell)$, and are evaluated on the exact unweighted objective vector before Deb and Jain (2014) [11] reference-point niching selects survivors.

---

# 4. Experimental Results

## 4.1. Benchmarks, Hardware Environment, and Computational Budget
All experiments were executed on a workstation equipped with an **Intel Core i7-12700H** processor (20 logical threads), **16 GB RAM** (15.7 GB usable), Windows 11, and Python 3.14.3, using deterministic random seeds keyed to each `(instance, seed, intensity)` tuple.

- **Benchmark Suites:**
  - **Solomon (12 core instances) [7]:** Four $n=25$ instances (`C101`, `C109`, `R101`, `RC101`), four $n=50$ prefixes (`C101`, `C106`, `R101`, `RC101`), and four full $n=100$ instances (`C101`, `C109`, `R101`, `RC101`).
  - **Gehring–Homberger (3 large-scale instances) [10]:** `C1_2_1`, `R1_2_1`, and `RC1_2_1` at $n=200$ (type-1, capacity $Q=200$, range $B=450$).
  - **RescueNet [13]:** Five test segmentation masks (`10801`, `10807`, `10917`, `11358`, `14898`) mapped onto a $50\times 50$ static terrain risk grid paired with `RC101_050`.
- **Default Configuration:** Objective weights $(w_d, w_r, w_\ell, w_u) = (1.0,\; 5.0,\; 1.0,\; 300.0)$, range $B=300$ (Solomon), no-fly threshold $\theta_{\text{ban}}=0.8$, depot safety radius $r_{\text{safe}}=8.0$, online reveal fraction $0.3$, minimum arrival-batch gap $\Delta_{\text{gap}}=40.0$, and periodic trigger $\Delta t = 100.0$. ALNS budgets are $150/250/400/600$ iterations for $n=25/50/100/200$; single-shot `alns_static` and `dyn_no_rolling` receive $3\times$ iterations at $t=0$.
- **Total Evaluation Volume:** 1,200 main Solomon runs (5 algorithms $\times$ 12 instances $\times$ 20 seeds) + 400 new ablation runs (+80 shared control runs) + 576 sensitivity runs ($n \le 50$) + 75 large-scale runs ($n=200$, 5 algorithms) + 135 large-scale sensitivity runs + 90 static multi-objective runs (3 algorithms $\times$ 3 instances $\times$ 10 seeds) + 75 RescueNet runs + 1,728 full-scale Pu et al. (2026) reproduction runs (819 single-type + 909 multi-type). Automated integrity checks confirmed **zero missing, duplicate, NaN, or errored records**.

## 4.2. Small-Scale Baselines and ALNS Convergence Calibration
Across six small Solomon instances ($n \in \{25, 50\} \times 5$ seeds), event-triggered cold `resolve` outperforms `alns_static` and `greedy` on 5/6 instances (e.g., `C101_050`: `2557` $\to$ `1542` $\to$ `1496`; `R101_050`: `5031` $\to$ `3793` $\to$ `3318`). Conversely, `greedy` finishes in under $0.25\,\text{s}$ but drops numerous tight-window targets (`R101_025`: mean `7.4/25` unserved).

From 1,000-iteration static convergence curves at $t=0$ (**Figure 1**), our selected budgets ($150/250/400/600$) lie within ~1% of the 1,000-iteration asymptote for $n \le 50$ and within ~4% for $n=200$, balancing solution quality against real-time responsiveness.

![Figure 1. Normalized ALNS static convergence trajectories at t = 0 on C101_050, R101_050, and RC101_100](../../figures/convergence.png)

## 4.3. Main Solomon Benchmark (1,200 Runs) and Two-Level Statistical Inference

### 4.3.1. Five-Algorithm Comparison (Controlling for Replanning Frequency)
To eliminate any potential bias from more frequent periodic updates ($\Delta t = 100.0$), we include **`resolve_periodic`**—cold-starting ALNS from empty routes at the exact same trigger schedule as `alns_dynamic`—directly in the main 5-algorithm benchmark. **Table 2** and **Figure 2** summarize the 240-run averages per algorithm under medium event intensity.

**Table 2.** Performance summary across five algorithms on the Solomon benchmark ($n=25$–$100$, 240 runs/algorithm).

| Algorithm | Mean $J_{\text{ref}}$ | Std. Dev. | Best | Mean Dist. | Mean Risk | Mean Late | Mean Unserved | Mean `ban_dist` | Mean `replans` | Mean `reassign` | Plan Time (s) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| `greedy` | 3980.65 | 2749.4 | 410.6 | 980.3 | 116.8 | 705.3 | 5.70 | 6.32 | 7.05 | 2.43 | 0.24 |
| `alns_static` | 2947.22 | 2091.7 | 308.5 | 835.1 | 107.3 | 491.8 | 3.61 | 6.09 | 7.05 | 2.37 | 1.77 |
| `resolve` | 2472.28 | 1579.5 | 290.7 | 838.1 | 116.3 | 391.6 | 2.20 | 8.07 | 12.78 | 139.95 | 4.48 |
| `resolve_periodic` | 2536.31 | 1586.9 | 290.7 | 863.4 | 124.5 | 396.7 | 2.18 | 9.50 | 18.40 | 172.55 | 15.44 |
| **`alns_dynamic`** | **2201.00** | **1475.8** | **290.7** | **774.8** | **104.8** | **392.0** | **1.70** | **7.44** | **18.40** | **60.33** | **4.79** |

Notably, although `resolve_periodic` shares the exact same `18.40` replanning triggers as `alns_dynamic`, its mean $J_{\text{ref}}$ actually **worsens relative to `resolve`** (`2536.31` vs. `2472.28`), reassignments climb to `172.55`, and planning time triples (`15.44s` vs. `4.79s`). Cold-restarting periodically disrupts intact route structures under a bounded iteration budget, whereas warm-starting preserves feasible structure to simultaneously deliver the lowest cost and $3.2\times$ faster runtime than `resolve_periodic`. Across problem scales, `alns_dynamic` progressively widens its lead: at $n=25$, $J_{\text{ref}}$ improves from `1746` (`greedy`) $\to$ `1466` (`alns_static`) $\to$ `1412` (`resolve`) / `1438` (`resolve_periodic`) $\to$ **`1239`**; at $n=50$, from `3174` $\to$ `2353` $\to$ `2079` / `2130` $\to$ **`1856`**; and at $n=100$, from `7022` $\to$ `5023` $\to$ `3925` / `4040` $\to$ **`3509`**. Across all 1,200 runs, mid-flight battery loss remained $n_{\text{lost}} = 0$.

![Figure 2. Reference cost J_ref distributions across problem sizes on the Solomon benchmark](../../figures/boxplot_main.png)

### 4.3.2. Two-Level Statistical Testing ($N=12$ Independent Instances and $N=240$ Paired Runs)
To prevent *pseudoreplication* from treating repeated random seeds on the same instance as independent observations, **Table 3** reports non-parametric tests at both the **independent instance level ($N=12$)** following Demšar (2006) [28] (averaging 20 seeds per instance) and the **paired run level ($N=240$)**:
- **Instance Level ($N=12$):** The Friedman test yields $\chi^2 = 42.67$ ($p = 1.21 \times 10^{-8}$) with average ranks **`alns_dynamic` = 1.00**, `resolve` = 2.33, `resolve_periodic` = 3.00, `alns_static` = 3.67, and `greedy` = 5.00. **`alns_dynamic` ranks first on all $12/12$ instances** against every competitor ($p_{\text{Holm}} = 0.00195$, rank-biserial $r = 1.00$).
- **Run-Pair Level ($N=240$):** Friedman gives $\chi^2 = 557.60$ ($p = 2.33 \times 10^{-119}$), with mean ranks `alns_dynamic` = 1.50 vs. 2.49 (`resolve`), 2.81 (`resolve_periodic`), 3.46 (`alns_static`), and 4.73 (`greedy`).

**Table 3.** Holm-adjusted Wilcoxon signed-rank tests ($p_{\text{Holm}}$) and effect sizes at instance and run-pair levels.

| Baseline vs. `alns_dynamic` | Rel. Gain (%) | $p_{\text{Holm}}$ ($N=12$) | Wins ($N=12$) | $p_{\text{Holm}}$ ($N=240$) | Wins ($N=240$) | $A_{12}$ ($N=240$) | Cliff's $\delta$ ($N=240$) |
|---|---:|---:|---:|---:|---:|---:|---:|
| `greedy` | **44.7%** | $1.95 \times 10^{-3}$ | **12/12** | $8.24 \times 10^{-40}$ | 234/240 | 0.703 | −0.405 |
| `alns_static` | **25.3%** | $1.95 \times 10^{-3}$ | **12/12** | $2.98 \times 10^{-34}$ | 217/240 | 0.600 | −0.200 |
| `resolve` | **11.0%** | $1.95 \times 10^{-3}$ | **12/12** | $6.92 \times 10^{-23}$ | 183/240 | 0.554 | −0.108 |
| `resolve_periodic` | **13.2%** | $1.95 \times 10^{-3}$ | **12/12** | $1.65 \times 10^{-27}$ | 195/240 | 0.569 | −0.138 |

## 4.4. Large-Scale Evaluation: Gehring–Homberger 200 Customers (75 Runs)
Results across all five algorithms on `C1_2_1`, `R1_2_1`, and `RC1_2_1` ($n=200$, $B=450$, 5 seeds) are detailed in **Table 4**.

**Table 4.** Large-scale 200-customer Gehring–Homberger results (15 runs/algorithm).

| Algorithm | Mean $J_{\text{ref}}$ | Mean Dist. | Mean Risk | Mean Late | Mean Unserved | Mean `ban_dist` | Mean `replans` | Plan Time (s) | Wall Time (s) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| `greedy` | 10714.93 | 5647.65 | 233.99 | 3597.31 | 1.00 | 15.44 | 11.80 | 2.26 | 2.38 |
| `alns_static` | 6913.23 | 4550.34 | 190.31 | 1391.36 | 0.07 | 12.16 | 11.80 | 25.84 | 25.98 |
| `resolve` | 6013.96 | 4337.13 | 211.20 | 600.84 | 0.07 | 20.02 | 16.53 | 63.54 | 63.67 |
| `resolve_periodic` | 6383.90 | 4539.40 | 237.63 | 636.35 | 0.07 | 27.03 | 23.47 | 179.92 | 180.37 |
| **`alns_dynamic`** | **5840.42** | **4220.27** | 214.87 | **525.79** | 0.07 | 18.69 | 23.47 | 67.70 | 67.84 |

`alns_dynamic` achieves reductions of **45.5%** over `greedy` ($p_{\text{Holm}} = 2.44 \times 10^{-4}$, 15/15 wins) and **15.5%** over `alns_static` ($p_{\text{Holm}} = 2.44 \times 10^{-4}$, 15/15 wins). Crucially, against **`resolve_periodic`** at an identical `23.47` replans, `alns_dynamic` lowers cost by **8.51%** ($p_{\text{Holm}} = 3.66 \times 10^{-4}$, winning **14/15** paired runs), cuts reassignments from `716.2` to `375.2`, and executes **2.66$\times$ faster** (`67.84s` vs. `180.37s`). Against event-driven `resolve`, the 2.89% gain (8/15 wins, $p_{\text{Holm}} = 0.208$) is not statistically significant at $N=15$.

## 4.5. Component Ablation Study (480 Runs)
Each architectural component was ablated across four Solomon instances ($n \le 50 \times 20$ seeds = 80 runs/variant; **Table 5**, **Figure 3**).

**Table 5.** Component ablation study on $n \le 50$ instances (80 runs/variant).

| Variant | Mean $J_{\text{ref}}$ | Std. Dev. | Mean Dist. | Mean Risk | Mean Late | Mean Unserved | $\Delta$ vs. Full |
|---|---:|---:|---:|---:|---:|---:|---:|
| `dyn_no_riskrem` | 1561 | 683.7 | 515.2 | 70.75 | 271.7 | 1.40 | −0.39% |
| **`alns_dynamic`** *(full)* | **1567** | **722.4** | **503.6** | **70.25** | **258.0** | **1.51** | **0.00%** |
| `dyn_no_riskprio` | 1570 | 709.0 | 507.8 | 71.32 | 259.3 | 1.49 | +0.20% |
| `dyn_no_warm` | 1734 | 731.4 | 553.8 | 80.58 | 263.6 | 1.71 | **+10.69%** |
| `resolve_periodic` | 1767 | 763.2 | 560.6 | 80.59 | 252.1 | 1.84 | **+12.78%** |
| `dyn_no_rolling` | 1884 | 961.4 | 529.2 | 71.09 | 309.8 | 2.30 | **+20.28%** |

![Figure 3. Impact of component removals on mean reference cost](../../figures/ablation.png)

**Table 5** confirms that **rolling-horizon updates (+20.28%)** and **warm-starting (+10.69%)** drive performance gains, whereas removing `riskprio` (+0.20%) or `risk` removal (−0.39%) produces negligible shifts within standard error. Once the route evaluator directly penalizes $w_r\rho$ and blocks $\mathrm{BAN}$ legs, general ALNS destroy/repair operators suffice to steer routes around hazards without specialized local risk heuristics.

## 4.6. Parameter Sensitivity Analysis
- **Moderate Scale ($n \le 50$, 576 runs, Figure 4):** The no-fly threshold $\theta_{\text{ban}}$ exhibits the strongest leverage: tightening from $0.9 \to 0.6$ raises $J_{\text{ref}}$ from `1378` $\to$ `2279` as dropped targets climb from $1.17 \to 3.25$. Risk weight $w_r$ displays a shallow U-curve with an optimum near $5.0$–$10.0$ (`1515`–`1524`), while $w_r = 20.0$ degrades $J_{\text{ref}}$ to `1917` via excessive target omissions ($2.92$). Increasing event intensity (`low` $\to$ `med` $\to$ `high`) monotonically raises $J_{\text{ref}}$ (`1322` $\to$ `1515` $\to$ `1563`), whereas $\Delta t \in [50, 400]$, $q_{\text{hi}} \in [0.1, 0.4]$, and iteration scaling remain stable (<5% variance).
- **Large Scale ($n = 200$, 135 runs):** Relaxing $\theta_{\text{ban}}$ from $0.6 \to 0.9$ consistently reduces $J_{\text{ref}}$ from `6529` $\to$ `5555`. However, increasing $w_r$ from $0 \to 20$ increases $J_{\text{ref}}$ monotonically (`5733` $\to$ `6554`): risk exposure drops (`251` $\to$ `170`) while cascading lateness surges (`368` $\to$ `1054`) due to long detours breaking tight downstream time windows.

![Figure 4. Multi-parameter sensitivity of Dynamic ALNS at n <= 50](../../figures/sensitivity.png)

## 4.7. Fair Multi-Objective Comparison: Naive NSGA-III, ALNS Archive, and Memetic NSGA-III
To eliminate the asymmetry of comparing a naive permutation evolutionary solver against route-specialized ALNS, we benchmarked all three algorithms under an identical budget of **930 objective evaluations** (`pop = 30, gens = 30`) on the static 3-objective formulation $(\sum D_k,\; \sum \rho,\; \sum \theta_j + \tfrac{w_u}{w_\ell}|\mathcal{U}|)$ across 3 instances (`R101_025`, `RC101_025`, `C101_050`) $\times$ 10 seeds = 30 paired runs (**Table 6**).

**Table 6.** Three-way static multi-objective comparison under equal budget (930 evaluations, 30 pairs).

| Algorithm | Mean Hypervolume (HV) | Mean IGD | Mean Front Size | Mean Time (s) | HV Wins | Wilcoxon $p$ |
|---|---:|---:|---:|---:|---:|---:|
| `nsga3` (naive permutation) | $1.02 \times 10^8$ | 1739.52 | 26.2 | 1.24 | — | — |
| `alns_archive` | $2.83 \times 10^8$ | 483.82 | **29.9** | **0.80** | 20/30 vs `nsga3` | $3.48 \times 10^{-3}$ |
| **`nsga3_memetic`** *(route-based)* | **$3.23 \times 10^8$** | **276.07** | 27.0 | 1.82 | **29/30 vs `alns_archive`** / **22/30 vs `nsga3`** | **$5.59 \times 10^{-9}$** / **$3.13 \times 10^{-4}$** |

**Table 6** clarifies the architectural trade-off: naive permutation `nsga3` underperforms because greedy permutation decoding ignores VRPTW route structure. Once equipped with route crossover and weight-perturbed destroy/repair operators, **`nsga3_memetic`** outperforms `alns_archive` on **29/30 pairs** ($p = 5.59 \times 10^{-9}$) and nearly halves IGD (`276.07` vs. `483.82`), because Das–Dennis niching actively preserves diverse trade-offs rather than sampling solely along a single-weight scalarization trajectory. Conversely, `alns_archive` runs **2.26$\times$ faster** (`0.80s` vs. `1.82s`), justifying single-objective ALNS inside tight online rolling-horizon loops while recommending memetic NSGA-III for offline Pareto planning.

## 4.8. Independent Reproduction and Methodological Critique of Pu et al. (2026)
Because Pu et al. (2026) [8] solve an open-route allocation problem without soft time windows or dynamic no-fly zones, we performed an **independent full-scale reproduction across all 9 task sizes** ($20$–$400$ tasks $\times$ 10 runs; **Table 7**, **Figures 5–7**) to audit its claims objectively.

**Table 7.** Full-scale reproduction of Pu et al. (2026) at $n=400$ and overall trends across 9 task scales (20–400).

| Experiment (Total Runs) | Algorithm | $n=400$ Eq. (14) Cost (Paper / Repro.) | Rank ($n=400$) | $n=400$ Time (s) | Cross-Scale Summary (9 Scales) |
|---|---|---:|---:|---:|---|
| Table 4: Single-type (819) | **OUR (`3D-SOM+Auction`)** | 1736.7 / **1673.1** | **1** | 18.28 | Best on **6/9** scales; 24.6% avg. gain vs. 9 baselines (paper: 33.9%) |
| Table 4: Single-type (819) | **KCA (`K-means+Auction`)** | 2159.7 / 1685.7 | 2 | 14.57 | Best on **3/9** scales; only **+0.5%** avg. behind OUR |
| Table 4: Single-type (819) | **3D-SOM** | 1926.0 / 1722.6 | 3 | 2.90 | Within **+4.3%** avg. of OUR |
| Table 5: Multi-type (909) | **KCA (`K-means+Auction`)** | 3882.6 / **2679.6** | **1** | 6.45 | **Best on all 9/9 scales** (**−15.1%** avg. vs. OUR) |
| Table 5: Multi-type (909) | **OUR-a0 (`α = 0`, control)** | — / 2682.8 | *(control)* | 9.55 | **−14.8%** avg. cheaper than `OUR (α=3)` |
| Table 5: Multi-type (909) | **DQN** | 5856.5 / 3242.6 | 2 | 16.60 | Outperforms OUR at $n=400$ under 3D-SOM load skew |
| Table 5: Multi-type (909) | **OUR (`α = 3`)** | 2805.4 / 3301.4 | 3 | 10.98 | 13.8% avg. gain (paper: 32.9%) due to 2/5 dead neurons |

![Figure 5. Single-type task allocation cost across 9 task scales (reproducing Pu et al. Table 4)](../../figures/paper_repro/full/alloc_single.png)

![Figure 6. Multi-type task allocation cost across 9 task scales (reproducing Pu et al. Table 5, full suite)](../../figures/paper_repro/full/alloc_multi.png)

Three empirical limitations emerged: (1) Under 3D-SOM with $\alpha = 3$, type-similarity terms dominated spatial proximity on 10/10 runs, collapsing allocations onto 3 neurons (leaving 2/5 UAVs idle) and causing `OUR` to lose all **9/9 scales** in **Figure 6** against `KCA` and the `α=0` control `OUR-a0`; (2) Optimizing RBF-MKELM hyperparameters strictly on training RMSE caused severe overfitting ($\text{MSE} \approx 1.5 \times 10^7$), while holdout tuning yielded $\text{MSE} = 5.92$, no better than standard baselines (`RF = 3.94`, `ELM = 4.56`, `RBF = 5.05`); and (3) In dynamic execution (**Figure 7**), tight auction-based distance balancing caused **all 5 UAVs to hit the 20% recharge threshold nearly simultaneously** at $t = 289$–$293$, creating an ~80-step service blackout.

![Figure 7. Reproduced Pu et al. (2026) Fig. 14 dynamic timeline showing synchronized battery depletion at t = 289–293](../../figures/paper_repro/full/dynamic_frames.png)

## 4.9. Case Study: Real Disaster Damage Masks from RescueNet
Mapping five RescueNet segmentation masks [13] onto $50\times 50$ risk grids with `RC101_050` (7 UAVs, 3 seeds) revealed one degenerate mask (`10801`), where rubble surrounded the depot and rendered 42/50 targets unreachable across all solvers; it was excluded from aggregate means. **Table 8** and **Table 9** present the 60 valid runs across the remaining four masks.

**Table 8.** Aggregate performance across four valid RescueNet masks (12 runs/algorithm).

| Algorithm | Mean $J_{\text{ref}}$ | Mean Dist. | Mean Risk | Mean Late | Mean Unserved | Mean `ban_dist` | $n_{\text{lost}}$ |
|---|---:|---:|---:|---:|---:|---:|---:|
| `greedy` | 8420.8 | 553.9 | 194.5 | 294.4 | 22.0 | 11.1 | 0.0 |
| `alns_static` | 6547.9 | 720.7 | 268.8 | 333.1 | 13.8 | 15.0 | 0.0 |
| `resolve` | 5467.4 | 834.5 | 317.3 | 421.5 | 8.8 | 22.1 | 0.0 |
| **`resolve_periodic`** | **5441.6** | 826.0 | 314.1 | 419.9 | **8.8** | 20.7 | **0.0** |
| `alns_dynamic` | 5566.3 | 796.2 | 304.2 | 374.2 | 9.6 | 23.2 | 0.0 |

**Table 9.** Mean $J_{\text{ref}}$ breakdown by valid RescueNet mask (3 seeds/mask).

| Mask | `greedy` | `alns_static` | `resolve` | `resolve_periodic` | `alns_dynamic` | Best Algorithm |
|---:|---:|---:|---:|---:|---:|---|
| `10807` | 7764.9 | 6893.2 | 6289.1 | 6234.2 | **6141.1** | `alns_dynamic` |
| `10917` | 7426.6 | 6262.9 | 5281.4 | **5217.6** | 5265.7 | `resolve_periodic` (`alns_dynamic` beats `resolve`) |
| `11358` | 10655.4 | 7707.6 | 5771.4 | **5763.9** | 6479.8 | `resolve_periodic` |
| `14898` | 7836.2 | 5327.8 | 4527.7 | 4550.5 | **4378.5** | `alns_dynamic` |

The per-mask breakdown (**Table 9**) exposes an instructive regime boundary: `alns_dynamic` outperforms event-driven `resolve` on **3/4 valid masks** (`10807`, `10917`, `14898`) and ranks first overall on `10807` and `14898`. On mask **`11358`**, however, dense static flooding/rubble fragments the terrain so severely that initial route topologies rapidly become stale; warm-start structural inertia then traps search in a suboptimal basin (`6479.8` vs. `5771.4`), pulling the 4-mask average slightly above `resolve`.

**Figure 8** illustrates mask `10917` (`seed=1`) around the `risk_change` event at $t = 62.04$. As a new hotspot at $(58,\, 78)$ expands the northeastern no-fly boundary, `alns_dynamic` retains feasible western loops while redirecting the cyan UAV southward, serving **42/50 targets** (`unserved = 8`, $J = 5490.93$) versus `40/50` for `alns_static` ($J = 6252.63$). Importantly, `alns_dynamic`'s `ban_dist` (`24.44`) is **substantially lower than both `resolve` (`42.95`) and `resolve_periodic` (`35.24`)** at 41 served targets ($J = 5462.71$ and $5372.26$), and exceeds `alns_static` (`13.40`) only because static planning abandons two perimeter targets near the shifting corridor.

![Figure 8. UAV routes before and after hazard expansion on RescueNet mask 10917 (seed=1)](../../figures/case_study.png)

## 4.10. Reproducibility and Artifact Availability
All algorithms, scenario generators, 33 automated unit/regression tests, and raw CSV outputs are organized in a self-contained repository on branch `uav-risk`: core solvers reside in `src/` (`model.py`, `risk_map.py`, `rolling_horizon.py`, `alns_dynamic.py`, `destroy_ops.py`, `repair_ops.py`, `nsga3.py`), experiment drivers in `run_batch.py`, `run_mo.py`, and `run_rescuenet.py` driven by `config.yaml`, and Pu et al. (2026) reproduction scripts in `paper_repro/`. Integrity verification (`check_completeness.py`), two-level statistical inference (`stats_tests.py`), report table/figure generation (`make_report.py`), and automated manuscript-to-CSV number auditing (`verify_numbers.py`) reproduce every table and figure deterministically from raw CSVs.

---

# 5. Discussion

## 5.1. Scientific and Practical Significance
Across more than 2,400 controlled dVRPTW simulations and 1,728 full-scale task-allocation runs, Warm-Start Rolling-Horizon ALNS establishes consistent, statistically verified gains:
1. **Superior Solution Quality and Operational Stability:** On the 1,200-run Solomon suite, the proposed framework ranks first on **12/12 independent instances** ($\chi^2 = 42.67$, $p = 1.21 \times 10^{-8}$; $p_{\text{Holm}} = 0.00195$ against all four baselines), lowering $J_{\text{ref}}$ by **44.7%** over greedy insertion, **25.3%** over static optimization, and **11.0%** over event-triggered cold re-solving while cutting route reassignments by **56.9%**.
2. **Eliminating Replanning-Frequency Confounding:** Controlling directly for identical replanning schedules via **`resolve_periodic`** proves that increasing trigger frequency *without* warm-start hurts performance by **13.2%** on Solomon and **8.51%** at 200 customers (losing 14/15 runs) while consuming $2.7$–$3.2\times$ more compute. The synergy of causal belief updates and feasible-tail reuse—not higher trigger counts—drives performance.

## 5.2. Negative and Unexpected Findings
1. **Neutrality of Risk-Specific ALNS Heuristics:** Ablating `riskprio` (+0.20%) or `risk` removal (−0.39%) produces negligible change compared to removing rolling-horizon updates (+20.28%) or warm-start (+10.69%). Once exact route evaluation embeds exposure penalties $w_r\rho$ and hard $\mathrm{BAN}$ leg rejection, domain-general destroy/repair operators suffice without specialized local risk heuristics that can narrow search diversity.
2. **Risk–Lateness Domino Trade-off at High Density ($n=200$):** Raising $w_r$ from $0 \to 20$ on 200-customer Homberger routes reduces risk exposure (`251` $\to$ `170`) but triggers a nearly three-fold surge in cascading lateness (`368` $\to$ `1054`), driving total $J_{\text{ref}}$ monotonically worse (`5733` $\to$ `6554`).
3. **Methodological Fragilities in Pu et al. (2026):** Full-scale reproduction exposed 3D-SOM neuron death under $\alpha = 3$ (causing `OUR` to lose all 9/9 multi-type scales to `KCA`), training-set hyperparameter leakage in RBF-MKELM, and fleet-wide synchronized battery depletion ($t=289$–$293$) under aggressive distance load balancing.
4. **Warm-Start Inertia vs. Memetic Diversity:** Severely fragmented static hazard maps (`RescueNet 11358`) penalize warm-start structural inertia relative to fresh cold restarts. Meanwhile, in static 3-objective planning, route-based `nsga3_memetic` dominates `alns_archive` (`29/30` runs, $p=5.59 \times 10^{-9}$) in HV/IGD diversity at $2.26\times$ runtime cost, demarcating fast single-objective ALNS for online loops versus memetic NSGA-III for offline Pareto generation.

## 5.3. Threats to Validity
- **Internal Validity:** ALNS budgets prioritize online latency (~1–4% below 1,000-iteration asymptotes). Multi-objective benchmarking with `nsga3_memetic` remains restricted to static snapshots rather than full closed-loop dynamic execution.
- **External Validity:** Dynamic episodes assume constant speed, single-flight battery limits without mid-mission recharging, and no 3D collision avoidance. RescueNet class-to-risk weights represent engineering approximations mapped onto $100\times 100$ grids (excluding depot-blocked mask `10801`), and $n=200$ tests cover three type-1 instances across five seeds.
- **Construct Validity (SOTA Reproduction):** Because original MATLAB source code for [8] is unavailable, ambiguous parameters ($\alpha$ normalization, pulse periods, battery scale) were explicitly documented and dynamic arrivals independently synthesized, restricting comparison to relative trends rather than exact raw costs.

---

# 6. Conclusion

This report presented a truth–belief mathematical formulation and **Warm-Start Rolling-Horizon ALNS** solver for risk-aware dynamic multi-UAV routing with time windows. Across 1,200 Solomon runs, 75 Gehring–Homberger runs, 480 ablation runs, 711 sensitivity runs, 90 multi-objective runs, 75 RescueNet runs, and 1,728 full-scale SOTA reproduction runs, three conclusions hold:
1. Warm-start rolling-horizon ALNS significantly outperforms greedy, static, cold event-driven, and schedule-matched periodic cold re-solving across all 12 Solomon instances ($p_{\text{Holm}} = 0.00195$, 11.0%–44.7% cost reductions, 56.9% fewer reassignments) and defeats schedule-matched `resolve_periodic` by 8.51% at 200 customers while running $2.66\times$ faster.
2. Rolling-horizon updates (+20.28%) and warm-starting (+10.69%) account for the primary gains, whereas exact cost-and-ban evaluation eliminates the need for risk-specialized destroy/repair heuristics.
3. Equipping NSGA-III with route crossover and weight-guided destroy/repair (`nsga3_memetic`) outperforms single-weight ALNS archiving on 29/30 multi-objective cases, clarifying the division between rapid scalarized online replanning and diverse offline Pareto search.

**Future Work:** (i) Integrate an **adaptive warm-start reset** threshold triggered by severe static corridor blockages (like `RescueNet 11358`); (ii) incorporate staggered recharge scheduling to prevent synchronized fleet depletion; and (iii) extend validation to human-detection disaster datasets such as C2A [24] and multi-depot recharging missions.

---

# References

[1] S. A. Ghauri, M. Sarfraz, R. A. Qamar, M. F. Sohail, and S. A. Khan, "A Review of Multi-UAV Task Allocation Algorithms for a Search and Rescue Scenario," *Journal of Sensor and Actuator Networks*, vol. 13, no. 5, Art. no. 47, 2024. DOI: 10.3390/jsan13050047.

[2] S. Alqefari and M. E. B. Menai, "Multi-UAV Task Assignment in Dynamic Environments: Current Trends and Future Directions," *Drones*, vol. 9, no. 1, Art. no. 75, 2025.

[3] V. Pillac, M. Gendreau, C. Guéret, and A. L. Medaglia, "A review of dynamic vehicle routing problems," *European Journal of Operational Research*, vol. 225, no. 1, pp. 1–11, 2013. DOI: 10.1016/j.ejor.2012.08.015.

[4] A. Larsen, O. Madsen, and M. Solomon, "Partially dynamic vehicle routing — models and algorithms," *Journal of the Operational Research Society*, vol. 53, no. 6, pp. 637–646, 2002. DOI: 10.1057/palgrave.jors.2601352.

[5] W. Wang, C. Fang, and T. Liu, "Multiperiod Unmanned Aerial Vehicles Path Planning With Dynamic Emergency Priorities for Geohazards Monitoring," *IEEE Transactions on Industrial Informatics*, vol. 18, no. 12, pp. 8851–8859, 2022. DOI: 10.1109/TII.2022.3153031.

[6] N. P. Borges, C. G. Ghedini, and C. H. C. Ribeiro, "Mitigating Risk in UAV Aid Delivery Missions: A Safe Path Prioritization Approach," *IEEE Access*, vol. 12, pp. 168765–168778, 2024. DOI: 10.1109/ACCESS.2024.3491893.

[7] M. M. Solomon, "Algorithms for the Vehicle Routing and Scheduling Problems with Time Window Constraints," *Operations Research*, vol. 35, no. 2, pp. 254–265, 1987. DOI: 10.1287/opre.35.2.254.

[8] Q. Pu, L. Yang, and T. Li, "Dynamic task allocation for multi-UAVs in disaster scenarios: A novel two-level optimization method with forecasting," *Aerospace Science and Technology*, vol. 172, Art. no. 111711, 2026. DOI: 10.1016/j.ast.2026.111711.

[9] S. Ropke and D. Pisinger, "An Adaptive Large Neighborhood Search Heuristic for the Pickup and Delivery Problem with Time Windows," *Transportation Science*, vol. 40, no. 4, pp. 455–472, 2006. DOI: 10.1287/trsc.1050.0135.

[10] J. Homberger and H. Gehring, "Two evolutionary metaheuristics for the vehicle routing problem with time windows," *INFOR*, vol. 37, no. 3, pp. 297–318, 1999.

[11] K. Deb and H. Jain, "An Evolutionary Many-Objective Optimization Algorithm Using Reference-Point-Based Nondominated Sorting Approach, Part I: Solving Problems With Box Constraints," *IEEE Transactions on Evolutionary Computation*, vol. 18, no. 4, pp. 577–601, 2014. DOI: 10.1109/TEVC.2013.2281535.

[12] E. Zitzler and L. Thiele, "Multiobjective evolutionary algorithms: a comparative case study and the strength Pareto approach," *IEEE Transactions on Evolutionary Computation*, vol. 3, no. 4, pp. 257–271, 1999.

[13] M. Rahnemoonfar, T. Chowdhury, and R. Murphy, "RescueNet: A High Resolution UAV Semantic Segmentation Dataset for Natural Disaster Damage Assessment," *Scientific Data*, vol. 10, Art. no. 913, 2023. DOI: 10.1038/s41597-023-02799-4.

[14] J. K. Lenstra and A. H. G. Rinnooy Kan, "Complexity of vehicle routing and scheduling problems," *Networks*, vol. 11, no. 2, pp. 221–227, 1981. DOI: 10.1002/net.3230110211.

[15] M. W. P. Savelsbergh, "Local search in routing problems with time windows," *Annals of Operations Research*, vol. 4, no. 1–4, pp. 285–305, 1985.

[16] H. N. Psaraftis, M. Wen, and C. A. Kontovas, "Dynamic vehicle routing problems: Three decades and counting," *Networks*, vol. 67, no. 1, pp. 3–31, 2016. DOI: 10.1002/net.21628.

[17] U. Ritzinger, J. Puchinger, and R. F. Hartl, "A survey on dynamic and stochastic vehicle routing problems," *International Journal of Production Research*, vol. 54, no. 1, pp. 215–231, 2016. DOI: 10.1080/00207543.2015.1043403.

[18] P. Shaw, "Using Constraint Programming and Local Search Methods to Solve Vehicle Routing Problems," in *Principles and Practice of Constraint Programming — CP98*, vol. 1520, Berlin, Heidelberg: Springer, 1998, p. 417. DOI: 10.1007/3-540-49481-2_30.

[19] K. Deb, A. Pratap, S. Agarwal, and T. Meyarivan, "A fast and elitist multiobjective genetic algorithm: NSGA-II," *IEEE Transactions on Evolutionary Computation*, vol. 6, no. 2, pp. 182–197, 2002. DOI: 10.1109/4235.996017.

[20] H. Jain and K. Deb, "An Evolutionary Many-Objective Optimization Algorithm Using Reference-Point Based Nondominated Sorting Approach, Part II: Handling Constraints and Extending to an Adaptive Approach," *IEEE Transactions on Evolutionary Computation*, vol. 18, no. 4, pp. 602–622, 2014. DOI: 10.1109/TEVC.2013.2281534.

[21] J. Blank and K. Deb, "pymoo: Multi-Objective Optimization in Python," *IEEE Access*, vol. 8, pp. 89497–89509, 2020. DOI: 10.1109/ACCESS.2020.2990567.

[22] E. Zitzler, L. Thiele, M. Laumanns, C. M. Fonseca, and V. G. da Fonseca, "Performance assessment of multiobjective optimizers: an analysis and review," *IEEE Transactions on Evolutionary Computation*, vol. 7, no. 2, pp. 117–132, 2003. DOI: 10.1109/TEVC.2003.810758.

[23] C. A. Coello Coello and N. Cruz Cortés, "Solving Multiobjective Optimization Problems Using an Artificial Immune System," *Genetic Programming and Evolvable Machines*, vol. 6, no. 2, pp. 163–190, 2005. DOI: 10.1007/s10710-005-6164-x.

[24] R. A. Nihal, B. Yen, K. Itoyama, and K. Nakadai, "UAV-Enhanced Combination to Application: Comprehensive Analysis and Benchmarking of a Human Detection Dataset for Disaster Scenarios," arXiv preprint arXiv:2408.04922, 2024. DOI: 10.48550/arXiv.2408.04922.

[25] M. Friedman, "The use of ranks to avoid the assumption of normality implicit in the analysis of variance," *Journal of the American Statistical Association*, vol. 32, no. 200, pp. 675–701, 1937.

[26] F. Wilcoxon, "Individual comparisons by ranking methods," *Biometrics Bulletin*, vol. 1, no. 6, pp. 80–83, 1945.

[27] S. Holm, "A Simple Sequentially Rejective Multiple Test Procedure," *Scandinavian Journal of Statistics*, vol. 6, no. 2, pp. 65–70, 1979.

[28] J. Demšar, "Statistical Comparisons of Classifiers over Multiple Data Sets," *Journal of Machine Learning Research*, vol. 7, pp. 1–30, 2006.

[29] A. Vargha and H. D. Delaney, "A Critique and Improvement of the CL Common Language Effect Size Statistics of McGraw and Wong," *Journal of Educational and Behavioral Statistics*, vol. 25, no. 2, pp. 101–132, 2000. DOI: 10.3102/10769986025002101.
