# 3. Phương pháp đề xuất

## 3.1. Mô hình toán học bài toán dVRPTW nhận thức rủi ro

### 3.1.1. Tập hợp, tham số và trạng thái
Xét đội UAV đồng nhất $\mathcal{K} = \{1, \dots, K\}$ xuất phát từ và quay về trạm trung tâm (depot) $0$ tại tọa độ $p_0 \in \mathbb{R}^2$ trước thời điểm kết thúc ngày bay $H$. Tập mục tiêu phục vụ gồm $\mathcal{N} = \{1, \dots, n\}$, trong đó mỗi điểm $i \in \mathcal{N}$ có tọa độ $p_i$, nhu cầu tải $q_i$, cửa sổ thời gian $[e_i, \ell_i]$, thời gian phục vụ $s_i$ và thời điểm xuất hiện $r_i \ge 0$ ($r_i = 0$ nếu biết trước khi cất cánh). Mỗi UAV có tốc độ bay danh định $v$ (mặc định $1{,}0$), công suất tải $Q$, năng lượng pin $E$ với suất tiêu hao $\varepsilon$ trên mỗi đơn vị quãng đường (tương đương cự ly bay tối đa $B = E / \varepsilon$; mặc định $B = 300$ cho Solomon và $B = 450$ cho Homberger 200 khách). Khoảng cách Euclid giữa hai nút $u, w$ là $d_{uw} = \lVert p_u - p_w \rVert_2$.

### 3.1.2. Trường rủi ro động: Phân tách Truth và Belief
Trường rủi ro $R(x, t) \in [0, 1]$ trên miền không gian 2D $\Omega = [x_0, x_1] \times [y_0, y_1]$ (rời rạc hóa thành lưới ô cạnh $2{,}0$) được hợp thành từ lớp tĩnh nền $R_{\text{static}}(x)$ (ví dụ trích từ bản đồ thiệt hại thực tế) và tập tâm nguy hiểm động $\mathcal{H}(t)$ qua mô hình noisy-OR:
$$r_h(x, t) = a_h(t)\,\exp\!\left(-\frac{\lVert x - c_h(t)\rVert_2^2}{2\sigma_h^2}\right), \qquad R(x, t) = 1 - \big(1 - R_{\text{static}}(x)\big)\prod_{h \in \mathcal{H}(t)}\big(1 - r_h(x, t)\big).$$
Để mô phỏng trung thực điều kiện ra quyết định trực tuyến, hệ thống tách biệt hoàn toàn hai biểu diễn rủi ro:
- **Trường thực tế (*truth*, $R(x,t)$):** Quỹ đạo thật từng đoạn của mọi tâm nguy hiểm, bao gồm các tâm mới xuất hiện hoặc đổi hướng bất ngờ; được dùng duy nhất khi đẩy trạng thái UAV bay thật và tính các chỉ số thực thi sau cùng.
- **Trường niềm tin (*belief*, $\hat{R}_\tau(x,t)$):** Thông tin nhân quả của bộ điều phối tại thời điểm lập lịch $\tau$. Bộ điều phối chỉ quan sát được các tâm nguy hiểm đang hoạt động ($t_{\text{start},h} \le \tau < t_{\text{end},h}$) và ngoại suy tuyến tính vị trí tương lai theo vận tốc tức thời tại $\tau$, không biết trước các cú đổi hướng hay sự cố phát sinh sau $\tau$.

Phơi nhiễm rủi ro tích lũy dọc chặng bay $u \to w$ khởi hành tại $t_0$ được xấp xỉ bằng $S = 6$ điểm lấy mẫu đều trên đoạn thẳng:
$$\rho(u, w, t_0) = \int_0^{d_{uw}} \hat{R}_\tau\!\left(p_u + \frac{s}{d_{uw}}(p_w - p_u),\; t_0 + \frac{s}{v}\right) ds.$$
Tại mỗi kỷ nguyên lập lịch, thời gian khởi hành được lượng tử hóa thành các thùng rộng $d_B = 20$ để dựng sẵn bảng tra phơi nhiễm $X_{b,u,w}$ và mặt nạ vùng cấm $\mathrm{BAN}_{b,u,w}$ ($\mathrm{BAN}_{b,u,w} = 1$ nếu tồn tại điểm mẫu ngoài bán kính an toàn quanh depot $r_{\text{safe}} = 8{,}0$ có $\hat{R}_\tau > \theta_{\text{ban}}$, mặc định $\theta_{\text{ban}} = 0{,}8$).

