# Tóm tắt kết quả (dữ liệu thật: Solomon gốc, Gehring–Homberger, nhãn RescueNet; số liệu từ `results/*.csv`, `tables/*.md`)

**Chính (1.200 run: 12 instance × 5 thuật toán × 20 seed).** J_ref trung bình: greedy 3981, alns_static 2947, resolve 2472, resolve_periodic 2536, alns_dynamic 2201 (−44,7%, −25,3%, −11,0%, −13,2%). Ở mức thể hiện độc lập Demšar ($N=12$), Friedman $\chi^2 = 42{,}67$ ($p = 1{,}21\times 10^{-8}$), `alns_dynamic` xếp hạng 1 trên **12/12** thể hiện trước cả 4 đối thủ ($p_{\text{Holm}} = 0{,}00195$). Ở mức lượt chạy ($N=240$), Friedman $p=2{,}33\times 10^{-119}$; Wilcoxon+Holm $p<10^{-22}$.

**Homberger 200 khách (75 run, 5 seed, pin 450).** greedy 10715, alns_static 6913, resolve 6014, resolve_periodic 6384, alns_dynamic 5840; `alns_dynamic` thắng `resolve_periodic` **14/15** lượt (−8,51%, $p_{\text{Holm}}=3{,}66\times 10^{-4}$) và nhanh hơn $2{,}66\times$ (67,8s vs 180,4s); so với `resolve` giảm 2,89% (8/15 cặp, $p=0{,}208$).

**Ablation (400 run + 80 đối chứng).** Bỏ rolling +20,28%; giải lại nguội cùng chu kỳ (`resolve_periodic`) +12,78%; bỏ warm-start +10,69%; bỏ risk-priority repair +0,20%; bỏ risk-based removal −0,39%.

**Độ nhạy (576 run).** `theta_ban` nhạy nhất (J 1378→2279 khi 0,9→0,6); `w_r` chữ U (tốt ở 5–10; 20 bỏ rơi khách); cường độ sự kiện low→high 1322→1563; `q_hi`, số vòng, `dt` bền (lệch <5%).

**Độ nhạy 200 khách (135 run).** `theta_ban` 0,6→0,9: J 6529→5555 (cùng hướng với n ≤ 50). `w_r` 0→20: J 5733→6554, tăng đều; rủi ro giảm 251→170 nhưng trễ tăng 368→1054.

**Đa mục tiêu tĩnh (90 run: `R101_025`, `RC101_025`, `C101_050` × 10 seed, cùng 930 đánh giá).** `nsga3` (hoán vị thuần): HV `1,02e8`, IGD `1740`, `1,24s`; `alns_archive`: HV `2,83e8`, IGD `484`, `0,80s` (thắng `nsga3` 20/30, $p=0{,}0035$); **`nsga3_memetic`** (route-based + destroy/repair VRPTW): HV **`3,23e8`**, IGD **`276`**, `1,82s` (thắng `alns_archive` **29/30**, $p=5{,}59\times 10^{-9}$ và thắng `nsga3` **22/30**, $p=3{,}13\times 10^{-4}$).

**RescueNet (4 mặt nạ hợp lệ × 3 seed × 5 thuật toán = 60 run, `RC101_050`).** greedy 8420,8, static 6547,9, resolve 5467,4, resolve_periodic 5441,6, dynamic 5566,3; `alns_dynamic` thắng `resolve` trên 3/4 mặt nạ (`10807`, `10917`, `14898`) nhưng thua ở mặt nạ chia cắt tĩnh `11358` (`6479,8` vs `5771,4`). Mặt nạ `10801` bị loại (suy biến).

Kết quả của đợt chạy đầu trên dữ liệu R/RC tự sinh nằm ở `results/synthetic_v1/` (kết luận định tính giống nhau).
