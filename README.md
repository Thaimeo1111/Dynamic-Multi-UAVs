# Dynamic risk-aware multi-UAV routing (dVRPTW, rolling-horizon ALNS)

## Cài đặt môi trường
```bash
pip install -r requirements.txt
```

## Chạy thí nghiệm
```bash
python -m pytest tests -q                  # 33 test (src + paper_repro)
python prepare_real_data.py <thu_muc>      # cắt Solomon gốc 25/50/100 và Homberger 200 vào data/
python run_small.py                        # T08/T09: 3 baseline trên 6 instance nhỏ × 5 seed
python tune_alns.py                        # T23: chọn số vòng ALNS
./run_all_experiments.sh                   # main -> ablation -> large -> sensitivity -> sensitivity_large (có --resume)
python run_batch.py --exp main --seeds 3 --out results/raw_main.csv --resume   # chạy thử nhanh
python run_mo.py --seeds 10                # T21: NSGA-III vs ALNS archive vs NSGA-III memetic (HV/IGD)
python run_rescuenet.py <thu_muc_nhan>     # kịch bản risk map từ nhãn RescueNet thật (5 thuật toán)
python make_case_study.py                  # T39: hình minh họa route trước/sau khi risk map đổi
python make_convergence.py                 # T33: đường hội tụ ALNS tại t=0
python make_report.py                      # bảng + hình + multi_seed.csv, ablation.csv, sensitivity.csv
python stats_tests.py                      # Friedman, Wilcoxon + Holm (mức lượt chạy & thể hiện Demšar), large_summary.md
python check_completeness.py               # kiểm số job/NaN/trùng -> tables/kiem_tra_du_lieu.md
python verify_numbers.py                   # T48: tự động đối chiếu số liệu CSV ↔ bảng ↔ báo cáo
python -m src.rescuenet_risk               # demo mặt nạ GIẢ -> risk map
python export_report.py --lang vi --src docs/report/manuscript_v2.md --docx docs/report/Bao_cao_Dynamic_Multi_UAV_Routing.docx --pdf docs/report/Bao_cao_Dynamic_Multi_UAV_Routing.pdf
python export_report.py --lang en --src docs/report/manuscript_en.md --docx docs/report/Dynamic_Multi_UAV_Routing_Report_EN.docx --pdf docs/report/Dynamic_Multi_UAV_Routing_Report_EN.pdf
```
Tham số ở `config.yaml` (instance, số vòng, seed, trọng số). Kết quả thô: `results/raw_*.csv`; tóm tắt: `docs/ket_qua_tom_tat.md`.

## Tái lập Pu et al. (2026) - `docs/1.pdf` (thư mục `paper_repro/`)
Bài báo: Pu, Yang, Li (2026), Aerospace Science and Technology 172:111711, DOI 10.1016/j.ast.2026.111711. File PDF (`docs/1.pdf`) không kèm trong repo vì lý do bản quyền.
Chạy bằng Python 3.11. Đặt `OMP_NUM_THREADS=1` trước khi chạy song song. Các lệnh chạy dài đều chạy tiếp được nếu bị dừng (bỏ qua phần đã xong).
```bash
py -3.11 -m pip install --user numpy scipy matplotlib scikit-learn statsmodels pytest
py -3.11 -m pytest tests/test_paper_repro.py -q
py -3.11 -m paper_repro.run_paper_repro --exp all --quick                          # thử nhanh, vài phút -> results/paper_repro/quick/
py -3.11 -m paper_repro.run_paper_repro --exp table1 table2 forecast dynamic --full # Bảng 1, 2, 7 + mô phỏng động (~20 phút)
py -3.11 -m paper_repro.forecast_seeds --seeds 1 2 3 4                             # Bảng 7 trên 4 bộ dữ liệu thêm (~30 phút)
py -3.11 -m paper_repro.run_paper_repro --exp single multi --full --workers 4      # Bảng 4, 5 (vài giờ)
py -3.11 -m paper_repro.report full                                                # sinh lại toàn bộ bảng + hình
```
CSV thô: `results/paper_repro/<quick|full>/` · bảng so sánh với bài: `tables/paper_repro/<mode>/` · hình: `figures/paper_repro/<mode>/` · báo cáo: `docs/tai_lap_pu2026.md`.

## Dữ liệu
| Bộ | Thư mục | Ghi chú |
|---|---|---|
| Solomon gốc C101, C106, C109, R101, RC101 (25/50 khách đầu) | `data/solomon_small/` | nguồn PyVRP/Instances |
| Solomon gốc 100 khách | `data/solomon_100/` | |
| Gehring–Homberger 200 khách C1_2_1, R1_2_1, RC1_2_1 | `data/homberger_200/` | chỉ loại 1 |
| RescueNet: 5 mặt nạ nhãn tập test | `data/rescuenet/` | CC BY-NC-ND 4.0; mặt nạ 10801 bị loại khỏi bảng (suy biến) |
| Instance tự sinh `SYN_*` (đợt chạy đầu) | `data/solomon_*/SYN_*` | kết quả cũ ở `results/synthetic_v1/` |

Kịch bản động (hotspot, sự kiện, đội UAV) do `src/event_generator.py` sinh, lưu ở `scenarios/`.

## Bố cục
`src/` mô hình, toán tử ALNS, mô phỏng rolling-horizon, baseline, NSGA-III · `docs/` mô hình toán, độ phức tạp, ý tưởng, ngân sách, tài liệu tham khảo, bản thảo báo cáo (`docs/report/`) và bản LaTeX chuẩn học thuật (`docs/report/latex/`: `manuscript_vi.tex`, `manuscript_en.tex`, `references.bib`, `README_LATEX.md`) · `tables/`, `figures/`, `scenarios/`, `data/`.

## Giới hạn cần nêu
- Hotspot, sự kiện và đội UAV là giả định mô hình hóa, không suy ra từ Solomon/Homberger.
- RescueNet: trọng số rủi ro theo lớp (`RISK_W`) là đề xuất, chưa có nguồn; mặt nạ bị co giãn về miền 100×100; chỉ 4 mặt nạ × 3 seed × 1 instance (RC101_050).
- Homberger 200 khách chỉ 3 instance × 5 seed; chưa có C2A; `pymoo` chưa cài (dùng `src/nsga3.py` với hai biến thể `nsga3` và `nsga3_memetic`).
- `docs/tuning_alns.md` tinh chỉnh trên một số instance `SYN_` cũ.
- Ngân sách thu nhỏ (`docs/ngan_sach_tinh_toan.md`); độ phân giải vùng cấm ≈ 2 đơn vị lưới.