### 3.1.3. Hàm mục tiêu $J(\pi)$, chỉ số thực thi $J_{\text{ref}}$ và ràng buộc
Tại thời điểm tái lập kế hoạch $\tau$, các điểm đã bắt đầu phục vụ và chặng đang bay dở được đóng băng; mỗi UAV $k$ xuất phát từ nút trạng thái hiện tại $x_k$ (sẵn sàng tại thời điểm $t_k \ge \tau$) với pin còn lại $B_k$ và tải còn lại $Q_k$. Với tuyến phần dư $\pi_k = (i_1, \dots, i_L)$, thời điểm đến $a_j$, thời điểm bắt đầu phục vụ $\sigma_j = \max(a_j, e_{i_j}, r_{i_j})$, thời điểm rời đi $\text{dep}_j = \sigma_j + s_{i_j}$ và độ trễ mềm $\theta_j = \max(0, \sigma_j - \ell_{i_j})$ được cập nhật tuần tự. Đặt $\mathcal{U}$ là tập mục tiêu chưa được phục vụ, bài toán con tại kỷ nguyên $\tau$ tối thiểu hóa hàm mục tiêu:
$$\min_{\pi}\; J(\pi) = w_d \sum_{k=1}^{K} D_k + w_r \sum_{k=1}^{K} \sum_{(u,w)\in\pi_k} \rho(u,w,t_{\text{dep}}) + w_\ell \sum_{k=1}^{K} \sum_{j\in\pi_k} \theta_j + w_u |\mathcal{U}|,$$
với bộ trọng số chuẩn $(w_d, w_r, w_\ell, w_u) = (1{,}0,\; 5{,}0,\; 1{,}0,\; 300{,}0)$ thỏa các ràng buộc cứng: **(C1)** tổng cự ly phần dư kể cả quay về depot $D_k \le B_k$; **(C2)** tổng nhu cầu còn lại $\sum_{i\in\pi_k} q_i \le Q_k$; **(C3)** mọi chặng hợp lệ $\mathrm{BAN}_{b,u,w} = 0$; **(C4)** thời điểm về depot $t_k^{\text{ret}} \le H$; **(C5)** mỗi mục tiêu phục vụ tối đa một lần.

Để đánh giá công bằng mọi thuật toán trên chuỗi quỹ đạo thực tế sau khi kết thúc ngày bay (đặc biệt trong phân tích độ nhạy khi trọng số nội bộ $w_r$ thay đổi), báo cáo phân biệt **$J_{\text{ref}}$** là chi phí thực thi cuối cùng được chấm trên trường *truth* bằng cùng bộ trọng số tham chiếu cố định $(1{,}0,\; 5{,}0,\; 1{,}0,\; 300{,}0)$:
$$J_{\text{ref}} = \sum_{k=1}^{K} D_k^{\text{real}} + 5{,}0 \sum \rho^{\text{real}} + \sum \theta_j^{\text{real}} + 300{,}0\,|\mathcal{U}^{\text{real}}|.$$
Ngoài $J_{\text{ref}}$, bộ mô phỏng còn ghi nhận cự ly thực lọt vào vùng cấm do thay đổi đột ngột ($\text{ban\_dist}$), số UAV cạn pin giữa đường ($n_{\text{lost}}$), số lần tái lập kế hoạch ($\text{replans}$) và số lần thay đổi UAV phân công trên các mục tiêu chưa phục vụ ($\text{reassign}$). Một tầng phản xạ an toàn tối thiểu (áp dụng đồng nhất cho mọi thuật toán) tự động hủy chặng kế tiếp nếu năng lượng thực còn lại không đủ để hoàn thành mục tiêu và quay về depot.

## 3.2. Khung Rolling-Horizon và Cơ chế Khởi động ấm
Khung điều phối vận hành theo vòng lặp khép kín gồm ba cơ chế phối hợp:
1. **Lịch kích hoạt lai:** Bao gồm (i) mọi sự kiện trọng yếu (`risk_change`, `battery_drop`, `deadline_change`), (ii) sự kiện mục tiêu mới (`new_target`) được gộp theo giãn cách tối thiểu $\Delta_{\text{gap}} = 40{,}0$ để tránh tái lập liên tiếp gây gián đoạn, và (iii) các mốc chu kỳ đều $\Delta t = 100{,}0$ để cập nhật trường ngoại suy *belief* ngay cả khi không có sự kiện rời rạc.
2. **Đóng băng nhân quả:** Trước mỗi mốc kích hoạt $\tau$, đội UAV dịch chuyển trên trường *truth* tới $\tau$. Các điểm đang hoặc đã phục vụ bị khóa cố định; UAV đang trên đường tới điểm cam kết giữ nguyên đích đến hiện tại, chỉ phần đuôi chưa thực thi mới được đưa vào bài toán tái tối ưu.
3. **Khởi động ấm (*Warm-Start*):** Thay vì xóa trắng toàn bộ tuyến cũ như giải lại từ đầu, bộ giải trích xuất các đoạn tuyến còn lại từ phương án trước làm nghiệm xuất phát. Nếu sự cố (như sụt pin hoặc vùng cấm mở rộng) làm phần cuối tuyến vi phạm ràng buộc cứng, cơ chế cắt đuôi loại bỏ dần các điểm từ cuối tuyến cho tới khi tuyến hợp lệ trở lại, rồi đẩy các điểm bị cắt cùng mục tiêu mới phát sinh vào tập chờ $\mathcal{U}$ để toán tử chèn tái phân bổ.

