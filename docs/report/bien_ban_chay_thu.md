# Biên bản chạy thử tái lập sạch (Cập nhật Cấp 1 + Cấp 2)

## 1. Môi trường kiểm thử
- **Hệ điều hành:** Windows 11 (`Windows-11-10.0.26300-SP0`)
- **Phần cứng:** `12th Gen Intel(R) Core(TM) i7-12700H` (20 luồng logic), `15,7 GB` RAM
- **Trình thông dịch:** Python `3.14.3` (không sử dụng Docker/container hay công cụ ngoài; không cài `pymoo`)
- **Nhánh làm việc:** `uav-risk`

## 2. Kết quả chạy kiểm tra toàn bộ pipeline sau nâng cấp Cấp 1 + Cấp 2

| STT | Lệnh thực thi | Kết quả xác nhận |
|---:|---|---|
| 1 | `python -m pytest tests -v` | **`33 passed in 13.75s`** (bao gồm regression test cho `nsga3_memetic`) |
| 2 | `python run_batch.py --exp main --out results/raw_main.csv --resume --workers 12` (+ bù `23` job với `--workers 4`) | Hoàn tất `240` job `resolve_periodic` (`280s` + `117s`), nâng tổng tập chính lên **1.200/1.200** dòng |
| 3 | `python run_batch.py --exp large --out results/raw_large.csv --resume --workers 12` (+ bù `4` job với `--workers 4`) | Hoàn tất `15` job `resolve_periodic` (`314s` + `187s`), nâng tập 200 khách lên **75/75** dòng |
| 4 | Bổ sung `resolve_periodic` trên `scenarios/rescuenet/` (`15` kịch bản) | Ghi **75/75** dòng (`60` dòng hợp lệ trên 4 mặt nạ), sinh bảng tổng hợp và phân tách theo từng mặt nạ |
| 5 | `python check_completeness.py` | `main` (1200/1200), `ablation` (400/400), `large` (75/75), `sensitivity` (576/576), `sensitivity_large` (135/135); **0 thiếu, 0 trùng, 0 NaN, 0 lỗi** |
| 6 | `python stats_tests.py` | Friedman cấp thể hiện $N=12$: $\chi^2=42{,}67$ ($p=1{,}21\times 10^{-8}$, `alns_dynamic` thắng 12/12, $p_{\text{Holm}}=0{,}00195$); cấp lượt chạy $N=240$: $\chi^2=557{,}60$ ($p=2{,}33\times 10^{-119}$); bổ sung `tables/large_summary.md` |
| 7 | `python run_mo.py --seeds 10` | Hoàn tất `90` dòng (3 thuật toán $\times$ 3 thể hiện $\times$ 10 seed): `nsga3_memetic` HV `3,23e8` thắng `alns_archive` **29/30** (`p=5,59e-09`) |
| 8 | `python -m paper_repro.run_paper_repro --exp multi --full --workers 8` | Hoàn tất **909/909** lượt (`1776s`) trên 9 quy mô 20–400; `KCA` thắng 9/9 quy mô (`−15,1%` vs `OUR`) |
| 9 | `python make_report.py`, `make_convergence.py`, `make_case_study.py`, `paper_repro --exp dynamic --full`, `paper_repro.report full` | Tái tạo toàn bộ bảng và 8 biểu đồ chuẩn xuất bản 200 DPI |
| 10 | `python verify_numbers.py` | **36/36 hạng mục `OK`** — 100% khớp giữa CSV gốc, bảng và báo cáo |
| 11 | `python export_report.py --lang vi` & `--lang en` | Xuất sạch Word (`.docx`) và PDF (`.pdf`) cả tiếng Việt và tiếng Anh, đã rà soát trực quan 16 trang mỗi bản |
