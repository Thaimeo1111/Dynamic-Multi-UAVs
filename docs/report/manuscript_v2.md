# Định tuyến đa UAV động nhận thức rủi ro bằng Rolling-Horizon ALNS khởi động ấm

*Báo cáo Nghiên cứu Khoa học — Nhánh kỹ thuật `uav-risk`*

---

# Tóm tắt

Nghiên cứu giải quyết bài toán định tuyến đa UAV động nhận thức rủi ro có cửa sổ thời gian (dVRPTW) trong cứu hộ thiên tai với mục tiêu phát sinh trực tuyến, hạn chót đổi đột xuất, pin sụt bất thường và bản đồ nguy hiểm di chuyển. Chúng tôi mô hình hóa độ lệch giữa trường rủi ro thực tế (*truth*) và trường ngoại suy nhân quả (*belief*), kèm ràng buộc tải trọng, pin và vùng cấm bay động. Trên nền đó, thuật toán **Rolling-Horizon ALNS khởi động ấm** kết hợp kích hoạt lai sự kiện–chu kỳ, đóng băng phần đã bay và tái sử dụng tuyến khả thi. Trên 1.200 lượt chạy Solomon ($N=12$ thể hiện), phương pháp đạt $J_{\text{ref}} = 2201{,}00$, đứng hạng nhất $12/12$ thể hiện và giảm **44,7%** so với Greedy, **25,3%** so với ALNS tĩnh, **11,0%** so với giải lại từ đầu và **13,2%** so với giải lại theo chu kỳ tương đương ($p_{\text{Holm}} = 0{,}00195$). Thử nghiệm Homberger 200 khách, nghiên cứu loại bỏ, NSGA-III memetic, RescueNet và tái lập Pu et al. (2026) khẳng định hiệu quả giải pháp.

**Từ khóa:** Định tuyến đa UAV động; dVRPTW; nhận thức rủi ro; Truth–Belief; Rolling-Horizon ALNS; khởi động ấm; RescueNet.

---

# 1. Giới thiệu

## 1.1. Bối cảnh cứu hộ thiên tai và bài toán điều phối đa UAV
Trong các chiến dịch ứng phó và cứu hộ sau thiên tai (bão lũ, động đất, sạt lở, cháy rừng), thiết bị bay không người lái (Unmanned Aerial Vehicles — UAV) giữ vai trò nòng cốt nhờ khả năng cơ động nhanh, tiếp cận khu vực hạ tầng bị chia cắt và thực hiện đồng thời nhiệm vụ trinh sát, đánh giá thiệt hại hay tiếp tế nhu yếu phẩm khẩn cấp [1, 2]. Tuy nhiên, khác với bài toán định tuyến giao hàng thương mại tĩnh, điều phối đội đa UAV trong môi trường thảm họa phải đối mặt đồng thời với bốn nguồn bất định nghiêm trọng:

1. **Nhu cầu xuất hiện động (dynamic target arrivals):** Điểm cần cứu trợ hoặc trinh sát phát sinh dần trong quá trình bay thay vì được biết toàn bộ tại thời điểm xuất phát $t = 0$ [3, 4].
2. **Thay đổi độ khẩn cấp và cửa sổ thời gian (deadline shifts):** Hạn chót phục vụ tại một số mục tiêu bị rút ngắn hoặc nới rộng đột xuất theo diễn biến hiện trường [5].
3. **Suy giảm năng lượng bất thường (abnormal battery drops):** Gió giật, mang tải hoặc sự cố cục bộ làm dung lượng pin khả dụng của UAV sụt giảm nhanh hơn dự kiến.
4. **Trường rủi ro biến đổi không gian–thời gian (spatio-temporal risk map):** Các vùng nguy hiểm như đám cháy lan, nhiễu động hay khu vực sụp đổ dịch chuyển theo thời gian, vừa tích lũy rủi ro phơi nhiễm vừa hình thành các vùng cấm bay động vượt ngưỡng an toàn [6].

## 1.2. Khoảng trống nghiên cứu
Phần lớn các công trình định tuyến đa UAV truyền thống hoặc giải quyết bài toán định tuyến có cửa sổ thời gian (VRPTW) ở chế độ tĩnh [7], hoặc đồng nhất nhận thức của bộ điều phối với diễn biến thực tế khi trường rủi ro chuyển hướng hay tâm nguy hiểm mới bất ngờ xuất hiện. Ở khía cạnh điều phối trực tuyến, các phương pháp cơ sở thường gặp bốn hạn chế: chiến lược chèn tham lam phản ứng tức thời nhưng chất lượng nghiệm kém; lập lịch tĩnh một lần lúc đầu bỏ sót biến động mới; giải lại hoàn toàn từ đầu theo sự kiện lãng phí ngân sách tìm kiếm do vứt bỏ cấu trúc tuyến tốt đang có và gây xáo trộn phân công lớn giữa các UAV; trong khi ngay cả giải lại từ đầu ở tần suất chu kỳ cao cũng không tận dụng được tính liên tục không gian–thời gian của lộ trình.

Mặt khác, hướng phân bổ tác vụ hai tầng gần đây của Pu et al. (2026) [8] kết hợp gom cụm 3D-SOM, đấu giá thứ cấp, TSP phân tầng và dự báo nhu cầu RBF-MKELM–AOO cho thấy triển vọng trên bài toán phân bổ đa UAV mở tuyến, song chưa xét đồng thời cửa sổ thời gian mềm–cứng, ràng buộc vùng cấm liên tục, và chưa công bố mã nguồn để kiểm chứng độc lập trên cùng một bộ chuẩn.

## 1.3. Đóng góp chính của báo cáo
Xuất phát từ các khoảng trống trên, nghiên cứu này đề xuất và thẩm định toàn diện khung điều phối đa UAV động nhận thức rủi ro (**Rolling-Horizon ALNS khởi động ấm**) với ba đóng góp chính:

1. **Mô hình hóa bài toán dVRPTW nhận thức rủi ro với cơ chế phân tách Truth–Belief:** Xây dựng mô hình toán học đầy đủ cho đội UAV giới hạn tải trọng, năng lượng pin, cửa sổ thời gian mềm, vùng cấm bay động ($\hat{R} > \theta_{\text{ban}}$) và bốn lớp sự kiện trực tuyến, trong đó phân tách chặt chẽ trường rủi ro thực tế (*truth*) với trường ngoại suy tuyến tính nhân quả (*belief*) tại từng thời điểm ra quyết định.
2. **Kiến trúc Rolling-Horizon ALNS khởi động ấm và kiểm chứng công bằng theo ngân sách tái lập:** Đề xuất cơ chế kích hoạt lai giữa sự kiện trọng yếu, sự kiện xuất hiện điểm mới được điều tiết giãn cách và chu kỳ $\Delta t$, kết hợp đóng băng nhân quả phần đã bay và tái sử dụng các đoạn tuyến khả thi cho Adaptive Large Neighborhood Search [9]. Thực nghiệm trên 1.200 lượt chạy Solomon ($n=25$–$100$) chứng minh thuật toán giảm **44,7%** chi phí tham chiếu $J_{\text{ref}}$ so với chèn tham lam, **25,3%** so với tối ưu tĩnh, **11,0%** so với giải lại từ đầu theo sự kiện và **13,2%** so với biến thể giải lại có cùng lịch kích hoạt chu kỳ ($p_{\text{Holm}} = 0{,}00195$ ở kiểm định mức thể hiện độc lập $N=12$), đồng thời giảm **56,9%** số lần điều chuyển mục tiêu so với giải lại theo sự kiện.
3. **Thẩm định mở rộng đa chiều, tối ưu đa mục tiêu memetic, dữ liệu RescueNet và tái lập SOTA độc lập:** Mở rộng đánh giá sang bộ benchmark 200 khách Gehring–Homberger [10], nghiên cứu loại bỏ thành phần (480 lượt), phân tích độ nhạy đa tham số (711 lượt), đối sánh đa mục tiêu công bằng giữa NSGA-III [11] thuần túy, ALNS lưu trữ Pareto và **NSGA-III memetic** [12], đánh giá hiện trường thảm họa thực tế RescueNet [13], và tái lập đầy đủ ở mọi quy mô đối với Pu et al. (2026) [8] kèm gói mã nguồn tái lập hoàn chỉnh.

