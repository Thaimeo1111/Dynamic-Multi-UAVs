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