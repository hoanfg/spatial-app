# Hướng dẫn bằng chứng

[English](README.md) · [Tiếng Việt](README-vi.md) · [Tình trạng kiểm chứng](../README-vi.md) · [Dữ liệu và phương pháp](../../docs/README-vi.md)

Thư mục này lưu dữ liệu đối chiếu và kết quả thực nghiệm của ứng dụng. Mỗi kết quả gắn với đúng địa bàn, năm, độ phân giải lưới và tệp đầu vào đã nêu.

## Cách phân loại bằng chứng

Repo chứa nhiều dạng kiểm tra phục vụ các mục đích khác nhau, được chia thành bốn nhóm rõ ràng:

| Mức độ | Ý nghĩa | Ví dụ |
| --- | --- | --- |
| Có sẵn tệp & chạy lại được | Bảng đầu vào và kết quả nằm ngay trong repo, có thể chạy lệnh kiểm tra cục bộ. | Bảo An A02, bảng đối chiếu Diên Khánh, các bộ mô phỏng G04-G28 |
| Kết quả thực địa đã hoàn tất lưu trữ | Đã đối chiếu hoàn chỉnh kèm báo cáo, bảng kê và mã băm SHA-256; một số tệp nhị phân lớn không bung sẵn trong checkout Git. | Kiểm chứng 3 địa bàn V11 và GHSL tại Thượng Hải |
| Kiểm thử đơn vị & quy ước mã | Kiểm tra công thức, định dạng cột, mặt nạ và xử lý lỗi trên các mẫu nhỏ có kiểm soát. | Gini, Moran, BH-FDR, NoData và giới hạn bộ nhớ đệm |
| Cần thêm dữ liệu ngoài | Phần mềm chạy đúng, nhưng để khẳng định sâu hơn trên thực địa cần bổ sung bộ dữ liệu mới ngoài repo. | Cảnh VIIRS thiếu quan sát thực tế, tải nhiều người dùng trên Cloud, biến kinh tế độc lập |

## Kiểm toán phát biểu khoa học

Cơ sở tài liệu học thuật, kiểm thử phần mềm và đối chiếu dữ liệu thực tế bổ sung cho nhau nhưng không thay thế lẫn nhau. Bảng dưới ghi nhận mức hỗ trợ hiện có cho từng nhóm nội dung chính:

