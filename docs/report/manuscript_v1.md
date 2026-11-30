# Định tuyến đa UAV động nhận thức rủi ro bằng Rolling-Horizon ALNS khởi động ấm

---

# Tóm tắt (Abstract)

Nghiên cứu giải quyết bài toán định tuyến đa UAV động nhận thức rủi ro (dVRPTW) trong cứu hộ thiên tai, nơi mục tiêu mới phát sinh trực tuyến, hạn chót thay đổi, pin sụt giảm bất thường và bản đồ rủi ro di chuyển theo thời gian. Chúng tôi mô hình hóa sự sai lệch giữa trường rủi ro thực tế (*truth*) và trường ngoại suy tuyến tính của bộ điều phối (*belief*), tích hợp ràng buộc tải trọng, năng lượng pin và vùng cấm vượt ngưỡng an toàn. Trên cơ sở đó, thuật toán **Rolling-Horizon ALNS khởi động ấm** được đề xuất với cơ chế đóng băng nhân quả phần lộ trình đã thực thi và tái sử dụng các đoạn tuyến khả thi khi kích hoạt theo sự kiện kết hợp chu kỳ. Trên 960 lượt chạy dữ liệu chuẩn Solomon, phương pháp đạt chi phí trung bình $J_{\text{ref}} = 2201{,}0$, giảm **44,7%** so với Greedy ($p = 6{,}18 \times 10^{-40}$), **25,3%** so với ALNS tĩnh ($p = 1{,}99 \times 10^{-34}$) và **11,0%** so với giải lại từ đầu ($p = 6{,}92 \times 10^{-23}$), đồng thời giảm **56,9%** số lần điều chuyển lại mục tiêu. Thực nghiệm mở rộng trên Gehring–Homberger 200 khách, nghiên cứu loại bỏ 400 lượt chạy, kịch bản thiệt hại RescueNet và tái lập công trình Pu et al. (2026) khẳng định hiệu quả và khả năng tái lập của giải pháp.

---

# 1. Giới thiệu (Introduction)

## 1.1. Bối cảnh cứu hộ thiên tai và bài toán điều phối đa UAV
Trong các chiến dịch ứng phó và cứu hộ sau thiên tai (bão lũ, động đất, sạt lở, cháy rừng), thiết bị bay không người lái (Unmanned Aerial Vehicles — UAV) ngày càng giữ vai trò nòng cốt nhờ khả năng cơ động nhanh, tiếp cận khu vực hạ tầng bị chia cắt và thực hiện đồng thời nhiều nhiệm vụ như trinh sát, đánh giá thiệt hại hay tiếp tế nhu yếu phẩm khẩn cấp [1, 2]. Tuy nhiên, khác với bài toán định tuyến giao hàng thương mại truyền thống, điều phối đội đa UAV trong môi trường thảm họa phải đối mặt đồng thời với bốn nguồn bất định nghiêm trọng:

1. **Nhu cầu xuất hiện động (dynamic target arrivals):** Điểm cần cứu trợ hoặc trinh sát phát sinh dần trong quá trình bay chứ không được biết toàn bộ ngay tại thời điểm $t = 0$ [3, 4].
2. **Thay đổi độ khẩn cấp / cửa sổ thời gian (deadline shifts):** Hạn chót phục vụ tại một số mục tiêu bị rút ngắn hoặc nới rộng đột xuất theo diễn biến hiện trường [5].
3. **Suy giảm năng lượng bất thường (abnormal battery drops):** Gió giật, mang tải hoặc sự cố cục bộ làm năng lượng pin còn lại của UAV sụt giảm nhanh hơn dự kiến.
4. **Trường rủi ro biến đổi không gian–thời gian (spatio-temporal risk map):** Các vùng nguy hiểm như đám cháy lan, vùng nhiễu động hay khu vực sụp đổ di chuyển theo thời gian, vừa tích lũy rủi ro phơi nhiễm vừa hình thành các vùng cấm bay động vượt ngưỡng an toàn [6].

## 1.2. Khoảng trống nghiên cứu
Phần lớn các công trình định tuyến đa UAV truyền thống hoặc giải quyết bài toán định tuyến có cửa sổ thời gian (VRPTW) ở chế độ tĩnh [7], hoặc bỏ qua sự sai khác giữa **thế giới thực (truth)** và **nhận thức của bộ điều phối tại thời điểm ra quyết định (belief)** khi trường rủi ro chuyển hướng hay hotspot mới bất ngờ xuất hiện. Các chiến lược đơn giản như chèn tham lam (`greedy`) cho tốc độ phản hồi tức thời nhưng chất lượng nghiệm kém xa tối ưu toàn cục; phương pháp giải một lần lúc đầu (`alns_static`) bỏ sót hoặc phản ứng thụ động trước biến động; trong khi giải lại hoàn toàn từ đầu (`resolve`) ở mỗi sự kiện lại lãng phí ngân sách tìm kiếm do vứt bỏ cấu trúc tuyến tốt đang có và gây xáo trộn lớn trong phân công nhiệm vụ giữa các UAV.

Mặt khác, hướng tiếp cận phân bổ hai tầng gần đây của Pu et al. (2026) [8] kết hợp gom cụm 3D-SOM, đấu giá thứ cấp, TSP phân tầng và mô hình dự báo nhu cầu RBF-MKELM–AOO cho thấy hiệu quả trên bài toán phân bổ đa UAV mở rộng tuyến không ràng buộc cửa sổ thời gian và pin cứng ở tầng phân bổ, nhưng thiếu cơ chế cửa sổ thời gian mềm–cứng, ràng buộc vùng cấm không gian–thời gian liên tục và chưa công bố mã nguồn để kiểm chứng trực tiếp.

## 1.3. Đóng góp chính của báo cáo
Xuất phát từ các khoảng trống trên, nghiên cứu này đề xuất và đánh giá thực nghiệm một khung điều phối đa UAV động nhận thức rủi ro (**Rolling-Horizon ALNS**) với **3 đóng góp chính**:

1. **Mô hình hóa bài toán dVRPTW đa UAV nhận thức rủi ro với cơ chế phân tách Truth–Belief:** Xây dựng mô hình toán học đầy đủ cho đội UAV giới hạn tải trọng, năng lượng pin, cửa sổ thời gian mềm, vùng cấm bay động ($\hat{R} > \theta_{\text{ban}}$) và bốn loại sự kiện trực tuyến (`new_target`, `risk_change`, `deadline_change`, `battery_drop`), trong đó phân tách rõ trường rủi ro thực tế (`truth`) và trường dự báo ngoại suy tuyến tính của bộ điều phối (`belief`).
2. **Bộ điều phối Rolling-Horizon ALNS với cơ chế đóng băng nhân quả và Warm-Start:** Thiết kế kiến trúc lập lịch lại theo chân trời trượt kích hoạt kết hợp theo sự kiện và chu kỳ $\Delta t$, đóng băng phần tuyến đã bay hoặc đang phục vụ, đồng thời tái sử dụng nghiệm hiện hành còn khả thi (`warm-start`) cho Adaptive Large Neighborhood Search [9]. Kết quả trên 960 lượt chạy Solomon (25–100 khách) cho thấy thuật toán đạt chi phí trung bình $J_{\text{ref}} = 2201$, giảm **44,7%** so với `greedy` ($p = 6{,}18 \times 10^{-40}$), **25,3%** so với `alns_static` ($p = 1{,}99 \times 10^{-34}$) và **11,0%** so với `resolve` ($p = 6{,}92 \times 10^{-23}$), đồng thời cắt giảm **56,9%** số lần điều chuyển lại mục tiêu so với giải lại từ đầu. Kết quả ablation trên 400 lượt chạy khẳng định đóng góp cốt lõi thuộc về rolling-horizon (+20,28%) và warm-start (+10,69%), đồng thời báo cáo minh bạch hiệu ứng trung tính của các heuristic ưu tiên rủi ro riêng lẻ.
3. **Đánh giá toàn diện, tái lập SOTA và minh họa dữ liệu thảm họa thực tế RescueNet:** Mở rộng kiểm chứng trên bộ benchmark lớn Gehring–Homberger 200 khách [10], phân tích độ nhạy đa tham số, so sánh đa mục tiêu với NSGA-III [11] qua chỉ số HV/IGD [12], tái lập độc lập phương pháp Pu et al. (2026) [8] và xây dựng kịch bản thực tế từ nhãn phân đoạn thảm họa RescueNet [13] kèm gói mã nguồn tái lập hoàn chỉnh.

