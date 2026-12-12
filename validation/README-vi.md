<a id="top"></a>

# Tình trạng kiểm chứng

[English](README.md) · [Tiếng Việt](README-vi.md) · [Sổ tay ứng dụng](../README-vi.md) · [Hướng dẫn bằng chứng](evidence/README-vi.md)

Mỗi kết quả dưới đây gắn với đúng địa bàn, năm, dữ liệu đầu vào và dung sai đã nêu. Tài liệu này tổng hợp toàn bộ `A01-A12`, `V11` và `G01-G29` theo 4 mức trạng thái rõ ràng để bạn đọc không phải tự đoán phần nào đã xong, phần nào mới là mô tả, và phần nào cần thêm dữ liệu thực tế:

- **Đã xác nhận (mã & toán học):** công thức, ràng buộc đầu vào và kiểm thử tự động đạt yêu cầu.
- **Đã đối chiếu thực địa:** đã kiểm tra trực tiếp trên dữ liệu vệ tinh thật (nêu rõ địa bàn và năm).
- **Chỉ mang tính mô tả:** chỉ số phản ánh phân bố ánh sáng ban đêm, không dùng để kết luận nhân quả hay thay thế biến kinh tế.
- **Cần thêm dữ liệu ngoài:** phần mềm chạy đúng, nhưng để khẳng định sâu hơn (ví dụ cảnh thật bị mây che thiếu quan sát, hay dữ liệu việc làm/CBD độc lập) thì cần thu thập thêm dữ liệu ngoài repo.

## Bản đồ thư mục và bằng chứng

> [!NOTE]
> Tên thư mục lưu trữ (`audit-2026-11-15/`, `a02_post_pr27/`, `g04_ntl_potential/`, ...) và vị trí các script gốc (`validation/g04_*.py`..`g18_*.py`) được giữ nguyên để hệ thống CI `--verify` đối chiếu trùng khớp từng byte qua mã băm SHA-256 với `scientific_closure_register.json`.

| Nhóm | Thư mục / Tệp | Nội dung và vai trò |
| --- | --- | --- |
| Bảng trạng thái chuẩn | [scientific_closure_register.json](scientific_closure_register.json) | Nguồn chuẩn đọc bằng máy cho `G01-G29` |
| Dữ liệu thực địa (VIIRS / LISA / GHSL) | [audit-2026-11-15/](evidence/audit-2026-11-15/), [a02_post_pr27/](evidence/a02_post_pr27/), [yanqing/](evidence/yanqing/README-vi.md), [cross_location/](cross_location/README-vi.md), [ntl_appgrid_multisource_2020/](evidence/ntl_appgrid_multisource_2020/README.md) | Kết quả thực tế tại Bảo An, Diên Khánh, Thượng Hải, Kỳ Môn cùng bảng kê và đối chiếu đa địa bàn |
| Dữ liệu mô phỏng & đối chiếu phương pháp | [a02/](evidence/a02/), [g04_ntl_potential/](evidence/g04_ntl_potential/), [g05_ntl_center/](evidence/g05_ntl_center/), [g06_pareto_tail/](evidence/g06_pareto_tail/), [g17_spatial_fdr/](evidence/g17_spatial_fdr/), [g18_zero_support/](evidence/g18_zero_support/), `evidence/g19_*.json`..`g28_*.json` | Thử nghiệm độ nhạy, mô phỏng có kiểm soát và tệp tham chiếu ước lượng/bootstrap |
| Chương trình kiểm tra | `validation/g04_*.py`..`g28_*.py`, `audit_*.py/.mjs`, `check_docs.mjs`, `generate_validation_figures.mjs` | Chạy lại kiểm chứng trên CI, đối chiếu CSV/raster độc lập, kiểm tra tài liệu và vẽ SVG |
| Hình minh họa | [figures/](figures/) | 32 hình SVG dựng trực tiếp từ kết quả đã lưu |

## Bảng tổng hợp trạng thái (A01-A12, V11, G01-G29)