## 1.4. Bố cục báo cáo
Phần tiếp theo tổng quan các nghiên cứu liên quan (**Mục 2**). **Mục 3** trình bày mô hình toán học, kiến trúc Rolling-Horizon ALNS khởi động ấm, các toán tử phá/sửa và phân tích độ phức tạp. **Mục 4** báo cáo toàn bộ kết quả thực nghiệm, kiểm định thống kê hai cấp, nghiên cứu loại bỏ, độ nhạy, so sánh đa mục tiêu, tái lập Pu et al. (2026), case study RescueNet và thông tin tái lập. **Mục 5** thảo luận ý nghĩa, các phát hiện ngoài kỳ vọng và giới hạn nghiên cứu trước khi kết luận tại **Mục 6**.

---

# 2. Nghiên cứu liên quan

## 2.1. Bài toán định tuyến phương tiện động (Dynamic VRPTW)
Bài toán định tuyến phương tiện có cửa sổ thời gian (VRPTW) được hệ thống hóa bởi Solomon (1987) [7] với các nhóm phân bố cụm, ngẫu nhiên và hỗn hợp (C/R/RC), sau đó được Homberger & Gehring (1999) [10] mở rộng lên quy mô 200–1000 điểm. Về lý thuyết độ phức tạp, VRPTW tổng quát hóa TSP và thuộc lớp NP-khó mạnh [14, 15], do đó các thuật toán metaheuristic là công cụ chủ đạo cho quy mô ứng dụng thực tế.

Khi chuyển sang bối cảnh động (dVRP), thông tin nhiệm vụ bộc lộ dần trong quá trình thực thi. Pillac et al. (2013) [3] phân loại bài toán định tuyến động theo hai trục tĩnh/động và tất định/ngẫu nhiên. Psaraftis et al. (2016) [16] và Ritzinger et al. (2016) [17] tổng hợp các chiến lược lập lịch lại hướng sự kiện, hướng chu kỳ (*rolling-horizon*) và tích hợp dự báo. Khái niệm *mức độ động (degree of dynamism)* của Larsen et al. (2002) [4] đo lường tỷ lệ yêu cầu xuất hiện trực tuyến trên tổng số mục tiêu — đây là cơ sở cho tham số điều tiết tỷ lệ xuất hiện trực tuyến trong nghiên cứu này.

## 2.2. Định tuyến và phân bổ tác vụ đa UAV trong cứu hộ thiên tai
Ghauri et al. (2024) [1] và Alqefari & Menai (2025) [2] tổng quan các phương pháp phân bổ tác vụ đa UAV trong cứu hộ động, chia làm ba hướng chính: đấu giá phân tán, metaheuristic lai và học tăng cường. Ở nhánh đa chu kỳ, Wang et al. (2022) [5] lập đường bay UAV khi mức độ khẩn cấp địa chất thay đổi theo từng giai đoạn. Gần nhất với khía cạnh an toàn bay, Borges et al. (2024) [6] tích hợp bản đồ rủi ro động và giới hạn năng lượng pin vào bài toán cứu trợ UAV. Tuy nhiên, phần lớn các công trình hiện có chưa phân tách rõ sai lệch giữa trạng thái thực (*truth*) và trạng thái dự báo nhân quả của bộ lập lịch (*belief*) khi vùng nguy hiểm đột ngột chuyển hướng, đồng thời hiếm khi báo cáo nghiên cứu loại bỏ hệ thống trên cả quy mô vừa và quy mô 200 điểm.

## 2.3. ALNS và tối ưu đa mục tiêu NSGA-III
Ý tưởng Large Neighborhood Search (LNS) với toán tử gỡ bỏ liên quan (*Shaw removal*) được đề xuất bởi Shaw (1998) [18], và được Ropke & Pisinger (2006) [9] phát triển thành **Adaptive Large Neighborhood Search (ALNS)** nhờ lựa chọn toán tử thích nghi theo bánh xe roulette kết hợp mô phỏng tôi luyện. Nhờ khả năng giữ lại cấu trúc tuyến khả thi (*warm-start*) và tái chèn cục bộ, ALNS đặc biệt phù hợp với bài toán tái lập lịch trực tuyến.

Trong tối ưu đa mục tiêu, Deb et al. (2002) [19] đề xuất NSGA-II dựa trên sắp xếp không trội và khoảng cách chen chúc, tiếp nối bởi **NSGA-III** của Deb & Jain (2014) [11, 20] dùng điểm tham chiếu Das–Dennis cho không gian từ 3 mục tiêu trở lên (phổ biến trong thư viện `pymoo` [21]). Chất lượng tập nghiệm Pareto thường được định lượng đồng thời bằng **Hypervolume (HV)** [12, 22] và **Inverted Generational Distance (IGD)** [23]. Để tránh so sánh khập khiễng giữa biến thể tiến hóa dùng hoán vị thuần túy và bộ giải hướng tuyến, nghiên cứu này cài đặt thêm **NSGA-III memetic hướng tuyến** kết hợp lai ghép tuyến và toán tử phá/sửa đặc thù VRPTW.

## 2.4. Tái lập SOTA Pu et al. (2026), dữ liệu thảm họa và kiểm định thống kê
Gần đây, Pu, Yang & Li (2026) [8] đề xuất khung hai tầng gồm gom cụm 3D-SOM kết hợp đấu giá thứ cấp, TSP phân tầng NN + 2-Opt, và mô hình dự báo RBF-MKELM tinh chỉnh bằng AOO. Bên cạnh phân tích sự khác biệt về miền ràng buộc với dVRPTW, chúng tôi tái lập độc lập mã thực nghiệm của [8] ở quy mô đầy đủ để kiểm chứng độ nhạy theo trọng số loại $\alpha$, hiện tượng quá khớp dự báo và tính liên tục pin. Trên dữ liệu hiện trường, bộ nhãn phân đoạn 10 lớp **RescueNet** [13] được dùng để xây dựng lớp nền rủi ro thảm họa thực tế (bên cạnh hướng phát hiện nạn nhân như C2A [24]). Toàn bộ suy diễn thống kê sử dụng kiểm định phi tham số Friedman [25], Wilcoxon hậu nghiệm hiệu chỉnh Holm [26, 27] ở cả cấp lượt chạy và cấp thể hiện độc lập theo khuyến nghị Demšar (2006) [28], kèm cỡ hiệu ứng $A_{12}$, Cliff's $\delta$ và tương quan nhị phân hạng [29].