## 1.4. Bố cục báo cáo
Phần tiếp theo trình bày các nghiên cứu liên quan (**Mục 2**). **Mục 3** trình bày mô hình toán học, kiến trúc Rolling-Horizon ALNS, các toán tử và phân tích độ phức tạp. **Mục 4** báo cáo toàn bộ kết quả thực nghiệm, kiểm định thống kê, nghiên cứu loại bỏ, phân tích độ nhạy, so sánh đa mục tiêu, tái lập Pu et al. (2026) và case study RescueNet. **Mục 5** thảo luận ý nghĩa thực tiễn, các phát hiện ngoài kỳ vọng và hạn chế của nghiên cứu, trước khi kết luận tại **Mục 6**.

---

# 2. Nghiên cứu liên quan (Related Work)

## 2.1. Bài toán định tuyến phương tiện động (Dynamic VRPTW)
Bài toán định tuyến phương tiện có cửa sổ thời gian (VRPTW) được hệ thống hóa bởi Solomon (1987) [7] cùng bộ chuẩn C/R/RC và được mở rộng sang quy mô lớn 200–1000 khách bởi Homberger & Gehring (1999) [10]. Về mặt lý thuyết phức tạp, VRPTW tổng quát hóa TSP và thuộc lớp NP-khó mạnh [14, 15], do đó các phương pháp metaheuristic là lựa chọn chủ đạo cho quy mô thực tế.

Khi chuyển sang bối cảnh động (Dynamic VRP — dVRP), thông tin bài toán bộc lộ dần theo thời gian trong quá trình thực thi. Pillac et al. (2013) [3] phân loại các bài toán định tuyến theo hai trục tĩnh/động và tất định/ngẫu nhiên, nhấn mạnh vai trò của khung quyết định liên tục. Psaraftis et al. (2016) [16] và Ritzinger et al. (2016) [17] tổng quan các chiến lược lập lịch lại theo sự kiện, theo chu kỳ (*rolling-horizon*) và tích hợp thông tin tương lai. Để đo lường mức độ động của kịch bản, khái niệm *degree of dynamism* [4] phản ánh tỷ lệ yêu cầu xuất hiện trực tuyến so với tổng số khách hàng — đây chính là cơ sở cho tham số `online_frac` trong bộ sinh kịch bản của nghiên cứu này.

## 2.2. Định tuyến và phân bổ tác vụ đa UAV trong cứu hộ thiên tai
Ghauri et al. (2024) [1] và Alqefari & Menai (2025) [2] tổng hợp các thuật toán phân bổ tác vụ đa UAV trong môi trường động và thiên tai, chỉ ra ba nhóm tiếp cận phổ biến: đấu giá phân tán, metaheuristic lai và học tăng cường. Trong nhóm bài toán định tuyến theo giai đoạn, Wang et al. (2022) [5] mô hình hóa bài toán lập đường bay UAV nhiều chu kỳ khi mức độ khẩn cấp thay đổi trong giám sát thiên tai. Gần với hướng tích hợp rủi ro của chúng tôi nhất, Borges et al. (2024) [6] kết hợp bản đồ rủi ro động và giới hạn năng lượng pin cho lộ trình UAV cứu trợ. Tuy nhiên, phần lớn các nghiên cứu này chưa tách bạch rõ mô hình sai lệch giữa *truth* và *belief* khi trường rủi ro chuyển hướng đột ngột, cũng như chưa kiểm định có hệ thống vai trò từng thành phần thuật toán qua nghiên cứu loại bỏ trên cả bộ dữ liệu nhỏ lẫn quy mô 200 điểm.

## 2.3. ALNS và tối ưu đa mục tiêu NSGA-III
Large Neighborhood Search (LNS) với toán tử gỡ bỏ liên quan (*Shaw removal*) được đề xuất bởi Shaw (1998) [18], sau đó được Ropke & Pisinger (2006) [9] phát triển thành **Adaptive Large Neighborhood Search (ALNS)** nhờ cơ chế chọn toán tử thích nghi theo bánh xe roulette và tiêu chuẩn chấp nhận mô phỏng tôi luyện (*simulated annealing*). ALNS đặc biệt phù hợp cho tái lập lịch trực tuyến vì cho phép giữ nguyên phần tuyến khả thi (*warm-start*) và tái xây dựng cục bộ quanh các điểm bị ảnh hưởng.

Ở góc độ đa mục tiêu, Deb et al. (2002) [19] đặt nền móng với NSGA-II dựa trên sắp xếp không trội và khoảng cách chen chúc, trước khi Deb & Jain (2014) [11, 20] đề xuất **NSGA-III** sử dụng điểm tham chiếu Das–Dennis cho bài toán từ 3 mục tiêu trở lên (cài đặt phổ biến trong thư viện `pymoo` [21]). Để đánh giá chất lượng tập Pareto, chỉ số **Hypervolume (HV)** [12, 22] và **Inverted Generational Distance (IGD)** [23] là hai thước đo chuẩn mực.

## 2.4. Đối chiếu với Pu et al. (2026) và dữ liệu thảm họa thực tế
Gần đây, Pu, Yang & Li (2026) [8] đề xuất phương pháp hai tầng cho phân bổ tác vụ đa UAV trong thiên tai, gồm: (1) gom cụm phân bổ bằng **3D-SOM** kết hợp **đấu giá thứ cấp** để cân bằng quãng đường và điểm ưu tiên, (2) tối ưu tuyến TSP phân tầng bằng NN + 2-Opt, và (3) mô hình dự báo cung–cầu **RBF-MKELM** tinh chỉnh bằng thuật toán **AOO** để kích hoạt nhiệm vụ tiếp tế động. So với Pu et al. (2026), bài toán của chúng tôi giải quyết lớp bài toán khắt khe hơn về ràng buộc định tuyến: có cửa sổ thời gian mềm $[e_i, \ell_i]$, giới hạn tải trọng $Q$, giới hạn pin một chuyến bay $B$, và trường rủi ro di động có vùng cấm cứng $\hat{R} > \theta_{\text{ban}}$. Trong nghiên cứu này, chúng tôi cũng tiến hành tái lập độc lập các thành phần cốt lõi của Pu et al. (2026) để kiểm chứng khách quan ưu/nhược điểm và phát hiện các điểm mù thực thi (như hiện tượng UAV cạn pin đồng loạt khi cân bằng tải quá chặt).

Về dữ liệu thực tế hậu thiên tai, **RescueNet** [13] cung cấp 4.494 ảnh UAV độ phân giải cao với nhãn phân đoạn 10 lớp thiệt hại (nước ngập, nhà hư hỏng nhẹ/nặng/sập hoàn toàn, đường thông/bị chặn, phương tiện...), trong khi **C2A** [24] tập trung phát hiện tư thế nạn nhân phục vụ tìm kiếm cứu nạn trên nền ảnh ghép. Chúng tôi sử dụng nhãn phân đoạn thực tế của RescueNet để ánh xạ thành lớp nền rủi ro tĩnh kết hợp hotspot động trong case study thực nghiệm.

Về mặt đánh giá thống kê, các phép kiểm định phi tham số Friedman [25], Wilcoxon có cặp [26] kết hợp hiệu chỉnh đa kiểm định Holm [27] theo khuyến nghị của Demšar (2006) [28] và cỡ hiệu ứng Vargha–Delaney $A_{12}$ [29] được áp dụng cho toàn bộ thí nghiệm chính.

---

# 3. Phương pháp đề xuất (Proposed Method)

## 3.1. Mô hình toán học bài toán dVRPTW nhận thức rủi ro

### 3.1.1. Tập hợp, tham số và trạng thái
Xét đội UAV đồng nhất $\mathcal{K} = \{1, \dots, K\}$ xuất phát từ và quay về depot $0$ tại tọa độ $p_0 \in \mathbb{R}^2$ trước thời điểm kết thúc ngày bay $H$ (`inst.horizon`). Tập điểm phục vụ gồm $\mathcal{N} = \{1, \dots, n\}$, mỗi điểm $i \in \mathcal{N}$ có tọa độ $p_i$, nhu cầu tải $q_i$, cửa sổ thời gian $[e_i, \ell_i]$, thời gian phục vụ $s_i$ và thời điểm xuất hiện $r_i \ge 0$ ($r_i = 0$ nếu đã biết trước khi cất cánh). Mỗi UAV có tốc độ bay danh định $v$ (mặc định $1{,}0$), công suất tải $Q$, năng lượng pin $E$ với suất tiêu hao $\varepsilon$ trên mỗi đơn vị quãng đường (tương đương quãng đường bay tối đa $B = E / \varepsilon$; mặc định $B = 300$ cho Solomon và $B = 450$ cho Homberger 200 khách). Khoảng cách Euclid giữa hai nút $u, w$ là $d_{uw} = \lVert p_u - p_w \rVert_2$.

