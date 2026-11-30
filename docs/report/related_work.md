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