**Bảng 1.** So sánh định tính phương pháp đề xuất với các nghiên cứu tiêu biểu.

| Công trình | Nhu cầu động | Bản đồ rủi ro động | Tách Truth–Belief | Cửa sổ thời gian | Giới hạn pin & vùng cấm | Nghiên cứu loại bỏ & TK | Dữ liệu thảm họa & tái lập |
|---|:---:|:---:|:---:|:---:|:---:|:---:|:---:|
| Solomon (1987) [7] | — | — | — | Cứng | — | Cổ điển | Bộ chuẩn C/R/RC |
| Pillac et al. (2013) [3] | Có | — | — | Có | Theo biến thể | Khung tổng quan | Tổng hợp dVRP |
| Wang et al. (2022) [5] | Theo chu kỳ | Ưu tiên động | — | Theo giai đoạn | Giới hạn hành trình | Có | Địa chất thực tế |
| Borges et al. (2024) [6] | — | Có | — | — | Có | Có | Kịch bản cứu trợ |
| Pu et al. (2026) [8] | Theo dự báo | — | — | — | Pin động (không cấm bay) | Không loại bỏ tầng sâu | Không công bố mã |
| **Đề xuất (Nghiên cứu này)** | **Có (4 loại sự kiện)** | **Có (Noisy-OR)** | **Có (nhân quả)** | **Mềm (phạt trễ)** | **Pin cứng + vùng cấm động** | **Loại bỏ 480 + Demšar** | **RescueNet + mở mã nguồn** |

---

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

---

# 4. Kết quả thực nghiệm

## 4.1. Thiết lập dữ liệu, môi trường phần cứng và ngân sách tính toán
Toàn bộ thực nghiệm được triển khai trên máy trạm trang bị vi xử lý **Intel Core i7-12700H** (20 luồng logic), **16 GB RAM** (15,7 GB khả dụng), hệ điều hành Windows 11 và Python 3.14.3, sử dụng hạt giống ngẫu nhiên cố định và kịch bản tất định theo bộ ba `(thể hiện, seed, cường độ)`.

- **Tập dữ liệu chuẩn:**
  - **Solomon (12 thể hiện chính) [7]:** 4 thể hiện $n=25$ (`C101`, `C109`, `R101`, `RC101`), 4 thể hiện $n=50$ (`C101`, `C106`, `R101`, `RC101`) cắt từ $n$ khách đầu tiên, và 4 thể hiện đầy đủ $n=100$ (`C101`, `C109`, `R101`, `RC101`).
  - **Gehring–Homberger (3 thể hiện lớn) [10]:** `C1_2_1`, `R1_2_1`, `RC1_2_1` cỡ $n=200$ (nhóm 1, $Q=200$, đặt cự ly pin $B=450$).
  - **RescueNet [13]:** 5 mặt nạ phân đoạn thiệt hại tập test (`10801`, `10807`, `10917`, `11358`, `14898`) ánh xạ thành lớp nền rủi ro tĩnh $50\times 50$ kết hợp động lực học trên `RC101_050`.
- **Tham số mặc định:** Trọng số $(w_d, w_r, w_\ell, w_u) = (1{,}0;\; 5{,}0;\; 1{,}0;\; 300{,}0)$, pin $B=300$ (Solomon), ngưỡng cấm $\theta_{\text{ban}}=0{,}8$, bán kính an toàn quanh depot $r_{\text{safe}}=8{,}0$, tỷ lệ mục tiêu xuất hiện trực tuyến $0{,}3$, giãn cách tái lập $\Delta_{\text{gap}}=40{,}0$, chu kỳ $\Delta t = 100{,}0$. Ngân sách ALNS mỗi lần giải là $150/250/400/600$ vòng ứng với $n=25/50/100/200$; thuật toán tĩnh `alns_static` và biến thể không rolling-horizon `dyn_no_rolling` được cấp ngân sách gấp $3\times$ ở lần giải duy nhất tại $t=0$.
- **Tổng khối lượng thử nghiệm:** 1.200 lượt chính Solomon (5 thuật toán $\times$ 12 thể hiện $\times$ 20 seed) + 400 lượt loại bỏ mới (+80 lượt đối chứng) + 576 lượt độ nhạy ($n \le 50$) + 75 lượt lớn ($n=200$, 5 thuật toán) + 135 lượt độ nhạy lớn ($n=200$) + 90 lượt đa mục tiêu tĩnh (3 thuật toán $\times$ 3 thể hiện $\times$ 10 seed) + 75 lượt RescueNet + 1.728 lượt phân bổ tái lập Pu et al. (2026) chế độ đầy đủ (819 lượt đơn loại + 909 lượt đa loại). Kiểm tra toàn vẹn dữ liệu tự động xác nhận **0 lượt thiếu, 0 dòng trùng, 0 giá trị NaN, 0 lỗi**.

## 4.2. Hiệu năng trên tập nhỏ và Phân tích hội tụ ALNS
Trên 6 thể hiện Solomon nhỏ ($n \in \{25, 50\} \times 5$ seed), chiến lược giải lại theo sự kiện `resolve` đạt $J_{\text{ref}}$ thấp hơn ở 5/6 thể hiện so với `alns_static` và `greedy` (ví dụ `C101_050`: `2557` $\to$ `1542` $\to$ `1496`; `R101_050`: `5031` $\to$ `3793` $\to$ `3318`). Ngược lại, `greedy` chạy dưới $0{,}25\,\text{s}$ nhưng bỏ sót nhiều điểm trên các thể hiện cửa sổ thời gian hẹp (`R101_025`: bỏ sót trung bình $7{,}4/25$ điểm).

Từ đường hội tụ tĩnh 1.000 vòng tại $t=0$ (**Hình 1**), các ngưỡng $150/250/400/600$ vòng đạt độ lệch dưới ~1% so với mốc 1.000 vòng ở $n \le 50$ và dưới ~4% ở $n=200$, tạo cân bằng hợp lý giữa chất lượng nghiệm và thời gian phản hồi trực tuyến.

![Hình 1. Đường hội tụ chuẩn hóa của ALNS tại thời điểm t = 0 trên C101_050, R101_050 và RC101_100](../../figures/convergence.png)

## 4.3. Kết quả chính trên Solomon (1.200 lượt chạy) và Kiểm định thống kê hai cấp

### 4.3.1. So sánh 5 thuật toán (bao gồm đối chứng cùng chu kỳ `resolve_periodic`)
Để loại trừ hoàn toàn nghi vấn lợi thế đến từ tần suất lập lịch cao hơn của chu kỳ $\Delta t = 100{,}0$, chúng tôi bổ sung trực tiếp **`resolve_periodic`** (giải lại từ đầu ở đúng mọi mốc kích hoạt của `alns_dynamic`) vào bộ chuẩn chính. **Bảng 2** và **Hình 2** tóm tắt kết quả trên 240 lượt/thuật toán (cường độ sự kiện trung bình `med`).

**Bảng 2.** Tổng hợp hiệu năng 5 thuật toán trên bộ chuẩn Solomon ($n=25$–$100$, 240 lượt/thuật toán).