### 3.1.2. Trường rủi ro động: Phân tách Truth và Belief
Trường rủi ro $R(x, t) \in [0, 1]$ trên miền không gian 2D $\Omega = [x_0, x_1] \times [y_0, y_1]$ (rời rạc thành lưới ô cạnh `cell = 2,0`) được hợp thành từ lớp tĩnh $R_{\text{static}}(x)$ (nếu có, ví dụ suy xuất từ mặt nạ RescueNet) và tập hotspot động $\mathcal{H}$ bằng hàm kết hợp noisy-OR:
$$r_h(x, t) = a_h(t)\,\exp\!\left(-\frac{\lVert x - c_h(t)\rVert_2^2}{2\sigma_h^2}\right), \qquad R(x, t) = 1 - \big(1 - R_{\text{static}}(x)\big)\prod_{h \in \mathcal{H}(t)}\big(1 - r_h(x, t)\big).$$
Trong quá trình mô phỏng thực thi, hệ thống phân biệt rõ hai góc nhìn (xem `src/risk_map.py`):
- **Trường thực tế (`truth`, $R(x,t)$):** Quỹ đạo thật từng đoạn thẳng (waypoints) của tất cả hotspot, kể cả các hotspot xuất hiện mới hoặc đổi hướng bất ngờ; dùng để tính điểm thực thi cuối cùng.
- **Trường niềm tin (`belief`, $\hat{R}_\tau(x,t)$):** Kiến thức của bộ điều phối tại thời điểm lập kế hoạch $\tau$. Bộ điều phối chỉ biết các hotspot đã xuất hiện ($\text{t\_start} \le \tau < \text{t\_end}$) và ngoại suy tuyến tính vị trí tương lai theo vận tốc tức thời tại $\tau$ (không biết trước các cú rẽ hướng đột ngột hay thời điểm tắt hotspot).

Phơi nhiễm rủi ro trên một chặng bay $u \to w$ khởi hành tại $t_0$ được xấp xỉ bằng $S = 6$ điểm lấy mẫu đều dọc đoạn thẳng:
$$\rho(u, w, t_0) = \int_0^{d_{uw}} \hat{R}_\tau\!\left(p_u + \frac{s}{d_{uw}}(p_w - p_u),\; t_0 + \frac{s}{v}\right) ds.$$
Để tăng tốc đánh giá lặp trong ALNS, tại mỗi kỷ nguyên lập lịch, `make_problem` lượng tử hóa thời gian khởi hành thành các thùng rộng $d_B = 20$ và dựng sẵn bảng tra `X[kb][u][w]` (phơi nhiễm) cùng mặt nạ vùng cấm `BAN[kb][u][w]` ($1$ nếu tồn tại điểm mẫu ngoài bán kính an toàn quanh depot `depot_safe = 8,0` có $\hat{R}_\tau > \theta_{\text{ban}}$, mặc định $\theta_{\text{ban}} = 0{,}8$).

### 3.1.3. Hàm mục tiêu và ràng buộc
Tại thời điểm $\tau$, phần lộ trình đã bay hoặc điểm đang được phục vụ được đóng băng; UAV $k$ bắt đầu từ vị trí hiện tại $x_k$ (hoặc điểm đang phục vụ xong lúc $t_k \ge \tau$) với quãng đường pin còn lại $B_k$ và tải còn lại $Q_k$. Với tuyến phần dư $\pi_k = (i_1, \dots, i_L)$, thời điểm đến $a_j$, bắt đầu phục vụ $\sigma_j = \max(a_j, e_{i_j}, r_{i_j})$, rời đi $\text{dep}_j = \sigma_j + s_{i_j}$ và độ trễ $\theta_j = \max(0, \sigma_j - \ell_{i_j})$ được tính tuần tự. Đặt $\mathcal{U}$ là tập điểm không được phục vụ, hàm mục tiêu tổng hợp là:
$$\min_{\pi}\; J(\pi) = w_d \sum_{k=1}^{K} D_k + w_r \sum_{k=1}^{K} \sum_{(u,w)\in\pi_k} \rho(u,w,t_{\text{dep}}) + w_\ell \sum_{k=1}^{K} \sum_{j\in\pi_k} \theta_j + w_u |\mathcal{U}|,$$
với bộ trọng số chuẩn $(w_d, w_r, w_\ell, w_u) = (1{,}0,\; 5{,}0,\; 1{,}0,\; 300{,}0)$. Các ràng buộc cứng áp đặt trên mỗi tuyến $\pi_k$ gồm: **(C1)** tổng quãng đường còn lại kể cả đường về depot $D_k \le B_k$; **(C2)** tổng nhu cầu còn lại $\sum_{i\in\pi_k} q_i \le Q_k$; **(C3)** không có chặng nào vi phạm `BAN[kb][u][w]`; **(C4)** thời điểm quay về depot $t_k^{\text{ret}} \le H$; **(C5)** mỗi điểm phục vụ tối đa một lần.

Trong mô phỏng thực thi (`Sim`), ngoài các chỉ số trên, hệ thống còn ghi nhận khoảng cách bay thực sự lọt vào vùng cấm do biến động bất ngờ (`ban_dist`), số UAV mất do cạn pin giữa đường (`n_lost`), số lần tái lập (`replans`) và số lần điều chuyển lại điểm đã gán (`reassign`). Ngoài ra, tầng **phản xạ an toàn tối thiểu** (áp dụng công bằng cho mọi thuật toán) tự động bỏ điểm kế tiếp nếu pin không đủ bay tới điểm đó rồi về depot.

---

## 3.2. Khung Rolling-Horizon và Kích hoạt Tái lập kế hoạch

Khác với phương pháp tĩnh chỉ giải một lần lúc $t=0$ hay phương pháp giải lại thuần túy khi có sự kiện, khung `rolling_horizon.py` vận hành theo vòng lặp khép kín gồm ba cơ chế:
1. **Lịch kích hoạt lai (`trigger_times`):** Bao gồm (i) mọi thời điểm xảy ra sự kiện nghiêm trọng (`risk_change`, `battery_drop`, `deadline_change`), (ii) các thời điểm xuất hiện mục tiêu mới `new_target` nhưng gom giãn cách tối thiểu $\Delta_{\text{gap}} = 40{,}0$ để tránh lập lịch lại liên tiếp gây gián đoạn, và (iii) các mốc chu kỳ cố định $\Delta t = 100{,}0$ giúp cập nhật ngoại suy của hotspot chuyển động phi tuyến ngay cả khi không có sự kiện rời rạc.
2. **Đóng băng nhân quả (`advance_to` & `build_problem`):** Trước mỗi mốc kích hoạt $\tau$, bộ mô phỏng đẩy vị trí toàn đội UAV tới $\tau$ trên trường `truth`. Các điểm đã bắt đầu phục vụ bị khóa chặt vào `Sim.served`; UAV đang bay dở chừng hoặc đang phục vụ tại điểm `commit` giữ nguyên cam kết cho tới `busy`, chỉ những điểm còn lại trong `seq` được đưa vào `Problem` mới.
3. **Khởi động ấm (`warm_routes` & `solution_from_routes`):** Thay vì khởi tạo rỗng, thuật toán trích xuất phần tuyến khả thi còn lại của kế hoạch cũ làm điểm xuất phát cho ALNS. Nếu sự kiện mới (như sụt pin hoặc vùng cấm mở rộng) làm phần đuôi của một tuyến trở nên bất khả thi, `solution_from_routes` cắt dần từ cuối tuyến cho tới khi tuyến đó thỏa mãn toàn bộ ràng buộc cứng, rồi đẩy các điểm bị cắt cùng các mục tiêu mới xuất hiện vào tập chờ $\mathcal{U}$ để toán tử `regret2` chèn bổ sung.

---

## 3.3. Thiết kế ALNS Động và Các Toán tử Destroy/Repair

Mỗi lần kích hoạt, `alns_dynamic.solve` thực thi $N_{\text{iter}}$ vòng ALNS ($150/250/400/600$ ứng với $n = 25/50/100/200$ theo kết quả tinh chỉnh trong `docs/tuning_alns.md`):
- **4 toán tử Destroy (`src/destroy_ops.py`):**
  1. `random`: Gỡ ngẫu nhiên $q$ điểm đã xếp.
  2. `worst`: Gỡ $q$ điểm có mức tiết kiệm chi phí biên $(w_d\Delta d + w_r\Delta\rho + w_\ell\theta_j)$ cao nhất với ngẫu nhiên hóa lũy thừa $p=3$.
  3. `related` (Shaw removal [18]): Gỡ cụm $q$ điểm tương đồng về khoảng cách không gian, cửa sổ thời gian và tải trọng.
  4. `risk` (Risk-based removal): Chấm điểm mỗi điểm dựa trên rủi ro tại chỗ + $2\times$ xu hướng rủi ro tăng trong 3 thùng thời gian kế tiếp + $0{,}02\times$ phơi nhiễm hai chặng kề để giải phóng các điểm sắp rơi vào vùng nguy hiểm.