| Trụ cột | Mã kiểm tra | Kết luận tóm tắt | Xem chi tiết |
| --- | --- | --- | --- |
| 1. Toàn vẹn dữ liệu & triển khai | `A01-A08`, `A10-A12`, `V11`, `G08-G10`, `G15-G16`, `G18-G21`, `G26-G27` | **Đã xác nhận (mã & toán học) & Đã đối chiếu thực địa** cho công thức lõi, cấu trúc A02, bảo toàn tổng lượng GHSL trên lưới gốc, khớp raster V11 ba địa bàn và ràng buộc thứ tự năm/NaN. **Cần thêm dữ liệu ngoài** cho một cảnh vệ tinh thật bị thiếu quan sát (`G10/G18/G19/G26`) và bài test tải ghép mảnh Earth Engine trực tiếp (`G20`). | [Sổ theo dõi phạm vi kiểm toán](#sổ-theo-dõi-phạm-vi-kiểm-toán), [Hướng dẫn bằng chứng](evidence/README-vi.md), [G19-G27](#g19-ảnh-hưởng-của-dữ-liệu-thiếu-và-zero-fill-lên-thống-kê-ntl) |
| 2. Chẩn đoán thống kê & không gian | `A09`, `G02`, `G06`, `G12`, `G14`, `G17`, `G22-G25`, `G28-G29` | **Chỉ mang tính mô tả** cho tương quan cắt ngang, độ nhạy khối MAUP, tương quan do dùng chung pixel nguồn và bootstrap có điều kiện. **Cần thêm dữ liệu ngoài** để hiệu chuẩn tỷ lệ phát hiện sai (FDR) trên dữ liệu thực có phụ thuộc không gian (`G17`), kiểm định quy luật Pareto có tái chọn ngưỡng (`G06`) và hiệu chuẩn độ phủ bootstrap thực địa (`G28`). | [G06](#g06-kiểm-định-đuôi-pareto-và-bootstrap-có-điều-kiện), [G17](#kiểm-chứng-g17-dưới-phụ-thuộc-không-gian), [G22-G29](#g22a07-trích-xuất-trực-tiếp-gộp-khối-và-phân-vùng-maup) |
| 3. Khoảng trống kinh tế & dữ liệu ngoài | `G01`, `G03-G05`, `G07`, `G11`, `G13` | **Chỉ mang tính mô tả** trên giao diện và tệp xuất. **Cần thêm dữ liệu ngoài** nếu muốn khẳng định lan tỏa nhân quả (`G01`), tiếp cận thị trường kinh tế (`G04`), tâm CBD thực (`G05`), phân lớp kinh tế (`G03`), khoảng cách tới biên đa giác thực (`G07`) hoặc độ chính xác trắc địa ở vùng cực/xuyên múi (`G11`). | [Bảng hợp nhất G01-G18](#các-khoảng-trống-khoa-học-còn-lại-g01-g18), [G04](#g04-tiềm-năng-ntl-theo-khoảng-cách-thử-cấu-trúc-và-độ-nhạy-thực-tế), [G05](#g05-độ-nhạy-theo-tâm-chọn-từ-ntl-và-độ-dốc-đô-thị) |

## Cách đọc một phép kiểm toán khoa học

Để đánh giá đúng sức nặng của từng phép kiểm tra, cần tách riêng năm loại bằng chứng thay vì gộp chung thành một chữ "đạt":

- **Bài toán mẫu tính tay:** kiểm tra công thức trên tập số nhỏ đã biết đáp án nhằm bắt lỗi lập trình, chưa phản ánh sai số ngoài thực tế.
- **Kiểm thử quy ước mã nguồn:** kiểm tra định dạng bảng xuất, hình học lưới, mặt nạ và xử lý lỗi cho từng luồng chạy của phần mềm.
- **Đối chiếu lại trên dữ liệu thực:** tính lại từng ô từ raster gốc hoặc sản phẩm đối chứng, luôn ghi rõ hai luồng có độc lập về nguồn dữ liệu hay dùng chung sản phẩm VIIRS.
- **Mô phỏng có biết trước cấu trúc sinh dữ liệu:** đo độ nhạy hoặc tỷ lệ sai số trong kịch bản giả định, giúp thấy rõ giới hạn phương pháp nhưng không thay thế số liệu thực địa.
- **Kiểm chứng khái niệm kinh tế & suy luận:** đòi hỏi biến kinh tế độc lập (việc làm, thu nhập, tâm hoạt động) hoặc thiết kế nhận dạng riêng; các hệ số tương quan hạng đơn thuần chỉ dừng ở mức mô tả liên hệ.

Toàn bộ chi tiết phép kiểm, lý do, trạng thái và giới hạn diễn giải của `G01-G18` được gom trong [bảng G01-G18 hợp nhất](#các-khoảng-trống-khoa-học-còn-lại-g01-g18) bên dưới; trạng thái chuẩn đọc bằng máy nằm tại [scientific_closure_register.json](scientific_closure_register.json).

### Quy tắc tính, báo sai số và diễn giải

- **Đối chiếu VIIRS theo ô:** so sánh `NTL_app` với trung bình pixel raster có trọng số diện tích giao trên đúng đa giác `grid_id`. CSV xuất 4 chữ số thập phân nên ngưỡng `0,00005` là dung sai làm tròn, còn hệ số Spearman gần 1 phản ánh sự trùng khớp về thứ hạng.
- **Đối chiếu GHSL:** các pixel gốc 100 m mang giá trị tổng lượng (diện tích xây dựng, dân số), nên phép tính cộng `quantity_pixel × intersection_area / pixel_area` trong hệ tọa độ phù hợp trước khi chia diện tích ô thành mật độ. Nếu khoảng tin cậy bootstrap của `rho` chứa số 0, mẫu đó chưa đủ bằng chứng cho một mối liên hệ đơn điệu khác 0.
- **Hoán vị và kiểm định nhiều lần:** cố định hạt ngẫu nhiên (seed) giúp chạy lại cùng kết quả trên cùng thuật toán, còn độ chính xác tuyệt đối của p-value giữa các thư viện khác nhau có thể chênh nhẹ do khác luồng ngẫu nhiên. Thủ tục BH so p-value đã sắp xếp với `i × alpha / m`; BY chia thêm cho tổng điều hòa.
- **Phụ thuộc không gian:** các ô lưới liền kề thường tương quan với nhau nên không độc lập hoàn toàn. Lấy mẫu theo khối (block bootstrap) phản ánh độ nhạy với cách chia đơn vị lấy mẫu chứ chưa tự bảo đảm độ phủ 95% trên mọi địa bàn.
- **Tái lập và nguồn gốc dữ liệu:** mã băm SHA-256 xác nhận tính toàn vẹn từng byte của tệp lưu trữ. Nếu tệp đầu vào gốc do tác giả giữ riêng ngoài repo, giới hạn chạy lại công khai được ghi rõ thay vì lấp bằng số liệu mô phỏng.

## Kết quả

| Hạng mục | Kết quả chính | Phạm vi áp dụng & lưu ý |
| --- | --- | --- |
| GADM Trung Quốc | **Đã đối chiếu thực địa:** 2.420 đơn vị biên tập khớp với bộ GADM 4.1 gốc ở độ chính xác đã ghi. | Chỉ kiểm tra khớp với bản phát hành GADM 4.1 cho Trung Quốc, không xác nhận ranh giới pháp lý hiện hành của mọi quốc gia. |
| VIIRS và LISA tại Diên Khánh | **Đã đối chiếu thực địa:** 8.332/8.333 ô năm 2020 khớp trong ngưỡng làm tròn 0,00005 (ô biên duy nhất lệch 0,0000643242); phân loại LISA độc lập khớp 8.154/8.333 ô (ghi nhận đủ 179 ô lệch). | LISA đối chiếu dùng NTL đã làm tròn 4 chữ số trong CSV và seed độc lập; hai mốc 2014 và 2020 chưa đủ suy ra xu thế từng năm. |
| Thượng Hải, Bảo An và Kỳ Môn (V11) | **Đã đối chiếu thực địa:** toàn bộ 15.330/15.330 ô đầy đủ nằm trong ngưỡng 0,00005; 1.846/1.847 ô cắt biên trong 0,00005 và 100% trong 0,0000501. | Báo cáo và bảng kê mã băm đã lưu đầy đủ; một số tệp nhị phân lớn không bung sẵn trong checkout Git này. |
| Siêu dữ liệu hỗ trợ quan sát A02 (Bảo An) | **Đã đối chiếu thực địa:** toàn bộ 7.148 ô có trạng thái `observed` và đủ 5 trường chất lượng hữu hạn; 32 cột chung giữa hai lần xuất khớp 100%. | Bảo An là ca có đủ quan sát ở mọi ô, nên chưa kiểm tra được hành vi thực tế khi một ô bị mất hoàn toàn dữ liệu vệ tinh. |
| Kỳ Môn 2016: radiance âm và số 0 thực đo | **Đã đối chiếu thực địa:** 1.079/12.202 pixel hợp lệ có trung vị âm và bị cắt về 0; 47/47 ô số 0 phủ bởi raster nguồn khớp sau khi căn lưới. | Căn chỉnh gián tiếp qua lưới 2020, 23 ô biên nằm ngoài vùng phủ nguồn và không có ô `no_observation` nào trong mẫu này. |
| GHSL tại Thượng Hải | **Đã đối chiếu thực địa:** sau khi giữ lưới gốc 100 m Mollweide, tái lập chính xác `rho`, khoảng bootstrap và AUC trên 715 ô đủ điều kiện. | Cả hai khoảng tin cậy của `rho` đều chứa 0, cho thấy chưa có bằng chứng rõ ràng về liên hệ đơn điệu trong mẫu nội đô này. |
| Hiệu năng chạy quy trình A02 (Bảo An) | Thời gian toàn quy trình giảm từ 46,6687 s xuống 37,6479 s, nhưng riêng bước `a02.cell_quality` là 26,4623 s (so với 25,0028 s trước đó). | Mới là hai lượt đo đơn lẻ, chưa đủ để khẳng định A02 nhanh hơn rõ rệt; cần đo lặp lại cùng cấu hình. |

![Hình A02.1: Siêu dữ liệu hỗ trợ quan sát trong CSV Bảo An đã lưu. Mọi dòng đều có quan sát; chưa kiểm chứng ca thiếu thực sự.](figures/a02_observed.svg)

*Hình A02.1. Siêu dữ liệu hỗ trợ quan sát trong CSV Bảo An đã lưu. Mọi dòng đều có quan sát; chưa kiểm tra trường hợp thiếu dữ liệu thực tế. [Nguồn bằng chứng](evidence/audit-2026-11-15/verified_summary.json).*

![Hình A03.1: Đối chiếu độc lập nhãn LISA cuối tại Diên Khánh. NTL làm tròn và seed hoán vị độc lập giới hạn mức khớp tuyệt đối.](figures/a03_yanqing.svg)

*Hình A03.1. Đối chiếu độc lập nhãn LISA cuối tại Diên Khánh. NTL làm tròn và seed hoán vị khác nhau tạo ra 179 ô chênh lệch. [Nguồn bằng chứng](evidence/yanqing/README-vi.md).*

![Hình V11.1: Đối chiếu đa giác và raster tại ba địa bàn theo dung sai làm tròn CSV bốn chữ số; một ô cắt biên vượt ngưỡng theo giá trị tuyệt đối.](figures/v11_cross_location.svg)

*Hình V11.1. Đối chiếu đa giác và raster tại ba địa bàn theo dung sai làm tròn CSV 4 chữ số; một ô cắt biên vượt nhẹ ngưỡng tuyệt đối. [Nguồn bằng chứng](evidence/README-vi.md).*

![Hình A08/A09.1: Ước lượng Spearman và khoảng block-bootstrap GHSL Thượng Hải đã lưu. Cả hai khoảng chứa 0; không chứng minh quan hệ kinh tế.](figures/a08_ghsl.svg)

*Hình A08/A09.1. Ước lượng Spearman và khoảng block-bootstrap GHSL Thượng Hải đã lưu. Cả hai khoảng đều chứa 0. [Nguồn bằng chứng](evidence/README-vi.md).*

Chi tiết vị trí tệp, mã băm và lệnh kiểm tra nằm trong [hướng dẫn bằng chứng](evidence/README-vi.md). Phần [kiểm toán phát biểu khoa học](evidence/README-vi.md#kiểm-toán-phát-biểu-khoa-học) phân tách rõ phần nào có cơ sở từ tài liệu học thuật, phần nào đã kiểm thử mã nguồn và phần nào đã đối chiếu thực địa.

## Sổ theo dõi phạm vi kiểm toán

Bảng dưới tóm tắt 12 hạng mục rà soát kỹ thuật ban đầu (`A01-A12`). Xem chi tiết phương pháp, số liệu và giới hạn tại [ma trận câu hỏi kiểm toán đầy đủ](evidence/README-vi.md#ma-trận-câu-hỏi-kiểm-toán-đầy-đủ).

| Mã | Trạng thái & kết luận ngắn gọn |
| --- | --- |
| A01 | **Đã xác nhận (mã & toán học):** CI hiện chạy toàn bộ bộ kiểm thử `tests/` qua hai job `core` và `ui-smoke` mà không bỏ sót tệp nào. |
| A02 | **Đã đối chiếu thực địa (ca đủ quan sát) / Cần thêm dữ liệu ngoài (ca thiếu quan sát):** Bảo An (7.148 ô) và Kỳ Môn 2016 (số 0 do cắt âm) đạt kiểm tra cấu trúc; độ nhạy khi thiếu dữ liệu đã chạy trên mô phỏng, còn một cảnh vệ tinh thật bị mất quan sát vẫn cần bổ sung. |
| A03 | **Đã xác nhận & Đã đối chiếu thực địa:** khớp các bài toán mẫu tính tay và đối chiếu 8.154/8.333 ô tại Diên Khánh; cần thêm địa bàn và chuỗi năm liên tục nếu muốn khái quát rộng. |
| A04 | **Đã xác nhận (mã & toán học):** một hàm `gini` dùng chung duy nhất cho mọi mô-đun, khớp công thức cặp đôi độc lập trong sai số $10^{-12}$ (`[5,5,5,5]` -> 0,000000; `[0,0,10,10]` -> 0,500000; `[1,2,3,4]` -> 0,250000; rỗng/toàn 0 -> 0) và báo `ValueError` khi gặp số âm, NaN hoặc vô cực. |
| A05 | **Đạt một phần:** môi trường kiểm thử đã cố định ESDA 2.10.0 và libpysal 4.15.1, nhưng `requirements.txt` cho bản chạy app chưa khóa phiên bản đầy đủ. |
| A06 | **Đạt một phần:** các thuật toán thống kê đã tách gọn vào thư mục `ntl/` kèm kiểm thử tích hợp; phần điều phối giao diện vẫn tập trung trong `app.py`. |
| A07 | **Đã xác nhận quy trình gộp khối / Cần thêm dữ liệu ngoài:** hàm gộp khối MAUP chạy đúng theo thiết kế, nhưng chưa có đối chiếu thực địa chứng minh gộp trung bình ô 500 m tương đương trích xuất trực tiếp trên lưới 1.000 m mới. |
| A08 | **Đã xác nhận & Đã đối chiếu thực địa:** sửa xong lỗi bảo toàn tổng lượng GHSL trên lưới Mollweide 100 m gốc; kết quả tại Thượng Hải tái lập đúng con số trên giao diện. |
| A09 | **Chỉ mang tính mô tả:** các mốc `rho` 0,4 và 0,6 chỉ là quy ước hiển thị trực quan; mẫu Thượng Hải có khoảng tin cậy chứa 0 nên chưa khẳng định liên hệ khác 0. |
| A10 | **Đã xác nhận giới hạn bộ nhớ cục bộ:** cache LISA giới hạn 5 bộ tham số; hai lượt Bảo An ghi nhận peak RAM 728,531 và 688,941 MiB, chưa đo tải nhiều người dùng đồng thời trên Cloud. |
| A11 | **Đã xác nhận ngoại tuyến:** kiểm thử tích hợp và hai bản xuất Bảo An (7.148 dòng khớp 32 cột chung) chạy ổn định; chưa có bài test tự động đăng nhập Earth Engine thật kèm giả lập lỗi mạng. |
| A12 | **Đã xác nhận tự động kiểm tra hình thức:** 13 tài liệu Markdown được kiểm tra tự động về liên kết, bảng cặp song ngữ, dấu công thức và ký tự cấm qua `check_docs.mjs`. |

![Hình A04.1: Ba phép kiểm Gini số học đã lưu với đầu vào không âm. Đây là kiểm tra công thức xác định, không phải kiểm chứng thực địa.](figures/a04_gini.svg)

*Hình A04.1. Ba bài toán mẫu kiểm tra hàm Gini với đầu vào không âm. [Nguồn bằng chứng](evidence/README-vi.md).*

## Phần có thể tái lập từ repo

| Phép kiểm | Lệnh chạy từ thư mục gốc | Phạm vi kiểm tra |
| --- | --- | --- |
| Bằng chứng Bảo An & Diên Khánh | `node validation/audit_public_evidence.mjs --check-result` | Kiểm tra số dòng, `grid_id`, trường A02, thống kê Diên Khánh và mã băm SHA-256 của các bảng kê. |
| Tài liệu & liên kết | `node validation/check_docs.mjs` | Kiểm tra 13 tài liệu Markdown, liên kết nội bộ và cú pháp công thức toán. |
| Bộ kiểm thử Python | `python -m pytest -q tests` | Kiểm tra công thức, cấu trúc dữ liệu, mặt nạ và giao diện trên dữ liệu đã lưu hoặc mô phỏng. |
| Đối chiếu raster 3 địa bàn | [Quy trình nhiều địa bàn](cross_location/README-vi.md) | Lưu phương pháp V11 đã hoàn tất, dung sai và bảng kê SHA-256 (một số raster gốc dung lượng lớn không bung sẵn trong Git). |

**Tái lập hình minh họa.** Chạy `node validation/generate_validation_figures.mjs` để vẽ lại 31 hình SVG từ dữ liệu lưu trữ, hoặc thêm `--verify` để kiểm tra khớp từng byte với các hình đã commit.

## Quy ước xử lý dữ liệu đang áp dụng

- **NTL mỗi ô:** trung bình bức xạ VIIRS hợp lệ theo tỷ lệ phủ điểm ảnh; giá trị âm hợp lệ được cắt về 0 ở đầu ra chính, còn tỷ lệ điểm ảnh âm và hỗ trợ quan sát được lưu riêng ở các cột `dq_*`.
- **Local vs. Global Moran:** Local Moran tính trên các ô lõi hoặc ô sáng đủ điều kiện với trọng số chuẩn hóa theo hàng; Global Moran ở màn hình tổng quan tính trên toàn bộ ô với trọng số Queen nhị phân. Hai chỉ số này có phạm vi và mẫu số khác nhau.
- **GHSL:** giữ nguyên lưới gốc Mollweide 100 m, cộng tổng lượng theo tỷ lệ diện tích giao rồi mới chia diện tích ô phân tích để ra mật độ.
- **Mức độ khái quát:** mỗi kết quả công bố cần đi kèm địa bàn, năm, kích thước lưới, phép biến đổi và dung sai tương ứng.

## Các khoảng trống khoa học còn lại: G01-G18

Bảng dưới tổng hợp toàn bộ 18 vấn đề khoa học (`G01-G18`) từ [scientific_closure_register.json](scientific_closure_register.json), nêu rõ trạng thái thực tế, phép tính đã có và dữ liệu cần thiết nếu muốn nâng cấp kết luận. Các tên cột cũ như `spatial_ar1_persistence`, `signed_dist_hh_km` hay `0_Treated_HH` được giữ nguyên để không làm gãy script phân tích của người dùng, nhưng cách gọi trên giao diện đã được chỉnh về đúng bản chất mô tả.

| Khoảng trống | Ưu tiên & Trạng thái | Phép kiểm đã thực hiện & lý do | Phạm vi diễn giải & dữ liệu cần bổ sung |
| --- | --- | --- | --- |
| G01 | P0 · **Chỉ mang tính mô tả** | Chia vòng khoảng cách (0-2, 2-5, 5-10 km) theo khoảng cách Euclid giữa **tâm ô** và cụm HH để cung cấp biến phân nhóm tái lập được. | Chỉ phản ánh mức độ gần cụm sáng, **không dùng như hiệu ứng lan tỏa nhân quả hay RDD**. Muốn chứng minh nhân quả cần có thiết kế can thiệp/ranh giới ngoại sinh. |
| G02 | P0 · **Chỉ mang tính mô tả** | Chuẩn hóa NTL thành `z`, tính trễ không gian `Wz`, và chú thích rõ `spatial_ar1_persistence` là tương quan cùng năm `Corr(z, Wz)`. | Chỉ đo mức độ tương quan không gian cắt ngang, chưa phải hệ số tự hồi quy không gian SAR hay kiểm định nghiệm đơn vị. |
| G03 | P1 · **Chỉ mang tính mô tả** | Áp ngưỡng bức xạ cố định 5/15/40 với nhãn mô tả cường độ sáng để phân nhóm đồng nhất khi chưa có nhãn kinh tế. | Chỉ là dải cường độ bức xạ. Muốn gắn nhãn loại hình kinh tế hay sử dụng đất cần đối chiếu dữ liệu quy hoạch/kinh tế địa phương. |
| G04 | P1 · **Cần thêm dữ liệu ngoài** | Tính tiềm năng ánh sáng `SOL_j × exp(-tau × d_ij)` trừ kỳ vọng hoán vị; đã thử độ nhạy tham số trên Bảo An 2020 và thử cấu trúc trên bề mặt việc làm mô phỏng. | Đo **tiềm năng ánh sáng**, chưa đo chi phí đi lại hay tiếp cận thị trường thực. Cần số liệu việc làm, dân số và mạng lưới giao thông độc lập để kiểm chứng ý nghĩa kinh tế. |
| G05 | P1 · **Cần thêm dữ liệu ngoài** | Chọn tâm từ cụm HH lớn nhất, hồi quy WLS `log1p(NTL)` theo khoảng cách tâm; đã đo độ sai lệch tâm khi có nguồn sáng nhiễu (mô phỏng) và khi đổi cách chọn tâm (Bảo An 2020). | $R^2$ nội mẫu cao chỉ phản ánh độ khớp của đường dốc ánh sáng. Cần tọa độ CBD hoặc trung tâm việc làm độc lập (khớp năm) để đánh giá độ đúng kinh tế. |
| G06 | P1 · **Chỉ mang tính mô tả** (suy luận có điều kiện) | Tính hệ số Hill và KS ở đuôi 5/10/15/20%, chạy 399 lần bootstrap cố định ngưỡng `u, k`, và so AICc với đuôi mũ và lognormal cắt tại Bảo An 2020. | Kết quả hiện tại là tham chiếu iid giữ nguyên ngưỡng `u`. Muốn khẳng định quy luật Pareto không gian cần mô phỏng null có phụ thuộc không gian và tái chọn ngưỡng ở mỗi lần lặp. |
| G07 | P1 · **Chỉ mang tính mô tả** | Giao diện và sổ tay ghi rõ `signed_dist_hh_km` là khoảng cách giữa **tâm các ô** với nhóm đối lập. | Đây là khoảng cách tâm ô, không phải khoảng cách tới đường biên đa giác cụm HH. Nếu bài toán cần khoảng cách biên hình học, phải tính trực tiếp từ đường bao đa giác. |
| G08 | P1 · **Đã xác nhận (mã & toán học)** | Chặn năm ngược (`year_t0 < year_t1`) ở cả hàm lõi và giao diện, có kiểm thử tự động từ chối năm trùng hoặc đảo ngược. | Bảo đảm thứ tự thời gian cho so sánh hai kỳ; diễn biến các năm nằm giữa hai mốc cần dữ liệu chuỗi năm đầy đủ hơn. |
| G09 | P1 · **Đã xác nhận (mã) / Cần thêm dữ liệu ngoài (dài hạn)** | Chặn chỉ số Shorrocks `(4 - trace(P))/3` trả về `NaN` nếu một phân vị khởi đầu không có ô nào (hoặc có dưới 12 ô đủ điều kiện). | Bảng chuyển tiếp 2 năm mới mô tả dịch chuyển ngắn hạn; chưa chứng minh tính dừng Markov dài hạn (cần panel nhiều năm liên tiếp). |
| G10 | P1 · **Cần thêm dữ liệu ngoài** | Tách biệt `dq_mean_valid_months` (số tháng hợp lệ) khỏi tổng lượt quan sát `cf_cvg_total` tùy chọn và thêm sàng lọc chất lượng A02 theo `grid_id`. | Dữ liệu Bảo An/Kỳ Môn có đủ quan sát nên chưa thử nghiệm được trường hợp mất dữ liệu thật. Cần một cảnh VIIRS thực tế bị mây che thiếu quan sát kèm bảng `cf_cvg` độc lập. |
| G11 | P1 · **Cần thêm dữ liệu ngoài** | Sàng lọc phạm vi tự động từ chối vùng cực/qua đường đổi ngày không phù hợp một múi UTM và cảnh báo vùng rộng. | Đã đo sai lệch diện tích UTM tại Bảo An (0,13%) và Kỳ Môn (0,07%). Ở vùng quá rộng hoặc cực đoan cần kiểm chuẩn lại bằng khoảng cách/diện tích trắc địa. |
| G12 | P2 · **Đã xác nhận (mã & ngữ nghĩa)** | Tách cờ kết luận suy luận (`resid_moran_inference_performed`) khỏi cờ mô tả (`descriptive_high_I`, `I > 0.3`) khi lưới quá lớn bỏ qua hoán vị. | Khi không chạy hoán vị, chỉ đọc Moran phần dư như số liệu mô tả mức độ tự tương quan. |
| G13 | P2 · **Chỉ mang tính mô tả** (cảnh báo lệch năm) | Giao diện tự cảnh báo và xuất độ lệch năm `GHSL - VIIRS` khi epoch 5 năm của GHSL không trùng với năm NTL. | Khi hai nguồn lệch năm, phép đối chiếu chỉ mang tính tham khảo bối cảnh; cần chọn năm NTL trùng epoch GHSL nếu muốn đối chiếu đồng thời. |
| G14 | P2 · **Chỉ mang tính mô tả** | Các ngưỡng Jaccard 0,70/0,50 và độ dịch chuyển được giữ như quy ước thực hành, hiển thị cảnh báo thận trọng trên giao diện thay vì đánh dấu đạt tuyệt đối. | Đây là thước đo thực nghiệm để nhận diện độ nhạy đặc tả, không phải ngưỡng kiểm định giả thuyết thống kê. |
| G15 | P2 · **Đã xác nhận (mã & ngữ nghĩa)** | Xác nhận `moran_I_lit` là trung bình Local Moran I trên ô được kiểm định, tách biệt hoàn toàn với Global Moran I toàn vùng. | Không đồng nhất hai khái niệm này khi viết báo cáo. |
| G16 | **Đã xác nhận (nhận dạng nguồn)** | Khớp ID sản phẩm NOAA `VCMSLCFG` giữa mã `GEE_DATASET`, tài liệu bằng chứng và kiểm thử tự động. | Đảm bảo đúng phiên bản sản phẩm vệ tinh; chỉ cần đối chiếu lại nếu nâng cấp mã tập dữ liệu GEE. |
| G17 | P1 · **Cần thêm dữ liệu ngoài** | Mô phỏng lưới 64 ô với trường Gaussian (400 lần lặp) và Local Moran (24 lần lặp, 999 hoán vị) so sánh raw, BH và BY; giao diện đã bổ sung cảnh báo giới hạn của BH trên dữ liệu không gian. | Kết quả hiện có chứng minh hành vi của BH/BY trên giả thuyết mô phỏng, chưa bảo đảm tỷ lệ phát hiện sai (FDR) thực tế ngoài thực địa khi chưa hiệu chuẩn giả thuyết không có phụ thuộc không gian. |
| G18 | P1 · **Cần thêm dữ liệu ngoài** | Mô phỏng lưới 144 ô (106 ô dương, 28 ô số 0 thực đo, 10 ô thiếu bị điền 0) và xây dựng trình kiểm tra thực địa từ chối các cảnh đủ quan sát. | Đã chứng minh độ nhạy trên mô phỏng và cơ chế cắt số âm tại Kỳ Môn 2016; vẫn cần một cảnh vệ tinh thật có ô `no_observation` để đo tác động thực tế. |

**Điểm sửa nổi bật của G09 (Shorrocks index).** Trước đây, công thức `(4 - trace(P)) / 3` vẫn chạy khi một phân vị ban đầu không có ô nào (hàng toàn số 0 trong ma trận chuyển tiếp). Trên một lưới thử nghiệm có 8 ô bằng 0 và 8 ô sáng đều nhau giữ nguyên qua hai kỳ, công thức cũ trả về `0,6667` dù không có ô nào chuyển nhóm. Hàm hiện tại trả về `NaN` kèm trạng thái `undefined_empty_initial_quartile` khi thiếu bất kỳ phân vị khởi đầu nào (hoặc có dưới 12 ô đủ điều kiện), trong khi giao diện vẫn giữ bảng 4×4 kèm ghi chú rõ ràng.

### Tóm tắt kết quả rà soát G01-G18

- **Các tính năng bảo vệ đã đưa vào mã nguồn:** Tách lượt quan sát `cf_cvg_total` khỏi số tháng hợp lệ (`G10`), bổ sung sàng lọc chất lượng A02 và trình kiểm tra cảnh thiếu dữ liệu (`G10/G18`), tách ngưỡng mô tả của Moran phần dư (`G12`), cảnh báo lệch mốc GHSL-VIIRS (`G13`) và cảnh báo giới hạn FDR (`G17`). Tất cả đều là lớp kiểm tra bổ sung, không làm thay đổi công thức NTL, LISA, Gini cũ hay kết quả V11 đã lưu.
- **Quy trình khi có cảnh thực thiếu quan sát (`G10/G18`):** (1) Lưu CSV A02 và GeoJSON ô lưới của cùng địa bàn-năm; (2) Dùng [script Earth Engine](g10_independent_support_gee.js) trích xuất độc lập `ref_observed_fraction`, `ref_mean_valid_months`, `ref_cf_cvg_total`; (3) Chạy `python validation/g10_reference_zonal.py --source-raster SOURCE.tif --grid-geojson CELLS.geojson --year YEAR --trusted-gee-export --out REFERENCE.csv` ([mã nguồn](g10_reference_zonal.py)); (4) Chạy `python validation/g10_g18_field_audit.py --input REAL_A02_CELLS.csv --out-dir OUTPUT_DIR --independent-reference REFERENCE.csv` ([mã nguồn](g10_g18_field_audit.py)).
- **Điểm dừng hợp lệ khi công bố kết quả:** Luôn ghi rõ phiên bản dữ liệu VIIRS, vùng-năm, trạng thái hỗ trợ A02, hệ tọa độ/cỡ lưới, quy tắc xử lý ô 0, số hoán vị và phép biến đổi đã dùng, đồng thời giữ ngôn ngữ ở mức độ mà bằng chứng hỗ trợ (mô tả hay suy luận).

### G04: Tiềm năng NTL theo khoảng cách, thử cấu trúc và độ nhạy thực tế

**Chỉ số được tính.** Ứng dụng chỉ sử dụng bức xạ VIIRS đã lưu, diện tích ô và tọa độ phẳng để tính $P_i=\sum_{j\ne i}w_{ij}\mathrm{SOL}_j$ và phần trừ kỳ vọng hoán vị $`\widetilde{P}_i = P_i - \overline{\mathrm{SOL}}_{core}\sum_{j \ne i} w_{ij}`$ với $w_{ij}=\exp(-\tau d_{ij})$ (mặc định $\tau=0,5\text{ km}^{-1}$, bán kính 5 ô = 2,5 km). Ứng dụng **không** nạp dữ liệu việc làm, dân số hay chi phí giao thông vào công thức này; dữ liệu việc làm mô phỏng trong script kiểm chứng chỉ dùng để thử độ nhạy khái niệm.

**Kết quả thử nghiệm cấu trúc (lưới mô phỏng 335 ô).** Khi chủ động gắn ánh sáng tỷ lệ với bề mặt việc làm mô phỏng (có nhiễu), hệ số tương quan hạng Spearman giữa tiềm năng NTL trừ kỳ vọng và tiềm năng việc làm đạt **0,9361**. Khi thêm một nguồn sáng mạnh không liên quan đến việc làm, tương quan giảm còn **0,4393**; và khi xáo trộn ngẫu nhiên vị trí ánh sáng (một lần chạy đối chứng), tương quan là **-0,2513**.

![Hình G04.1: Độ nhạy của tiềm năng NTL trừ kỳ vọng trước bề mặt việc làm mô phỏng.](figures/g04_construct.svg)

*Hình G04.1. Độ nhạy của tiềm năng NTL trừ kỳ vọng trước bề mặt việc làm mô phỏng. [Nguồn bằng chứng](evidence/g04_ntl_potential/summary.json).*

**Độ nhạy tham số trên dữ liệu thực Bảo An (2020, 500 m, 6.186 ô lõi đủ điều kiện từ 7.148 ô).** Thay đổi bán kính (3, 5, 8 bước ô = 1,5; 2,5; 4,0 km) và hệ số suy giảm $\tau\in\{0,25; 0,5; 1,0\}\text{ km}^{-1}$ cho thấy thứ hạng chung rất ổn định, nhưng tập 10% ô đứng đầu thay đổi đáng kể theo bán kính:

| Bán kính (bước ô) | Cự ly tối đa | Khoảng Spearman qua các $\tau$ | Khoảng Jaccard top 10% qua các $\tau$ |
| --- | --- | --- | --- |
| 3 | 1,5 km | 0,9855 đến 0,9891 | 0,7813 đến 0,8152 |
| 5 | 2,5 km | 0,9984 đến 1,0000 | 0,9344 đến 1,0000 |
| 8 | 4,0 km | 0,9733 đến 0,9985 | 0,7839 đến 0,9527 |

Ở cấu hình mặc định, tiềm năng thô có tương quan hạng **0,4085** với thành phần kỳ vọng hình học, giảm còn **0,1758** sau khi trừ kỳ vọng (50,73% ô đủ điều kiện mang giá trị âm, nghĩa là thấp hơn kỳ vọng hoán vị chứ không phải thất nghiệp hay tiếp cận âm).

![Hình G04.2: Độ nhạy Jaccard nhóm 10% cao nhất theo bán kính và độ suy giảm trên NTL Bảo An 2020.](figures/g04_kernel.svg)

*Hình G04.2. Độ nhạy Jaccard nhóm 10% cao nhất theo bán kính và độ suy giảm trên NTL Bảo An 2020. [Nguồn bằng chứng](evidence/g04_ntl_potential/summary.json).*

**Tệp tái lập:** [g04_ntl_potential_experiment.py](g04_ntl_potential_experiment.py) cùng toàn bộ 5 tệp đầu ra trong `validation/evidence/g04_ntl_potential/` (đối chiếu khớp từng byte trên CI). Để dùng chỉ số này như thước đo tiếp cận thị trường kinh tế thực sự, cần đối chiếu với dữ liệu việc làm, thu nhập và chi phí đi lại độc lập (xem Donaldson & Hornbeck, 2016; Borusyak & Hull, 2023).

### G06: Kiểm định đuôi Pareto và bootstrap có điều kiện

**Cách thức kiểm tra.** App ước lượng số mũ Hill trên 10% ô lõi sáng nhất và báo p-value KS tiệm cận từ `ntl.lisa_diagnostics.ks_pareto`. Thí nghiệm G06 bổ sung kiểm tra 4 mức cắt đuôi (5%, 10%, 15%, 20%), thực hiện **399 lần bootstrap tham số có ước lượng lại $\alpha$ trong từng mẫu lặp** (giữ nguyên ngưỡng `u` và `k`, p-value nhỏ nhất là **0,0025**), đồng thời so AICc có điều kiện với phân phối mũ và lognormal bị cắt tại cùng ngưỡng `u`.

**Kiểm chứng trên 3 phân phối mô phỏng chuẩn (5.000 quan sát độc lập mỗi loại):**
- Pareto thật ($\alpha = 2,5$): bootstrap KS p-value từ **0,4050 đến 0,8075**; AICc chọn đúng Pareto ở 3/4 mức cắt đuôi.
- Lognormal: p-value từ **0,0025 đến 0,0850**; AICc chọn đúng lognormal bị cắt ở 4/4 mức cắt.
- Mũ dịch chuyển: p-value từ **0,0025 đến 0,0500**; AICc chọn đúng phân phối mũ ở 3/4 mức cắt.

**Kết quả trên NTL Bảo An 2020 (6.186 ô lõi dương từ 7.148 ô):**

| Tỷ lệ đuôi dương | Số ô đuôi `k` | Số mũ Hill | KS p-value tiệm cận cũ | KS p-value bootstrap ước lượng lại | AICc có điều kiện tốt nhất |
| --- | ---: | ---: | ---: | ---: | --- |
| Top 5% | 309 | 5,6726 | 0,00665 | 0,0025 | Pareto |
| Top 10% (mặc định) | 618 | 5,5904 | 0,09511 | 0,0225 | Pareto |
| Top 15% | 927 | 4,6953 | 0,000009 | 0,0025 | Lognormal bị cắt |
| Top 20% | 1.237 | 4,0730 | < 0,000001 | 0,0025 | Lognormal bị cắt |

Ở mức cắt mặc định 10%, p-value tiệm cận cũ (0,09511) không bác bỏ Pareto, nhưng khi ước lượng lại $\alpha$ trong bootstrap thì p-value giảm còn **0,0225** (dưới 0,05). Điều này cho thấy công thức tiệm cận cũ quá lạc quan; đồng thời giao diện đã bỏ nhãn thành công màu xanh cho `power_law_ok`.

![Hình G06.1: p-value bootstrap Pareto ước lượng lại $\alpha$ theo bốn tỷ lệ đuôi cố định; đường đứt nét là mức 0,05.](figures/g06_pareto.svg)

*Hình G06.1. p-value bootstrap Pareto ước lượng lại $\alpha$ theo bốn tỷ lệ đuôi cố định; đường đứt nét là mức 0,05. [Nguồn bằng chứng](evidence/g06_pareto_tail/summary.json).*

![Hình G06.2: Hàm sống log-log của 618 ô sáng nhất Bảo An 2020 và đường Pareto khớp tại mức cắt 10%.](figures/g06_ccdf.svg)

*Hình G06.2. Hàm sống log-log của 618 ô sáng nhất Bảo An 2020 và đường Pareto khớp tại mức cắt 10%. [Nguồn bằng chứng](evidence/g06_pareto_tail/baoan_tail_observations.csv).*

**Tệp tái lập & bước tiếp theo:** [g06_pareto_tail_experiment.py](g06_pareto_tail_experiment.py) và 5 tệp trong `validation/evidence/g06_pareto_tail/`. Để kiểm định chặt chẽ hơn trên dữ liệu thực, cần áp dụng quy trình chọn lại ngưỡng `u` trong từng lần mô phỏng có phụ thuộc không gian (theo Clauset, Shalizi & Newman, 2009).

### G05: Độ nhạy theo tâm chọn từ NTL và độ dốc đô thị

**Mục tiêu.** Các chỉ số `urban_gradient_decay` và `monocentric_r2` lấy tâm từ cụm HH lớn nhất (hoặc ô sáng nhất) rồi hồi quy $\log(1+\mathrm{NTL}_i)$ lên khoảng cách tới chính tâm đó. Thí nghiệm G05 kiểm tra độ nhạy của phương pháp này khi có nguồn sáng nhiễu hoặc khi thay đổi định nghĩa tâm.

**Phần A (mô phỏng lưới 25 × 25 ô có tâm gốc biết trước):**

| Bề mặt NTL mô phỏng | Độ lệch tâm chọn từ tâm gốc | $R^2$ tại tâm gốc | $R^2$ tại tâm LISA | Độ dốc $\gamma$ tại tâm LISA (km⁻¹) |
| --- | ---: | ---: | ---: | ---: |
| Không có nguồn nhiễu | 0,025 km | 0,874 | 0,874 | 0,3752 |
| Thêm nguồn sáng nhiễu (biên độ 60) | 0,090 km | 0,533 | 0,541 | 0,3067 |
| Thêm nguồn sáng nhiễu mạnh (biên độ 170) | 6,335 km | 0,304 | 0,128 | 0,1059 |

Khi nguồn sáng nhiễu lấn át tâm gốc, tâm LISA bị kéo lệch 6,335 km và độ dốc giảm từ 0,2579 xuống 0,1059 km⁻¹ (kèm 960 lần chạy lặp của 3 quy tắc chọn tâm nhanh lưu trong `synthetic_replications.csv`).

![Hình G05.1: Sai lệch vị trí tâm chọn so với tâm gốc khi cường độ nguồn sáng nhiễu thay đổi.](figures/g05_center.svg)

*Hình G05.1. Sai lệch vị trí tâm chọn so với tâm gốc khi cường độ nguồn sáng nhiễu thay đổi. [Nguồn bằng chứng](evidence/g05_ntl_center/summary.json).*

**Phần B (Bảo An 2020, 6.186 ô lõi, khôi phục tâm LISA cũ với sai số trung vị 0,254 m):**

| Quy tắc chọn tâm Bảo An 2020 | Khoảng cách tới tâm LISA cũ | Độ dốc $\gamma$ (km⁻¹) | $R^2$ nội mẫu |
| --- | ---: | ---: | ---: |
| Tâm LISA đã chọn trước đây | 0 km | 0,02601 | 0,37988 |
| Trọng tâm hình học theo diện tích | 33,000 km | 0,02736 | 0,10613 |
| Tâm theo trọng số NTL | 22,833 km | 0,04070 | 0,34348 |
| Ô NTL sáng nhất | 9,326 km | 0,02677 | 0,37505 |

Mức chênh $R^2$ lên tới 0,274 giữa các cách chọn tâm cho thấy `monocentric_r2` phản ánh hình học phân bố ánh sáng quanh tâm được chọn, không phải phép kiểm xác nhận CBD kinh tế hay cấu trúc đô thị đơn tâm.

![Hình G05.2: Độ phù hợp gradient trên NTL Bảo An 2020 theo các cách chọn tâm khác nhau.](figures/g05_gradient.svg)

*Hình G05.2. Độ phù hợp gradient trên NTL Bảo An 2020 theo các cách chọn tâm khác nhau. [Nguồn bằng chứng](evidence/g05_ntl_center/summary.json).*

**Tệp tái lập & bước tiếp theo:** [g05_ntl_center_experiment.py](g05_ntl_center_experiment.py) và 6 tệp trong `validation/evidence/g05_ntl_center/`. Cần đối chiếu với tọa độ CBD hoặc trung tâm việc làm được xác minh độc lập vào khoảng năm 2020 để đánh giá sai lệch theo nghĩa kinh tế.

### Kiểm chứng G17 dưới phụ thuộc không gian

Thí nghiệm G17 tách biệt hai bài toán: (A) đo tỷ lệ phát hiện sai (FDR) thực nghiệm và lực kiểm định của BH/BY khi p-value hợp lệ nhưng các ô có phụ thuộc không gian; (B) chạy trực tiếp `local_moran` và `bh_reject` của app trên trường lognormal có tương quan.

**Phần A (lưới 8×8, $\rho\in\{0; 0,5; 0,8; -0,5\}$, 400 lần lặp/cấu hình, $\alpha=0,05$, chèn tín hiệu +2,75 SD tại 9 ô trung tâm):**

| Chỉ tiêu qua 8 cấu hình không gian | BH | BY |
| --- | ---: | ---: |
| FDR thực nghiệm khi toàn bộ 64 ô là H₀ | 0,0475 đến 0,0575 | 0,0075 đến 0,0175 |
| FDR thực nghiệm khi có cụm 9 ô tín hiệu | 0,0353 đến 0,0483 | 0,0087 đến 0,0164 |
| Lực phát hiện cụm 9 ô | 0,4222 đến 0,4467 | 0,2194 đến 0,2544 |

**Phần B (chạy hàm LISA thật, 999 hoán vị có điều kiện, 24 lần lặp/cấu hình):** Khi $\rho=0$ (độc lập), cả BH và BY đều không bác bỏ ô nào trong 24/24 lần. Khi $\rho=0,8$, BH bác bỏ ít nhất 1 ô ở 16/24 lượt Queen và 1/24 lượt Rook (do nền tương quan cao tự tạo liên kết cục bộ thật chứ không mặc nhiên là lỗi dương tính giả), còn BY không bác bỏ ô nào vì p-value nhỏ nhất bị chặn ở `2/(999+1) = 0,002` (với 64 ô, BY chỉ có thể bác bỏ từ hạng 13 trở lên).

![Hình G17.1: FDR thực nghiệm của BH và BY trên các cấu hình Gaussian toàn-null.](figures/g17_fdr.svg)

*Hình G17.1. FDR thực nghiệm của BH và BY trên các cấu hình Gaussian toàn-null. [Nguồn bằng chứng](evidence/g17_spatial_fdr/summary.json).*

![Hình G17.2: Lực phát hiện cụm 9 ô tín hiệu của BH và BY kèm khoảng bất định Monte Carlo.](figures/g17_power.svg)

*Hình G17.2. Lực phát hiện cụm 9 ô tín hiệu của BH và BY kèm khoảng bất định Monte Carlo. [Nguồn bằng chứng](evidence/g17_spatial_fdr/summary.json).*

#### G17: Đối chiếu giả thuyết không từ pixel nguồn độc lập (64 ô lõi Bảo An, 102 pixel)

Dùng 999 trường tham chiếu và 400 trường thử từ các pixel Gaussian độc lập (seed 171723) chiếu qua trọng số giao pixel-ô thực tế:

| Chỉ tiêu (400 trường thử, 25.600 kiểm định ô) | Hoán vị cấp ô | Tham chiếu từ pixel nguồn |
| --- | ---: | ---: |
| Tỷ lệ p ≤ 0,05 | 10,5547% | 5,1836% |
| Raw: số lượt có ≥ 1 ô bác bỏ | 394 | 385 |
| BH: số lượt có ≥ 1 ô bác bỏ | 21 (5,25%) | 2 (0,5%) |
| BY: số lượt có ≥ 1 ô bác bỏ | 0 | 0 |

![Hình G17.3: Tần suất bác bỏ dưới giả thuyết không từ pixel nguồn độc lập so với hoán vị cấp ô.](figures/g17_source_null.svg)

*Hình G17.3. Tần suất bác bỏ dưới giả thuyết không từ pixel nguồn độc lập so với hoán vị cấp ô. [Nguồn bằng chứng](evidence/g20_g23_g17_raster_summary.json).*

**Tệp tái lập & bước tiếp theo:** [g17_spatial_fdr_experiment.py](g17_spatial_fdr_experiment.py) (`validation/evidence/g17_spatial_fdr/`) và [g17_source_support_null.py](g17_source_support_null.py) (`validation/evidence/g20_g23_g17_raster_summary.json`). Cần hiệu chuẩn mô hình giả thuyết không phù hợp với phụ thuộc không gian thực địa trước khi phát biểu bảo đảm FDR danh nghĩa trên dữ liệu thật.

### Bằng chứng mô phỏng G18 (độ nhạy chính sách số 0 và thiếu dữ liệu)

Trên lưới mô phỏng 12×12 (106 ô dương, 28 ô số 0 thực đo và 10 ô thiếu quan sát bị điền 0 theo mặc định cũ; Queen, 999 hoán vị, seed 42, BH-FDR $\alpha=0,05$):

| Chính sách tập mẫu | Số ô kiểm định | Số ô HH | Số ô LL |
| --- | ---: | ---: | ---: |
| Chỉ giữ ô NTL dương có quan sát | 106 | 22 | 21 |
| Giữ thêm 28 ô số 0 thực đo | 134 | 21 | 17 |
| Giữ cả 10 ô thiếu bị điền 0 | 144 | 18 | 13 |

Đưa 28 ô số 0 thực đo vào làm đổi nhãn 50/134 ô (gồm 28 ô `DARK` trước đó) và 45/134 số lượng láng giềng; gộp nhầm 10 ô thiếu dữ liệu vào làm đổi nhãn 9/134 ô có quan sát và 112/134 p-value. Song song đó, kiểm tra thực tế tại Kỳ Môn 2016 xác nhận 49/49 ô số 0 của app đều có hỗ trợ quan sát đầy đủ và bắt nguồn từ trung vị radiance âm bị cắt về 0 (47/47 ô nằm trong vùng phủ nguồn khớp hoàn toàn).

![Hình G18.1: Số ô HH và LL thay đổi theo ba chính sách xử lý số 0 và dữ liệu thiếu trên lưới mô phỏng 12 × 12.](figures/g18_support.svg)

*Hình G18.1. Số ô HH và LL thay đổi theo ba chính sách xử lý số 0 và dữ liệu thiếu trên lưới mô phỏng 12 × 12. [Nguồn bằng chứng](evidence/g18_zero_support/summary.json).*

**Tệp tái lập:** [g18_zero_support_experiment.py](g18_zero_support_experiment.py) và `validation/evidence/g18_zero_support/`.

#### G10/G18: Kiểm tra hỗ trợ quan sát trên 5 bộ CSV thực tế đã xuất

| Địa bàn và năm | Số bản ghi CSV | Tỷ lệ báo cáo đủ quan sát |
| --- | ---: | ---: |
| Kỳ Môn 2014 | 9.143 | 100% |
| Kỳ Môn 2016 | 9.143 | 100% |
| Kỳ Môn 2020 | 9.143 | 100% |
| Bảo An 2020 | 7.148 | 100% |
| Thượng Hải 2020 | 886 | 100% |
| Tổng | 35.463 | 100% |

Tất cả 8.909 pixel hữu hạn Bảo An và 12.202 pixel hữu hạn Kỳ Môn 2016 đều có `cf_cvg > 0`. Việc toàn bộ 5 mẫu đã xuất đều có đủ quan sát cho thấy cần tìm thêm một địa bàn bị thiếu dữ liệu thật (mây che kéo dài) để kiểm nghiệm trường hợp `no_observation` ngoài thực tế.

![Hình G10/G18.2: Toàn bộ 35.463 bản ghi ở năm tập CSV thực tế đều báo hỗ trợ quan sát đầy đủ.](figures/g10_support.svg)

*Hình G10/G18.2. Toàn bộ 35.463 bản ghi ở năm tập CSV thực tế đều báo hỗ trợ quan sát đầy đủ. [Nguồn bằng chứng](evidence/g19_g29_independent_audit.json).*

### G19: Ảnh hưởng của dữ liệu thiếu và zero-fill lên thống kê NTL

Vì `median.unmask(0.0)` và `fillna(0.0)` biến ô thiếu quan sát thành 0 trong mảng giá trị chính, phép thử minh họa trên 4 ô bằng diện tích (ô thứ 3 thiếu quan sát) cho thấy chỉ riêng việc điền 0 đã làm thay đổi đáng kể cả trung bình lẫn Gini:

| Chính sách | Số ô | NTL trung bình | Gini |
| --- | ---: | ---: | ---: |
| Điền 0 vào ô thiếu (`[10, 20, 0, 30]`) | 4 | 15 | 0,416666667 |
| Chỉ tính trên ô có quan sát (`[10, 20, 30]`) | 3 | 20 | 0,222222222 |

![Hình G19.1: So sánh trung bình và Gini khi điền 0 vào ô thiếu so với chỉ giữ ô có quan sát.](figures/g19_missing.svg)

*Hình G19.1. So sánh trung bình và Gini khi điền 0 vào ô thiếu so với chỉ giữ ô có quan sát. [Nguồn bằng chứng](evidence/g19_g29_independent_audit.json).*

**Tệp lưu trữ:** [g19_g29_independent_audit.mjs](g19_g29_independent_audit.mjs), [g19_g29_independent_audit.json](evidence/g19_g29_independent_audit.json). Cần bổ sung một cảnh VIIRS thực tế bị thiếu quan sát để đo mức độ chênh lệch giữa hai chính sách cho toàn bộ chỉ số SOL, Gini và LISA.

### G20: Tính toàn vẹn của lưới pixel khi ghép tile VIIRS

Cắt raster Bảo An 2020 (109 × 217 pixel) thành 4 cửa sổ con theo đúng hệ affine gốc rồi ghép lại bằng `rasterio.merge(method='first')` cho kết quả **trùng khớp 100%** (0 sai khác trên toàn bộ 8.909 pixel hữu hạn, affine transform và mặt nạ NaN giống hệt nhau).

| Đại lượng so sánh | Kết quả |
| --- | --- |
| Kích thước mosaic (hàng × cột) | 109 × 217 |
| Affine transform và mask hữu hạn | Trùng khớp |
| Pixel hữu hạn được so | 8.909 |
| Sai khác tuyệt đối lớn nhất | 0 |
| Số pixel sai khác sau đồng nhất NaN | 0 |

![Hình G20.1: Sơ đồ kiểm tra ghép bốn tile offline đã căn chỉnh cùng hệ lưới gốc.](figures/g20_tiles.svg)

*Hình G20.1. Sơ đồ kiểm tra ghép bốn tile offline đã căn chỉnh cùng hệ lưới gốc. [Nguồn bằng chứng](evidence/g20_g23_g17_raster_summary.json).*

**Tệp lưu trữ & bước tiếp theo:** [g20_g23_raster_audit.py](g20_g23_raster_audit.py), [g20_g23_g17_raster_summary.json](evidence/g20_g23_g17_raster_summary.json). Bước ghép nội bộ đã xác minh; để kiểm tra trọn vẹn khi tải nhiều mảnh trực tiếp từ Earth Engine, cần đối chiếu bản tải 1 mảnh với bản tải nhiều mảnh qua mạng trên cùng AOI, năm và affine transform gốc (xem [hướng dẫn export của Earth Engine](https://developers.google.com/earth-engine/guides/exporting_images)).

### G26: Hỗ trợ quan sát chung trong phân tích không gian và thời gian

Nếu một ô thiếu dữ liệu ở năm `t0` bị điền 0 rồi có ánh sáng ở năm `t1`, tỷ lệ gia nhập (`extensive_entry`) sẽ bị tính khống. Trên ví dụ `t0=[10,0,0,5]` -> `t1=[10,8,0,5]` (ô thứ 2 thiếu ở `t0`), điền 0 cho tỷ lệ entry **50%** (1/2) thay vì **0%** (0/1) khi chỉ xét tập ô có quan sát ở cả hai kỳ. Đối chiếu trên Kỳ Môn qua ba cặp năm 2014, 2016, 2020 xác nhận toàn bộ 9.143 `grid_id` đều khớp tọa độ tâm, diện tích xuất và có đủ hỗ trợ quan sát:

| Cặp năm Kỳ Môn | ID khớp | Tâm và diện tích xuất khớp | Dương sang zero CSV | Zero CSV sang dương |
| --- | ---: | ---: | ---: | ---: |
| 2014-2016 | 9.143 | 9.143 | 56 | 0 |
| 2014-2020 | 9.143 | 9.143 | 0 | 0 |
| 2016-2020 | 9.143 | 9.143 | 0 | 56 |

![Hình G26.1: Đối chiếu tỷ lệ chuyển từ tối sang sáng khi điền 0 so với khi chỉ giữ ô có quan sát ở cả hai kỳ.](figures/g26_temporal.svg)

*Hình G26.1. Đối chiếu tỷ lệ chuyển từ tối sang sáng khi điền 0 so với khi chỉ giữ ô có quan sát ở cả hai kỳ. [Nguồn bằng chứng](evidence/g19_g29_independent_audit.json).*

**Tệp lưu trữ:** [g19_g29_independent_audit.mjs](g19_g29_independent_audit.mjs), [g19_g29_independent_audit.json](evidence/g19_g29_independent_audit.json). Cần thêm một cặp năm thực tế có ô thiếu quan sát ở ít nhất một kỳ để kiểm chứng lọc tập hỗ trợ chung.

### G11: Độ chính xác diện tích UTM so với diện tích ellipsoid

So sánh diện tích phẳng trong múi UTM khai báo với diện tích trắc địa trên ellipsoid WGS84 (`pyproj.Geod`) cho từng đa giác đã xuất:

| Địa bàn | Số ô | Sai lệch tương đối trung bình | Sai lệch tương đối lớn nhất |
| --- | ---: | ---: | ---: |
| Bảo An | 7.148 | 0,13057% | 0,19250% |
| Kỳ Môn | 9.143 | 0,07141% | 0,07907% |

![Hình G11.1: Sai khác tương đối trung bình và cực đại giữa diện tích UTM và diện tích ellipsoid trên hai bộ đa giác xuất.](figures/g11_area.svg)

*Hình G11.1. Sai khác tương đối trung bình và cực đại giữa diện tích UTM và diện tích ellipsoid trên hai bộ đa giác xuất. [Nguồn bằng chứng](evidence/g20_g23_g17_raster_summary.json).*

**Tệp lưu trữ:** [g20_g23_raster_audit.py](g20_g23_raster_audit.py), [g20_g23_g17_raster_summary.json](evidence/g20_g23_g17_raster_summary.json). Sai số diện tích tại các vùng vĩ độ trung bình là rất nhỏ (~0,1%); các vùng quá rộng, vùng cực hoặc qua đường đổi ngày cần kiểm tra lại bằng chuẩn trắc địa.

### G21: Trung bình raster theo diện tích góc và diện tích vật lý

Trong hệ tọa độ độ (`EPSG:4326`), tỷ lệ phủ hình học tính theo diện tích góc có thể lệch nhẹ so với trọng số theo diện tích vật lý thực trên ellipsoid. Kết quả đối chiếu trực tiếp cho thấy chênh lệch giữa hai cách tính là cực nhỏ:

| Chỉ tiêu | Bảo An 2020 | Kỳ Môn 2016 |
| --- | ---: | ---: |
| Ô có kết quả hữu hạn để so | 7.147 | 9.143 |
| Ô có hỗ trợ hình học ≥ 0,999 | 7.103 | 9.117 |
| Sai khác tuyệt đối trung bình | 0,000009862 | 0,000000114 |
| Phân vị sai khác 95% | 0,000034017 | 0,000000225 |
| Sai khác lớn nhất | 0,000299313 | 0,000018815 |
| Spearman rho | 0,9999999998 | 0,9999999993 |
| SOL dùng mean diện tích góc | 34.196,306051 | 115,380656 |
| SOL dùng mean diện tích vật lý | 34.196,307125 | 115,380622 |

![Hình G21.1: Sai khác tuyệt đối trung bình giữa trọng số diện tích giao góc và diện tích vật lý (đơn vị phần triệu radiance).](figures/g21_weighting.svg)

*Hình G21.1. Sai khác tuyệt đối trung bình giữa trọng số diện tích giao góc và diện tích vật lý (đơn vị phần triệu radiance). [Nguồn bằng chứng](evidence/g20_g23_g17_raster_summary.json).*

**Tệp lưu trữ:** [g20_g23_raster_audit.py](g20_g23_raster_audit.py), [g20_g23_g17_raster_summary.json](evidence/g20_g23_g17_raster_summary.json). Xem thêm tài liệu của [exactextract](https://isciences.github.io/exactextract/operations.html).

### G22/A07: Trích xuất trực tiếp, gộp ô và hiệu ứng phân vùng MAUP

Đối chiếu việc trích xuất trực tiếp raster Bảo An 2020 trên lưới UTM 1.000 m, 1.500 m và 2.000 m (gốc 0 và dịch nửa ô) với kết quả gộp từ ô 500 m theo diện tích hỗ trợ:

| Cạnh ô (m) | Dịch gốc (m) | Số ô | Ô có raster hữu hạn |
| --- | ---: | ---: | ---: |
| 1.000 | 0 | 1.921 | 1.920 |
| 1.000 | 500 | 1.912 | 1.912 |
| 1.500 | 0 | 913 | 913 |
| 1.500 | 750 | 902 | 902 |
| 2.000 | 0 | 539 | 539 |
| 2.000 | 1.000 | 540 | 540 |

| Cạnh ô tại gốc 0 | Sai khác trung bình (trực tiếp vs. gộp) | Sai khác lớn nhất |
| --- | ---: | ---: |
| 1.000 m | 0,000022939 | 0,000279087 |
| 1.500 m | 0,000049633 | 0,000540609 |
| 2.000 m | 0,000074602 | 0,000415689 |

Tổng SOL qua 6 cấu hình ổn định trong khoảng 34.196,307188 đến 34.196,307441. Tuy nhiên, cần lưu ý thước đo `coarse_covered_by_fine`: một block 2×2 chứa đúng 1 ô HH sẽ cho tỷ lệ block có giao bằng 100%, trong khi tỷ lệ diện tích HH thực tế chỉ là 25%.

![Hình G22.1: Sai khác giữa trích xuất trực tiếp và gộp theo diện tích hỗ trợ tại lưới cùng gốc (đơn vị phần triệu radiance).](figures/g22_maup.svg)

*Hình G22.1. Sai khác giữa trích xuất trực tiếp và gộp theo diện tích hỗ trợ tại lưới cùng gốc (đơn vị phần triệu radiance). [Nguồn bằng chứng](evidence/g20_g23_g17_raster_summary.json).*

![Hình G22.2: Minh họa sự khác nhau giữa tỷ lệ block lớn có giao bất kỳ với HH và tỷ lệ diện tích HH giao thực tế.](figures/g22_overlap.svg)

*Hình G22.2. Minh họa sự khác nhau giữa tỷ lệ block lớn có giao bất kỳ với HH và tỷ lệ diện tích HH giao thực tế. [Nguồn bằng chứng](evidence/g19_g29_independent_audit.json).*

**Tệp lưu trữ:** [g19_g29_independent_audit.mjs](g19_g29_independent_audit.mjs), [g20_g23_raster_audit.py](g20_g23_raster_audit.py). Phép so sánh LISA chạy trực tiếp trên từng lưới thô và đo Jaccard theo diện tích giao đa giác HH vẫn là hướng mở rộng hợp lý tiếp theo.

### G23: Phụ thuộc không gian do các ô phân tích dùng chung pixel

Vì một pixel VIIRS gốc (~463 m) thường cắt qua ranh giới của nhiều ô phân tích 500 m, các ô kề nhau tự nhiên chia sẻ thông tin nguồn ngay cả khi trường pixel gốc hoàn toàn độc lập. Thử nghiệm 400 trường nhiễu độc lập (seed 20261125) cho thấy:

| Cấu hình | Global Moran trung bình | Phân vị thực nghiệm 2,5% | Phân vị thực nghiệm 97,5% |
| --- | ---: | ---: | ---: |
| Lưới lý tưởng thẳng hàng | -0,001514 | -0,060801 | 0,056433 |
| Lưới lý tưởng dịch nửa pixel | 0,496455 | 0,441207 | 0,550105 |
| Hình học thực Bảo An (6.185 ô lõi) | 0,209232 | 0,190961 | 0,228331 |

Tại Bảo An, toàn bộ 23.900 cạnh Rook đều dùng chung ít nhất một pixel nguồn (tương quan kỳ vọng trung bình giữa hai ô kề nhau là **0,230268**, phân vị 95% là **0,415925**). Đây là lý do giao diện cảnh báo các ô lưới dưới 1.000 m không độc lập hoàn toàn về mặt đo lường.

![Hình G23.1: Global Moran trung bình và phân vị 2,5%–97,5% từ 400 trường mô phỏng pixel nguồn độc lập.](figures/g23_shared.svg)

*Hình G23.1. Global Moran trung bình và phân vị 2,5%–97,5% từ 400 trường mô phỏng pixel nguồn độc lập. [Nguồn bằng chứng](evidence/g20_g23_g17_raster_summary.json).*

![Hình G23.2: Sơ đồ giải thích nguyên nhân ô dịch gốc dùng chung pixel nguồn.](figures/g23_support_geometry.svg)

*Hình G23.2. Sơ đồ giải thích nguyên nhân ô dịch gốc dùng chung pixel nguồn. [Nguồn bằng chứng](evidence/g19_g29_independent_audit.json).*

**Tệp lưu trữ:** [g19_g29_independent_audit.mjs](g19_g29_independent_audit.mjs), [g20_g23_raster_audit.py](g20_g23_raster_audit.py).

### G24: Đối chiếu Global Moran và độ dốc Moran scatterplot

Độ dốc đường hồi quy trên đồ thị Moran scatterplot của LISA khác với Global Moran toàn vùng và `moran_I_lit` (trung bình Local I) do khác tập ô tham gia (ô lõi dương đủ láng giềng `focal` so với toàn bộ ô), phép biến đổi và cách chuẩn hóa:

| Địa bàn 2020 | Global I toàn ô (gốc) | Slope lõi dương (gốc) | Slope lõi dương (log) |
| --- | ---: | ---: | ---: |
| Kỳ Môn | 0,817250 | 0,800781 | 0,866488 |
| Bảo An | 0,903654 | 0,921101 | 0,962057 |
| Thượng Hải | 0,810675 | 0,802565 | 0,830273 |

Đối chiếu riêng trên tập `members` và `focal` (tái dựng độc lập từ CSV) theo `minK` (1 và 4) và phép biến đổi:

| Địa bàn | minK | Biến đổi | Mean Local I | Global I (hàng không kiểm định = 0) | Slope từ cột làm tròn |
| --- | ---: | --- | ---: | ---: | ---: |
| Thượng Hải | 1 | Gốc | 0,801442 | 0,802565 | 0,802564 |
| Thượng Hải | 4 | Gốc | 0,797679 | 0,798796 | 0,800380 |
| Thượng Hải | 4 | Log | 0,821366 | 0,822517 | 0,826898 |
| Bảo An | 1 | Gốc | 0,920898 | 0,921047 | 0,921100 |
| Bảo An | 4 | Gốc | 0,916000 | 0,916148 | 0,924092 |
| Bảo An | 4 | Log | 0,952249 | 0,952403 | 0,961792 |

![Hình G24.1: So sánh Mean Local I, Global I chuẩn hóa hàng và độ dốc scatterplot tại minK = 4.](figures/g24_moran.svg)

*Hình G24.1. So sánh Mean Local I, Global I chuẩn hóa hàng và độ dốc scatterplot tại minK = 4. [Nguồn bằng chứng](evidence/g24_g25_g27_estimand_reference.json).*

**Tệp lưu trữ:** [g19_g29_independent_audit.mjs](g19_g29_independent_audit.mjs), [g24_g25_g27_estimand_reference.mjs](g24_g25_g27_estimand_reference.mjs).

### G25: Mẫu số diện tích của tỷ trọng High-High trên tập được kiểm định

Trong `run_lisa`, `members` là toàn bộ ô đủ điều kiện lập đồ thị láng giềng, còn `focal` là các ô đạt điều kiện tối thiểu `minK` láng giềng để thực sự chạy hoán vị. Chia diện tích HH cho tổng diện tích `members` hay `focal` tạo ra mức chênh nhỏ (~0,13 điểm phần trăm ở Bảo An `minK=4` log NTL):

| Địa bàn | minK | Biến đổi | Ô HH (BH) | HH / members (%) | HH / focal (%) |
| --- | ---: | --- | ---: | ---: | ---: |
| Thượng Hải | 1 | Gốc | 77 | 10,7687 | 10,7687 |
| Thượng Hải | 4 | Gốc | 77 | 10,7687 | 10,8141 |
| Thượng Hải | 4 | Log | 90 | 12,5870 | 12,6400 |
| Bảo An | 1 | Gốc | 1.027 | 16,6023 | 16,6049 |
| Bảo An | 4 | Gốc | 1.042 | 16,8448 | 16,9213 |
| Bảo An | 4 | Log | 1.719 | 27,7890 | 27,9151 |

Cụ thể tại Bảo An (`minK=4`, log): 429,740468 km² HH chia cho 1.546,441985 km² `members` hoặc 1.539,456485 km² `focal`. Tại Kỳ Môn 2020 (`minK=4`), `members` có 8.532 ô và `focal` có 8.513 ô.

![Hình G25.1: Quan hệ lồng nhau giữa toàn vùng, members, focal và HH tại Bảo An 2020 (log NTL, minK = 4).](figures/g25_denominator.svg)

*Hình G25.1. Quan hệ lồng nhau giữa toàn vùng, members, focal và HH tại Bảo An 2020 (log NTL, minK = 4). [Nguồn bằng chứng](evidence/g24_g25_g27_estimand_reference.json).*

**Tệp lưu trữ:** [g19_g29_independent_audit.mjs](g19_g29_independent_audit.mjs), [g24_g25_g27_estimand_reference.mjs](g24_g25_g27_estimand_reference.mjs).

### G27: Tính đồng nhất đặc tả phân tích trong panel vùng-năm

Trong `ntl/lisa_ui.py`, khóa bảng panel `KEY_COLS` gồm `(iso3, region_id, year, cell_size_m)`. Khi bấm thêm lại một vùng-năm với khóa trùng nhưng thay đổi tham số LISA (số hoán vị, `log`, `alpha`, FDR), dòng mới sẽ ghi đè dòng cũ. Nếu ghép các năm dùng khác tham số LISA vào cùng một bảng panel, biến động đo được có thể phản ánh thay đổi tham số chứ không phải thay đổi kinh tế thực. Cần giữ nhất quán thông số phân tích (các cột `p_cfg_*`) qua các năm trong cùng nghiên cứu panel.

![Hình G27.1: Ví dụ xung đột khóa vùng-năm-lưới khi hai đặc tả phân tích khác nhau ghi đè lên nhau.](figures/g27_panel.svg)

*Hình G27.1. Ví dụ xung đột khóa vùng-năm-lưới khi hai đặc tả phân tích khác nhau ghi đè lên nhau. [Nguồn bằng chứng](evidence/g24_g25_g27_estimand_reference.json).*

**Tệp lưu trữ:** [g19_g29_independent_audit.mjs](g19_g29_independent_audit.mjs), [g24_g25_g27_estimand_reference.mjs](g24_g25_g27_estimand_reference.mjs).

### G28: Kích thước block và độ bao phủ spatial bootstrap

Thử nghiệm mô phỏng trên lưới 20×20 (120 cặp trường Gaussian phụ thuộc có tương quan Spearman quần thể biết trước 0,581920104, seed 271128, 200 lượt bootstrap) kiểm tra tỷ lệ khoảng tin cậy 95% phủ trúng giá trị thật khi thay đổi kích thước block (1, 2, 4, 5 ô; block 10 ô bị loại vì dưới ngưỡng tối thiểu 5 block của production):

| Độ lệch chuẩn kernel làm trơn (ô) | Block (ô) | Số block | CI chứa giá trị thật / 120 | Độ phủ (%) | Độ rộng CI trung bình |
| --- | ---: | ---: | ---: | ---: | ---: |
| 0 (độc lập) | 1 | 400 | 113 | 94,17 | 0,135668 |
| 0 | 2 | 100 | 113 | 94,17 | 0,134333 |
| 0 | 4 | 25 | 113 | 94,17 | 0,132027 |
| 0 | 5 | 16 | 109 | 90,83 | 0,127445 |
| 1 | 1 | 400 | 63 | 52,50 | 0,131316 |
| 1 | 2 | 100 | 84 | 70,00 | 0,201810 |
| 1 | 4 | 25 | 96 | 80,00 | 0,241167 |
| 1 | 5 | 16 | 95 | 79,17 | 0,254773 |
| 2 | 1 | 400 | 31 | 25,83 | 0,130763 |
| 2 | 2 | 100 | 61 | 50,83 | 0,240598 |
| 2 | 4 | 25 | 89 | 74,17 | 0,374397 |
| 2 | 5 | 16 | 96 | 80,00 | 0,400860 |

Khi dữ liệu có phụ thuộc không gian mạnh (kernel 2), lấy mẫu từng ô riêng lẻ (block = 1) cho độ phủ tụt xuống còn **25,83%**; dùng block mặc định 5 ô nâng độ phủ lên **79,17% - 80,00%** (tốt hơn nhiều nhưng vẫn thấp hơn mức danh nghĩa 95%). Do đó các khoảng tin cậy bootstrap theo khối nên được diễn giải như khoảng nhạy không gian mô tả.

![Hình G28.1: Độ bao phủ thực nghiệm của khoảng bootstrap theo cạnh block và mức phụ thuộc không gian.](figures/g28_coverage.svg)

*Hình G28.1. Độ bao phủ thực nghiệm của khoảng bootstrap theo cạnh block và mức phụ thuộc không gian. [Nguồn bằng chứng](evidence/g28_block_coverage_reference.json).*

![Hình G28.2: Độ rộng khoảng tin cậy trung bình trong cùng thiết kế mô phỏng.](figures/g28_width.svg)

*Hình G28.2. Độ rộng khoảng tin cậy trung bình trong cùng thiết kế mô phỏng. [Nguồn bằng chứng](evidence/g28_block_coverage_reference.json).*

**Tệp lưu trữ:** [g28_block_coverage_reference.py](g28_block_coverage_reference.py), [g28_block_coverage_reference.json](evidence/g28_block_coverage_reference.json).

### G29: Tính tương đương của quy ước p-value trong tài liệu và production

Khi phân phối tham chiếu hoán vị bị lệch (bất đối xứng), công thức minh họa tổng quát trong sổ tay (đếm giá trị có trị tuyệt đối `|I*| >= |I_obs|`) cho kết quả khác với thuật toán thực thi trong `ntl/lisa_core.py` (lấy `min(2 * p_một_đuôi, 1)`). Trên ví dụ Local I = 2 và 9 giá trị mô phỏng `[-5,-4,-3,-2,-1,0,1,2,3]`:

| Quy ước | p-value |
| --- | ---: |
| Đếm trị tuyệt đối, hiệu chỉnh +1 | 0,7 |
| Nhân đôi đuôi nhỏ hơn, hiệu chỉnh +1 | 0,6 |

![Hình G29.1: Minh họa sự khác nhau giữa quy ước trị tuyệt đối và nhân đôi đuôi nhỏ hơn trên phân phối bất đối xứng.](figures/g29_tails.svg)

*Hình G29.1. Minh họa sự khác nhau giữa quy ước trị tuyệt đối và nhân đôi đuôi nhỏ hơn trên phân phối bất đối xứng. [Nguồn bằng chứng](evidence/g19_g29_independent_audit.json).*

**Tệp lưu trữ:** [g19_g29_independent_audit.mjs](g19_g29_independent_audit.mjs), [g19_g29_independent_audit.json](evidence/g19_g29_independent_audit.json).

### Tiêu chí nghiệm thu cho các kiểm chứng bổ sung trong tương lai

- **G04/G05/G06:** khi có dữ liệu ngoài mới, lưu đủ nguồn dữ liệu độc lập, đơn vị không gian, công thức, seed và bảng độ nhạy theo từng cấu hình.
- **G17:** định trước cách sinh giả thuyết không và mức $\alpha$ danh nghĩa, báo cáo số phát hiện sai, FDR thực nghiệm và lực kiểm định (tham khảo [Benjamini & Yekutieli, 2001](https://doi.org/10.1214/aos/1013699998)).
- **G18 & A02/A07:** chỉ chạy kiểm tra mới khi thu thập được một cảnh vệ tinh thực tế có ô `no_observation` hoặc bộ raster trích xuất trực tiếp trên lưới thô; không cần lặp lại các bài kiểm tra Bảo An hay V11 đã hoàn tất.
- **G03/G09/G13/G14:** duy trì các điều kiện về nhãn bức xạ, panel nhiều kỳ, độ lệch năm GHSL và ngưỡng Jaccard theo [scientific_closure_register.json](scientific_closure_register.json).