| Thuật toán | $J_{\text{ref}}$ TB | Độ lệch chuẩn | Tốt nhất | Quãng đường TB | Rủi ro TB | Trễ TB | Bỏ sót TB | `ban_dist` TB | `replans` TB | `reassign` TB | Thời gian lập KH (s) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| `greedy` | 3980,65 | 2749,4 | 410,6 | 980,3 | 116,8 | 705,3 | 5,70 | 6,32 | 7,05 | 2,43 | 0,24 |
| `alns_static` | 2947,22 | 2091,7 | 308,5 | 835,1 | 107,3 | 491,8 | 3,61 | 6,09 | 7,05 | 2,37 | 1,77 |
| `resolve` | 2472,28 | 1579,5 | 290,7 | 838,1 | 116,3 | 391,6 | 2,20 | 8,07 | 12,78 | 139,95 | 4,48 |
| `resolve_periodic` | 2536,31 | 1586,9 | 290,7 | 863,4 | 124,5 | 396,7 | 2,18 | 9,50 | 18,40 | 172,55 | 15,44 |
| **`alns_dynamic`** | **2201,00** | **1475,8** | **290,7** | **774,8** | **104,8** | **392,0** | **1,70** | **7,44** | **18,40** | **60,33** | **4,79** |

Một phát hiện then chốt từ **Bảng 2** là `resolve_periodic` tuy có cùng số lần tái lập (`18,40`) với `alns_dynamic`, nhưng chi phí $J_{\text{ref}}$ chẳng những không giảm mà còn **xấu hơn `resolve`** (`2536,31` so với `2472,28`), số lần điều chuyển vọt lên `172,55` và thời gian lập kế hoạch tăng hơn 3 lần (`15,44s` so với `4,79s` của `alns_dynamic`). Nguyên nhân là vì giải lại từ đầu ở mỗi mốc chu kỳ làm xáo trộn cấu trúc tuyến đang ổn định dưới một ngân sách cố định, trong khi `warm-start` tận dụng nghiệm cũ khả thi nên vừa đạt nghiệm tốt nhất vừa chạy nhanh hơn $3{,}2\times$. Phân tách theo quy mô cho thấy lợi thế của `alns_dynamic` mở rộng theo kích thước bài toán: tại $n=25$, $J_{\text{ref}}$ giảm từ `1746` (`greedy`) $\to$ `1466` (`alns_static`) $\to$ `1412` (`resolve`) / `1438` (`resolve_periodic`) $\to$ **`1239`**; tại $n=50$, từ `3174` $\to$ `2353` $\to$ `2079` / `2130` $\to$ **`1856`**; và tại $n=100$, từ `7022` $\to$ `5023` $\to$ `3925` / `4040` $\to$ **`3509`**. Trong toàn bộ 1.200 lượt chạy, số UAV cạn pin giữa đường là $n_{\text{lost}} = 0$.

![Hình 2. Phân phối chi phí tham chiếu J_ref theo quy mô khách hàng trên bộ chuẩn Solomon](../../figures/boxplot_main.png)

### 4.3.2. Kiểm định thống kê hai cấp (Cấp lượt chạy $N=240$ và Cấp thể hiện độc lập $N=12$)
Để tránh sai lệch *pseudoreplication* khi coi các hạt giống khác nhau trên cùng thể hiện là hoàn toàn độc lập, **Bảng 3** trình bày song song kiểm định ở **cấp thể hiện độc lập ($N = 12$)** theo đúng khuyến nghị của Demšar (2006) [28] (lấy trung bình 20 seed cho mỗi thể hiện) và **cấp lượt chạy ghép cặp ($N = 240$)**:
- **Cấp thể hiện độc lập ($N=12$):** Kiểm định Friedman cho $\chi^2 = 42{,}67$ ($p = 1{,}21 \times 10^{-8}$), thứ hạng trung bình đạt **`alns_dynamic` = 1,00**, `resolve` = 2,33, `resolve_periodic` = 3,00, `alns_static` = 3,67, `greedy` = 5,00. **`alns_dynamic` đứng hạng nhất trên toàn bộ $12/12$ thể hiện** trước cả 4 đối thủ (Wilcoxon–Holm $p_{\text{Holm}} = 0{,}00195$, tương quan nhị phân hạng $r = 1{,}00$).
- **Cấp lượt chạy ghép cặp ($N=240$):** Friedman cho $\chi^2 = 557{,}60$ ($p = 2{,}33 \times 10^{-119}$), thứ hạng trung bình `alns_dynamic` = 1,50 so với 2,49 (`resolve`), 2,81 (`resolve_periodic`), 3,46 (`alns_static`) và 4,73 (`greedy`).

**Bảng 3.** Kiểm định hậu nghiệm Wilcoxon có hiệu chỉnh Holm ($p_{\text{Holm}}$) và cỡ hiệu ứng ở hai cấp độ tổng hợp.

| Đối thủ so với `alns_dynamic` | Giảm tương đối (%) | $p_{\text{Holm}}$ ($N=12$) | Thắng ($N=12$) | $p_{\text{Holm}}$ ($N=240$) | Thắng ($N=240$) | $A_{12}$ ($N=240$) | Cliff's $\delta$ ($N=240$) |
|---|---:|---:|---:|---:|---:|---:|---:|
| `greedy` | **44,7%** | $1{,}95 \times 10^{-3}$ | **12/12** | $8{,}24 \times 10^{-40}$ | 234/240 | 0,703 | −0,405 |
| `alns_static` | **25,3%** | $1{,}95 \times 10^{-3}$ | **12/12** | $2{,}98 \times 10^{-34}$ | 217/240 | 0,600 | −0,200 |
| `resolve` | **11,0%** | $1{,}95 \times 10^{-3}$ | **12/12** | $6{,}92 \times 10^{-23}$ | 183/240 | 0,554 | −0,108 |
| `resolve_periodic` | **13,2%** | $1{,}95 \times 10^{-3}$ | **12/12** | $1{,}65 \times 10^{-27}$ | 195/240 | 0,569 | −0,138 |

## 4.4. Mở rộng quy mô lớn: Gehring–Homberger 200 khách (75 lượt chạy)
Trên 3 thể hiện `C1_2_1`, `R1_2_1`, `RC1_2_1` ($n=200$, $B=450$, 5 seed), kết quả tổng hợp 5 thuật toán được trình bày trong **Bảng 4**.

**Bảng 4.** Hiệu năng 5 thuật toán trên tập Gehring–Homberger 200 khách (15 lượt/thuật toán).

| Thuật toán | $J_{\text{ref}}$ TB | Quãng đường TB | Rủi ro TB | Trễ TB | Bỏ sót TB | `ban_dist` TB | `replans` TB | Thời gian lập KH (s) | Thời gian thực (s) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| `greedy` | 10714,93 | 5647,65 | 233,99 | 3597,31 | 1,00 | 15,44 | 11,80 | 2,26 | 2,38 |
| `alns_static` | 6913,23 | 4550,34 | 190,31 | 1391,36 | 0,07 | 12,16 | 11,80 | 25,84 | 25,98 |
| `resolve` | 6013,96 | 4337,13 | 211,20 | 600,84 | 0,07 | 20,02 | 16,53 | 63,54 | 63,67 |
| `resolve_periodic` | 6383,90 | 4539,40 | 237,63 | 636,35 | 0,07 | 27,03 | 23,47 | 179,92 | 180,37 |
| **`alns_dynamic`** | **5840,42** | **4220,27** | 214,87 | **525,79** | 0,07 | 18,69 | 23,47 | 67,70 | 67,84 |