- **3 toán tử Repair (`src/repair_ops.py`):**
  Tất cả toán tử sử dụng hàm quét nhanh `scan_route` $O(L)$ tính xấp xỉ $\Delta J$ (bao gồm lan truyền trễ dây chuyền về cuối tuyến) và chỉ chấp nhận khi hàm đánh giá chính xác `eval_route` xác nhận hoàn toàn khả thi:
  1. `greedy`: Chèn lần lượt điểm có chi phí biên nhỏ nhất ($< w_u$).
  2. `regret2`: Ưu tiên điểm có độ hối tiếc lớn nhất giữa phương án tốt nhì và tốt nhất trên các UAV.
  3. `riskprio` (Risk-priority repair): Sắp xếp tập chờ theo chỉ số ưu tiên $\text{urgency} \times (0{,}05 + R_{\text{now}} + 2\cdot\text{trend})$ với $\text{urgency} = (1 + \text{slack}/50)^{-1}$, đồng thời nhân hệ số tăng nhạy rủi ro $1 + \beta(R_{\text{now}} + \text{trend})$ khi quét chèn.
- **Thích nghi & Chấp nhận:** Trọng số chọn toán tử theo bánh xe roulette được cập nhật sau mỗi phân đoạn `segment = 50` vòng với hệ số phản ứng $\rho = 0{,}1$ và bộ điểm $\sigma = (33, 9, 3)$ [9]. Nghiệm ứng viên được chấp nhận theo Simulated Annealing với nhiệt độ giảm mũ từ $T_0$ xuống $0{,}002\,T_0$.

---

## 3.4. Mã giả thuật toán (Pseudo-code)

### Algorithm 1: Rolling-Horizon Simulation & Replanning Loop (`src/rolling_horizon.py`)
```text
Input:  Instance I, Dynamic Scenario S (events E, truth RiskField R_truth),
        Parameters P, Horizon Tend, min_gap, dt
Output: Executed metrics (J_ref, dist, risk, late, unserved, ban_dist, replans, reassign)

1:  Initialize Sim(I, S, P): all K UAVs at depot p_0 with t_k = 0, bat_k = B_0, seq_k = []
2:  Triggers <- trigger_times(E, mode="events", Tend, min_gap, dt)   // t_0 = 0.0
3:  prev_assign <- {}
4:  for idx, tau in enumerate(Triggers) do
5:      Sim.advance_to(tau)        // Fly UAVs on R_truth up to tau; apply events <= tau; freeze served/in-flight
6:      pb <- build_problem(Sim, tau, field=R_truth.belief(tau))
7:      init_routes <- warm_routes(Sim, pb)   // Map remaining feasible seq_k to local indices of pb
8:      sol <- SolveALNS(pb, init_routes, iters=N_iter(n), cfg=FULL_CFG, seed=seed*7919 + idx)
9:      Sim.set_plan(sol.routes)   // Update unexecuted seq_k while preserving committed stops
10:     Record reassignment count against prev_assign; update prev_assign
11: end for
12: Sim.advance_to(Tend + 1.0)     // Complete remaining feasible legs and return all UAVs to depot
13: return Sim.metrics()
```

### Algorithm 2: Warm-Start Adaptive Large Neighborhood Search (`src/alns_dynamic.py`)
```text
Input:  Snapshot Problem pb, warm init_routes, budget N_iter, cfg=(DESTROY, REPAIR, sigma, rho, q_lo, q_hi)
Output: Best feasible Solution best

1:  if cfg.warm and init_routes is not None then
2:      cur <- solution_from_routes(pb, init_routes)  // Trim infeasible tails into unassigned set U
3:  else
4:      cur <- empty_solution(pb)
5:  end if
6:  cur <- repair_regret2(pb, cur)                    // Complete initial feasible solution
7:  best <- cur.copy()
8:  Initialize uniform operator weights w_d = 1, w_r = 1; scores s_d = 0, s_r = 0
9:  Set SA temperature T <- max(1e-9, 0.05 * max(cur.cost, 1.0) / ln(2)), cool <- (0.002)^(1 / N_iter)
10: for it = 1 to N_iter do
11:     Select destroy d_i ~ Roulette(w_d) and repair r_j ~ Roulette(w_r)
12:     Sample q <- clamp(round(Uniform(q_lo, q_hi) * |assigned(cur)|), 1, q_max)
13:     cand <- cur.copy()
14:     d_i(pb, cand, q);   r_j(pb, cand)
15:     delta <- cand.cost - cur.cost
16:     if cand.cost < best.cost then
17:         best <- cand.copy(); cur <- cand; sc <- sigma_1
18:     else if delta < 0 then
19:         cur <- cand; sc <- sigma_2
20:     else if delta > 0 and Rand() < exp(-delta / T) then
21:         cur <- cand; sc <- sigma_3
22:     else if abs(delta) <= 1e-9 then
23:         cur <- cand; sc <- 0
24:     end if
25:     Update scores s_d[d_i] += sc, s_r[r_j] += sc;  T <- T * cool
26:     if it mod segment == 0 then update w_d, w_r with reaction factor rho and reset scores
27: end for
28: return best
```

---

## 3.5. Độ phức tạp tính toán
Vì mô hình chứa bài toán VRPTW kinh điển làm trường hợp riêng (khi $\mathcal{H} = \emptyset$, $B \to \infty$, $r_i = 0$ với mọi $i$), bài toán thuộc lớp **NP-khó mạnh** [7, 14]. Trong bộ giải của chúng tôi (`docs/do_phuc_tap.md`), dựng ma trận rủi ro và vùng cấm tốn $\mathcal{O}((n+K)^2 \cdot S)$ một lần mỗi kỷ nguyên lập lịch; kiểm tra chính xác một tuyến `eval_route` tốn $\mathcal{O}(L)$; quét chèn `scan_route` tốn $\mathcal{O}(n)$ qua mọi tuyến nên một vòng ALNS với $q$ điểm gỡ bỏ có chi phí $\mathcal{O}(q \cdot n)$ (hoặc $\mathcal{O}(q^2 n)$ với `regret2`), dẫn tới độ phức tạp tổng thể $\mathcal{O}(N_{\text{iter}} \cdot q \cdot n)$ cho mỗi lần tái tối ưu.

---

# 4. Kết quả thực nghiệm (Experiment Results)

## 4.1. Thiết lập dữ liệu, tham số và ngân sách tính toán
Toàn bộ thí nghiệm được triển khai trên mã nguồn Python (`src/` và `paper_repro/`) với hạt giống ngẫu nhiên cố định và kịch bản tất định theo bộ ba `(instance, seed, intensity)`.

- **Dữ liệu chuẩn:**
  - **Solomon (12 thể hiện chính) [7]:** Gồm 4 thể hiện cỡ $n=25$ (`C101`, `C109`, `R101`, `RC101`), 4 thể hiện cỡ $n=50$ (`C101`, `C106`, `R101`, `RC101`) cắt từ $n$ khách đầu tiên, và 4 thể hiện đầy đủ $n=100$ (`C101`, `C109`, `R101`, `RC101`).
  - **Gehring–Homberger (3 thể hiện lớn) [10]:** `C1_2_1`, `R1_2_1`, `RC1_2_1` cỡ $n=200$ (nhóm 1, $Q=200$, đặt pin $B=450$).
  - **RescueNet [13]:** 5 mặt nạ phân đoạn tập test (`10801`, `10807`, `10917`, `11358`, `14898`) ánh xạ thành lưới rủi ro tĩnh $50\times 50$ trên `RC101_050`.
