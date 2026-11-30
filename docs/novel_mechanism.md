# Đóng góp cốt lõi & Cơ chế đề xuất (T36)

## 1. Tuyên bố đóng góp chính (1 câu)

> **Cơ chế lập lịch lại theo chân trời trượt (rolling-horizon) kết hợp khởi động ấm (warm-start) từ phần lộ trình còn khả thi trên trường niềm tin rủi ro cập nhật $\hat{R}_\tau(x,t)$ giúp giảm 11,0% tổng chi phí (giảm 25,3% so với ALNS tĩnh và 44,7% so với Greedy) đồng thời cắt giảm 56,9% số lần điều chuyển lại mục tiêu so với việc giải lại từ đầu ở mọi sự kiện.**

---

## 2. Chứng minh thực nghiệm qua nghiên cứu loại bỏ (Ablation Study — 400 lần chạy)

Kết quả tổng hợp từ [ablation.md](../tables/ablation.md) (4 benchmark Solomon cỡ 25–50 khách $\times$ 20 seed = 80 lần chạy mỗi biến thể):

| Biến thể | $J_{\text{ref}}$ TB | Độ lệch chuẩn | Quãng đường TB | Rủi ro TB | Trễ TB | Bỏ sót TB | Số lần tái lập | $\Delta$ so với bản đầy đủ |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| `dyn_no_riskrem` *(bỏ risk-based removal)* | 1561 | 683,7 | 515,2 | 70,75 | 271,7 | 1,400 | 17,6 | −0,39% |
| **`alns_dynamic`** *(bản đầy đủ)* | **1567** | **722,4** | **503,6** | **70,25** | **258,0** | **1,512** | **17,6** | **0,00%** |
| `dyn_no_riskprio` *(bỏ risk-priority repair)* | 1570 | 709,0 | 507,8 | 71,32 | 259,3 | 1,488 | 17,6 | +0,20% |
| `dyn_no_warm` *(bỏ warm-start)* | 1734 | 731,4 | 553,8 | 80,58 | 263,6 | 1,712 | 17,6 | **+10,69%** |
| `resolve_periodic` *(bộ cơ sở theo chu kỳ)* | 1767 | 763,2 | 560,6 | 80,59 | 252,1 | 1,837 | 17,6 | **+12,78%** |
| `dyn_no_rolling` *(bỏ rolling-horizon)* | 1884 | 961,4 | 529,2 | 71,09 | 309,8 | 2,300 | 5,975 | **+20,28%** |

---

## 3. Diễn giải trung thực cơ chế đóng góp

1. **Đóng góp thực chất nằm ở kiến trúc Rolling-Horizon + Warm-Start:**
   - **Loại bỏ Rolling-Horizon (`dyn_no_rolling`)** khiến chi phí tăng vọt **+20,28%** (từ 1567 lên 1884) và số điểm bỏ sót tăng từ 1,51 lên 2,30, vì kế hoạch không phản ứng với biến đổi của vùng rủi ro, thời hạn hay sụt pin giữa chu kỳ.
   - **Loại bỏ Warm-Start (`dyn_no_warm`)** hoặc dùng giải lại nguội theo đúng chu kỳ (`resolve_periodic`) làm chi phí tăng **+10,69%** đến **+12,78%** dưới cùng ngân sách vòng lặp (150–250 vòng mỗi lần kích hoạt). Trong bảng tổng hợp chính 960 lần chạy ([multi_seed_overall.md](../tables/multi_seed_overall.md)), warm-start còn giúp giảm trung bình số lần đổi UAV/bỏ điểm (`reassign`) từ **139,9** (`resolve`) xuống **60,3** (`alns_dynamic`), tăng độ ổn định điều phối.
2. **Kết quả âm tính minh bạch đối với hai toán tử rủi ro (`risk-based removal`, `risk-priority repair`):**
   - Khi loại bỏ `risk-priority repair`, $J_{\text{ref}}$ chỉ tăng nhẹ **+0,20%** (1570 vs 1567); khi loại bỏ `risk-based removal`, $J_{\text{ref}}$ thậm chí giảm nhẹ **−0,39%** (1561 vs 1567) — nằm hoàn toàn trong nhiễu thống kê ($\text{std} \approx 684\text{--}722$).
   - **Nguyên nhân kỹ thuật:** Trong [model.py](../src/model.py) và [repair_ops.py](../src/repair_ops.py), mọi toán tử repair (kể cả `greedy` và `regret2`) đều đã kiểm tra vùng cấm cứng (`BAN[kb][u][v]`) và tối ưu trực tiếp thành phần phơi nhiễm $w_r \cdot \rho$ ở mỗi lần đánh giá chèn (`scan_route`). Do đó, phần lớn lợi ích tránh rủi ro đã được tầng mô hình chi phí và kiểm tra vùng cấm xử lý triệt để, khiến các heuristic ưu tiên rủi ro bổ sung ở tầng ALNS không tạo thêm bước nhảy đáng kể. Việc báo cáo thẳng kết quả âm tính này là bằng chứng thực nghiệm quan trọng, tránh thổi phồng đóng góp của từng toán tử riêng lẻ.