`alns_dynamic` cải thiện **45,5%** so với `greedy` ($p_{\text{Holm}} = 2{,}44 \times 10^{-4}$, thắng 15/15) và **15,5%** so với `alns_static` ($p_{\text{Holm}} = 2{,}44 \times 10^{-4}$, thắng 15/15). Đặc biệt, khi đối đầu với **`resolve_periodic`** ở đúng cùng số lần tái lập (`23,47`), `alns_dynamic` giảm **8,51%** chi phí ($p_{\text{Holm}} = 3{,}66 \times 10^{-4}$, thắng **14/15** lượt) đồng thời **nhanh hơn 2,66 lần** về thời gian thực (`67,84s` so với `180,37s`), và giảm số lần điều chuyển từ `716,2` xuống `375,2`. So với `resolve` theo sự kiện, mức giảm 2,89% (thắng 8/15 lượt, $p_{\text{Holm}} = 0{,}208$) chưa đạt ý nghĩa thống kê ở cỡ mẫu 5 seed.

## 4.5. Nghiên cứu loại bỏ thành phần (Ablation Study — 480 lượt)
Nghiên cứu loại bỏ từng thành phần được thực hiện trên 4 thể hiện Solomon ($n \le 50 \times 20$ seed = 80 lượt/biến thể; **Bảng 5**, **Hình 3**).

**Bảng 5.** Kết quả loại bỏ thành phần thuật toán ($n \le 50$, 80 lượt/biến thể).

| Biến thể | $J_{\text{ref}}$ TB | Độ lệch chuẩn | Quãng đường TB | Rủi ro TB | Trễ TB | Bỏ sót TB | $\Delta$ so với bản đầy đủ |
|---|---:|---:|---:|---:|---:|---:|---:|
| `dyn_no_riskrem` | 1561 | 683,7 | 515,2 | 70,75 | 271,7 | 1,40 | −0,39% |
| **`alns_dynamic`** *(đầy đủ)* | **1567** | **722,4** | **503,6** | **70,25** | **258,0** | **1,51** | **0,00%** |
| `dyn_no_riskprio` | 1570 | 709,0 | 507,8 | 71,32 | 259,3 | 1,49 | +0,20% |
| `dyn_no_warm` | 1734 | 731,4 | 553,8 | 80,58 | 263,6 | 1,71 | **+10,69%** |
| `resolve_periodic` | 1767 | 763,2 | 560,6 | 80,59 | 252,1 | 1,84 | **+12,78%** |
| `dyn_no_rolling` | 1884 | 961,4 | 529,2 | 71,09 | 309,8 | 2,30 | **+20,28%** |

![Hình 3. Ảnh hưởng khi loại bỏ từng thành phần đối với chi phí tham chiếu trung bình](../../figures/ablation.png)

Kết quả **Bảng 5** chứng minh **kiến trúc rolling-horizon (+20,28%)** và **khởi động ấm (+10,69%)** là hai động lực cốt lõi tạo nên mức cải thiện hiệu năng. Ngược lại, bỏ `riskprio` (+0,20%) hay `risk` removal (−0,39%) nằm trong dao động sai số chuẩn, cho thấy khi hàm đánh giá tuyến đã lượng hóa trực tiếp phơi nhiễm $w_r\rho$ và áp đặt vùng cấm cứng $\mathrm{BAN}$, các toán tử phá/sửa tổng quát đã đủ dẫn hướng tránh vùng nguy hiểm mà không cần heuristic rủi ro cục bộ.

## 4.6. Phân tích độ nhạy tham số
- **Quy mô $n \le 50$ (576 lượt, Hình 4):** Ngưỡng cấm $\theta_{\text{ban}}$ có độ nhạy cao nhất: siết từ $0{,}9 \to 0{,}6$ khiến $J_{\text{ref}}$ tăng vọt từ `1378` $\to$ `2279` (điểm bỏ sót tăng từ $1{,}17 \to 3{,}25$). Trọng số rủi ro $w_r$ tạo đường cong chữ U nhẹ, tối ưu quanh $5{,}0$–$10{,}0$ (`1515`–`1524`), trong khi tăng lên $20{,}0$ đẩy $J_{\text{ref}}$ lên `1917` do UAV bỏ mục tiêu ($2{,}92$) thay vì bay qua vùng rủi ro trung bình. Cường độ sự kiện tăng từ `low` $\to$ `med` $\to$ `high` làm $J_{\text{ref}}$ tăng đơn điệu `1322` $\to$ `1515` $\to$ `1563`, còn $\Delta t \in [50, 400]$, $q_{\text{hi}} \in [0{,}1, 0{,}4]$ và hệ số vòng lặp biến thiên dưới 5%.
- **Quy mô $n = 200$ (135 lượt):** Tăng $\theta_{\text{ban}}$ từ $0{,}6 \to 0{,}9$ giảm $J_{\text{ref}}$ từ `6529` $\to$ `5555` (nhất quán với $n \le 50$). Tuy nhiên, tăng $w_r$ từ $0 \to 20$ làm $J_{\text{ref}}$ tăng đều `5733` $\to$ `6554`: phơi nhiễm rủi ro giảm `251` $\to$ `170` nhưng độ trễ bùng phát `368` $\to$ `1054` vì các đoạn bay vòng gây trễ dây chuyền.

![Hình 4. Phân tích độ nhạy đa tham số của Dynamic ALNS trên quy mô n <= 50](../../figures/sensitivity.png)

## 4.7. So sánh đa mục tiêu công bằng: NSGA-III thuần, ALNS Archive và NSGA-III Memetic
Để tránh phép so sánh thiên lệch giữa tiến hóa hoán vị thuần túy và bộ giải hướng tuyến, chúng tôi đánh giá đối đầu 3 phương pháp dưới cùng ngân sách đúng **930 lượt đánh giá** (`pop = 30, gens = 30`) trên bài toán 3 mục tiêu tĩnh $(\sum D_k,\; \sum \rho,\; \sum \theta_j + \tfrac{w_u}{w_\ell}|\mathcal{U}|)$ tại 3 thể hiện (`R101_025`, `RC101_025`, `C101_050`) $\times$ 10 seed = 30 cặp (**Bảng 6**).

**Bảng 6.** So sánh 3 phương pháp đa mục tiêu tĩnh với ngân sách đồng nhất 930 đánh giá (30 cặp).

| Phương pháp | Hypervolume (HV) TB | IGD TB | Số điểm Pareto TB | Thời gian TB (s) | Thắng HV (vs đối thủ) | Wilcoxon $p$ |
|---|---:|---:|---:|---:|---:|---:|
| `nsga3` (hoán vị thuần) | $1{,}02 \times 10^8$ | 1739,52 | 26,2 | 1,24 | — | — |
| `alns_archive` | $2{,}83 \times 10^8$ | 483,82 | **29,9** | **0,80** | 20/30 vs `nsga3` | $3{,}48 \times 10^{-3}$ |
| **`nsga3_memetic`** *(hướng tuyến)* | **$3{,}23 \times 10^8$** | **276,07** | 27,0 | 1,82 | **29/30 vs `alns_archive`** / **22/30 vs `nsga3`** | **$5{,}59 \times 10^{-9}$** / **$3{,}13 \times 10^{-4}$** |