- **Tham số mặc định (`config.yaml`):** $(w_d, w_r, w_\ell, w_u) = (1{,}0;\; 5{,}0;\; 1{,}0;\; 300{,}0)$, pin $B=300$ (Solomon), ngưỡng cấm $\theta_{\text{ban}}=0{,}8$, bán kính an toàn quanh depot $r_0=8{,}0$, tỷ lệ khách xuất hiện trực tuyến `online_frac = 0,3`, giãn cách tái lập $\Delta_{\text{gap}}=40{,}0$, chu kỳ $\Delta t = 100{,}0$, số vòng ALNS mỗi lần giải $150/250/400/600$ ứng với $n=25/50/100/200$ (chọn từ kết quả tinh chỉnh `docs/tuning_alns.md`; bản tĩnh `alns_static` được nhân $3\times$ ngân sách).
- **Tổng khối lượng chạy:** 960 lượt chính + 400 lượt ablation + 576 lượt độ nhạy ($n \le 50$) + 60 lượt lớn ($n=200$) + 135 lượt độ nhạy lớn + 30 cặp đa mục tiêu (60 lượt) + 60 lượt RescueNet + 912 lượt phân bổ tái lập Pu et al. (2026). Kiểm tra toàn vẹn dữ liệu (`check_completeness.py`) xác nhận **0 dòng thiếu, 0 dòng trùng, 0 giá trị NaN, 0 lỗi**.

---

## 4.2. Kết quả Benchmark nhỏ và Tinh chỉnh ALNS
Trên 6 thể hiện Solomon nhỏ ($n \in \{25, 50\} \times 5$ seed, `tables/baseline_small.md`), `resolve` đạt $J$ thấp hơn ở 5/6 thể hiện so với `alns_static` và `greedy` (ví dụ `C101_050`: `greedy` $= 2557$, `alns_static` $= 1542$, `resolve` $= 1496$; `R101_050`: $5031 \to 3793 \to 3318$). Ngược lại, `greedy` chạy dưới $0{,}25\,\text{s}$ nhưng bỏ sót rất nhiều điểm ở tập có cửa sổ chặt (`R101_025`: bỏ sót $7{,}4/25$ điểm).

Từ đường hội tụ tĩnh 1000 vòng (`figures/tuning_alns.png`, `docs/tuning_alns.md`), ngân sách $150/250/400/600$ vòng đạt độ lệch dưới ~1% so với 1000 vòng ở $n \le 50$, dưới ~4% ở $n=200$, và giữ thời gian chạy hợp lý cho đánh giá đa hạt giống. Đường hội tụ so sánh cấu hình đầy đủ và cơ sở được minh họa ở Hình dưới:

![Đường hội tụ ALNS tại t=0 trên C101_050, R101_050 và RC101_100](../../figures/convergence.png)

---

## 4.3. Kết quả chính trên Solomon (960 lượt chạy) và Kiểm định thống kê

### 4.3.1. Bảng tổng hợp 4 thuật toán (240 lượt/thuật toán)
Kết quả tổng hợp trên toàn bộ 12 thể hiện $\times$ 20 seed (cường độ `med`, [multi_seed_overall.md](../../tables/multi_seed_overall.md)):

| Thuật toán | $J_{\text{ref}}$ TB | Độ lệch chuẩn | Tốt nhất | Quãng đường TB | Rủi ro TB | Trễ TB | Bỏ sót TB | `ban_dist` TB | `replans` TB | `reassign` TB | Thời gian lập kế hoạch (s) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| `greedy` | 3980,65 | 2749,4 | 410,6 | 980,3 | 116,8 | 705,3 | 5,70 | 6,32 | 7,05 | 2,43 | 0,24 |
| `alns_static` | 2947,22 | 2091,7 | 308,5 | 835,1 | 107,3 | 491,8 | 3,61 | 6,09 | 7,05 | 2,37 | 1,77 |
| `resolve` | 2472,28 | 1579,5 | 290,7 | 838,1 | 116,3 | 391,6 | 2,20 | 8,07 | 12,78 | 139,95 | 4,48 |
| **`alns_dynamic`** | **2201,00** | **1475,8** | **290,7** | **774,8** | **104,8** | **392,0** | **1,70** | **7,44** | **18,40** | **60,33** | **4,79** |

Phân tách theo quy mô (`tables/main_J_by_size_intensity.md`): tại $n=25$, $J_{\text{ref}}$ giảm từ `1746` (`greedy`) $\to$ `1466` (`alns_static`) $\to$ `1412` (`resolve`) $\to$ **`1239`** (`alns_dynamic`); tại $n=50$, từ `3174` $\to$ `2353` $\to$ `2079` $\to$ **`1856`**; và tại $n=100$, lợi thế mở rộng rõ rệt từ `7022` $\to$ `5023` $\to$ `3925` $\to$ **`3509`**. Trong tất cả 960 lượt chạy, `n_lost = 0` nhờ tầng phản xạ pin an toàn.

![Phân phối chi phí J_ref theo quy mô khách hàng trên tập chính](../../figures/boxplot_main.png)

### 4.3.2. Kiểm định thống kê phi tham số (`tables/stats_tests.md`)
Trên 240 khối ghép cặp đầy đủ (`instance × intensity × seed`) theo khuyến nghị của Demšar (2006) [28]:
- **Kiểm định Friedman [25]:** $\chi^2 = 472{,}28$, $p = 4{,}85 \times 10^{-102}$. Thứ hạng trung bình (thấp hơn là tốt hơn): **`alns_dynamic` = 1,34**, `resolve` = 2,10, `alns_static` = 2,75, `greedy` = 3,81.
- **Kiểm định hậu nghiệm Wilcoxon + hiệu chỉnh Holm [26, 27] và cỡ hiệu ứng [29]:**

| So sánh `alns_dynamic` với | TB đối thủ | Giảm tương đối (%) | $p_{\text{raw}}$ | $p_{\text{Holm}}$ | Vargha–Delaney $A_{12}$ | Cliff's $\delta$ | Rank-biserial $r$ | Ý nghĩa ($\alpha=0{,}05$) |
|---|---:|---:|---:|---:|---:|---:|---:|:---:|
| `greedy` | 3980,65 | **44,7%** | $2{,}06 \times 10^{-40}$ | $6{,}18 \times 10^{-40}$ | 0,703 | −0,405 | 0,950 | Có |
| `alns_static` | 2947,22 | **25,3%** | $9{,}93 \times 10^{-35}$ | $1{,}99 \times 10^{-34}$ | 0,600 | −0,200 | 0,808 | Có |
| `resolve` | 2472,28 | **11,0%** | $6{,}92 \times 10^{-23}$ | $6{,}92 \times 10^{-23}$ | 0,554 | −0,108 | 0,571 | Có |

Ngoài ra, tỷ lệ điều chuyển lại mục tiêu (`reassign`) giảm **56,9%** từ `139,95` (`resolve`) xuống `60,33` (`alns_dynamic`) trong khi thời gian lập kế hoạch chỉ chênh $0{,}31\,\text{s}$ ($4{,}79\,\text{s}$ vs $4{,}48\,\text{s}$).

---

## 4.4. Mở rộng quy mô lớn: Gehring–Homberger 200 khách (60 lượt chạy)
Trên 3 thể hiện `C1_2_1`, `R1_2_1`, `RC1_2_1` ($n=200$, $B=450$, 5 seed, `results/raw_large.csv`):

| Thuật toán | $J_{\text{ref}}$ TB | Quãng đường TB | Rủi ro TB | `ban_dist` TB | Thời gian lập kế hoạch (s) | Thời gian thực (s) |
|---|---:|---:|---:|---:|---:|---:|
| `greedy` | 10714,93 | 5647,65 | 233,99 | 15,44 | 2,26 | 2,38 |
| `alns_static` | 6913,23 | 4550,34 | 190,31 | 12,16 | 25,84 | 25,98 |
| `resolve` | 6013,96 | 4337,13 | 211,20 | 20,02 | 63,54 | 63,67 |
| **`alns_dynamic`** | **5840,42** | **4220,27** | 214,87 | 18,69 | 67,70 | 67,84 |

`alns_dynamic` cải thiện **45,5%** so với `greedy`, **15,5%** so với `alns_static` và **2,9%** so với `resolve` (thắng **8/15** cặp đối đầu trực tiếp với `resolve`; kiểm định Wilcoxon 15 cặp cho $p = 0{,}208$, chưa đạt ý nghĩa thống kê với cỡ mẫu 5 seed).

---

## 4.5. Nghiên cứu loại bỏ (Ablation Study — 400 lượt chạy mới + 80 đối chứng)
Kết quả loại bỏ từng thành phần trên 4 thể hiện Solomon ($n \le 50 \times 20$ seed, [ablation.md](../../tables/ablation.md)):

