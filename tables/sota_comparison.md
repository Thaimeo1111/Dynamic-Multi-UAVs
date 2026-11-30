# Tổng hợp so sánh thuật toán đề xuất với Baseline, Đa mục tiêu và Pu et al. (2026)

> **Lưu ý phương pháp luận:** Mục 1 so sánh **trực tiếp trên cùng bộ dữ liệu, hàm mục tiêu và ràng buộc dVRPTW**; Mục 2 báo cáo **tái lập độc lập ở chế độ `--full` (9 quy mô 20–400)** bài toán phân bổ mở (open-TSP) của Pu et al. (2026), nhằm kiểm chứng độc lập ưu/nhược điểm phương pháp SOTA gần nhất.

## 1. So sánh trực tiếp trên chuẩn dVRPTW động, RescueNet & Đa mục tiêu

| Bộ thí nghiệm | Thuật toán | Chỉ số chính | Giá trị | Chỉ số phụ | Giá trị phụ | Thời gian lập KH (s) |
|---|---|---|---:|---|---:|---:|
| Solomon (`n=25–100`, 240 run/TT) | `greedy` | $J_{\text{ref}}$ TB | 3980,65 | Bỏ sót TB | 5,70 | 0,24 |
| Solomon (`n=25–100`, 240 run/TT) | `alns_static` | $J_{\text{ref}}$ TB | 2947,22 | Bỏ sót TB | 3,61 | 1,77 |
| Solomon (`n=25–100`, 240 run/TT) | `resolve` | $J_{\text{ref}}$ TB | 2472,28 | Bỏ sót / Reassign | 2,20 / 139,95 | 4,48 |
| Solomon (`n=25–100`, 240 run/TT) | `resolve_periodic` | $J_{\text{ref}}$ TB | 2536,31 | Bỏ sót / Reassign | 2,18 / 172,55 | 15,44 |
| Solomon (`n=25–100`, 240 run/TT) | **`alns_dynamic` (Đề xuất)** | $J_{\text{ref}}$ TB | **2201,00** | Bỏ sót / Reassign | **1,70 / 60,33** | 4,79 |
| Homberger (`n=200`, 15 run/TT) | `greedy` | $J_{\text{ref}}$ TB | 10714,93 | Quãng đường TB | 5647,65 | 2,26 |
| Homberger (`n=200`, 15 run/TT) | `alns_static` | $J_{\text{ref}}$ TB | 6913,23 | Quãng đường TB | 4550,34 | 25,84 |
| Homberger (`n=200`, 15 run/TT) | `resolve` | $J_{\text{ref}}$ TB | 6013,96 | Quãng đường TB | 4337,13 | 63,54 |
| Homberger (`n=200`, 15 run/TT) | `resolve_periodic` | $J_{\text{ref}}$ TB | 6383,90 | Quãng đường TB | 4539,40 | 179,92 |
| Homberger (`n=200`, 15 run/TT) | **`alns_dynamic` (Đề xuất)** | $J_{\text{ref}}$ TB | **5840,42** | Quãng đường TB | **4220,27** | 67,70 |
| RescueNet (`RC101_050`, 4 mask hợp lệ) | `alns_static` | $J_{\text{ref}}$ TB | 6547,9 | Bỏ sót TB | 13,8 | 0,47 |
| RescueNet (`RC101_050`, 4 mask hợp lệ) | `resolve` / `resolve_periodic` | $J_{\text{ref}}$ TB | 5467,4 / **5441,6** | Bỏ sót TB | **8,8** / **8,8** | 1,00 / 1,07 |
| RescueNet (`RC101_050`, 4 mask hợp lệ) | `alns_dynamic` | $J_{\text{ref}}$ TB | 5566,3 | Thắng 3/4 mask (trừ `11358`) | 9,6 | 1,12 |
| Đa mục tiêu tĩnh (30 cặp) | `nsga3` (hoán vị thuần) | HV TB | $1{,}02 \times 10^8$ | IGD TB | 1739,52 | 1,24 |
| Đa mục tiêu tĩnh (30 cặp) | `alns_archive` | HV TB | $2{,}83 \times 10^8$ | IGD TB | 483,82 | **0,80** |
| Đa mục tiêu tĩnh (30 cặp) | **`nsga3_memetic` (route-based)** | HV TB | **$3{,}23 \times 10^8$** | IGD TB | **276,07** | 1,82 |

## 2. Tái lập SOTA Pu et al. (2026) — Chế độ đầy đủ (`--full`, $n = 400$, 5 UAV)

| Thí nghiệm | Thuật toán | Chi phí Eq.14 (Ta / Bài) | Thứ hạng Ta | Thời gian Ta / Bài (s) | Nhận xét đối chiếu |
|---|---|---:|---:|---:|---|
| Bảng 4 (`single`, 819 lượt) | **OUR (`3D-SOM+đấu giá`)** | **1673,1** / 1736,7 | **1** | 18,3 / 7,5 | Thắng 6/9 quy mô; hơn 9 baseline TB 24,6% |
| Bảng 4 (`single`, 819 lượt) | **KCA (`K-means+đấu giá`)** | 1685,7 / 2159,7 | 2 | 14,6 / 4,1 | Thắng 3/9 quy mô; chỉ kém OUR TB +0,5% |
| Bảng 4 (`single`, 819 lượt) | **3D-SOM** | 1722,6 / 1926,0 | 3 | 2,9 / 0,7 | Chỉ kém OUR TB +4,3% |
| Bảng 5 (`multi`, 909 lượt) | **KCA (`K-means+đấu giá`)** | **2679,6** / 3882,6 | **1** | 6,45 / 4,3 | Thắng **9/9** quy mô (`−15,1%` so với OUR) |
| Bảng 5 (`multi`, 909 lượt) | **OUR-a0 (`α = 0`)** | 2682,8 / - | *(đối chứng)* | 9,55 / - | Tốt hơn `OUR (α=3)` TB `−14,8%` |
| Bảng 5 (`multi`, 909 lượt) | **DQN** | 3242,6 / 5856,5 | 2 | 16,60 / 615,8 | Vượt OUR tại `n=400` khi 3D-SOM lệch tải |
| Bảng 5 (`multi`, 909 lượt) | **OUR (`α = 3`)** | 3301,4 / 2805,4 | 3 | 10,98 / 26,7 | Giảm TB 13,8% (bài báo 32,9%) do neuron chết |