Kết quả **Bảng 6** làm sáng tỏ rõ rệt sự đánh đổi kiến trúc: bản `nsga3` hoán vị thuần túy thua kém đáng kể do bộ giải mã tham lam không nắm bắt được cấu trúc VRPTW; khi được trang bị phép lai tuyến và toán tử phá/sửa theo trọng số Dirichlet ngẫu nhiên, **`nsga3_memetic`** vượt trội `alns_archive` ở **29/30** cặp đối đầu ($p = 5{,}59 \times 10^{-9}$), giảm IGD gần một nửa (`276,07` so với `483,82`) nhờ cơ chế duy trì điểm tham chiếu Das–Dennis phủ rộng toàn mặt Pareto thay vì chỉ bám quanh một quỹ đạo đơn trọng số. Ngược lại, `alns_archive` nhanh hơn **2,26 lần** (`0,80s` so với `1,82s`), lý giải hợp lý lựa chọn sử dụng ALNS đơn mục tiêu trong vòng lặp tái lập trực tuyến khi đòi hỏi tốc độ phản hồi cao.

## 4.8. Tái lập độc lập và Phân tích giới hạn phương pháp Pu et al. (2026)
Do phương pháp phân bổ hai tầng của Pu et al. (2026) [8] giải lớp bài toán open-TSP không ràng buộc cửa sổ thời gian và vùng cấm bay, phần này thực hiện **tái lập độc lập ở quy mô đầy đủ 9 bậc kích thước** (20–400 tác vụ $\times$ 10 lần chạy) nhằm thẩm định tính tái lập của các kết luận gốc (**Bảng 7**, **Hình 5–7**).

**Bảng 7.** Tổng hợp tái lập Pu et al. (2026) chế độ đầy đủ tại quy mô $n=400$ và xu hướng 9 quy mô (20–400).

| Bài toán (Số lượt) | Thuật toán | Chi phí Eq. (14) $n=400$ (Bài / Tái lập) | Hạng ($n=400$) | Thời gian $n=400$ (s) | Nhận xét qua toàn bộ 9 quy mô |
|---|---|---:|---:|---:|---|
| Bảng 4: 1 loại task (819) | **OUR (`3D-SOM+Đấu giá`)** | 1736,7 / **1673,1** | **1** | 18,28 | Thắng **6/9** quy mô; vượt 9 benchmark TB 24,6% (bài báo 33,9%) |
| Bảng 4: 1 loại task (819) | **KCA (`K-means+Đấu giá`)** | 2159,7 / 1685,7 | 2 | 14,57 | Thắng **3/9** quy mô; chỉ kém OUR TB **+0,5%** |
| Bảng 4: 1 loại task (819) | **3D-SOM** | 1926,0 / 1722,6 | 3 | 2,90 | Kém OUR TB **+4,3%** |
| Bảng 5: Nhiều loại task (909) | **KCA (`K-means+Đấu giá`)** | 3882,6 / **2679,6** | **1** | 6,45 | **Thắng cả 9/9 quy mô** (rẻ hơn OUR TB **−15,1%**) |
| Bảng 5: Nhiều loại task (909) | **OUR-a0 (`α = 0`, đối chứng)** | — / 2682,8 | *(đối chứng)* | 9,55 | Rẻ hơn `OUR (α=3)` TB **−14,8%** |
| Bảng 5: Nhiều loại task (909) | **DQN** | 5856,5 / 3242,6 | 2 | 16,60 | Xếp trên OUR ở $n=400$ khi 3D-SOM mất cân bằng |
| Bảng 5: Nhiều loại task (909) | **OUR (`α = 3`)** | 2805,4 / 3301,4 | 3 | 10,98 | Giảm TB 13,8% (bài 32,9%) do 2/5 UAV "neuron chết" |

![Hình 5. So sánh chi phí phân bổ 1 loại tác vụ trên 9 quy mô (Pu et al., Bảng 4)](../../figures/paper_repro/full/alloc_single.png)

![Hình 6. So sánh chi phí phân bổ nhiều loại tác vụ trên 9 quy mô (Pu et al., Bảng 5 đầy đủ)](../../figures/paper_repro/full/alloc_multi.png)

Ba phát hiện định lượng rút ra từ quá trình tái lập gồm: (1) Ở phân cụm 3D-SOM (**Bảng 1 & 2** của [8]), khi $\alpha = 3$, cả 10 lần chạy đều xuất hiện 2/5 UAV nhận 0 tác vụ ("neuron chết"), làm `OUR` mất lợi thế trên toàn bộ 9/9 quy mô bài toán đa loại (**Hình 6**), trong khi tắt phân biệt loại (`OUR-a0`) hoặc dùng `KCA` đều cho nghiệm tốt hơn rõ rệt; (2) Ở tầng dự báo cung–cầu (**Bảng 7** của [8]), tối ưu siêu tham số RBF-MKELM trực tiếp trên tập huấn luyện gây quá khớp cực đoan ($\text{MSE} \approx 1{,}5 \times 10^7$), và sau khi sửa bằng đánh giá *holdout* ($\text{MSE} = 5{,}92$), mô hình chỉ tương đương `RBF` (`5,05`), `ELM` (`4,56`) và kém `RF` (`3,94`); (3) Ở mô phỏng động (**Hình 7**), sự cân bằng tải chặt chẽ qua đấu giá khiến cả 5 UAV sụt dưới ngưỡng 20% pin gần như cùng lúc tại bước $t = 289$–$293$, gây khoảng trống dịch vụ ~80 bước liên tiếp.

![Hình 7. Diễn biến mô phỏng động tái lập Hình 14 của Pu et al. (2026) cho thấy cạn pin đồng loạt tại t = 289–293](../../figures/paper_repro/full/dynamic_frames.png)

## 4.9. Case Study: Kịch bản Thiệt hại Thực tế RescueNet
Trên 5 mặt nạ phân đoạn tập test của RescueNet [13] ánh xạ sang lưới rủi ro tĩnh $50\times 50$ kết hợp `RC101_050` (7 UAV, 3 seed), mặt nạ `10801` suy biến do vùng đổ nát bao quanh depot (khiến 42/50 điểm bất khả thi với mọi thuật toán) được tách riêng khỏi thống kê. Kết quả tổng hợp và phân tách theo từng mặt nạ trên 4 mặt nạ hợp lệ (60 lượt chạy) được trình bày ở **Bảng 8** và **Bảng 9**.

**Bảng 8.** Hiệu năng trung bình 5 thuật toán trên 4 mặt nạ RescueNet hợp lệ (12 lượt/thuật toán).