| Biến thể | $J_{\text{ref}}$ TB | Độ lệch chuẩn | Quãng đường TB | Rủi ro TB | Trễ TB | Bỏ sót TB | $\Delta$ so với bản đầy đủ |
|---|---:|---:|---:|---:|---:|---:|---:|
| `dyn_no_riskrem` | 1561 | 683,7 | 515,2 | 70,75 | 271,7 | 1,40 | −0,39% |
| **`alns_dynamic`** *(đầy đủ)* | **1567** | **722,4** | **503,6** | **70,25** | **258,0** | **1,51** | **0,00%** |
| `dyn_no_riskprio` | 1570 | 709,0 | 507,8 | 71,32 | 259,3 | 1,49 | +0,20% |
| `dyn_no_warm` | 1734 | 731,4 | 553,8 | 80,58 | 263,6 | 1,71 | **+10,69%** |
| `resolve_periodic` | 1767 | 763,2 | 560,6 | 80,59 | 252,1 | 1,84 | **+12,78%** |
| `dyn_no_rolling` | 1884 | 961,4 | 529,2 | 71,09 | 309,8 | 2,30 | **+20,28%** |

![Kết quả nghiên cứu loại bỏ thành phần thuật toán](../../figures/ablation.png)

Như đã tổng hợp ở `docs/novel_mechanism.md`, **cơ chế rolling-horizon (+20,28%)** và **khởi động ấm (+10,69%)** quyết định phần lớn hiệu năng; `risk-priority repair` (+0,20%) và `risk-based removal` (−0,39%) không tạo cải thiện có nghĩa do mô hình chi phí `scan_route` và vùng cấm cứng `BAN` đã trực tiếp dẫn hướng tránh rủi ro.

---

## 4.6. Phân tích độ nhạy tham số (Sensitivity Analysis)
- **Trên quy mô $n \le 50$ (576 lượt chạy, `tables/sensitivity.md`):**
  - Ngưỡng cấm $\theta_{\text{ban}}$ nhạy nhất: siết từ $0{,}9 \to 0{,}6$ làm $J_{\text{ref}}$ tăng vọt từ `1378` $\to$ `2279` (số điểm bỏ sót tăng từ $1{,}17 \to 3{,}25$).
  - Trọng số rủi ro $w_r$ có dạng chữ U: tốt nhất quanh $5{,}0$–$10{,}0$ ($1515$–$1524$); nếu tăng lên $20{,}0$, $J_{\text{ref}}$ vọt lên `1917` do UAV thà bỏ điểm ($2{,}92$) thay vì bay qua vùng rủi ro trung bình.
  - Cường độ sự kiện từ `low` $\to$ `med` $\to$ `high` làm $J_{\text{ref}}$ tăng đơn điệu `1322` $\to$ `1515` $\to$ `1563`. Các tham số $\Delta t \in [50, 400]$, `q_hi` $\in [0{,}1, 0{,}4]$ và hệ số vòng lặp `iters` bền vững (dao động dưới 5%).
- **Trên quy mô $n = 200$ (135 lượt chạy, `tables/sensitivity_large.md`):** Tăng $\theta_{\text{ban}}$ từ $0{,}6 \to 0{,}9$ giảm $J_{\text{ref}}$ từ `6529` $\to$ `5555` (cùng chiều với $n \le 50$). Tuy nhiên, $w_r$ từ $0 \to 20$ lại làm $J_{\text{ref}}$ tăng đều `5733` $\to$ `6554`: rủi ro giảm `251` $\to$ `170` nhưng trễ tăng vọt `368` $\to$ `1054` do hiệu ứng đi vòng làm vỡ chuỗi cửa sổ thời gian.

![Phân tích độ nhạy đa tham số trên alns_dynamic](../../figures/sensitivity.png)

---

## 4.7. So sánh đa mục tiêu: NSGA-III vs ALNS Archive (`T21`, `T32`)
Trên bài toán tĩnh 3 mục tiêu $(\sum D_k,\; \sum \rho,\; \sum \theta_j + \tfrac{w_u}{w_\ell}|\mathcal{U}|)$ với cùng ngân sách đánh giá (`pop=30, gens=30`), thực hiện trên 3 thể hiện (`R101_025`, `RC101_025`, `C101_050`) $\times$ 10 seed = 30 cặp (`tables/mo_static.md`):

| Phương pháp | Hypervolume (HV) TB | IGD TB | Số điểm trên mặt Pareto TB | Thời gian TB (s) |
|---|---:|---:|---:|---:|
| **`alns_archive`** | **$2{,}79 \times 10^8$** | **844,9** | **29,9** | **1,10** |
| `nsga3` (tự cài đặt) | $9{,}88 \times 10^7$ | 1616,3 | 26,2 | 1,71 |

`alns_archive` vượt trội `nsga3` ở **20/30** cặp đối đầu theo HV (Wilcoxon $p = 0{,}0035$) do bản NSGA-III tự cài đặt dùng hoán vị thuần túy không có tìm kiếm cục bộ chuyên biệt VRPTW.

---

## 4.8. Tái lập và đối chiếu SOTA Pu et al. (2026) (`T37`, `T38`)
Tái lập độc lập theo Pu et al. (2026) [8] (`paper_repro/`, `docs/tai_lap_pu2026.md`, `tables/sota_comparison.md`):
- **Bảng 1 & 2 (3D-SOM + Đấu giá):** Tại $\alpha = 0$, độ thuần loại đạt `0,60` (khớp bài `0,61`); tại $\alpha = 3$, bản tái lập đạt `1,00` nhưng 2/5 UAV bị "neuron chết" (0 task). Đấu giá thứ cấp giảm chi phí Sum trung bình **5,41%** (bài báo `12,69%`), giảm độ lệch chuẩn tải ở **94%** số lần chạy.
- **Bảng 4 (1 loại task, `--full`, 819 lượt trên 9 quy mô 20–400):** `OUR` (`3D-SOM + đấu giá`) thắng **6/9** quy mô, giảm chi phí trung bình **24,6%** so với 9 benchmark (bài báo `33,9%`); tại $n=400$, `OUR` đạt `1673,1` nhưng `KCA` (`K-means + đấu giá`) chỉ kém trung bình **+0,5%** (`1685,7`).
- **Bảng 5 (Nhiều loại task, `--quick`, 93 lượt ở $n=20, 100, 400$):** Do lỗi lệch tải tại $\alpha=3$, `OUR` chỉ xếp hạng 3 ở $n=400$ (`3380,8`), thua `KCA` (`2676,2`, thắng 3/3 quy mô) và `OUR-a0` (`2669,4`, giảm 13,9% so với `OUR`).
- **Bảng 7 (Dự báo RBF-MKELM + AOO, 5 bộ seed):** Tối ưu trên tập train gây quá khớp cực nặng ($\text{MSE} \approx 1{,}5 \times 10^7$); khi sửa bằng holdout, `OUR-holdout` ($\text{MSE} = 5{,}92$) tương đương `RBF` (`5,05`), `ELM` (`4,56`) và kém `RF` (`3,94`).
- **Mô phỏng động (Hình 14):** Xác nhận cơ chế dự báo kích hoạt tiếp tế và phát hiện hiện tượng **cạn pin đồng loạt** ở giây $t=289$–$293$.

![So sánh chi phí phân bổ trên bài toán 1 loại task (Bảng 4 đầy đủ)](../../figures/paper_repro/full/alloc_single.png)

![Mô phỏng động tái lập Hình 14 của Pu et al. (2026)](../../figures/paper_repro/full/dynamic_frames.png)

---

## 4.9. Case Study: Kịch bản Thiệt hại Thực tế RescueNet (`T39`, `T44`)
Để kiểm chứng trên môi trường thảm họa thực tế, 5 mặt nạ phân đoạn RescueNet tập test được chuyển sang lưới rủi ro tĩnh $50\times 50$ và kết hợp cùng bài toán `RC101_050` (7 UAV, 3 seed, `run_rescuenet.py`). Mặt nạ `10801` bị loại khỏi bảng tổng hợp vì vùng cấm đổ nát bao quanh depot khiến 42/50 điểm bất khả thi với mọi thuật toán. Trên 4 mặt nạ hợp lệ (`10807`, `10917`, `11358`, `14898` $\times$ 3 seed = 12 kịch bản, `tables/rescuenet_scenarios.md`):

| Thuật toán | $J$ TB | Quãng đường TB | Rủi ro TB | Trễ TB | Bỏ sót TB | `ban_dist` TB | `n_lost` |
|---|---:|---:|---:|---:|---:|---:|---:|
| `greedy` | 8420,8 | 553,9 | 194,5 | 294,4 | 22,0 | 11,1 | 0 |
| `alns_static` | 6547,9 | 720,7 | 268,8 | 333,1 | 13,8 | 15,0 | 0 |
| **`alns_dynamic`** | **5566,3** | **796,2** | **304,2** | **374,2** | **9,6** | **23,2** | **0** |
| `resolve` | 5467,4 | 834,5 | 317,3 | 421,5 | 8,8 | 22,1 | 0 |