## 3.3. Thiết kế ALNS Động và Các Toán tử Destroy/Repair
Tại mỗi kỷ nguyên tái lập, ALNS thực thi $N_{\text{iter}}$ vòng lặp ($150/250/400/600$ ứng với $n = 25/50/100/200$):
- **4 toán tử phá hủy (Destroy):** (1) `random` (gỡ ngẫu nhiên $q$ điểm); (2) `worst` (gỡ có xác suất theo mức tiết kiệm chi phí biên với lũy thừa ngẫu nhiên hóa $p=3$); (3) `related` (Shaw removal [18], gỡ cụm điểm tương đồng về khoảng cách, cửa sổ thời gian và tải); (4) `risk` (chấm điểm rủi ro hiện tại $+ 2\times$ xu hướng tăng rủi ro trong 3 thùng kế tiếp $+ 0{,}02\times$ phơi nhiễm hai chặng kề).
- **3 toán tử tái thiết (Repair):** Dùng hàm quét nhanh $\mathcal{O}(L)$ tính xấp xỉ $\Delta J$ (có xét lan truyền trễ) rồi xác thực chính xác trước khi nhận: (1) `greedy` (chèn chi phí biên nhỏ nhất $< w_u$); (2) `regret2` (chèn theo độ hối tiếc bậc 2); (3) `riskprio` (ưu tiên điểm khẩn cấp nằm trong vùng rủi ro đang tăng theo $\text{urgency}\times(0{,}05 + R_{\text{now}} + 2\cdot\text{trend})$ với $\text{urgency} = (1 + \text{slack}/50)^{-1}$).
- **Cơ chế thích nghi & tôi luyện:** Trọng số chọn toán tử theo bánh xe roulette cập nhật sau mỗi phân đoạn `segment = 50` vòng ($\rho = 0{,}1$, bộ điểm $\sigma = (33, 9, 3)$ [9]). Nhiệt độ tôi luyện giảm mũ từ $T_0 = \frac{0{,}05\max(\text{cost}_0, 1)}{\ln 2}$ xuống $0{,}002\,T_0$.

## 3.4. Mã giả thuật toán

### Thuật toán 1: Vòng lặp mô phỏng và tái lập kế hoạch Rolling-Horizon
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

### Thuật toán 2: Warm-Start Adaptive Large Neighborhood Search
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

## 3.5. Phân tích độ phức tạp và mở rộng đa mục tiêu Memetic NSGA-III
Vì mô hình chứa VRPTW tĩnh kinh điển làm trường hợp riêng ($\mathcal{H} = \emptyset$, $B \to \infty$, $r_i = 0\;\forall i$), bài toán thuộc lớp **NP-khó mạnh** [7, 14]. Trong từng kỷ nguyên lập lịch, dựng bảng phơi nhiễm và mặt nạ cấm tốn $\mathcal{O}((n+K)^2 \cdot S)$, đánh giá chính xác một tuyến tốn $\mathcal{O}(L)$, quét chèn toàn tuyến tốn $\mathcal{O}(n)$, đưa độ phức tạp mỗi vòng ALNS với $q$ điểm gỡ bỏ về $\mathcal{O}(q \cdot n)$ (hoặc $\mathcal{O}(q^2 n)$ với `regret2`), dẫn tới tổng chi phí $\mathcal{O}(N_{\text{iter}} \cdot q \cdot n)$ mỗi lần tái lập.

Đối với tối ưu đa mục tiêu tĩnh $(\sum D_k,\; \sum \rho,\; \sum \theta_j + \tfrac{w_u}{w_\ell}|\mathcal{U}|)$, bên cạnh biến thể cơ sở NSGA-III mã hóa hoán vị và biến thể lưu trữ Pareto của ALNS đơn trọng số, chúng tôi thiết kế **NSGA-III memetic hướng tuyến**. Ở mỗi thế hệ, cá thể con được sinh bằng phép lai ghép bảo toàn một nửa số tuyến của cá thể cha kết hợp loại trùng từ cá thể mẹ, sau đó biến dị bằng một bước phá/sửa ALNS dưới bộ trọng số nhiễu ngẫu nhiên Dirichlet $(w_d, w_r, w_\ell)$ nhưng luôn định giá lại trên hàm mục tiêu gốc trước khi áp dụng sắp xếp không trội và cơ chế niching chuẩn hóa theo điểm tham chiếu Das–Dennis của Deb & Jain (2014) [11].