| Thuật toán | $J_{\text{ref}}$ TB | Quãng đường TB | Rủi ro TB | Trễ TB | Bỏ sót TB | `ban_dist` TB | $n_{\text{lost}}$ |
|---|---:|---:|---:|---:|---:|---:|---:|
| `greedy` | 8420,8 | 553,9 | 194,5 | 294,4 | 22,0 | 11,1 | 0,0 |
| `alns_static` | 6547,9 | 720,7 | 268,8 | 333,1 | 13,8 | 15,0 | 0,0 |
| `resolve` | 5467,4 | 834,5 | 317,3 | 421,5 | 8,8 | 22,1 | 0,0 |
| **`resolve_periodic`** | **5441,6** | 826,0 | 314,1 | 419,9 | **8,8** | 20,7 | **0,0** |
| `alns_dynamic` | 5566,3 | 796,2 | 304,2 | 374,2 | 9,6 | 23,2 | 0,0 |

**Bảng 9.** Chi phí $J_{\text{ref}}$ trung bình theo từng mặt nạ RescueNet hợp lệ (3 seed/mặt nạ).

| Mặt nạ | `greedy` | `alns_static` | `resolve` | `resolve_periodic` | `alns_dynamic` | Thuật toán tốt nhất |
|---:|---:|---:|---:|---:|---:|---|
| `10807` | 7764,9 | 6893,2 | 6289,1 | 6234,2 | **6141,1** | `alns_dynamic` |
| `10917` | 7426,6 | 6262,9 | 5281,4 | **5217,6** | 5265,7 | `resolve_periodic` (`alns_dynamic` thắng `resolve`) |
| `11358` | 10655,4 | 7707,6 | 5771,4 | **5763,9** | 6479,8 | `resolve_periodic` |
| `14898` | 7836,2 | 5327,8 | 4527,7 | 4550,5 | **4378,5** | `alns_dynamic` |

Phân tách theo từng mặt nạ (**Bảng 9**) lý giải hoàn chỉnh cơ chế hoạt động: `alns_dynamic` vượt `resolve` trên **3/4 mặt nạ** (`10807`, `10917`, `14898`) và xếp hạng nhất tuyệt đối trên `10807` và `14898`. Tuy nhiên, trên mặt nạ **`11358`**, vùng ngập/đổ nát tĩnh chia cắt mạnh bản đồ khiến cấu trúc tuyến khởi tạo sớm bị lỗi thời nặng; lúc này quán tính giữ tuyến của `warm-start` làm `alns_dynamic` phục vụ ít điểm hơn cục bộ (`J = 6479,8` so với `5771,4` của `resolve`), kéo trung bình cộng 4 mặt nạ nhỉnh hơn `resolve` (+1,8%). Đây là một giới hạn biên thực chất của khởi động ấm khi nền địa hình tĩnh bị phân mảnh cực đoan.

**Hình 8** trực quan hóa kịch bản mặt nạ `10917` (`seed=1`) ngay trước và sau sự kiện `risk_change` ($t = 62{,}04$). Khi tâm nguy hiểm mới xuất hiện tại $(58,\, 78)$ mở rộng vùng cấm phía đông bắc, `alns_dynamic` giữ lại cụm phía tây ổn định và tái phân bổ tuyến xanh lam sang cụm mục tiêu phía nam, phục vụ **42/50 mục tiêu** (`unserved = 8`, $J = 5490{,}93$) so với `40/50` của `alns_static` ($J = 6252{,}63$). Lưu ý rằng `ban_dist` của `alns_dynamic` trên kịch bản này là `24,44` — **thấp hơn đáng kể so với `resolve` (`42,95`) và `resolve_periodic` (`35,24`)** cùng phục vụ 41 điểm ($J = 5462{,}71$ và $5372{,}26$), và chỉ cao hơn `alns_static` (`13,40`) vì bản tĩnh bỏ hẳn 2 mục tiêu nằm sát rìa hành lang nguy hiểm động.

![Hình 8. Minh họa lộ trình UAV trước và sau khi trường rủi ro biến đổi trên mặt nạ RescueNet 10917 (seed=1)](../../figures/case_study.png)

## 4.10. Tính tái lập và gói mã nguồn
Toàn bộ mã nguồn, kịch bản, tập kiểm thử (`33` unit test và regression test) và dữ liệu thô được tổ chức theo cấu trúc tái lập khép kín: các mô-đun cốt lõi (`model.py`, `risk_map.py`, `rolling_horizon.py`, `alns_dynamic.py`, `destroy_ops.py`, `repair_ops.py`, `nsga3.py`) nằm trong `src/`; kịch bản thực nghiệm chạy qua `run_batch.py`, `run_mo.py`, `run_rescuenet.py` dựa trên tham số chuẩn tại `config.yaml`; phần tái lập [8] nằm trong `paper_repro/`. Các tập kiểm tra toàn vẹn (`check_completeness.py`), kiểm định thống kê (`stats_tests.py`) và đối chiếu tự động số liệu báo cáo (`verify_numbers.py`) tái sinh toàn bộ bảng và đồ thị từ CSV gốc mà không can thiệp thủ công.

---

# 5. Thảo luận

## 5.1. Ý nghĩa thực tiễn và khoa học của kết quả
Qua tổng cộng hơn 2.400 lượt mô phỏng dVRPTW có kiểm soát trên chuẩn Solomon, Gehring–Homberger và RescueNet cùng 1.728 lượt phân bổ tái lập Pu et al. (2026), nghiên cứu khẳng định kiến trúc **Rolling-Horizon ALNS khởi động ấm** tạo ra lợi thế nhất quán và có ý nghĩa thống kê trên bài toán điều phối đa UAV động nhận thức rủi ro:
1. **Cải thiện chất lượng và độ ổn định kế hoạch:** Trên bộ chuẩn Solomon 1.200 lượt, thuật toán đề xuất đứng hạng nhất trên **12/12 thể hiện độc lập** theo tiêu chuẩn Demšar ($\chi^2 = 42{,}67$, $p = 1{,}21 \times 10^{-8}$; $p_{\text{Holm}} = 0{,}00195$ trước cả 4 đối thủ), giảm $J_{\text{ref}}$ **44,7%** so với Greedy, **25,3%** so với ALNS tĩnh và **11,0%** so với giải lại theo sự kiện, đồng thời cắt giảm **56,9%** số lần đổi UAV giữa chặng so với giải lại từ đầu.
2. **Loại trừ nghi vấn về bất đối xứng tần suất tái lập:** Thử nghiệm đối chứng **`resolve_periodic`** chứng minh chỉ riêng việc tăng số lần tái lập theo chu kỳ mà không giữ nghiệm cũ (*warm-start*) khiến chi phí xấu đi **13,2%** trên Solomon (và **8,51%** trên 200 khách, thua 14/15 lượt) trong khi tốn thời gian tính toán gấp $2{,}7$–$3{,}2$ lần. Như vậy, hiệu năng vượt trội đến từ sự cộng hưởng giữa **cập nhật belief định kỳ** và **khởi động ấm giữ cấu trúc tuyến khả thi**.