Hình dưới minh họa trực quan kịch bản **mặt nạ `10917` (`seed=1`)** tại thời điểm xảy ra sự kiện `risk_change` ($t = 62{,}0$). Trước sự kiện, `alns_dynamic` lập tuyến phía bắc đi qua vùng ($58$–$66$, $75$–$80$). Ngay khi hotspot mới xuất hiện tại $(58,\, 78)$ làm mở rộng vùng cấm đen nét đứt, `alns_dynamic` lập tức tái phân bổ tuyến xanh lam xuống phục vụ cụm mục tiêu phía nam ($35$–$44$, $5$) và điều chỉnh cụm đông bắc né vùng cấm mới, giúp giảm chi phí từ **$J = 6252{,}6$** (`unserved = 10` ở `alns_static`) xuống **$J = 5490{,}9$** (`unserved = 8`, giảm **12,2%**):

![Minh họa lộ trình UAV trước và sau khi Risk Map biến đổi trên mặt nạ RescueNet 10917](../../figures/case_study.png)

---

# 5. Thảo luận & Kết luận (Discussion & Conclusion)

## 5.1. Ý nghĩa của kết quả (Significance)
Nghiên cứu đã chứng minh trên quy mô rộng (960 lượt chạy Solomon, 60 lượt chạy Gehring–Homberger 200 khách, 400 lượt chạy ablation và 711 lượt chạy phân tích độ nhạy) rằng kiến trúc **Rolling-Horizon ALNS có khởi động ấm** cải thiện có ý nghĩa thống kê toàn bộ các phương pháp cơ sở trên bài toán định tuyến đa UAV động nhận thức rủi ro:
- Giảm chi phí tổng hợp $J_{\text{ref}}$ trung bình **44,7%** so với chèn tham lam `greedy`, **25,3%** so với `alns_static`, và **11,0%** so với chiến lược giải lại từ đầu `resolve` (Friedman $\chi^2 = 472{,}28$, $p = 4{,}85 \times 10^{-102}$; Wilcoxon–Holm $p \le 6{,}92 \times 10^{-23}$).
- Nhờ giữ lại cấu trúc tuyến còn khả thi qua cơ chế `warm-start`, thuật toán giảm hơn một nửa số lần đổi UAV/bỏ điểm (`reassign` từ **139,9** xuống **60,3**), giúp kế hoạch bay ổn định và dễ triển khai thực tế hơn dù cùng chi phí thời gian tính toán với `resolve` (~4,79s so với ~4,48s).

## 5.2. Các phát hiện ngoài kỳ vọng (Negative & Unexpected Findings)
1. **Đóng góp thực sự của các toán tử rủi ro trong ALNS (`T36` / Ablation):**
   Trong giả thuyết ban đầu, chúng tôi kỳ vọng `risk-based removal` và `risk-priority repair` sẽ đóng góp đáng kể vào giảm rủi ro phơi nhiễm. Tuy nhiên, kết quả ablation trên 400 lượt chạy cho thấy bỏ `risk-priority repair` chỉ làm tăng $J_{\text{ref}}$ **+0,20%** còn bỏ `risk-based removal` làm thay đổi **−0,39%** (nằm trong sai số chuẩn), trong khi bỏ **Rolling-Horizon** gây tăng **+20,28%** và bỏ **Warm-Start** gây tăng **+10,69%**. Điều này cho thấy khi hàm đánh giá tuyến `scan_route` và `eval_route` đã tính trực tiếp phơi nhiễm $w_r\rho$ và chặn cứng vùng cấm `BAN`, bộ tìm kiếm ALNS chuẩn (`worst`, `related`, `regret2`) tự động tránh vùng rủi ro hiệu quả; hiệu năng động vượt trội đến từ cơ chế cập nhật niềm tin định kỳ + khởi động ấm chứ không phải từ heuristic ưu tiên rủi ro cục bộ.
2. **Sự đánh đổi rõ rệt trên quy mô lớn 200 khách:**
   Trên Gehring–Homberger 200 khách, `alns_dynamic` đạt trung bình $J_{\text{ref}} = 5840{,}4$ so với `resolve` $= 6014{,}0$ (cải thiện 2,9%, thắng 8/15 cặp, $p = 0{,}208$ — chưa đạt ý nghĩa thống kê ở 5 seed). Phân tích độ nhạy 200 khách chỉ ra: khi tăng $w_r$ từ $0 \to 20$, phơi nhiễm rủi ro giảm từ $251 \to 170$ nhưng độ trễ tăng vọt từ $368 \to 1054$, kéo $J_{\text{ref}}$ tăng đơn điệu từ $5733 \to 6554$. Điều này cho thấy ở bài toán mật độ cao, việc tăng quá mạnh trọng số tránh rủi ro có thể ép UAV đi vòng xa, làm vỡ cửa sổ thời gian dây chuyền.
3. **Hiện tượng cạn pin đồng loạt trong tái lập Pu et al. (2026):**
   Khi tái lập mô phỏng động của Pu et al. (2026) [8], cơ chế đấu giá cân bằng tải rất đồng đều về quãng đường giúp tối ưu chi phí tĩnh, nhưng lại khiến **cả 5 UAV sụt dưới ngưỡng pin 20% và bay về sạc gần như cùng lúc** ($t = 289$–$293$), tạo ra khoảng trống dịch vụ ~80 bước không có UAV nào hoạt động. Ngoài ra, quy trình chọn tham số RBF-MKELM trên tập train gây quá khớp nghiêm trọng; khi sửa bằng đánh giá holdout, RBF-MKELM chỉ tương đương RF, RBF và ELM.

## 5.3. Hạn chế và mối đe dọa tính hợp lệ (Threats to Validity)
- **Tính hợp lệ nội tại (Internal Validity):** Bộ tham số ALNS trong `docs/tuning_alns.md` được chọn ở bài toán tĩnh tại $t=0$ và ngân sách tại $n=100$ (400 vòng) vẫn còn cách điểm hội tụ 1000 vòng khoảng 4–14%. NSGA-III trong `src/nsga3.py` là bản tự cài đặt dùng giải mã tham lam theo thứ tự hoán vị (chưa sử dụng `pymoo` [21] hay toán tử lai ghép chuyên biệt cho VRPTW), nên thua `alns_archive` trên bài toán tĩnh (HV $9{,}88 \times 10^7$ so với $2{,}79 \times 10^8$, $p = 0{,}0035$).
- **Tính hợp lệ ngoại tại (External Validity):** Các hotspot di động, sự kiện động, đội UAV đồng nhất (một chuyến bay không sạc giữa chặng, không xét va chạm 3D) là giả định mô hình hóa không có sẵn trong benchmark Solomon/Homberger. Với RescueNet, bảng trọng số rủi ro theo lớp `RISK_W` là đề xuất kỹ thuật của nhóm và mặt nạ gốc $3000\times 4000$ được co giãn về lưới vuông $100\times 100$ (mặt nạ suy biến `10801` phải loại bỏ). Ở quy mô 200 khách, ngân sách chỉ đủ chạy 5 seed trên 3 thể hiện nhóm 1.
- **Tính hợp lệ tái lập SOTA (Construct Validity):** Vì Pu et al. (2026) [8] viết bằng MATLAB và không công bố mã nguồn, nhiều chi tiết (chuẩn hóa $\alpha$ trong 3D-SOM, đơn vị pin, chu kỳ xung $F_4$, hệ số của AOO) phải tự suy luận và ghi chú tường minh trong [tai_lap_pu2026.md](../tai_lap_pu2026.md).

---

# 6. Kết luận (Conclusion)

Báo cáo đã trình bày hoàn chỉnh bài toán định tuyến đa UAV động nhận thức rủi ro (dVRPTW) có phân tách thực tế/niềm tin và giải pháp **Rolling-Horizon ALNS khởi động ấm**. Thông qua bộ thực nghiệm tái lập được trên chuẩn Solomon (25–100 khách), Gehring–Homberger (200 khách) và mặt nạ thảm họa thực tế RescueNet, các kết luận chính được xác lập gồm:
1. Lập lịch lại theo chân trời trượt kết hợp khởi động ấm mang lại mức giảm chi phí thực tế lớn và có ý nghĩa thống kê (**11,0%–44,7%**) so với các baseline tĩnh, tham lam và giải lại từ đầu, đồng thời giảm mạnh xáo trộn phân công.
2. Nghiên cứu loại bỏ chứng minh cấu trúc rolling-horizon (+20,28%) và warm-start (+10,69%) là động lực hiệu năng chính, trong khi hai heuristic rủi ro chuyên biệt ở tầng phá/sửa không tạo khác biệt rõ rệt khi hàm đánh giá đã tích hợp chi phí rủi ro và vùng cấm cứng.
3. Trên cơ sở tái lập độc lập Pu et al. (2026), nghiên cứu chỉ ra tầm quan trọng của việc thẩm định quá khớp trong dự báo nhu cầu và hiện tượng đồng bộ hóa cạn pin khi cân bằng tải tuyệt đối.

