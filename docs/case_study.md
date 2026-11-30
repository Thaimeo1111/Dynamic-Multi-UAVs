# Case Study: Kịch bản Thiệt hại Thực tế RescueNet (`T39`)

## 1. Thiết lập kịch bản
- **Mặt nạ thiệt hại:** RescueNet tập test mã `10917` (chuyển từ mặt nạ phân đoạn $3000 \times 4000$ sang lưới rủi ro tĩnh $50 \times 50$ trên miền $[0, 100]^2$ bằng `mask_to_grid` trong [rescuenet_risk.py](../src/rescuenet_risk.py)).
- **Bài toán định tuyến:** `RC101_050` (50 điểm phục vụ, 7 UAV, $Q=200$, $B=300$, ngưỡng cấm $\theta_{\text{ban}}=0{,}8$, `seed=1`, cường độ sự kiện `med`).
- **Hình minh họa:** [figures/case_study.png](../figures/case_study.png) (sinh bởi [make_case_study.py](../make_case_study.py)).

![Case study RescueNet trước và sau khi risk map thay đổi](../figures/case_study.png)

---

## 2. Diễn biến trước và sau khi Risk Map biến đổi ($t = 62{,}0$)
1. **Trước sự kiện (`t = 61,99`, khung trái):** Các vùng rủi ro tĩnh từ RescueNet tạo sẵn các vùng cấm bay lớn ở dải giữa–đông và phía nam (đường nét đứt đen). Các UAV đang vận hành theo kế hoạch tin cậy trước đó, trong đó nhóm tuyến phía bắc (tím, xanh dương) dự kiến bay qua khu vực $(58\text{--}66,\, 75\text{--}80)$, còn cụm phía tây nam được giao cho tuyến đỏ/hồng.
2. **Sự kiện `risk_change` lúc `t = 62,0`:** Một hotspot động mới xuất hiện ngay sát cụm điểm đông bắc quanh $(58,\, 78)$, làm mở rộng ranh giới vùng cấm $R > 0{,}8$ (ký hiệu dấu `×` màu đen ở khung phải).
3. **Phản ứng tái lập lịch của `alns_dynamic` (khung phải):**
   - Trong vòng lập lại kế hoạch ngay tại $t = 62{,}0$, `alns_dynamic` giữ nguyên các phần đã bay/đang phục vụ, cập nhật trường niềm tin $\hat{R}_{62}(x,t)$ và khởi động ấm lại các tuyến còn lại.
   - Tuyến xanh lam (cyan) được điều chuyển đảm nhiệm cụm mục tiêu phía nam $(35\text{--}44,\, 5)$ tách biệt khỏi vùng đổ nát phía đông nam, trong khi các tuyến phía bắc (tím, xanh dương) co gọn và vòng tránh rìa vùng cấm mới xuất hiện.

---

## 3. So sánh định lượng trên kịch bản `10917` (`seed=1`) và toàn bộ 4 mặt nạ RescueNet

Trên kịch bản minh họa `10917` (`seed=1`):
- **`alns_static`:** $J = 6252{,}6$, quãng đường $1007{,}9$, rủi ro $350{,}6$, trễ $491{,}5$, bỏ sót **10** khách (`served=40`), `ban_dist = 13,4`, tái lập 4 lần (chỉ khi có khách mới, $0{,}67\,\text{s}$).
- **`alns_dynamic`:** $J = 5490{,}9$ (**giảm 12,2%**), quãng đường $951{,}0$, rủi ro $327{,}8$, trễ $501{,}0$, bỏ sót **8** khách (`served=42`, phục vụ thêm 2 điểm), `ban_dist = 24,4`, `n_lost = 0`, tái lập 10 lần ($1{,}50\,\text{s}$).

Tổng hợp trung bình trên cả **4 mặt nạ hợp lệ $\times$ 3 seed = 12 kịch bản** ([rescuenet_scenarios.md](../tables/rescuenet_scenarios.md)):
- `greedy`: $J = 8420{,}8$ (bỏ sót $22{,}0$)
- `alns_static`: $J = 6547{,}9$ (bỏ sót $13{,}8$)
- `alns_dynamic`: $J = 5566{,}3$ (bỏ sót $9{,}6$)
- `resolve`: $J = 5467{,}4$ (bỏ sót $8{,}8$)

*(Ghi chú: mặt nạ `10801` bị loại khỏi bảng tổng hợp do suy biến khi vùng đổ nát bao vây depot khiến 42/50 khách không khả thi ở mọi thuật toán. Khi có mặt nạ thiệt hại tĩnh dày đặc chiếm nhiều ô lưới như RescueNet, `alns_dynamic` và `resolve` cho kết quả gần tương đương nhau vì không gian khả thi còn lại bị thắt chặt mạnh.)*