## 5.2. Các phát hiện ngoài kỳ vọng và kết quả âm
1. **Vai trò thực sự của toán tử phá/sửa ưu tiên rủi ro trong ALNS:** Trái với giả thuyết ban đầu, kết quả nghiên cứu loại bỏ trên 480 lượt chạy cho thấy bỏ `riskprio` (+0,20%) hoặc bỏ `risk` removal (−0,39%) không làm suy giảm chất lượng nghiệm, trong khi bỏ cơ chế rolling-horizon (+20,28%) và khởi động ấm (+10,69%) gây tổn thất lớn nhất. Điều này chỉ ra một nguyên lý thiết kế thực dụng: khi hàm đánh giá tuyến đã nội hóa chính xác phơi nhiễm $w_r\rho$ và chặn cứng vùng cấm $\mathrm{BAN}$, các toán tử phá/sửa tổng quát tự nhiên né vùng nguy hiểm mà không cần các heuristic cục bộ đặc thù vốn dễ làm hẹp không gian tìm kiếm.
2. **Đánh đổi giữa né rủi ro và trễ dây chuyền ở mật độ cao ($n = 200$):** Khi tăng trọng số $w_r$ từ $0 \to 20$ trên Homberger 200 khách, phơi nhiễm rủi ro giảm từ $251 \to 170$ nhưng độ trễ bùng phát từ $368 \to 1054$, kéo chi phí tổng thể tăng đơn điệu từ $5733 \to 6554$. Trong đô thị hay hiện trường mật độ dày, ép né rủi ro quá mức gây hiệu ứng domino làm vỡ chuỗi cửa sổ thời gian.
3. **Điểm nghẽn cạn pin đồng loạt và quá khớp trong Pu et al. (2026):** Tái lập độc lập ở chế độ đầy đủ phát hiện đấu giá cân bằng tải chặt làm cả 5 UAV chạm ngưỡng pin 20% gần như đồng thời ($t = 289$–$293$), tạo khoảng trống dịch vụ ~80 bước; thuật toán phân cụm 3D-SOM với $\alpha=3$ phát sinh 2/5 neuron chết khiến hiệu năng kém `KCA` trên cả 9/9 quy mô đa loại; và mô hình RBF-MKELM chỉ tương đương RF/RBF/ELM khi loại bỏ rò rỉ dữ liệu chọn tham số.
4. **Giới hạn của khởi động ấm trên hành lang hẹp bị chia cắt tĩnh (`RescueNet 11358`) và vai trò của tìm kiếm memetic đa mục tiêu:** Trên mặt nạ `11358`, quán tính cấu trúc cũ của `warm-start` thua `resolve` lạnh; đồng thời trên bài toán đa mục tiêu tĩnh, **NSGA-III memetic hướng tuyến** thắng `alns_archive` ở **29/30** cặp theo HV ($p = 5{,}59 \times 10^{-9}$) nhưng chậm hơn 2,26 lần, khẳng định ALNS đơn mục tiêu phù hợp cho lập lịch động thời gian thực còn NSGA-III memetic vượt trội khi cần dựng mặt Pareto đầy đủ ngoại tuyến.

## 5.3. Mối đe dọa tính hợp lệ (Threats to Validity)
- **Tính hợp lệ nội tại:** Ngân sách vòng lặp ALNS được hiệu chỉnh trên bài toán tĩnh tại $t=0$ nhằm cân bằng thời gian thực thi trực tuyến (~4–14% dưới giới hạn 1.000 vòng trên bài toán 100–200 khách). Mặc dù biến thể `nsga3_memetic` đã giải quyết tính công bằng về phép biến đổi tuyến so với `alns_archive`, hai thuật toán vẫn được thử nghiệm trên bài toán tĩnh 3 mục tiêu thay vì ghép trực tiếp vào vòng lặp động đa mục tiêu.
- **Tính hợp lệ ngoại tại:** Bộ kịch bản động sử dụng giả định tốc độ không đổi, một lần sạc/chuyến bay và không xét va chạm 3D giữa các UAV; trên RescueNet, bảng trọng số thiệt hại từng lớp phân đoạn là thiết kế mô hình hóa thực nghiệm và mặt nạ $3000 \times 4000$ được co giãn về lưới vuông $100 \times 100$ (trong đó mặt nạ `10801` bị loại vì phong tỏa depot). Ở quy mô 200 khách, thực nghiệm mới phủ 3 thể hiện nhóm 1 với 5 seed mỗi thể hiện.
- **Tính hợp lệ dựng lại SOTA:** Vì Pu et al. (2026) [8] không công bố mã nguồn gốc, một số siêu tham số ẩn (chuẩn hóa thành phần loại trong 3D-SOM, đơn vị năng lượng, chu kỳ xung) phải tự chuẩn hóa tường minh và kịch bản động được sinh độc lập nên chỉ so sánh ở cấp xu hướng và phần trăm cải thiện.

---

# 6. Kết luận

Báo cáo đã trình bày mô hình hóa bài toán định tuyến đa UAV động nhận thức rủi ro (dVRPTW) có phân tách Truth–Belief và giải pháp **Rolling-Horizon ALNS khởi động ấm**. Thông qua thực nghiệm hệ thống trên chuẩn Solomon (1.200 lượt), Gehring–Homberger 200 khách (75 lượt), nghiên cứu loại bỏ (480 lượt), phân tích độ nhạy (711 lượt), tối ưu đa mục tiêu (90 lượt), dữ liệu thiệt hại RescueNet (75 lượt) và tái lập độc lập Pu et al. (2026) ở chế độ đầy đủ (1.728 lượt), các kết luận cốt lõi được rút ra gồm:
1. Rolling-Horizon ALNS khởi động ấm vượt trội có ý nghĩa thống kê toàn bộ các phương pháp cơ sở trên bộ chuẩn Solomon ở cả cấp lượt chạy ($N=240$) và cấp thể hiện độc lập ($N=12$, thắng $12/12$ thể hiện, giảm **11,0%–44,7%** chi phí và **56,9%** xáo trộn phân công), đồng thời đánh bại đối chứng giải lại cùng chu kỳ `resolve_periodic` **13,2%** trên Solomon và **8,51%** trên quy mô 200 khách với thời gian chạy nhanh hơn gần 3 lần.
2. Nghiên cứu loại bỏ chứng minh cấu trúc chân trời trượt (+20,28%) và khởi động ấm (+10,69%) quyết định hiệu năng, còn tối ưu chi phí–rủi ro tại tầng đánh giá tuyến đã thay thế phần lớn nhu cầu về heuristic phá/sửa rủi ro chuyên biệt.
3. Trên đa mục tiêu tĩnh, trang bị lai ghép tuyến và phá/sửa memetic giúp NSGA-III vượt `alns_archive` trên 29/30 cặp (HV $3{,}23\times 10^8$ so với $2{,}83\times 10^8$), xác định rõ ranh giới sử dụng giữa bộ giải nhanh trực tuyến và bộ tìm kiếm Pareto toàn diện ngoại tuyến.

**Hướng phát triển tiếp theo:** (i) Kết hợp cơ chế **tái khởi động thích nghi** (*adaptive reset*) trong Rolling-Horizon khi mức độ xáo trộn bản đồ vượt ngưỡng để khắc phục hạn chế quán tính ở các kịch bản tương tự mặt nạ `RescueNet 11358`; (ii) Tích hợp chiến lược sạc luân phiên ngăn chặn cạn pin đồng loạt trong các nhiệm vụ kéo dài có trạm sạc trung gian; (iii) Kiểm chứng mở rộng trên bộ dữ liệu tìm kiếm nạn nhân C2A [24] và kịch bản phối hợp đa trạm sạc.

---

# Tài liệu tham khảo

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