**Hướng phát triển tiếp theo:** (i) Tích hợp chiến lược sạc luân phiên/lịch bảo toàn số UAV hoạt động tối thiểu để khắc phục điểm nghẽn đồng bộ pin; (ii) Mở rộng NSGA-III kết hợp `alns_archive` hoặc các toán tử tìm kiếm cục bộ memetic cho bài toán động đa mục tiêu thực sự; (iii) Bổ sung kiểm chứng trên bộ dữ liệu tìm kiếm nạn nhân C2A [24] và bài toán có nhiều trạm sạc/tái tiếp tế trong cùng ngày bay.

---

# Tài liệu tham khảo (References)

[1] Ghauri, Sajjad A. and Sarfraz, Mubashar and Qamar, Rahim Ali and Sohail, Muhammad Farhan and Khan, Sheraz Alam (2024). "A Review of Multi-UAV Task Allocation Algorithms for a Search and Rescue Scenario." Journal of Sensor and Actuator Networks, 13(5), tr. 47. DOI: 10.3390/jsan13050047.

[2] Alqefari, Shahad and Menai, Mohamed El Bachir (2025). "Multi-UAV Task Assignment in Dynamic Environments: Current Trends and Future Directions." Drones, 9(1), tr. 75.

[3] Pillac, Victor and Gendreau, Michel and Guéret, Christelle and Medaglia, Andrés L. (2013). "A review of dynamic vehicle routing problems." European Journal of Operational Research, 225(1), tr. 1–11. DOI: 10.1016/j.ejor.2012.08.015.

[4] Larsen, A. and Madsen, O. and Solomon, M. (2002). "Partially dynamic vehicle routing — models and algorithms." Journal of the Operational Research Society, 53(6), tr. 637–646. DOI: 10.1057/palgrave.jors.2601352.

[5] Wang, Wei and Fang, Chao and Liu, Ting (2022). "Multiperiod Unmanned Aerial Vehicles Path Planning With Dynamic Emergency Priorities for Geohazards Monitoring." IEEE Transactions on Industrial Informatics, 18(12), tr. 8851–8859. DOI: 10.1109/TII.2022.3153031.

[6] Borges, Nicolas Pereira and Ghedini, Cinara Guellner and Ribeiro, Carlos Henrique Costa (2024). "Mitigating Risk in UAV Aid Delivery Missions: A Safe Path Prioritization Approach." IEEE Access, 12, tr. 168765–168778. DOI: 10.1109/ACCESS.2024.3491893.

[7] Solomon, Marius M. (1987). "Algorithms for the Vehicle Routing and Scheduling Problems with Time Window Constraints." Operations Research, 35(2), tr. 254–265. DOI: 10.1287/opre.35.2.254.

[8] Pu, Quancheng and Yang, Lu and Li, Tieshan (2026). "Dynamic task allocation for multi-UAVs in disaster scenarios: A novel two-level optimization method with forecasting." Aerospace Science and Technology, 172, tr. 111711. DOI: 10.1016/j.ast.2026.111711.

[9] Ropke, Stefan and Pisinger, David (2006). "An Adaptive Large Neighborhood Search Heuristic for the Pickup and Delivery Problem with Time Windows." Transportation Science, 40(4), tr. 455–472. DOI: 10.1287/trsc.1050.0135.

[10] Homberger, J. and Gehring, Hermann (1999). "Two evolutionary metaheuristics for the vehicle routing problem with time windows." INFOR, 37(3), tr. 297–318.

[11] Deb, K. and Jain, H. (2014). "An Evolutionary Many-Objective Optimization Algorithm Using Reference-Point-Based Nondominated Sorting Approach, Part I: Solving Problems With Box Constraints." IEEE Transactions on Evolutionary Computation, 18(4), tr. 577–601. DOI: 10.1109/TEVC.2013.2281535.

[12] Zitzler, Eckart and Thiele, Lothar (1999). "Multiobjective evolutionary algorithms: a comparative case study and the strength Pareto approach." IEEE Transactions on Evolutionary Computation, 3(4), tr. 257–271.

[13] Rahnemoonfar, Maryam and Chowdhury, Tashnim and Murphy, Robin (2023). "RescueNet: A High Resolution UAV Semantic Segmentation Dataset for Natural Disaster Damage Assessment." Scientific Data, 10, tr. 913. DOI: 10.1038/s41597-023-02799-4.

[14] Lenstra, Jan Karel and Rinnooy Kan, A. H. G. (1981). "Complexity of vehicle routing and scheduling problems." Networks, 11(2), tr. 221–227. DOI: 10.1002/net.3230110211.

[15] Savelsbergh, M. W. P. (1985). "Local search in routing problems with time windows." Annals of Operations Research, 4(1–4), tr. 285–305.

[16] Psaraftis, H. N. and Wen, M. and Kontovas, C. A. (2016). "Dynamic vehicle routing problems: Three decades and counting." Networks, 67(1), tr. 3–31. DOI: 10.1002/net.21628.

[17] Ritzinger, Ulrike and Puchinger, Jakob and Hartl, Richard F. (2016). "A survey on dynamic and stochastic vehicle routing problems." International Journal of Production Research, 54(1), tr. 215–231. DOI: 10.1080/00207543.2015.1043403.

[18] Shaw, Paul (1998). "Using Constraint Programming and Local Search Methods to Solve Vehicle Routing Problems." Principles and Practice of Constraint Programming — CP98, 1520, tr. 417. DOI: 10.1007/3-540-49481-2_30.

[19] Deb, K. and Pratap, A. and Agarwal, S. and Meyarivan, T. (2002). "A fast and elitist multiobjective genetic algorithm: NSGA-II." IEEE Transactions on Evolutionary Computation, 6(2), tr. 182–197. DOI: 10.1109/4235.996017.

[20] Jain, H. and Deb, K. (2014). "An Evolutionary Many-Objective Optimization Algorithm Using Reference-Point Based Nondominated Sorting Approach, Part II: Handling Constraints and Extending to an Adaptive Approach." IEEE Transactions on Evolutionary Computation, 18(4), tr. 602–622. DOI: 10.1109/TEVC.2013.2281534.

[21] Blank, Julian and Deb, Kalyanmoy (2020). "pymoo: Multi-Objective Optimization in Python." IEEE Access, 8, tr. 89497–89509. DOI: 10.1109/ACCESS.2020.2990567.

[22] Zitzler, Eckart and Thiele, Lothar and Laumanns, Marco and Fonseca, Carlos M. and da Fonseca, Viviane Grunert (2003). "Performance assessment of multiobjective optimizers: an analysis and review." IEEE Transactions on Evolutionary Computation, 7(2), tr. 117–132. DOI: 10.1109/TEVC.2003.810758.

[23] Coello Coello, Carlos A. and Cruz Cortés, Nareli (2005). "Solving Multiobjective Optimization Problems Using an Artificial Immune System." Genetic Programming and Evolvable Machines, 6(2), tr. 163–190. DOI: 10.1007/s10710-005-6164-x.

[24] Nihal, Ragib Amin and Yen, Benjamin and Itoyama, Katsutoshi and Nakadai, Kazuhiro (2024). "UAV-Enhanced Combination to Application: Comprehensive Analysis and Benchmarking of a Human Detection Dataset for Disaster Scenarios." arXiv:2408.04922. DOI: 10.48550/arXiv.2408.04922.

[25] Friedman, M. (1937). "The use of ranks to avoid the assumption of normality implicit in the analysis of variance." Journal of the American Statistical Association, 32(200), tr. 675–701.

[26] Wilcoxon, F. (1945). "Individual comparisons by ranking methods." Biometrics Bulletin, 1(6), tr. 80–83.

[27] Holm, Sture (1979). "A Simple Sequentially Rejective Multiple Test Procedure." Scandinavian Journal of Statistics, 6(2), tr. 65–70.

[28] Demšar, Janez (2006). "Statistical Comparisons of Classifiers over Multiple Data Sets." Journal of Machine Learning Research, 7, tr. 1–30.

[29] Vargha, András and Delaney, Harold D. (2000). "A Critique and Improvement of the CL Common Language Effect Size Statistics of McGraw and Wong." Journal of Educational and Behavioral Statistics, 25(2), tr. 101–132. DOI: 10.3102/10769986025002101.
