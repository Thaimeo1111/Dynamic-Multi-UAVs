# Biên bản duyệt cuối nội dung kỹ thuật & Nghiệm thu tổng thể (Cấp 1 + Cấp 2 & Bản tiếng Anh)

## 1. Xác nhận nghiệm thu tổng thể
- **Nhánh mã nguồn:** `uav-risk`
- **Tiến độ kế hoạch (`ke_hoach_cong_viec_7_ngay.xlsx`):** **52/52 đầu việc (`T01`–`T52`)** đạt trạng thái `Hoàn thành` (công thức sheet `Tổng hợp` được bảo toàn).
- **Mức hoàn thiện chuẩn xuất bản:** Đã hoàn tất nâng cấp toàn bộ cả **Cấp 1** (chuẩn biên tập IEEE/Elsevier, bảng/hình đánh số, 8 hình 200 DPI nhãn tiếng Anh chuẩn, tách biệt mã công việc nội bộ khỏi thân bài) và **Cấp 2** (bổ sung `resolve_periodic` vào benchmark chính/lớn/RescueNet, kiểm định 2 cấp tránh *pseudoreplication*, NSGA-III memetic hướng tuyến công bằng, Bảng 5 `--full` 909 lượt), đồng thời hoàn thành bản thảo tiếng Anh tương ứng.

---

## 2. Nâng cấp Cấp 2 (Thực nghiệm & Thống kê)
1. **Khóa chặt phản biện tần suất tái lập (`resolve_periodic` trong `main`, `large`, `RescueNet`):**
   - Bổ sung `resolve_periodic` (cùng lịch kích hoạt định kỳ với `alns_dynamic`) vào `config.yaml`, `src/algorithms.py` và `run_rescuenet.py`.
   - Trên Solomon (`1.200` lượt), `alns_dynamic` (`2201,00`) vượt `resolve_periodic` (`2536,31`) **13,2%** ($p_{\text{Holm}} = 1{,}65 \times 10^{-27}$ ở $N=240$; $12/12$ thể hiện ở $N=12$) và chạy nhanh hơn $3{,}2\times$ (`4,79s` vs `15,44s`).
   - Trên Homberger 200 khách (`75` lượt), `alns_dynamic` (`5840,42`, `67,84s`) thắng `resolve_periodic` (`6383,90`, `180,37s`) **8,51%** trên `14/15` lượt ($p_{\text{Holm}} = 3{,}66 \times 10^{-4}$), nhanh hơn $2{,}66\times$.
   - Trên RescueNet (`60` lượt hợp lệ), `alns_dynamic` thắng `resolve` trên 3/4 mặt nạ (`10807`, `10917`, `14898`) và phân tích rõ hạn chế quán tính khởi động ấm ở mặt nạ chia cắt tĩnh `11358`.
2. **Kiểm định thống kê hai cấp chống *pseudoreplication* (`stats_tests.py`):**
   - Bổ sung kiểm định mức thể hiện độc lập theo Demšar ($N=12$): Friedman $\chi^2 = 42{,}67$ ($p = 1{,}21 \times 10^{-8}$), `alns_dynamic` đứng hạng `1,00`, thắng `12/12` trước cả 4 đối thủ ($p_{\text{Holm}} = 0{,}00195$), song song với kiểm định ghép cặp $N=240$ (`tables/stats_tests.csv`, `tables/stats_tests_instance.csv`) và `tables/large_summary.md`.
3. **So sánh đa mục tiêu 3 chiều công bằng (`src/nsga3.py`, `run_mo.py`):**
   - Cài đặt `nsga3_memetic` kết hợp lai ghép tuyến và toán tử phá/sửa ALNS dưới trọng số nhiễu Dirichlet, chạy đối đầu với `alns_archive` và `nsga3` thuần ở cùng ngân sách `930` đánh giá (`90` dòng).
   - `nsga3_memetic` đạt HV `3,23e8`, IGD `276,07` (`1,82s`), thắng `alns_archive` **29/30** ($p = 5{,}59 \times 10^{-9}$) và thắng `nsga3` **22/30** ($p = 3{,}13 \times 10^{-4}$).
4. **Hoàn tất Bảng 5 của Pu et al. (2026) chế độ đầy đủ (`--full`, `909` lượt):**
   - Hoàn thành đủ 9 quy mô 20–400 (`alloc_multi.csv`), chứng minh `KCA` thắng 9/9 quy mô (`−15,1%` vs `OUR`) và `OUR-a0` rẻ hơn `OUR` `14,8%`, cập nhật đồng bộ tại `docs/tai_lap_pu2026.md`, `results/sota_comparison.csv` và `tables/sota_comparison.md`.

---

## 3. Nâng cấp Cấp 1 & Xuất bản Song ngữ
- **Hình ảnh chuẩn xuất bản:** Tái tạo toàn bộ 8 biểu đồ ở độ phân giải 200 DPI với nhãn tiếng Anh khoa học, loại bỏ tiếng Việt không dấu khỏi đồ thị (`make_report.py`, `make_convergence.py`, `make_case_study.py`, `paper_repro/report.py`, `paper_repro/dynamic_sim.py`).
- **Biên tập & đối chiếu:** Gỡ bỏ mã quản lý công việc (`Txx`), tên file và ký hiệu code khỏi thân bài, quy về mục riêng *"Tính tái lập và gói mã nguồn"*; đánh số nhất quán `Bảng 1`–`Bảng 9` và `Hình 1`–`Hình 8`; chuẩn hóa đủ `29/29` tài liệu tham khảo theo phong cách IEEE; sửa lỗi lồng `{,}` trong `\frac` ở `export_report.py`.
- **Sản phẩm nộp cuối (Việt & Anh):**
  - Tiếng Việt: [manuscript_v2.md](manuscript_v2.md), [Bao_cao_Dynamic_Multi_UAV_Routing.docx](Bao_cao_Dynamic_Multi_UAV_Routing.docx), [Bao_cao_Dynamic_Multi_UAV_Routing.pdf](Bao_cao_Dynamic_Multi_UAV_Routing.pdf) (tóm tắt 188 từ).
  - Tiếng Anh: [manuscript_en.md](manuscript_en.md), [Dynamic_Multi_UAV_Routing_Report_EN.docx](Dynamic_Multi_UAV_Routing_Report_EN.docx), [Dynamic_Multi_UAV_Routing_Report_EN.pdf](Dynamic_Multi_UAV_Routing_Report_EN.pdf) (abstract 176 words).
- **Kiểm định cuối:** `verify_numbers.py` đạt **36/36 `OK`** ([doi_chieu_so_lieu.md](doi_chieu_so_lieu.md)), `check_completeness.py` đạt 0 thiếu/trùng/NaN/lỗi, `pytest tests -v` đạt **33/33 passed**.