| Nhóm nội dung | Cơ sở tài liệu | Kiểm tra trong repo | Kết luận phù hợp |
| --- | --- | --- | --- |
| Phép đo VIIRS & hỗ trợ quan sát | [Danh mục VIIRS trên Earth Engine](https://developers.google.com/earth-engine/datasets/catalog/NOAA_VIIRS_DNB_MONTHLY_V1_VCMSLCFG) mô tả `avg_rad`, `cf_cvg`, pixel ~463,83 m, khả năng có bức xạ âm và độ phủ tháng không đồng đều. | Kiểm thử cấu trúc A02 và bản xuất Bảo An xác nhận các trường `dq_*` được điền đầy đủ. | **Đã đối chiếu thực địa (ca đủ quan sát):** các cột chất lượng hoạt động đúng; vẫn cần thêm một cảnh bị mây che thiếu quan sát thật. |
| Trích xuất raster theo tỷ lệ phủ | Baston (2023), [DOI 10.5281/zenodo.11396419](https://doi.org/10.5281/zenodo.11396419), chuẩn hóa phép tổng hợp raster theo tỷ lệ giao đa giác. | Kiểm thử hàm `exactextract` và đối chiếu 8.333 ô tại Diên Khánh. | **Đã đối chiếu thực địa:** trích xuất theo tỷ lệ phủ chạy chính xác trên toàn bộ các ô kiểm tra. |
| MAUP & kích thước lưới | Openshaw (1984) và Fotheringham & Wong (1991), [DOI 10.1068/a231025](https://doi.org/10.1068/a231025), chỉ ra kết quả phụ thuộc quy mô và ranh giới lưới. | Module `robustness.py` (A07) và thực nghiệm G22 trên Bảo An. | **Chỉ mang tính mô tả:** lưới đều chuẩn hóa diện tích ô nhưng không triệt tiêu MAUP; độ nhạy thay đổi lưới cần được báo cáo kèm kết quả. |
| Moran, LISA & hiệu chỉnh nhiều lần | Moran (1950), Anselin (1995), Benjamini & Hochberg (1995). | Chuẩn tính tay, hoán vị có điều kiện và đối chiếu 8.333 ô tại Diên Khánh. | **Đã xác nhận (mã & toán học):** công thức và nhãn cụm chạy đúng quy tắc; cụm `HH/LL` phản ánh tụ cụm không gian chứ chưa phải tác động nhân quả. |
| Ánh sáng ban đêm làm biến đại diện kinh tế | Henderson và cộng sự (2012), Gibson và cộng sự (2021) phân tích cả tiềm năng lẫn sai lệch đo lường của NTL. | Repo chưa gắn dữ liệu GDP, thu nhập hay việc làm thực tế theo ô lưới. | **Chỉ mang tính mô tả:** ứng dụng đo bức xạ ban đêm và cấu trúc cụm ánh sáng, không mặc nhiên thay thế GDP hoặc phúc lợi. |
| Đối chiếu ngoài với GHSL | Bộ [GHS-BUILT-S](https://doi.org/10.2905/9F06F36F-4B11-47EC-ABB0-4F8B7B1D72EA) và [GHS-POP](https://doi.org/10.2905/2FF68A52-5B5B-4A22-8F40-C41DA8332CFE) của JRC. | Kiểm thử bảo toàn tổng lượng trên lưới gốc 100 m và gói đối chiếu Thượng Hải. | **Đã đối chiếu thực địa:** phép tính lưới gốc tái lập đúng số liệu giao diện; tại Thượng Hải cả hai khoảng tin cậy của `rho` đều chứa 0. |

## Bằng chứng hiện có

Các bộ dữ liệu lưu trữ được phân thành hai nhóm **Thực địa** và **Mô phỏng & tham chiếu** (tên thư mục gốc được giữ nguyên cho kiểm tra SHA-256 trên CI).

| Nhóm | Bằng chứng | Tệp | Kết quả chính | Phạm vi & lưu ý |
| --- | --- | --- | --- | --- |
| Thực địa | Bảo An 2020 (bản nền) | [CSV 7.148 ô, JSON hiệu năng và bản tóm tắt](audit-2026-11-15/) | Mã `grid_id` duy nhất; 100% dòng có trạng thái `observed` và đủ 5 trường chất lượng A02. Toàn quy trình chạy 46,6687 s (A02: 25,0028 s). | Toàn bộ ô đều có quan sát nên chưa gặp trường hợp thiếu dữ liệu. |
| Thực địa | A02 sau tối ưu nhiều dải | [CSV từng ô và JSON hiệu năng](a02_post_pr27/) | Toàn bộ 32 cột chung khớp tuyệt đối với bản xuất 7.148 dòng trước đó; bổ sung thêm cột LISA. Toàn quy trình chạy 37,6479 s (A02: 26,4623 s). | Bước A02 riêng lẻ không nhanh hơn trong lượt đo đơn này; cần đo lặp lại để đánh giá tốc độ. |
| Thực địa | Diên Khánh 2014 & 2020 | [Dữ liệu ô, raster tham chiếu và bảng đối chiếu](yanqing/README-vi.md) | Kiểm chứng VIIRS, LISA và biến động 2 kỳ trên 8.333 ô. | Hai mốc năm chưa đủ suy ra xu thế liên tục; một số raster chiến dịch do chủ sở hữu giữ ngoài repo. |
| Thực địa | Thượng Hải, Bảo An & Kỳ Môn (V11) | [Ranh giới và quy trình đối chiếu](../cross_location/README-vi.md) | Đối chiếu hoàn chỉnh 17.177 ô kèm bảng kê mã băm SHA-256. | Một số tệp nhị phân lớn không bung sẵn trong Git checkout. |
| Thực địa | Lấy mẫu khối đa nguồn 2020 | [Tổng hợp theo khối Bảo An](ntl_appgrid_multisource_2020/README.md) | Ghi lại tóm tắt lấy mẫu khối không gian và mã băm SHA-256 trên lưới 500 m. | Một địa bàn và một năm. |
| Mô phỏng & tham chiếu | Độ nhạy A02 và bộ G04-G28 | [A02](a02/), [G04](g04_ntl_potential/), [G05](g05_ntl_center/), [G06](g06_pareto_tail/), [G17](g17_spatial_fdr/), [G18](g18_zero_support/), `g19_g29_*.json`..`g28_*.json` | Kiểm tra công thức, độ nhạy thiếu dữ liệu, tâm LISA, bootstrap và FDR dưới phụ thuộc không gian. | Dùng để kiểm chứng cơ chế và độ nhạy, không thay thế số liệu thực địa mới. |

## Ma trận câu hỏi kiểm toán đầy đủ

Bảng dưới gộp toàn bộ 12 hạng mục `A01-A12`, `V11` và `GADM` vào một ma trận duy nhất kèm câu hỏi, phương pháp, con số định lượng và giới hạn áp dụng.

| Mã và câu hỏi | Dữ liệu & nguồn | Phương pháp kiểm tra | Kết quả định lượng | Phạm vi & lưu ý |
| --- | --- | --- | --- | --- |
| A01. CI có chạy toàn bộ bộ kiểm thử đang duy trì không? | [Workflow CI](../../.github/workflows/tests.yml) và [tests/](../../tests/) | Chia đều toàn bộ cây `tests/` cho hai job `core` và `ui-smoke` mà không bỏ sót tệp nào. | Khoảng trống trước đây đã được khắc phục; cả hai job đều chạy đầy đủ và xanh trên CI. | Kiểm tra luồng mã trong môi trường CI; chưa bao gồm kết nối Earth Engine trực tiếp hay tải Cloud nhiều người dùng. |
| A02. Có phân biệt được số 0 thực đo với thiếu quan sát không? | [CSV Bảo An](audit-2026-11-15/), [JSON mô phỏng](a02/synthetic_sensitivity.json), `tests/test_data_semantics.py`, `tests/test_a02_field_schema.py` | Kiểm tra `grid_id` duy nhất, dải giá trị `dq_*`, số tháng `[0,12]` và chạy mặt nạ thiếu dữ liệu mô phỏng 6 ô. | Bảo An: 7.148/7.148 dòng hợp lệ; số tháng trung bình 10-12 (trung bình 11,9880599727). Che 6 ô mô phỏng làm đổi mean, Gini, Global Moran, 6 nhãn LISA và 33 chế độ Không-Thời gian. | Bảo An có đủ quan sát ở 100% ô; vẫn cần kiểm tra một cảnh vệ tinh thật bị thiếu quan sát. |
| A03. Các công thức thống kê có khớp chuẩn độc lập không? | `tests/test_numerical_validation_a03.py`, `tests/test_advanced_statistics_a03b.py`, `tests/test_audit_regressions.py`, [Diên Khánh](yanqing/README-vi.md) | Đối chiếu bài toán mẫu tính tay (Moran, Queen, BH-FDR) và chạy lại phân loại LISA độc lập trên Diên Khánh. | Global Moran mẫu = $1/3$; Local I = $[0,45;0,15;0,15;0,45]$; BH-FDR 5% bác bỏ vị trí 2 và 4 trong $[0,2;0,01;0,04;0,001]$. Diên Khánh khớp 8.154/8.333 nhãn LISA cuối. | Khác biệt 179 ô tại Diên Khánh đến từ giá trị NTL làm tròn trong CSV và seed hoán vị khác nhau. |
| A04. Mọi đầu ra Gini có chung quy tắc xử lý đầu vào không? | `ntl/ntl_distribution.py::gini` và các module gọi lại | Đối chiếu công thức cặp đôi độc lập ở sai số $10^{-12}$; chặn giá trị âm/NaN/vô cực bằng `ValueError` thay vì tự ý bỏ dòng. | `[5,5,5,5]` -> 0,000000; `[0,0,10,10]` -> 0,500000; `[1,2,3,4]` -> 0,250000; rỗng/toàn 0 -> 0. Giá trị `-0,1`, NaN, vô cực đều báo `ValueError`. Toàn bộ CI đạt 118 test (34 lõi + 84 còn lại). | Quy tắc áp dụng cho đầu vào của hàm Gini; việc cắt giá trị âm trước đó vẫn được ghi lại ở `dq_*`. |
| A05. Có tái lập được môi trường phần mềm không? | `requirements.txt`, `requirements-test.txt` và workflow CI | Ghi nhận phiên bản Python và thư viện khoa học dùng trên CI và khi sinh bằng chứng. | Bộ test cố định ESDA 2.10.0 và libpysal 4.15.1; CI dùng Python 3.11 và 3.13. | `requirements.txt` cho app chính chưa khóa chặt từng phiên bản thư viện. |
| A06. Mức độ tách module đã đủ an toàn khi sửa code chưa? | `app.py`, `ntl/` và các test tích hợp | Kiểm thử tích hợp nối liền bước đọc raster, lưới, thống kê, giao diện và xuất CSV. | Các thuật toán lõi nằm gọn trong `ntl/` và có test hồi quy riêng. | Phần lớn logic giao diện và điều phối vẫn nằm trong `app.py`. |
| A07. Gộp khối MAUP có tương đương trích xuất trực tiếp lưới thô không? | `ntl/robustness.py`, `tests/test_robustness.py` | Phân biệt gộp trung bình các ô 500 m với việc dựng lại lưới 1.000 m mới rồi trích xuất lại raster. | Ứng dụng tính đúng đường gộp khối và mức trùng HH; G22 đo chênh lệch trung bình 0,0000229 ở lưới 1.000 m thẳng gốc. | Chưa có đối chiếu thực địa cho thấy hàm gộp khối production trùng hoàn toàn với trích xuất trực tiếp trên lưới thô. |
| A08. Tổng lượng GHSL có được bảo toàn trên lưới gốc không? | `ntl/ghsl_native.py`, `tests/test_ghsl_native_grid.py`, `tests/test_ghsl_computepixels.py`, gói Thượng Hải | Giữ nguyên lưới pixel 100 m Mollweide, chuyển hệ tọa độ cho đa giác ô lưới và cộng tổng theo diện tích giao. | Cách tái chiếu cũ làm diện tích xây dựng tăng sai 16,51428% và dân số tăng sai 16,59686%. Sau khi sửa (715 ô Thượng Hải): xây dựng rho -0,0794533, CI [-0,220123; 0,086086], AUC 0,394636; dân số rho 0,1358105, CI [-0,029628; 0,271008], AUC 0,576274. | Kết quả tại Thượng Hải chưa khái quát sang Bảo An, Kỳ Môn hay epoch khác. |
| A09. Ngưỡng 0,4 và 0,6 của Spearman có phải ngưỡng kiểm định không? | `ntl/validation.py` và kết quả GHSL Thượng Hải | Tính Spearman `rho`, khoảng tin cậy bootstrap khối 5×5 và AUC top 25%. | Cả hai khoảng tin cậy `rho` tại Thượng Hải đều chứa 0. | Hai mốc 0,4 / 0,6 chỉ là quy ước hiển thị màu sắc trên giao diện, không phải ngưỡng kiểm định thống kê. |
| A10. Bộ nhớ đệm và RAM vận hành có được kiểm soát không? | `ntl/lisa_ui.py`, JSON hiệu năng Bảo An | Giới hạn cache LISA và đo thời gian từng bước kèm RSS tiến trình. | Cache LISA giới hạn tối đa 5 bộ tham số; peak RAM đo được ở Bảo An là 728,531 và 688,941 MiB (toàn quy trình 46,6687 s và 37,6479 s). | RSS là số đo cấp tiến trình máy chủ; chưa đo tải nhiều người dùng đồng thời trên Streamlit Cloud. |
| A11. Quy trình có chạy thông suốt từ đầu vào đến tệp xuất không? | `tests/test_pipeline_integration.py`, `tests/test_ui_smoke.py`, bản xuất Bảo An | Kiểm thử tích hợp ngoại tuyến kết hợp đối chiếu bản xuất CSV thực tế và bảng ghi thời gian 13 bước. | Lượt Bảo An thành công cả 13 bước; hai bản xuất 7.148 dòng khớp nhau hoàn toàn ở 32 cột chung. | Bộ test tự động không đăng nhập Earth Engine thật để giả lập lỗi mạng trực tiếp. |
| A12. Tài liệu song ngữ có khớp với mã nguồn và bằng chứng không? | [check_docs.mjs](../check_docs.mjs), các cặp README Anh-Việt | Tự động kiểm tra cặp ngôn ngữ, liên kết tương đối, công thức LaTeX và dấu câu cấm. | Toàn bộ 13 tài liệu Markdown đều đạt kiểm tra tự động qua `check_docs.mjs`. | Kiểm tra tự động chỉ đảm bảo cấu trúc; nội dung học thuật và bản dịch vẫn cần con người đọc duyệt. |
| V11. Trích xuất VIIRS độc lập có khớp ở ba địa bàn khác nhau không? | [Quy trình nhiều địa bàn](../cross_location/README-vi.md), báo cáo V11 | Tích phân lại raster VIIRS trên đúng đa giác ô của ứng dụng ở độ phân giải 500 m. | Tổng 17.177 ô (Thượng Hải 886, Bảo An 7.148, Kỳ Môn 9.143): 15.330/15.330 ô đầy đủ đạt ngưỡng 0,00005; 1.846/1.847 ô cắt biên trong 0,00005 và 100% trong 0,0000501. | Dùng lại đa giác cắt biên từ bản xuất của app; một số tệp nhị phân lớn không bung sẵn trong checkout. |
| GADM. Ranh giới Trung Quốc có khớp nguồn GADM 4.1 không? | [Hướng dẫn dữ liệu và phương pháp](../../docs/README-vi.md), `data/` | Đối chiếu từng mã định danh `GID_x` và loại hình hành chính thay vì gộp theo tên hiển thị. | Khớp 2.420 đơn vị biên tập; loại 1 bản ghi nguồn thiếu thông tin hành chính; `CHN.14.10.2_1` được nhận diện đúng là Nam trong khi vẫn giữ tên tệp cũ. | Chỉ xác nhận khớp bản phát hành GADM 4.1 cho Trung Quốc. |

## Kiểm tra hỗ trợ quan sát tại Bảo An

**Mục tiêu.** Xác nhận bộ trường A02 (`dq_*`) được điền đầy đủ để phân biệt giá trị 0 đo được với trường hợp thiếu dữ liệu vệ tinh.

**Kết quả trên 7.148 ô lưới 500 m (năm 2020):**
- 7.148/7.148 ô đạt kiểm tra cấu trúc (`grid_id` duy nhất, `dq_status=observed`, `dq_stat_missing=false`, `legacy_zero_fill`).
- `dq_observed_fraction = 1` ở mọi ô; tỷ lệ điểm ảnh âm, giá trị 0 và ít tháng đều bằng 0.
- Số tháng có quan sát hợp lệ từ 10 đến 12 tháng (trung bình **11,9880599727**).
- Bản xuất lần sau giữ nguyên 100% giá trị trong 32 cột chung và chỉ bổ sung thêm các cột LISA.

Vì Bảo An có đủ quan sát ở mọi ô, phép kiểm tra này xác nhận luồng tạo metadata A02 chạy chuẩn xác nhưng chưa gặp tình huống thiếu dữ liệu thực tế.

## So sánh hiệu năng

Tách riêng thời gian thực thi của bước `a02.cell_quality` khỏi tổng thời gian chạy để đánh giá cải tiến đọc nhiều dải cùng lúc:

| Chỉ tiêu | Lượt trước | Lượt sau | Ghi chú |
| --- | ---: | ---: | --- |
| Toàn quy trình | 46,6687 s | 37,6479 s | Tổng thời gian giảm 9,0208 s |
| Dựng lưới | 9,7399 s | 5,0124 s | Giảm ở bước dựng hình học |
| Trung bình vùng NTL | 9,6193 s | 4,4589 s | Giảm ở bước trích xuất NTL |
| Chất lượng ô A02 | 25,0028 s | 26,4623 s | Bước A02 chậm hơn 1,4595 s trong lượt đo này |
| RAM tiến trình (peak lấy mẫu) | 728,531 MiB | 688,941 MiB | Peak lấy mẫu thấp hơn |

Vì mới là hai lượt chạy đơn lẻ và lượt trước không ghi mã commit, hiện chưa đủ cơ sở để kết luận bước A02 tăng tốc rõ rệt.

## Độ nhạy với dữ liệu thiếu nhân tạo

Trên ví dụ mô phỏng 36 ô khi che mất quan sát ở 6 ô, việc điền 0 mặc định làm trung bình NTL giảm từ 10,9444 xuống 9,1944, tỷ lệ ô 0 tăng từ 0,0278 lên 0,1944, Gini tăng từ 0,3054 lên 0,4289, Global Moran giảm từ 0,7319 xuống 0,6210, đồng thời làm đổi 6 nhãn LISA và 33 trạng thái Không-Thời gian. Ví dụ này minh họa lý do cần xuất kèm cột `dq_*` khi công bố dữ liệu.

## Kiểm tra VIIRS và LISA tại ba địa bàn

Để kiểm tra xem sai số trích xuất có thay đổi theo hình thái đô thị hay không, nhóm V11 đối chiếu độc lập 3 địa bàn tương phản ở độ phân giải 500 m (nội đô Thượng Hải, quận đa tâm Bảo An và huyện nông thôn Kỳ Môn):

| Địa bàn | Toàn bộ ô | Ô đầy đủ | Ô cắt biên |
| --- | ---: | ---: | ---: |
| Thượng Hải | 886 | 706 | 180 |
| Bảo An | 7.148 | 6.131 | 1.017 |
| Kỳ Môn | 9.143 | 8.493 | 650 |
| Tổng | 17.177 | 15.330 | 1.847 |

Toàn bộ 15.330 ô đầy đủ đạt dung sai 0,00005. Trong 1.847 ô cắt biên, 1.846 ô đạt 0,00005; ô duy nhất lệch nhẹ là `grid_id=628` tại Bảo An (18,8768 so với 18,876850039, tức lệch vượt ngưỡng $3,93\times10^{-8}$ và vẫn nằm trong 0,0000501).

## Kiểm tra GHSL tại Thượng Hải

Trước khi sửa lỗi bảo toàn tổng lượng trên lưới gốc 100 m Mollweide (`ESRI:54009`), phép tái chiếu cũ biến 36.234 pixel nguồn thành 42.244 pixel đích, làm diện tích xây dựng phình sai **16,51428%** (từ 118.319.940 lên 137.859.621 m²) và dân số phình sai **16,59686%** (từ 11.674.618,205 lên 13.612.238,308 người). Sau khi sửa (cộng theo tỷ lệ giao ngay trên lưới 100 m gốc), kết quả trên 715 ô đủ điều kiện khớp hoàn toàn với giao diện:

| Chỉ tiêu | Diện tích xây dựng | Dân số |
| --- | ---: | ---: |
| Ô đủ điều kiện có proxy dương | 715 | 715 |
| Spearman rho | -0,0794533 | 0,1358105 |
| Khoảng bootstrap 95% | [-0,220123; 0,086086] | [-0,029628; 0,271008] |
| AUC một phần tư cao nhất | 0,394636 | 0,576274 |
| Mật độ GHSL trung vị | 353.036 m²/km² | 33.799 người/km² |

Cả hai khoảng tin cậy của `rho` đều chứa 0, cho thấy ở khu vực nội đô Thượng Hải năm 2020 không có mối liên hệ đơn điệu rõ rệt giữa NTL và hai biến GHSL này.

## Kiểm tra G10/G18 tại Kỳ Môn 2016: số 0 có quan sát

**Mục tiêu.** Xác minh các ô có NTL = 0 tại Kỳ Môn năm 2016 (9.143 ô) là do thiếu dữ liệu hay do bức xạ âm hợp lệ bị cắt về 0. (Cả hai đường xử lý đều dùng NOAA `VCMSLCFG`; các tệp gốc và script `reproduce_qimen_2016.py` do tác giả giữ ngoài repo.)

**Kết quả chính:**
1. Trong 12.202 pixel nguồn hợp lệ (tất cả đều có `cf_cvg_total > 0`), có **1.079 pixel mang trung vị âm** và không có pixel nào bằng đúng 0.
2. App phân loại **49 ô** thực sự bằng 0 (toàn bộ đều có `dq_observed_fraction=1` và `dq_negative_fraction=1`), cùng 7 ô dương rất nhỏ bị làm tròn thành `0.0000` khi xuất CSV.
3. Sau khi căn gián tiếp sang hệ lưới pixel 2020, **9.120/9.143** ô đối chiếu được (Spearman **0,9988467**, MAE **0,00007570**; riêng 8.532 ô đầy đủ có MAE **0,00002711**).
4. **47/47 ô số 0** nằm trong vùng phủ nguồn khớp hoàn toàn giá trị 0 từ nguồn (23 ô biên còn lại nằm ngoài vùng cắt ROI).

Kết quả này xác nhận cơ chế cắt bức xạ âm về 0 hoạt động đúng như thiết kế; tuy nhiên do không có ô `no_observation` trong dữ liệu Kỳ Môn 2016, trường hợp mất quan sát hoàn toàn vẫn cần dữ liệu thực địa bổ sung.

**Mã băm SHA-256 đầu vào:** raster 2016 `28c8db4486455a6df1aa2f120ff1ff1d39f61336c80b90b0432e58cd79b4358e`; lưới 2020 `c3a209ff1e800b960f69a986b425941e958fe368fd421858bcf4405004d83f0f`; CSV app `447690688e1f648eee5b57e38eda0c82edc81680086a475baed5c224b7607e64`; GeoJSON app `4758265ca72ba9540ccb55bab1d179590e87f63c77c410cdc4a26b4940daf2c0`.

## Kiểm tra số học và tích hợp

Bộ test tự động kiểm tra Global Moran tính tay ($1/3$), Local I ($[0,45;0,15;0,15;0,45]$), láng giềng Queen lưới 2×2, Gini đối chiếu công thức cặp đôi, biên BH-FDR, đuôi hoán vị có điều kiện, xử lý năm thiếu của Không-Thời gian, xuất/đọc lại CSV và mặt nạ NoData trên raster.

## Độ nhạy đặc tả đã ghi tại Diên Khánh

Phần này lưu lại kết quả khảo sát độ nhạy tại Diên Khánh (8.333 ô) từ bảng kê kiểm toán trước đây (bộ bảng đầy đủ từng ô chưa nằm trong checkout hiện tại):

### Trung vị năm và trung bình năm

Đổi phép tổng hợp tháng năm 2020 từ trung vị sang trung bình làm NTL trung bình tăng 4,366% (từ 1,4137188 lên 1,4754449), Gini đổi từ 0,6809244 lên 0,6861015, Global Moran từ 0,914128499 lên 0,914558970, số ô HH từ 370 lên 385 và LL từ 2.510 xuống 2.499 (Jaccard HH = 0,96104; LL = 0,96201).

### Dữ liệu thô, chặn P99 và log

Trên cùng 7.733 ô tham gia (Queen, 999 hoán vị, seed 42, BH-FDR $\alpha=0,05$):

| Kết quả | NTL thô | Chặn P99 | Log NTL |
| --- | ---: | ---: | ---: |
| Số ô HH | 370 | 457 | 1.050 |
| Số ô LL | 2.510 | 2.510 | 2.441 |
| Tổng ô có ý nghĩa sau FDR | 2.880 | 2.967 | 3.491 |
| Tỷ lệ diện tích HH | 4,617% | 5,702% | 13,102% |
| Độ lệch (skewness) đầu vào | 6,312 | 4,905 | 1,928 |

Jaccard HH giữa thô và P99 là **0,809628**, giữa thô và log là **0,352381** (toàn bộ 370 ô HH thô vẫn giữ nguyên trong tập log, phần chênh do log mở rộng thêm 680 ô sáng vừa).

### Queen, Rook và độ phân giải lưới

| Đặc tả | Số ô lưới | Ô kiểm định | HH | LL | Tỷ lệ diện tích HH |
| --- | ---: | ---: | ---: | ---: | ---: |
| Queen 500 m | 8.333 | 7.733 | 370 | 2.510 | 4,6169% |
| Rook 500 m | 8.333 | 7.733 | 187 | 906 | 2,3334% |
| Queen 1.000 m | 2.162 | 1.865 | 92 | 562 | 4,5919% |
| Rook 1.000 m | 2.162 | 1.865 | 46 | 210 | 2,2960% |

Tại 500 m, Jaccard HH giữa Queen và Rook là **0,5054**. Khi dựng lại lưới 1.000 m mới, Jaccard theo diện tích HH giữa 500 m và 1.000 m là **0,6547** (Queen) và **0,6864** (Rook), cho thấy tổng diện tích HH tương đương nhau không đồng nghĩa vị trí điểm nóng trùng khít. Chi tiết danh mục tệp nằm tại [bảng kê 118 bản ghi](audit-2026-11-15/recovered-originals/SPATIAL_APP_AUDIT_FILE_MANIFEST_2026-11-15.csv).

## Cách kiểm tra

Chạy từ thư mục gốc của repo:

```sh
node validation/audit_public_evidence.mjs --check-result
node validation/check_docs.mjs
python -m pytest -q tests
```
