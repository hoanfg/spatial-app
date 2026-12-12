<a id="top"></a>

# Tình trạng kiểm chứng

[English](README.md) · [Tiếng Việt](README-vi.md) · [Sổ tay ứng dụng](../README-vi.md) · [Hướng dẫn bằng chứng](evidence/README-vi.md)

Mỗi kết quả kiểm chứng dưới đây gắn với đúng địa bàn, năm, dữ liệu đầu vào và dung sai đã nêu. Để người đọc phân biệt rạch ròi phần đã kiểm chứng chắc chắn với phần chỉ mang tính mô tả hoặc còn thiếu dữ liệu ngoài, tài liệu dùng 4 mức trạng thái xuyên suốt:

- **Đã xác nhận (mã & toán học):** công thức, ràng buộc đầu vào và kiểm thử tự động đạt yêu cầu trên bài toán chuẩn hoặc kịch bản kiểm soát.
- **Đã đối chiếu thực địa:** đã kiểm tra trực tiếp trên dữ liệu vệ tinh thật (nêu rõ địa bàn, năm và độ chính xác).
- **Chỉ mang tính mô tả:** chỉ số phản ánh phân bố ánh sáng ban đêm theo định nghĩa đã chọn, không dùng để kết luận nhân quả hay thay thế biến kinh tế.
- **Cần thêm dữ liệu ngoài:** phần mềm chạy đúng, nhưng để khẳng định sâu hơn về kinh tế học hoặc sai số thực địa (chẳng hạn cảnh vệ tinh bị mây che thiếu quan sát thật hay tâm việc làm độc lập) thì cần thu thập thêm dữ liệu ngoài repo.

## Bản đồ thư mục và bằng chứng

> [!NOTE]
> Tên thư mục lưu trữ (`audit-2026-11-15/`, `a02_post_pr27/`, `g04_ntl_potential/`, ...) và vị trí các chương trình gốc (`validation/g04_*.py`..`g18_*.py`) được giữ nguyên để hệ thống CI `--verify` đối chiếu trùng khớp từng byte qua mã băm SHA-256 với `scientific_closure_register.json`.

| Nhóm | Thư mục / Tệp | Nội dung và vai trò |
| --- | --- | --- |
| Bảng trạng thái chuẩn | [scientific_closure_register.json](scientific_closure_register.json) | Nguồn chuẩn đọc bằng máy cho `G01-G29` |
| Dữ liệu thực địa (VIIRS / LISA / GHSL) | [audit-2026-11-15/](evidence/audit-2026-11-15/), [a02_post_pr27/](evidence/a02_post_pr27/), [yanqing/](evidence/yanqing/README-vi.md), [cross_location/](cross_location/README-vi.md), [ntl_appgrid_multisource_2020/](evidence/ntl_appgrid_multisource_2020/README.md) | Kết quả thực tế tại Bảo An, Diên Khánh, Thượng Hải, Kỳ Môn cùng bảng kê và đối chiếu đa địa bàn |
| Dữ liệu mô phỏng & đối chiếu phương pháp | [a02/](evidence/a02/), [g04_ntl_potential/](evidence/g04_ntl_potential/), [g05_ntl_center/](evidence/g05_ntl_center/), [g06_pareto_tail/](evidence/g06_pareto_tail/), [g17_spatial_fdr/](evidence/g17_spatial_fdr/), [g18_zero_support/](evidence/g18_zero_support/), `evidence/g19_*.json`..`g28_*.json` | Thử nghiệm độ nhạy, mô phỏng có kiểm soát và tệp tham chiếu ước lượng/bootstrap |
| Chương trình kiểm tra | `validation/g04_*.py`..`g28_*.py`, `audit_*.py/.mjs`, `check_docs.mjs`, `generate_validation_figures.mjs` | Chạy lại kiểm chứng trên CI, đối chiếu CSV/raster độc lập, kiểm tra tài liệu và dựng 31 hình SVG |
| Hình minh họa | [figures/](figures/) | Các hình SVG dựng trực tiếp từ kết quả đã lưu |

## Bảng tổng hợp trạng thái (A01-A12, V11, G01-G29)

| Trụ cột | Mã kiểm tra | Kết luận tóm tắt | Xem chi tiết |
| --- | --- | --- | --- |
| 1. Toàn vẹn dữ liệu & triển khai | `A01-A08`, `A10-A12`, `V11`, `G08-G10`, `G15-G16`, `G18-G21`, `G26-G27` | **Đã xác nhận (mã & toán học) & Đã đối chiếu thực địa** cho công thức lõi, cấu trúc A02, bảo toàn tổng lượng GHSL trên lưới gốc, khớp raster V11 ba địa bàn và ràng buộc thứ tự năm/NaN. **Cần thêm dữ liệu ngoài** cho một cảnh vệ tinh thật bị thiếu quan sát (`G10/G18/G19/G26`) và bài kiểm tra tải ghép mảnh Earth Engine trực tiếp (`G20`). | [Sổ theo dõi phạm vi kiểm toán](#sổ-theo-dõi-phạm-vi-kiểm-toán), [Hướng dẫn bằng chứng](evidence/README-vi.md), [G19-G27](#g19-ảnh-hưởng-của-dữ-liệu-thiếu-và-zero-fill-lên-thống-kê-ntl) |
| 2. Chẩn đoán thống kê & không gian | `A09`, `G02`, `G06`, `G12`, `G14`, `G17`, `G22-G25`, `G28-G29` | **Chỉ mang tính mô tả** cho tương quan cắt ngang, độ nhạy khối MAUP, tương quan do dùng chung pixel nguồn và bootstrap có điều kiện. **Cần thêm dữ liệu ngoài** để hiệu chuẩn tỷ lệ phát hiện sai (FDR) trên dữ liệu thực có phụ thuộc không gian (`G17`), kiểm định quy luật Pareto có tái chọn ngưỡng (`G06`) và hiệu chuẩn độ phủ bootstrap thực địa (`G28`). | [G06](#g06-kiểm-chứng-đuôi-pareto-bằng-bootstrap-có-điều-kiện), [G17](#kiểm-chứng-g17-dưới-phụ-thuộc-không-gian), [G22-G29](#g22a07-trích-xuất-trực-tiếp-gộp-ô-và-hiệu-ứng-phân-vùng-maup) |
| 3. Khoảng trống kinh tế & dữ liệu ngoài | `G01`, `G03-G05`, `G07`, `G11`, `G13` | **Chỉ mang tính mô tả** trên giao diện và tệp xuất. **Cần thêm dữ liệu ngoài** nếu muốn khẳng định lan tỏa nhân quả (`G01`), tiếp cận thị trường kinh tế (`G04`), tâm CBD thực (`G05`), phân lớp kinh tế (`G03`), khoảng cách tới biên đa giác thực (`G07`) hoặc độ chính xác trắc địa ở vùng cực/xuyên múi (`G11`). | [Bảng hợp nhất G01-G18](#các-khoảng-trống-khoa-học-còn-lại-g01-g18), [G04](#g04-tiềm-năng-ntl-có-trọng-số-khoảng-cách-và-kiểm-chứng-độ-nhạy), [G05](#g05-độ-nhạy-khi-chọn-tâm-từ-ntl-khi-ước-lượng-độ-dốc-và-hệ-số-phù-hợp) |

## Cách đọc một phép kiểm toán khoa học

Một phép kiểm toán chỉ đủ rõ khi trả lời được sáu câu hỏi: **đầu vào và đơn vị quan sát là gì; đại lượng nào được tính; chuẩn đối chiếu là gì; vì sao chọn phép kiểm; sai số hoặc độ nhạy được đánh giá như thế nào; và kết luận tối đa được phép phát biểu là gì**.

Kiểm thử công thức trên mã nguồn, kiểm thử trên dữ liệu mô phỏng, phép đối chiếu hai quy trình xử lý cùng một sản phẩm vệ tinh, và đối chiếu với dữ liệu kinh tế độc lập ngoài thực địa là **bốn tầng chứng cứ khác nhau**. Kết quả ở tầng trước giúp phát hiện lỗi lập trình hoặc sai lệch hình học, nhưng không tự động thay thế tầng sau:

- **Chuẩn số học (bài toán mẫu tính tay):** kiểm tra công thức trên tập mẫu nhỏ đã biết đáp án nhằm phát hiện lỗi tính toán, chưa phản ánh hiện tượng hay sai số ngoài thực địa.
- **Kiểm chứng quy ước mã nguồn:** kiểm tra định dạng bảng xuất, hình học lưới, mặt nạ và xử lý ngoại lệ để bảo đảm từng luồng chạy của phần mềm hoạt động nhất quán trên các ca thử nghiệm.
- **Đối chiếu nguồn trên ô thực:** tính lại từng ô từ raster gốc, polygon hoặc sản phẩm đối chứng; luôn nêu rõ hai luồng có độc lập về dữ liệu đầu vào hay dùng chung sản phẩm VIIRS, đồng thời báo sai số làm tròn và lấy mẫu.
- **Mô phỏng có cấu trúc sinh dữ liệu biết trước:** đo độ nhạy hoặc tỷ lệ sai số của kiểm định khi biết rõ cơ chế sinh dữ liệu giả định; hữu ích để bộc lộ ranh giới phương pháp, nhưng không suy rộng thành hiệu năng thực địa.
- **Kiểm chứng giá trị khái niệm kinh tế và suy luận:** đòi hỏi biến kinh tế độc lập (việc làm, thu nhập, tâm hoạt động), thiết kế nhận dạng nhân quả hoặc giả thuyết không được hiệu chuẩn phù hợp; các bảng tương quan đơn thuần chỉ cung cấp bằng chứng mô tả.

Toàn bộ câu hỏi, phép tính, lý do chọn phương pháp và phạm vi kết luận của `G01-G18` được hợp nhất trong [bảng G01-G18](#các-khoảng-trống-khoa-học-còn-lại-g01-g18) bên dưới; trạng thái chuẩn đọc bằng máy nằm tại [sổ G01-G18](scientific_closure_register.json).

### Quy tắc tính, báo sai số và lý do chọn chuẩn

- **Đối chiếu VIIRS theo ô:** trên đúng đa giác `grid_id`, so sánh `NTL_app` với trung bình pixel raster có trọng số diện tích giao; giữ lại sai khác tuyệt đối từng ô và liệt kê các ngoại lệ. Vì CSV xuất 4 chữ số thập phân, `0,00005` là **dung sai làm tròn**, không phải sai số đo của cảm biến. Hệ số Spearman gần 1 chỉ bảo đảm **thứ hạng**, không bảo đảm hai giá trị trùng nhau tuyệt đối.
- **Đối chiếu GHSL:** các điểm ảnh nguồn 100 m mang giá trị tổng lượng (diện tích xây dựng hoặc dân số), nên phép tính cộng `quantity_pixel × intersection_area / pixel_area` ngay trên hệ tọa độ diện tích phù hợp để tránh phát sinh hoặc thất thoát lượng do tái lấy mẫu rồi mới chia diện tích ô thành mật độ. Đối chiếu `rho` và AUC kèm khoảng bootstrap theo khối; nếu khoảng tin cậy của `rho` chứa 0, không được khẳng định tồn tại mối liên hệ đơn điệu khác 0 từ mẫu đó.
- **Hoán vị và kiểm định nhiều lần:** cố định hạt ngẫu nhiên (seed) giúp tái lập kết quả trên **cùng một thuật toán**, nhưng không bảo đảm p-value trùng khớp giữa hai bộ mã dùng trình sinh số ngẫu nhiên khác nhau. Thủ tục BH so sánh p-value đã sắp thứ tự với `i × alpha / m`; thủ tục BY điều chỉnh thêm bằng tổng điều hòa. Việc chia tách họ kiểm định hay thay đổi số ô tham gia sẽ làm thay đổi ngưỡng và cách diễn giải p-value.
- **Phụ thuộc không gian:** các ô lưới liền kề không thể mặc nhiên xem là quan sát độc lập cùng phân phối (iid). Hệ số Spearman mô tả liên hệ đơn điệu; khoảng lấy mẫu lại theo khối (block bootstrap) phản ánh **độ nhạy đối với đơn vị lấy mẫu**, không tự tạo ra khoảng tin cậy đã hiệu chuẩn 95% hay bằng chứng nhân quả.
- **Tái lập và tính độc lập của nguồn:** mã băm SHA-256 xác nhận tính toàn vẹn từng byte của tệp lưu trữ chứ không tự chứng nhận phép đo khoa học đúng. Xử lý lại cùng sản phẩm VIIRS theo một tuyến mã khác là đối chiếu quy trình triển khai, không phải đối chiếu với cảm biến vệ tinh độc lập. Khi tệp đầu vào do tác giả lưu giữ ngoài repo, giới hạn chạy lại công khai được ghi rõ thay vì lấp bằng số liệu mô phỏng.

## Kết quả

| Hạng mục | Kết quả chính | Phạm vi áp dụng và lưu ý |
| --- | --- | --- |
| GADM Trung Quốc | **Đã đối chiếu thực địa:** 2.420 đơn vị biên tập khớp nguồn GADM 4.1 độ phân giải đầy đủ trong giới hạn độ chính xác đã ghi. | Chỉ kiểm tra khớp với bản phát hành GADM 4.1 cho Trung Quốc, không xác nhận ranh giới pháp lý hiện nay hay mọi quốc gia. |
| VIIRS và LISA tại Diên Khánh | **Đã đối chiếu thực địa:** bảng đối chiếu đa giác năm 2020 có 8.332/8.333 ô trong ngưỡng 0,00005; ô vượt ngưỡng duy nhất là ô biên với sai khác 0,0000643242. Bảng LISA độc lập khớp 8.154/8.333 nhãn cuối và ghi đủ 179 ô chênh lệch. | Phép LISA đối chiếu dùng NTL đã làm tròn 4 chữ số trong CSV và hạt hoán vị độc lập, nên chênh lệch nhãn được báo cáo rõ thay vì coi mọi ô khác là lỗi lập trình. Hai mốc 2014 và 2020 chưa chứng minh xu thế hằng năm liên tục. |
| Thượng Hải, Bảo An và Kỳ Môn (V11) | **Đã đối chiếu thực địa:** toàn bộ 15.330/15.330 ô đầy đủ nằm trong ngưỡng làm tròn CSV 4 chữ số; 1.846/1.847 ô cắt biên trong ngưỡng 0,00005 và 100% trong 0,0000501. Bảng kê phục hồi ghi đủ raster nguồn, CSV ứng dụng và kết quả từng ô biên. | Checkout Git hiện tại lưu báo cáo, bảng kê và mã băm SHA-256 thay vì bung sẵn toàn bộ tệp nhị phân lớn; không nên nhầm giới hạn đóng gói này với việc kiểm chứng chưa hoàn tất. |
| Siêu dữ liệu hỗ trợ quan sát A02 (Bảo An) | **Đã đối chiếu thực địa:** toàn bộ 7.148 ô trong CSV Bảo An có trạng thái `observed` và đủ 5 trường chất lượng hữu hạn ở mọi dòng; toàn bộ 32 cột chung giữa hai bản xuất trước và sau khớp 100% (bản sau bổ sung cột LISA). | Bảo An là trường hợp mọi ô đều có quan sát, nên chưa kiểm tra được hành vi thực tế khi một ô bị mất hoàn toàn dữ liệu vệ tinh. |
| Kỳ Môn 2016: radiance âm và số 0 có quan sát | **Đã đối chiếu thực địa:** 1.079/12.202 pixel nguồn hợp lệ có trung vị âm và bị cắt về 0; 49 ô của app bằng 0 theo phân lớp gốc, và 47/47 ô nằm trong vùng phủ nguồn khớp số 0 sau căn lưới. Xem chi tiết công thức, căn chỉnh và sai số ở [hướng dẫn bằng chứng](evidence/README-vi.md#kiểm-tra-g10g18-tại-kỳ-môn-2016-số-0-có-quan-sát). | Căn chỉnh gián tiếp qua lưới tham chiếu 2020; 23 ô biên nằm ngoài vùng cắt nguồn ROI; không có ô `no_observation` thực và chưa còn file raster 6 band gốc nội bộ năm 2016 để đối chiếu geotransform tuyệt đối. |
| GHSL tại Thượng Hải | **Đã đối chiếu thực địa:** gói kiểm chứng độc lập lưu đủ raster lưới gốc và kiểu ứng dụng, JSON kiểm chứng từng ô, mã băm, chương trình và báo cáo. Phép tính trên lưới gốc 100 m Mollweide tái lập chính xác `rho`, khoảng bootstrap và AUC trên 715 ô đủ điều kiện. | Cả hai khoảng tin cậy của `rho` đều chứa 0, cho thấy mẫu nội đô này chưa chứng minh được mối liên hệ đơn điệu khác 0 chứ không phải bằng chứng đồng thuận GHSL nói chung hay giá trị kinh tế. |
| Hiệu năng quy trình A02 (Bảo An) | Lượt Bảo An sau ghi nhận 37,6479 giây cho toàn quy trình và 26,4623 giây cho bước A02, so với 46,6687 giây và 25,0028 giây ở lượt trước. | Tổng thời gian toàn quy trình ngắn hơn nhưng riêng bước A02 không nhanh hơn trong lượt đo đơn lẻ này; cần đo lặp lại nhiều lần với cùng cấu hình. |

![Hình A02.1: Siêu dữ liệu hỗ trợ quan sát trong CSV Bảo An đã lưu. Mọi dòng đều có quan sát; chưa kiểm chứng ca thiếu thực sự.](figures/a02_observed.svg)

*Hình A02.1. Siêu dữ liệu hỗ trợ quan sát trong CSV Bảo An đã lưu. Mọi dòng đều có quan sát; chưa kiểm tra trường hợp thiếu dữ liệu thực tế. [Nguồn bằng chứng](evidence/audit-2026-11-15/verified_summary.json).*

![Hình A03.1: Đối chiếu độc lập nhãn LISA cuối tại Diên Khánh. NTL làm tròn và seed hoán vị độc lập giới hạn mức khớp tuyệt đối.](figures/a03_yanqing.svg)

*Hình A03.1. Đối chiếu độc lập nhãn LISA cuối tại Diên Khánh. NTL đã làm tròn và hạt hoán vị độc lập tạo ra 179 ô chênh lệch. [Nguồn bằng chứng](evidence/yanqing/README-vi.md).*

![Hình V11.1: Đối chiếu đa giác và raster tại ba địa bàn theo dung sai làm tròn CSV bốn chữ số; một ô cắt biên vượt ngưỡng theo giá trị tuyệt đối.](figures/v11_cross_location.svg)

*Hình V11.1. Đối chiếu đa giác và raster tại ba địa bàn theo dung sai làm tròn CSV bốn chữ số; một ô cắt biên vượt nhẹ ngưỡng tuyệt đối. [Nguồn bằng chứng](evidence/README-vi.md).*

![Hình A08/A09.1: Ước lượng Spearman và khoảng block-bootstrap GHSL Thượng Hải đã lưu. Cả hai khoảng chứa 0; không chứng minh quan hệ kinh tế.](figures/a08_ghsl.svg)

*Hình A08/A09.1. Ước lượng Spearman và khoảng block-bootstrap GHSL Thượng Hải đã lưu. Cả hai khoảng đều chứa 0; không chứng minh quan hệ kinh tế. [Nguồn bằng chứng](evidence/README-vi.md).*

Vị trí tệp, mã băm SHA-256 và các lệnh chạy kiểm tra nằm trong [hướng dẫn bằng chứng](evidence/README-vi.md). Mục [kiểm toán phát biểu khoa học](evidence/README-vi.md#kiểm-toán-phát-biểu-khoa-học) tách riêng phần có cơ sở từ tài liệu học thuật, phần đã kiểm thử mã nguồn và phần đã đối chiếu thực địa, vì trích dẫn lý thuyết không thay thế được phép kiểm thực nghiệm trên đầu ra của ứng dụng.

## Sổ theo dõi phạm vi kiểm toán

Đợt rà soát mã nguồn ban đầu dùng các mã `A01` đến `A12`. Bảng dưới tóm tắt trạng thái hiện nay; [ma trận câu hỏi kiểm toán đầy đủ](evidence/README-vi.md#ma-trận-câu-hỏi-kiểm-toán-đầy-đủ) ghi chi tiết câu hỏi, lý do, tệp bằng chứng, phương pháp kiểm tra, kết quả định lượng, dung sai và giới hạn của từng mục.

| Mã | Trạng thái và kết luận hiện nay |
| --- | --- |
| A01 | **Đã xác nhận (mã & toán học):** khoảng trống bỏ sót tệp kiểm thử Không-Thời gian trong CI trước đây đã được khắc phục; quy trình hiện tại chạy toàn bộ cây `tests/` qua hai job `core` và `ui-smoke`. |
| A02 | **Đã đối chiếu thực địa (ca đủ quan sát) / Cần thêm dữ liệu ngoài (ca thiếu quan sát):** cấu trúc trường hỗ trợ đã được xác minh trên Bảo An (7.148 ô đủ quan sát) và Kỳ Môn 2016 (49 ô số 0 do cắt radiance âm); độ nhạy khi thiếu dữ liệu đã đo trên mô phỏng, còn một cảnh vệ tinh thật mất quan sát vẫn cần bổ sung. |
| A03 | **Đã xác nhận & Đã đối chiếu thực địa:** khớp chuẩn số học tính tay và đối chiếu 8.154/8.333 ô tại Diên Khánh; muốn khái quát rộng hơn cần thêm địa bàn đa dạng hình thái và chuỗi năm liên tục. |
| A04 | **Đã xác nhận (mã & toán học):** một hàm `gini` dùng chung duy nhất cho toàn ứng dụng trả về `0,000000` cho `[5,5,5,5]`, `0,500000` cho `[0,0,10,10]`, `0,250000` cho `[1,2,3,4]` và `0` cho mẫu rỗng/toàn 0, khớp công thức cặp đôi độc lập trong sai số $10^{-12}$. Ba ca đầu vào không hợp lệ (`-0,1`, NaN, vô cực) đều báo `ValueError` thay vì âm thầm loại dòng. |
| A05 | **Đạt một phần:** môi trường kiểm thử đã cố định ESDA 2.10.0 và libpysal 4.15.1, nhưng `requirements.txt` cho ứng dụng vận hành và tệp khóa tái lập đầy đủ đa phiên bản vẫn chưa hoàn thiện. |
| A06 | **Đạt một phần:** các hàm thống kê lõi đã tách gọn vào thư mục `ntl/` kèm kiểm thử tích hợp qua ranh giới raster-lưới-UI-CSV; phần điều phối chính vẫn tập trung trong `app.py`. |
| A07 | **Đã xác nhận quy trình gộp khối / Cần thêm dữ liệu ngoài:** đường gộp khối MAUP chạy đúng theo thiết kế; chưa có đối chiếu thực địa chứng minh gộp trung bình các ô 500 m tương đương với trích xuất raster trực tiếp trên lưới 1.000 m mới dựng lại. |
| A08 | **Đã xác nhận & Đã đối chiếu thực địa:** sửa xong lỗi bảo toàn tổng lượng GHSL trên lưới gốc Mollweide 100 m và chuyển đổi hệ tọa độ; đối chiếu độc lập tại Thượng Hải đã hoàn tất với đầy đủ raster, JSON theo ô, chương trình và mã băm SHA-256 trong manifest phục hồi. |
| A09 | **Chỉ mang tính mô tả:** các mốc phân ngưỡng của `rho` (0,4 và 0,6) chỉ là quy ước hiển thị; tại Thượng Hải cả hai khoảng tin cậy đều chứa 0 nên chưa khẳng định được liên hệ đơn điệu khác 0. |
| A10 | **Đã xác nhận giới hạn bộ nhớ cục bộ:** cache LISA trong phiên giới hạn 5 bộ tham số và có hai hồ sơ đo hiệu năng Bảo An; chưa đo năng lực chịu tải đồng thời nhiều người dùng trên Streamlit Cloud. |
| A11 | **Đã xác nhận ngoại tuyến:** kiểm thử tích hợp mô phỏng và hai lượt xuất Bảo An (7.148 dòng khớp 100% ở 32 cột chung) bao phủ nhiều công đoạn; chưa có bài kiểm tra tự động đăng nhập Earth Engine thật từ giao diện kèm tình huống lỗi mạng chủ động. |
| A12 | **Đã xác nhận tự động kiểm tra hình thức:** 13 tài liệu Markdown được kiểm tra tự động về liên kết, cặp song ngữ Anh–Việt, dấu công thức toán học và ký tự cấm qua `check_docs.mjs`; việc đối chiếu ngữ nghĩa và lập luận khoa học vẫn cần đọc duyệt thủ công. |

![Hình A04.1: Ba phép kiểm Gini số học đã lưu với đầu vào không âm. Đây là kiểm tra công thức xác định, không phải kiểm chứng thực địa.](figures/a04_gini.svg)

*Hình A04.1. Ba phép kiểm Gini số học đã lưu với đầu vào không âm. Đây là kiểm tra công thức xác định, không phải kiểm chứng thực địa. [Nguồn bằng chứng](evidence/README-vi.md).*

## Phần có thể tái lập từ repo

| Phép kiểm | Lệnh hoặc dữ liệu | Phạm vi kiểm tra |
| --- | --- | --- |
| Bằng chứng Bảo An | `node validation/audit_public_evidence.mjs --check-result` | Kiểm tra số dòng, `grid_id`, các trường chất lượng A02, bản tóm tắt Diên Khánh và mã băm SHA-256 của bảng kê đã lưu. |
| Tài liệu và liên kết | `node validation/check_docs.mjs` | Kiểm tra 13 hướng dẫn Anh–Việt, liên kết nội bộ và cú pháp dấu công thức toán học. |
| Quy ước mã nguồn của ứng dụng | `python -m pytest -q tests` | Kiểm tra công thức số học, cấu trúc bảng, mặt nạ và giao diện bằng đầu vào đã lưu hoặc mô phỏng. |
| Đối chiếu raster ba địa bàn | [Quy trình nhiều địa bàn](cross_location/README-vi.md) và manifest phục hồi | Ghi lại phương pháp V11 đã hoàn tất, đầu vào, tệp ô biên, dung sai và kết quả; checkout hiện tại không bung sẵn gói nhị phân lớn để chạy lại trực tiếp. |

**Tái lập hình minh họa.** Chạy `node validation/generate_validation_figures.mjs` để sinh lại 31 hình SVG từ bằng chứng đã lưu; thêm cờ `--verify` để đối chiếu từng byte với các hình đang commit trong repo. Hai bộ tài liệu Anh–Việt dùng chung các hình SVG với chú thích tương ứng theo ngôn ngữ; hình minh họa chỉ trực quan hóa số liệu đã lưu chứ không tạo thêm bằng chứng thực địa mới.

## Giới hạn phương pháp

- NTL mỗi ô là trung bình bức xạ VIIRS hợp lệ theo tỷ lệ diện tích giao điểm ảnh. Giá trị âm hợp lệ được cắt về 0 ở đầu ra chính để tương thích lịch sử, còn tỷ lệ điểm ảnh âm và hỗ trợ quan sát được tách riêng ở các cột `dq_*`.
- Local Moran tính trên các ô lõi hoặc ô sáng đủ điều kiện với trọng số chuẩn hóa theo hàng; Global Moran ở bảng tổng quan tính trên toàn bộ ô với trọng số Queen nhị phân. Hai thống kê này dùng miền ô và chuẩn hóa khác nhau nên không thể thay thế cho nhau.
- Lượng trên từng điểm ảnh GHSL (diện tích xây dựng, dân số) được cộng theo tỷ lệ diện tích giao với đa giác ngay trên lưới gốc 100 m Mollweide, sau đó mới chia diện tích ô để lấy mật độ.
- Kiểm thử tự động, đối chiếu số liệu đã lưu và phép kiểm dịch vụ trực tiếp trả lời những câu hỏi khác nhau. Mỗi kết quả công bố cần nêu rõ đầu vào, phiên bản mã, địa bàn, năm, kích thước lưới và dung sai tương ứng.

## Các khoảng trống khoa học còn lại: G01-G18

Bảng dưới tổng hợp toàn bộ 18 vấn đề khoa học (`G01-G18`) từ [sổ G01-G18](scientific_closure_register.json), nối tiếp các kết quả `A01-A12`, `V11`, Diên Khánh, Bảo An và GHSL Thượng Hải ở trên. Lưu ý rằng sửa nhãn diễn giải cho chính xác hơn **không phải** kiểm chứng thực địa mới; các bằng chứng số học, manifest lưu trữ, dữ liệu và tên cột CSV lịch sử như `spatial_ar1_persistence`, `signed_dist_hh_km`, `0_Treated_HH` vẫn được giữ nguyên để không làm gián đoạn mã của người dùng, nhưng cách gọi không hàm ý đã nhận dạng được mô hình kinh tế hay nhân quả.

| Mã | Ưu tiên & Trạng thái | Phép kiểm và cách tính | Vì sao dùng phương pháp đó | Cách diễn giải, giới hạn và dữ liệu cần thêm |
| --- | --- | --- | --- | --- |
| G01 | P0 · **Chỉ mang tính mô tả** | Từ các ô High-High (HH), lấy khoảng cách Euclid giữa **tâm ô** và phân nhóm theo các vòng khoảng cách (0-2, 2-5, 5-10 km). | Cung cấp biến phân nhóm khoảng cách quanh HH có thể tái lập được mà không giả định tồn tại can thiệp ngoại sinh. | Chỉ là phân bố theo khoảng cách quanh HH, **không phải hiệu ứng lan tỏa nhân quả hay hồi quy gián đoạn (RDD)**. Giao diện đã bỏ nhãn nhân quả; muốn khẳng định nhân quả cần thiết kế can thiệp/ranh giới độc lập và kiểm tra tính liên tục. |
| G02 | P0 · **Chỉ mang tính mô tả** | Chuẩn hóa NTL thành `z`, tính độ trễ không gian `Wz`, và báo `Corr(z, Wz)` trên cùng một lát cắt thời gian. | Tách biệt tương quan không gian đồng thời giữa ô và láng giềng khỏi động học theo thời gian. | Giao diện nêu rõ `spatial_ar1_persistence` là `Corr(z, Wz)` cùng năm, **không phải** hệ số tự hồi quy không gian AR(1) hay kiểm định nghiệm đơn vị. Cần ước lượng mô hình không gian tường minh và phép kiểm tính dừng riêng nếu cần. |
| G03 | P1 · **Chỉ mang tính mô tả** | Áp ngưỡng bức xạ cố định 5/15/40 vào các giá trị NTL để gán nhóm cường độ sáng. | Tạo quy tắc phân tầng bức xạ tái lập được ngay cả khi chưa có nhãn kinh tế hay quy hoạch chuẩn. | `ntl_class_label` chỉ mô tả dải bức xạ, **không tự mang nghĩa** khu việc làm, CBD hay trình độ phát triển kinh tế. Cần dữ liệu sử dụng đất và biến kinh tế độc lập tại nhiều địa bàn để hiệu chuẩn. |
| G04 | P1 · **Cần thêm dữ liệu ngoài** | Tính `SOL_j = NTL_j × area_j`; cộng `SOL_j × exp(-tau × distance_ij)` trong bán kính đặt trước; so biến đổi thứ hạng và Jaccard top 10% theo bán kính, `tau`, và thử trên dữ liệu việc làm mô phỏng. | Kiểm tra xem chỉ số nhạy thế nào với tham số hạt nhân khoảng cách và trường hợp nguồn sáng trùng hoặc lệch khỏi vị trí việc làm biết trước. | Đây là **tiềm năng ánh sáng**, không đo thời gian đi lại hay tiếp cận thị trường thực; việc trừ kỳ vọng hoán vị không tạo biến công cụ ngoại sinh. Đã có bằng chứng độ nhạy trên Bảo An 2020 và lưới mô phỏng 335 ô; vẫn cần dữ liệu việc làm, dân số, chi phí vận tải thực tế khớp địa bàn-thời gian. |
| G05 | P1 · **Cần thêm dữ liệu ngoài** | Chọn tâm từ cụm HH có ý nghĩa lớn nhất theo trọng số `SOL`; hồi quy WLS theo diện tích của `log1p(NTL)` lên khoảng cách tâm; so độ dốc và $R^2$ với tâm biết trước (mô phỏng) và các tâm thay thế (Bảo An). | Phát hiện độ nhạy nội sinh khi chính dữ liệu NTL vừa được dùng để chọn tâm vừa là biến phụ thuộc trong phương trình gradient. | $R^2$ nội mẫu cao **không xác nhận tâm CBD kinh tế**. Bảo An chưa có dữ liệu tâm việc làm độc lập; cần tọa độ CBD, POI hoặc trung tâm hoạt động xác minh độc lập cùng thời kỳ 2020 để đánh giá độ lệch kinh tế. |
| G06 | P1 · **Chỉ mang tính mô tả** (suy luận có điều kiện) | Xét bốn tỷ lệ đuôi dương 5/10/15/20%, ước lượng Hill và KS; chạy 399 lần bootstrap Pareto **ước lượng lại alpha nhưng giữ cố định ngưỡng `u` và `k`**; so AICc với đuôi mũ và lognormal cắt trái tại cùng `u`. | Phân biệt p-value KS tiệm cận cũ (vốn quá lạc quan khi alpha vừa khớp từ mẫu) với phân phối độ phù hợp có điều kiện và các phân phối đuôi cạnh tranh. | Không bác bỏ KS hay có AICc thấp nhất **không chứng minh quy luật Pareto không gian** vì bootstrap giữ nguyên `u` và giả định iid (chưa có phụ thuộc không gian). Đã bỏ đánh dấu thành công xanh cho `power_law_ok`; muốn khẳng định quy luật thực địa cần tái chọn ngưỡng `u` trong mô phỏng null không gian. |
| G07 | P1 · **Chỉ mang tính mô tả** | Tính `signed_dist_hh_km` từ **tâm ô** tới tâm ô HH gần nhất theo quy tắc mã nguồn. | Minh bạch đại lượng hình học thực sự đang tính thay vì gọi nhầm khoảng cách tâm ô là khoảng cách tới biên cụm. | Không dùng thay cho khoảng cách hình học tới đường biên đa giác cụm HH nếu chưa tính trực tiếp từ ranh giới đa giác trên nhiều hình thái lưới. |
| G08 | P1 · **Đã xác nhận (mã & toán học)** | Ép điều kiện `year_t0 < year_t1` trong hàm lõi và giao diện; kiểm thử tự động từ chối cặp năm bằng nhau hoặc đảo ngược. | Bảo đảm thứ tự thời gian hợp lệ cho phép so sánh hai mốc. | Là ràng buộc thứ tự thời gian, không nhận dạng nhân quả và không cho biết diễn biến các năm ở giữa. Bằng chứng hai kỳ cũ được giữ nguyên. |
| G09 | P1 · **Đã xác nhận (mã) / Cần thêm dữ liệu ngoài (dài hạn)** | Lập ma trận chuyển nhóm tứ phân vị, chỉ tính chỉ số Shorrocks `(4 - trace(P))/3` **khi cả 4 phân vị nguồn đều có ô** (tối thiểu 12 ô đủ điều kiện); trả về `NaN` nếu có phân vị nguồn rỗng. | Tránh biến hàng toàn 0 (không phải phân phối xác suất) thành đóng góp giả vào chỉ số dịch chuyển, vốn có thể cho giá trị dương ngay cả khi mọi ô đứng yên. | Bảng chuyển tiếp 2 mốc mới mô tả biến động ngắn hạn; chưa kiểm chứng tính dừng hay giả định chuỗi Markov dài hạn (cần panel nhiều năm và kiểm tra độ nhạy đồng hạng). |
| G10 | P1 · **Cần thêm dữ liệu ngoài** | Tách biệt `dq_mean_valid_months` (số tháng hợp lệ) với tổng lượt quan sát `cf_cvg_total` (dải tùy chọn mới) và đối chiếu `dq_observed_fraction`, mặt nạ trên từng `grid_id`. | Một tháng có thể chứa nhiều lượt quét không mây; số tháng, tổng lượt quan sát và tỷ lệ diện tích được phủ trả lời ba câu hỏi đo lường khác nhau. | Bảo An và Kỳ Môn đều có quan sát ở 100% ô nên chưa kiểm nghiệm được chính sách cho ô **không có quan sát thực**, và cũng chưa chứng minh cách đánh trọng số theo `cf_cvg` là tối ưu. Cần một cảnh VIIRS thực bị thiếu quan sát kèm `cf_cvg` độc lập. |
| G11 | P1 · **Cần thêm dữ liệu ngoài** | Sàng lọc phạm vi để từ chối vùng cực hoặc qua đường đổi ngày khi dùng một múi UTM, đồng thời cảnh báo vùng rộng cần đối chiếu trắc địa. | Phép chiếu UTM phẳng làm méo khoảng cách và diện tích khi vùng nghiên cứu trải quá rộng hoặc nằm ở vĩ độ cực đoan. | Đã đo sai lệch diện tích UTM trên Bảo An (0,13%) và Kỳ Môn (0,07%); bộ sàng lọc chỉ là cảnh báo phạm vi chứ chưa tự chứng nhận sai số toàn cầu. Cần chuẩn trắc địa độc lập cho vùng rộng/đặc biệt. |
| G12 | P2 · **Đã xác nhận (mã & ngữ nghĩa)** | Tách cờ mô tả (`descriptive_high_I` từ `I > 0,3`) khỏi cờ suy luận (`resid_moran_inference_performed`) khi lưới quá lớn không chạy hoán vị. | Độ lớn của hệ số tự tương quan `I` không tự thay thế được p-value hay phân phối tham chiếu dưới giả thuyết không. | Khi bỏ qua phép kiểm hoán vị ở lưới lớn, chỉ được diễn giải Moran phần dư là mức độ tự tương quan mô tả; muốn suy luận ý nghĩa cần phép kiểm và phân phối tham chiếu hợp lệ. |
| G13 | P2 · **Chỉ mang tính mô tả** (cảnh báo lệch năm) | Ghi nhận và cảnh báo trên giao diện/CSV độ lệch năm `GHSL - VIIRS` khi epoch 5 năm của GHSL không trùng với năm VIIRS. | GHSL chỉ phát hành theo các mốc 5 năm nên phép đối chiếu cắt ngang dễ bị lệch thời điểm nếu không đánh dấu rõ. | Khi hai nguồn lệch năm, tương quan chỉ có giá trị tham khảo bối cảnh; muốn đối chiếu đồng thời cần khớp đúng năm hoặc kiểm chứng độ nhạy theo thời gian. (Kết quả Thượng Hải 2020 không bị ảnh hưởng.) |
| G14 | P2 · **Chỉ mang tính mô tả** | Tính Jaccard hai tập HH, tần suất lõi, độ dao động theo seed, dịch tâm và giữ các ngưỡng 0,70/0,50 như quy ước thực hành (hiển thị nhãn heuristic thay vì đạt chuẩn thống kê). | Đếm bằng nhau số ô HH chưa cho biết **vị trí** điểm nóng có chồng lấn và ổn định thực sự hay không. | Các mốc Jaccard/SD/cự ly là quy ước kinh nghiệm để chẩn đoán độ nhạy, không kèm p-value hay tính phổ quát được xác nhận nếu chưa đo trên nhiều kịch bản thực địa. |
| G15 | P2 · **Đã xác nhận (mã & ngữ nghĩa)** | Kiểm tra và giữ đúng định nghĩa `moran_I_lit` là trung bình Local Moran I trên tập được kiểm định, tách biệt với Global Moran I. | Local Moran và Global Moran dùng tập ô, chuẩn hóa trọng số và mục tiêu thống kê khác nhau. | Không bao giờ gọi trung bình Local I là hệ số Global Moran I trên giao diện, tệp xuất hoặc báo cáo phân tích. |
| G16 | **Đã xác nhận (nhận dạng nguồn)** | Đối chiếu mã sản phẩm NOAA `VCMSLCFG` giữa tài liệu hướng dẫn, hằng số `GEE_DATASET` trong mã nguồn và kiểm thử tự động. | Đổi phiên bản sản phẩm vệ tinh có thể làm thay đổi bước lọc ánh sáng lạc, mặt nạ mây và tính so sánh giữa các năm. | Xác nhận **đúng nguồn sản phẩm được sử dụng**, không chứng nhận độ chính xác vật lý của cảm biến; chỉ cần kiểm tra lại nếu nâng cấp mã tập dữ liệu GEE. |
| G17 | P1 · **Cần thêm dữ liệu ngoài** | Trên lưới 64 ô, chạy mô phỏng Gaussian biết trước H₀/H₁ (400 lượt/cấu hình) và mô phỏng LISA thực tế (24 lượt/cấu hình, 999 hoán vị), so raw, BH và BY theo `FDP = V/max(R,1)`. | Muốn ước lượng FDR thực nghiệm buộc phải biết giả thuyết nào thực sự đúng, còn việc thay đổi cấu trúc phụ thuộc không gian giúp vạch rõ giới hạn giả định PRDS. | Giao diện đã bổ sung cảnh báo giới hạn FDR; các mô phỏng Gaussian cho thấy hành vi khi p-value hợp lệ, chứ **không chứng minh** p hoán vị Local Moran ngoài thực địa hợp lệ hay thỏa điều kiện PRDS. |
| G18 | P1 · **Cần thêm dữ liệu ngoài** | Tạo lưới mô phỏng 144 ô (106 dương, 28 số 0 quan sát, 10 ô thiếu điền 0) và chạy LISA theo ba chính sách trước/sau BH; đồng thời viết trình kiểm tra thực địa từ chối cảnh đủ quan sát. | Cô lập xem việc nhầm ô thiếu dữ liệu với ô tối thực sự làm đổi quần thể chuẩn hóa, bậc láng giềng và họ kiểm định đến mức nào. | Chênh lệch HH/LL chỉ đo **độ nhạy trong kịch bản mô phỏng**; kết quả Kỳ Môn 2016 mới xác nhận nguồn gốc số 0 do cắt radiance âm. Vẫn cần một cảnh VIIRS thực bị mất quan sát kèm nguồn đối chứng độc lập. |

**G09: Sửa có giới hạn (chỉ số Shorrocks).** Công thức Shorrocks bốn nhóm trước đây tính `(4 - trace(P)) / 3` ngay cả khi một hoặc nhiều phân vị ban đầu không có ô nào, dẫn tới những hàng toàn số 0 trong bảng chuyển tiếp. Các hàng toàn 0 không phải phân phối xác suất. Trên lưới thử nghiệm 4×4 ô đầy đủ gồm 8 ô NTL bằng 0 và 8 ô có cùng mức sáng đều giữ nguyên qua hai kỳ, công thức cũ trả về **0,6667** dù không có ô nào chuyển nhóm. Hàm đã sửa trả về `NaN` kèm trạng thái `undefined_empty_initial_quartile` và liệt kê phân vị nguồn rỗng (đồng thời yêu cầu tối thiểu 12 ô đủ điều kiện); trường hợp đủ cả 4 nhóm và đứng yên vẫn trả về **0**. Để tương thích ngược, bảng Markov cũ vẫn giữ hàng 0 khi xuất nhưng giao diện cảnh báo đây là giá trị chưa xác định. Đây là phép kiểm bất biến số học, **không phải** kiểm chứng thực địa mới hay xác nhận giả định Markov dài hạn.

### Tổng hợp biện pháp kỹ thuật và lộ trình G01-G18

Bảng trạng thái chuẩn đọc bằng máy nằm tại [scientific_closure_register.json](scientific_closure_register.json), tách rõ ba tầng: *đã sửa và kiểm thử số học*, *đại lượng mô tả có giới hạn phát biểu*, và *kết luận đòi hỏi dữ liệu thực ngoài repo*. Việc ghi nhận giới hạn diễn giải giúp diễn đạt trung thực chứ không có nghĩa mã nguồn xuất hiện lỗi mới.

- **Các biện pháp bảo vệ đã triển khai:** Bổ sung tùy chọn cộng **số lượt quan sát** `cf_cvg_total` từ Earth Engine tách biệt với số tháng hợp lệ (`G10`); thêm sàng lọc metadata A02 và bộ chương trình đối chiếu khi gặp cảnh thiếu quan sát thực (`G10/G18`); tách cờ suy luận Moran phần dư khỏi ngưỡng mô tả `I > 0,3` (`G12`); thêm cảnh báo lệch mốc GHSL–VIIRS (`G13`) và cảnh báo giới hạn kiểm soát FDR thực địa (`G17`). Các bổ sung này **không** làm thay đổi trung vị VIIRS vận hành, thuật toán Local Moran, Gini, mô phỏng G17 hay bằng chứng V11 đã lưu.
- **Quy trình thu thập bằng chứng thực địa G10/G18 (áp dụng khi tìm được cảnh bị mất quan sát thật):** (1) Lưu CSV A02 thực và GeoJSON đa giác ô của **cùng** địa phương, lưới và năm (không dùng lại Bảo An vì mọi ô đều đã quan sát đủ). (2) Trích xuất độc lập ba lớp `ref_observed_fraction`, `ref_mean_valid_months`, `ref_cf_cvg_total` trên lưới pixel nguồn bằng [script Earth Engine](g10_independent_support_gee.js) sau khi cập nhật đúng năm và vùng nghiên cứu. (3) Chạy `python validation/g10_reference_zonal.py --source-raster SOURCE.tif --grid-geojson CELLS.geojson --year YEAR --trusted-gee-export --out REFERENCE.csv` ([mã nguồn](g10_reference_zonal.py)), kiểm tra mã băm và xuất xứ tác vụ. (4) Chạy `python validation/g10_g18_field_audit.py --input REAL_A02_CELLS.csv --out-dir OUTPUT_DIR --independent-reference REFERENCE.csv` ([mã nguồn](g10_g18_field_audit.py)). Chương trình yêu cầu 30 đến 20.000 ô, tọa độ chiếu cùng EPSG, có ít nhất một ô không quan sát và một ô NTL sau cắt bằng 0 nhưng có hỗ trợ, đồng thời tự động từ chối dữ liệu đủ quan sát hoặc thiếu metadata. Đầu ra gồm bảng CSV từng ô và tệp JSON lưu hash, seed cùng các thước đo chênh lệch (lưu ý: khớp số học với nguồn tham chiếu vẫn chưa tự chứng minh mô hình trọng số theo `cf_cvg` là tối ưu).
- **Những kết luận bắt buộc cần dữ liệu ngoài mới có thể khẳng định:** tiếp cận thị trường kinh tế (`G04`), tâm CBD thực (`G05`), quy luật Pareto không gian thực địa (`G06`), sai lệch LISA trên cảnh VIIRS thực thiếu quan sát (`G10/G18`), hiệu chuẩn FDR thực địa (`G17`), độ chính xác trắc địa ở vùng cực/trải rộng (`G11`), và tính dừng Markov nhiều năm (`G09`). Đây là ranh giới của kết luận khoa học, không phải yêu cầu chạy lại các kiểm chứng A02/V11/GHSL đã hoàn thành.
- **Quy chuẩn báo cáo khi công bố kết quả:** luôn nêu rõ phiên bản raster, địa bàn-năm, trạng thái hỗ trợ A02, hệ tọa độ/kích thước lưới, chính sách xử lý ô 0, số hoán vị và họ kiểm định, độ nhạy không gian cùng đúng đại lượng thực sự được tính. CI xanh hoặc kiểm thử mô phỏng không thay thế được chứng cứ kinh tế, nhân quả hay kiểm soát FDR ngoài thực tế.

### G04: Tiềm năng NTL có trọng số khoảng cách và kiểm chứng độ nhạy

**Dữ liệu thực sự được dùng và dữ liệu không có trong phép tính.** Trong ứng dụng vận hành, chỉ số này chỉ sử dụng bức xạ NTL VIIRS, diện tích ô, tọa độ phẳng trên lưới chiếu và tham số hàm suy giảm khoảng cách. `SOL = NTL × diện tích ô`; khoảng cách Euclid chỉ đo độ gần nhau về mặt địa lý chứ không phải thời gian di chuyển hay chi phí vận tải thực tế. **Ứng dụng không nạp dữ liệu việc làm, dân số, thu nhập, sức mua, kết quả thị trường hay mạng lưới giao thông để tính chỉ số này.** Biến "việc làm" xuất hiện trong thử nghiệm dưới đây hoàn toàn do mã kiểm chứng tự sinh ra để kiểm tra hành vi của chỉ số, không phải khảo sát thực tế và không đi vào mã vận hành. Nhờ vậy phép tính chạy độc lập không cần số liệu kinh tế, nhưng cũng vì thế chưa thể khẳng định nó đo lường tiếp cận thị trường kinh tế.

**Đại lượng được kiểm tra và lý do.** Mã nguồn hiện hành tính $P_i=\sum_{j\ne i}w_{ij}\mathrm{SOL}_j$ và dạng đã trừ kỳ vọng không gian $`\widetilde{P}_i = P_i - \overline{\mathrm{SOL}}_{core}\sum_{j \ne i} w_{ij}`$, với $w_{ij}=\exp(-\tau d_{ij})$ cắt trong một bán kính Euclid cố định trên lưới. Ở cấu hình mặc định, $\tau=0,5$ mỗi km và bán kính 5 bước trên lưới 500 m tương ứng **2,5 km** (khoảng cách làm trọng số giảm một nửa là khoảng 1,386 km). Vì phép biến đổi này chỉ trừ đi **kỳ vọng dưới một phép hoán vị không giới hạn các giá trị SOL giữa các ô lõi**, nó giúp tách bớt phần tổng trọng số thuần túy do hình dạng ranh giới (hiệu ứng biên), chứ **không** đo chi phí giao thông hay tạo ra biến ngoại sinh kiểu tái định tâm theo phân bổ cú sốc phản thực. (Đẳng thức toán học của kỳ vọng đã được kiểm tra ở T07 trước đây nên không chạy lại.)

**Thí nghiệm mô phỏng với bề mặt việc làm biết trước.** Trên lưới không đều gồm 335 ô, nguồn việc làm giả lập được tạo trước; sau đó trường ánh sáng mới được sinh ra có liên hệ với việc làm (kèm nhiễu), cộng thêm một nguồn sáng mạnh không đại diện cho việc làm, hoặc bị xáo trộn vị trí ngẫu nhiên một lần theo seed (đối chứng mô tả, không phải kiểm định hoán vị). Ở cấu hình mặc định, tương quan thứ hạng Spearman giữa **tiềm năng NTL đã trừ kỳ vọng** và **tiềm năng việc làm giả lập** thay đổi như sau:

| Kịch bản NTL nhân tạo | Tương quan với tiềm năng việc làm nhân tạo |
| --- | ---: |
| Ánh sáng được sinh có liên hệ trực tiếp với việc làm | 0,9361 |
| Thêm nguồn chiếu sáng mạnh không đại diện việc làm | 0,4393 |
| Xáo vị trí NTL một lần theo seed | -0,2513 |

Các con số này cho thấy phép tính có thể phản ánh tốt bề mặt hoạt động khi ánh sáng gắn chặt với việc làm (0,9361), nhưng lập tức suy giảm mạnh (còn 0,4393) nếu xuất hiện các nguồn sáng phi kinh tế như hạ tầng giao thông hay nhà máy tự động ít lao động, và đảo chiều khi cấu trúc không gian bị phá vỡ (-0,2513). Tuy nhiên, đây là độ nhạy theo **cơ chế tạo dữ liệu giả định** chứ không phải độ chính xác kinh tế thực địa vì ánh sáng được sinh trực tiếp từ chính bề mặt việc làm mô phỏng.

![Hình G04.1: Độ nhạy so với tiềm năng việc làm nhân tạo. Trường sáng đồng hướng được sinh trực tiếp từ việc làm giả lập, không phải dữ liệu kinh tế độc lập.](figures/g04_construct.svg)

*Hình G04.1. Độ nhạy so với tiềm năng việc làm nhân tạo. Trường sáng đồng hướng được sinh trực tiếp từ việc làm giả lập, không phải dữ liệu kinh tế độc lập. [Nguồn bằng chứng](evidence/g04_ntl_potential/summary.json).*

**Độ nhạy tham số trên NTL thực tại Bảo An (2020, 500 m).** Tái sử dụng đúng CSV gốc **7.148 ô** đã kiểm tra A02 (100% ở trạng thái `observed`). Có **6.186 ô lõi đầy đủ** đi vào phép tính trọng số khoảng cách; 962 ô biên vẫn giữ trong tệp kết quả theo mã ô nhưng để trống chỉ số tiềm năng (1 dòng không thuộc lõi có trường không hợp lệ được loại bỏ thay vì tự điền dữ liệu). So với cấu hình mặc định trên cùng tập ô lõi qua các mức $\tau\in\{0,25; 0,5; 1,0\}$ mỗi km:

| Bán kính (bước lưới) | Bán kính tối đa | Khoảng tương quan Spearman theo $\tau$ | Khoảng Jaccard của nhóm 10% cao nhất |
| --- | --- | --- | --- |
| 3 | 1,5 km | 0,9855 đến 0,9891 | 0,7813 đến 0,8152 |
| 5 | 2,5 km | 0,9984 đến 1,0000 | 0,9344 đến 1,0000 |
| 8 | 4,0 km | 0,9733 đến 0,9985 | 0,7839 đến 0,9527 |

Vì phân bố ánh sáng đô thị trơn và tập trung cao, thứ hạng tổng thể giữa các cấu hình gần nhau rất ổn định (Spearman trên 0,97), nhưng danh tính nhóm 10% ô đứng đầu dịch chuyển đáng kể khi đổi bán kính từ 2,5 km sang 1,5 km hoặc 4,0 km (Jaccard xuống tới ~0,78). Ở cấu hình mặc định, tương quan thứ hạng giữa tiềm năng NTL thô và thành phần kỳ vọng chỉ phụ thuộc hình học là **0,4085**, giảm xuống còn **0,1758** sau khi trừ kỳ vọng; điều này minh họa vì sao bước trừ kỳ vọng giúp giảm bớt thiên lệch hình học vùng biên dù không tạo ra độc lập thống kê hoàn toàn. Lưu ý rằng các giá trị âm (50,73% số ô đủ điều kiện) chỉ mang nghĩa **thấp hơn kỳ vọng hoán vị tham chiếu**, không hàm ý việc làm hay tiếp cận thị trường mang giá trị âm.

![Hình G04.2: Độ nhạy Jaccard của nhóm 10% cao nhất theo bán kính và hệ số suy giảm trên NTL thực Bảo An 2020.](figures/g04_kernel.svg)

*Hình G04.2. Độ nhạy Jaccard của nhóm 10% cao nhất theo bán kính và hệ số suy giảm trên NTL thực Bảo An 2020. [Nguồn bằng chứng](evidence/g04_ntl_potential/summary.json).*

**Bằng chứng lưu trữ đầy đủ:** [chương trình tái lập](g04_ntl_potential_experiment.py), [CSV đầu vào nhân tạo 335 ô có quy mô việc làm](evidence/g04_ntl_potential/synthetic_input.csv), [1.005 kết quả cấp ô nhân tạo ở cấu hình mặc định](evidence/g04_ntl_potential/synthetic_cell_results.csv), [kết quả cấp ô theo 7.148 ID Bảo An](evidence/g04_ntl_potential/baoan_cell_results.csv), [bảng 36 trường hợp độ nhạy](evidence/g04_ntl_potential/sensitivity.csv) và [JSON gồm mã băm SHA-256 nguồn, phiên bản thư viện, định nghĩa và giới hạn](evidence/g04_ntl_potential/summary.json). CSV gốc Bảo An được bảo quản ở `validation/evidence/a02_post_pr27/`; CI kiểm tra tái lập đúng từng byte cả 5 tệp mới này.

**Phạm vi kết luận và bước tiếp theo:** Các thử nghiệm trên đã định lượng đầy đủ độ nhạy thuật toán trên dữ liệu mô phỏng và bức xạ VIIRS thực, nhưng không chứng minh ý nghĩa kinh tế. Để hiệu chuẩn chỉ số như thước đo tiếp cận thị trường thực sự, cần dữ liệu việc làm hoặc dân số thu thập độc lập cùng thời kỳ và lưới không gian, kết hợp chi phí giao thông thực tế và tốt nhất là có biến kết quả thị trường để đối chiếu (xem [Donaldson và Hornbeck, 2016](https://doi.org/10.1093/qje/qjw002) về tiếp cận thị trường và [Borusyak và Hull, 2023](https://doi.org/10.3982/ECTA19367) về điều kiện xác định cú sốc ngoại sinh khi tái định tâm).

### G06: Kiểm chứng đuôi Pareto bằng bootstrap có điều kiện

**Ước lượng Hill không đồng nghĩa xác nhận phân phối Pareto.** Ứng dụng hiện ước lượng số mũ Hill cho 10% ô lõi sáng nhất có NTL dương, còn hàm `ntl.lisa_diagnostics.ks_pareto` báo **p-value KS theo công thức tiệm cận chuẩn**, ngay cả khi tham số $\alpha$ vừa được ước lượng từ chính tập mẫu đang kiểm định. Dù kiểm thử T09 trước đây đã xác nhận phần lập trình công thức không có lỗi số học, p-value tiệm cận đó vốn giả định tham số biết trước nên thường **quá lạc quan** (khó bác bỏ giả thuyết Pareto hơn thực tế). G06 giữ nguyên mã ước lượng và cấu trúc CSV vận hành để đảm bảo tương thích, đồng thời thiết kế kiểm định chặt hơn nhằm đo mức độ sai khác này.

**Thiết kế kiểm chứng và lý do chọn bootstrap ước lượng lại alpha.** Thí nghiệm chọn trước 4 tỷ lệ cắt đuôi: 5%, 10%, 15% và 20% số ô lõi có NTL dương. Ở mỗi tỷ lệ, ngưỡng `u` là giá trị thứ `k+1` từ trên xuống (khớp quy tắc Hill hiện hành), `k` ô sáng nhất lập thành mẫu đuôi. Tính $\widehat\alpha=1/\overline{\log(x/u)}$ và thống kê KS $D_{\mathrm{obs}}$ so với phân phối Pareto có điều kiện vừa khớp. Sau đó sinh **399 mẫu bootstrap tham số từ chính phân phối Pareto đó** với `u` và `k` cố định, **ước lượng lại $\alpha$ trên từng mẫu bootstrap** rồi mới tính $D^*$. Nhờ bước ước lượng lại $\alpha$, phân phối tham chiếu của $D^*$ phản ánh đúng việc tham số được khớp từ mẫu; p-value bằng $(1+\#\{D^{*}\ge D_{\mathrm{obs}}\})/(399+1)$ (mức nhỏ nhất có thể ghi là **0,0025**). Song song, hai phân phối cạnh tranh là phân phối mũ của phần vượt ngưỡng và **lognormal bị cắt trái tại chính ngưỡng `u`** cũng được ước lượng trên cùng `k` quan sát để so sánh bằng AICc có điều kiện (tránh sai lầm so sánh hàm hợp lý vô điều kiện của lognormal với hàm hợp lý có điều kiện của Pareto).

**Giới hạn của phương pháp này:** Bootstrap vẫn **giữ cố định `u`, `k` và giả định các quan sát vượt ngưỡng độc lập cùng phân phối (iid)** chứ chưa tối ưu lại ngưỡng `u` trong từng lần lặp như quy trình đầy đủ của [Clauset, Shalizi và Newman (2009)](https://doi.org/10.1137/070710111), và cũng chưa tính đến tương quan không gian giữa các ô VIIRS kề nhau.

**Kiểm chứng năng lực phân biệt trên 3 phân phối nhân tạo (mỗi trường 5.000 quan sát độc lập):**

| Phân phối sinh dữ liệu biết trước | Khoảng p-value KS bootstrap | So sánh ứng viên bằng AICc có điều kiện |
| --- | ---: | --- |
| Pareto, alpha thật bằng 2,5 | 0,4050 đến 0,8075 | Pareto có AICc thấp nhất ở 3/4 ngưỡng, lognormal ở 1/4 |
| Lognormal | 0,0025 đến 0,0850 | Lognormal cắt ngưỡng có AICc thấp nhất ở 4/4 ngưỡng |
| Exponential có dịch gốc | 0,0025 đến 0,0500 | Exponential có AICc thấp nhất ở 3/4, lognormal cắt ngưỡng ở 1/4 |

Kết quả cho thấy bootstrap ước lượng lại $\alpha$ phân biệt khá tốt ở các ngưỡng vừa và rộng, còn tại ngưỡng hẹp 5% cho dữ liệu lognormal (p = 0,085), phép kiểm KS đôi khi thiếu lực phân biệt do cỡ mẫu đuôi ít. Vì vậy không bác bỏ ở một ngưỡng ngắn đơn lẻ không đủ để kết luận dữ liệu tuân theo quy luật Pareto.

**Kết quả trên NTL thực Bảo An năm 2020 (6.186 ô lõi có NTL dương từ 7.148 ô):**

| Nhóm ô lõi sáng nhất | Số ô đuôi `k` | Hệ số Hill | p-value KS tiệm cận cũ | p-value KS bootstrap ước lượng lại alpha | AICc có điều kiện tốt nhất |
| --- | ---: | ---: | ---: | ---: | --- |
| 5% | 309 | 5,6726 | 0,00665 | 0,0025 | Pareto |
| 10% (mặc định ứng dụng) | 618 | 5,5904 | 0,09511 | 0,0225 | Pareto |
| 15% | 927 | 4,6953 | 0,000009 | 0,0025 | Lognormal cắt ngưỡng |
| 20% | 1.237 | 4,0730 | Rất gần 0 ở độ chính xác hiển thị | 0,0025 | Lognormal cắt ngưỡng |

**Vì sao kết quả lại như vậy và cách diễn giải:** Ở ngưỡng mặc định 10% (618 ô), công thức KS tiệm cận cũ cho p = 0,09511 (không bác bỏ ở mức 5%), trong khi bootstrap ước lượng lại $\alpha$ hạ p-value xuống **0,0225** (dưới 0,05). Sự chênh lệch này chứng minh trực tiếp rằng bỏ qua bước tái ước lượng $\alpha$ làm kiểm định cũ bị lạc quan giả tạo; do đó giao diện đã bỏ nhãn đạt chuẩn màu xanh cho `power_law_ok`. Đồng thời, việc AICc chọn Pareto ở 5% và 10% dù bootstrap p = 0,0025 ở 5% **không hề mâu thuẫn**: AICc chỉ là so sánh **tương đối** giữa 3 ứng viên đang xét (ứng viên tốt nhất trong 3 mô hình vẫn có thể khớp kém về mặt tuyệt đối), và khi mở rộng đuôi sang 15%–20%, lognormal bị cắt lại khớp tốt hơn Pareto. Dù vậy, vẫn chưa thể dùng 0,0225 để kết luận bác bỏ hoàn toàn quy luật đuôi trên thực địa vì bootstrap này chưa hiệu chỉnh tự tương quan không gian giữa các ô kề nhau.

![Hình G06.1: P-value bootstrap Pareto độc lập có điều kiện, ước lượng lại hệ số tại bốn tỷ lệ đuôi cố định; đường đứt nét biểu thị 0,05.](figures/g06_pareto.svg)

*Hình G06.1. P-value bootstrap Pareto độc lập có điều kiện, ước lượng lại hệ số tại bốn tỷ lệ đuôi cố định; đường đứt nét biểu thị 0,05. [Nguồn bằng chứng](evidence/g06_pareto_tail/summary.json).*

![Hình G06.2: Hàm sống có điều kiện log-log của 618 quan sát NTL lõi dương cao nhất tại Bảo An và Pareto fitted với ngưỡng cố định 10%. Chỉ giảm mật độ điểm hiển thị để dễ đọc.](figures/g06_ccdf.svg)

*Hình G06.2. Hàm sống có điều kiện log-log của 618 quan sát NTL lõi dương cao nhất tại Bảo An và Pareto fitted với ngưỡng cố định 10%. Chỉ giảm mật độ điểm hiển thị để dễ đọc. [Nguồn bằng chứng](evidence/g06_pareto_tail/baoan_tail_observations.csv).*

**Bằng chứng đầy đủ có thể tái lập:** [chương trình sinh phép kiểm](g06_pareto_tail_experiment.py), [5.000 đầu vào nhân tạo](evidence/g06_pareto_tail/synthetic_input.csv), [7.148 ô Bảo An gốc có cờ lõi, quan sát dương và thứ hạng](evidence/g06_pareto_tail/baoan_tail_observations.csv), [16 trường hợp phân phối/ngưỡng](evidence/g06_pareto_tail/tail_cases.csv), [6.384 lần bootstrap có hệ số alpha và KS sau ước lượng lại](evidence/g06_pareto_tail/bootstrap_replications.csv), và [JSON tổng hợp, phiên bản thư viện, mã băm SHA-256 và giới hạn](evidence/g06_pareto_tail/summary.json). CI đối chiếu khớp **từng byte của cả 5 tệp mới** trên bộ thư viện đã khóa phiên bản.

**Phạm vi kết luận và bước tiếp theo:** Cờ `power_law_ok` cũ chỉ nên đọc như một phép sàng lọc mô tả; kết quả hiện có **không chứng nhận NTL tuân theo quy luật Pareto thực địa**. Bước tiếp theo cần kết hợp bootstrap theo khối địa lý hoặc mô phỏng null có phụ thuộc không gian, kiểm tra tính ổn định theo thời gian và tái chọn ngưỡng `u` trong từng vòng lặp trên nhiều địa bàn độc lập.

### G05: Độ nhạy khi chọn tâm từ NTL khi ước lượng độ dốc và hệ số phù hợp

**Vấn đề nội sinh cần kiểm tra.** Ứng dụng tính `urban_gradient_decay` và `monocentric_r2` bằng cách lấy tâm từ trọng tâm `SOL` của cụm HH có ý nghĩa lớn nhất (hoặc ô kết hợp sáng nhất nếu không có cụm HH đạt điều kiện), rồi chạy hồi quy WLS theo diện tích của $\log(1+\mathrm{NTL}_i)$ lên khoảng cách Euclid tới chính tâm vừa chọn. Do **chính biến NTL vừa quyết định vị trí tâm vừa là biến được giải thích**, giá trị $R^2$ cao trong mẫu chỉ mô tả mức độ ánh sáng suy giảm đều quanh điểm sáng chính của vùng đó, không tự chứng minh đó là trung tâm kinh tế CBD hay đô thị đơn tâm thực sự. Công thức WLS và cấu trúc CSV cũ vẫn giữ nguyên, nhưng nhãn diễn giải trên giao diện đã được thu hẹp về đúng bản chất mô tả.

**Phần A: mô phỏng có tâm gốc đặt trước trên lưới 25 × 25 ô.** Để tách biệt ảnh hưởng của tâm tự chọn khỏi cấu trúc thực chưa biết, thí nghiệm cố định tâm sinh dữ liệu **trước khi** tạo trường ánh sáng, rồi tạo ba bề mặt dùng chung nhiễu nền: (1) chỉ có ánh sáng suy giảm quanh tâm gốc, (2) cộng thêm một nguồn sáng nhiễu không đại diện hoạt động kinh tế với biên độ 60, và (3) nguồn nhiễu mạnh với biên độ 170. Trên mỗi trường, gọi trực tiếp hàm `run_lisa` của ứng dụng (Queen, 999 hoán vị, BH-FDR mức 0,05, cụm tối thiểu 4 ô; mỗi trường lần lượt cho 1, 2 và 1 cụm HH đủ điều kiện) để quan sát tâm bị kéo lệch và sai khác về $R^2$, độ dốc $\gamma$:

| Bề mặt NTL nhân tạo | Khoảng lệch giữa tâm LISA và tâm sinh dữ liệu | R² theo tâm đã biết | R² theo tâm LISA | Độ dốc $\gamma$ theo tâm LISA, mỗi km |
| --- | ---: | ---: | ---: | ---: |
| Không có nguồn sáng gây nhiễu | 0,025 km | 0,874 | 0,874 | 0,3752 |
| Nguồn sáng không đại diện hoạt động, biên độ 60 | 0,090 km | 0,533 | 0,541 | 0,3067 |
| Nguồn sáng gây nhiễu mạnh, biên độ 170 | 6,335 km | 0,304 | 0,128 | 0,1059 |

**Giải thích cơ chế:** Kết quả bác bỏ định kiến đơn giản cho rằng chọn tâm nội sinh luôn làm thổi phồng $R^2$. Ở kịch bản nhiễu vừa (biên độ 60), $R^2$ tăng nhẹ khoảng 0,008; nhưng khi nguồn sáng phi kinh tế đủ mạnh (biên độ 170), thuật toán LISA bị kéo tâm ra ngoài tới **6,335 km** về phía nguồn nhiễu, làm độ dốc ước lượng rơi từ 0,2579 xuống **0,1059 mỗi km** và $R^2$ giảm mạnh khoảng **0,176** (từ 0,304 xuống 0,128). Ngoài ra, chương trình còn lưu **960 lần chạy** (80 lần lặp × 3 trường × các quy tắc chọn tâm thay thế nhanh như trọng tâm hình học, trọng số NTL và ô sáng nhất) trong `synthetic_replications.csv`; lưu ý không lấy độ phân tán của các quy tắc thay thế này để gán cho thuật toán chọn tâm cụm HH của production vì cụm HH chỉ chạy trên 3 bề mặt cố định trên.

![Hình G05.1: Khoảng cách sai lệch so với tâm sinh dữ liệu nhân tạo khi cường độ nguồn sáng không đại diện việc làm thay đổi.](figures/g05_center.svg)

*Hình G05.1. Khoảng cách sai lệch so với tâm sinh dữ liệu nhân tạo khi cường độ nguồn sáng không đại diện việc làm thay đổi. [Nguồn bằng chứng](evidence/g05_ntl_center/summary.json).*

**Phần B: độ nhạy trên NTL thực Bảo An 2020 (6.186 ô lõi từ 7.148 ô A02).** Không trích xuất lại VIIRS, tâm LISA lịch sử được khôi phục hình học từ cột `dist_to_core_km` (làm tròn 0,001 km) với sai lệch tái dựng trung vị chỉ **0,254 m** (phân vị 99% là **0,505 m**). So sánh cùng hồi quy WLS khi đổi qua lại giữa 4 định nghĩa tâm trên cùng 6.186 ô:

| Quy tắc chọn tâm Bảo An 2020 | Khoảng cách tới tâm NTL lịch sử | Độ dốc $\gamma$, mỗi km | R² nội mẫu |
| --- | ---: | ---: | ---: |
| Tâm NTL được chọn từ kết quả trước đây | 0 km | 0,02601 | 0,37988 |
| Trọng tâm hình học có trọng số diện tích | 33,000 km | 0,02736 | 0,10613 |
| Tâm theo trọng số NTL cùng năm | 22,833 km | 0,04070 | 0,34348 |
| Ô NTL sáng nhất cùng năm | 9,326 km | 0,02677 | 0,37505 |

**Giải thích:** Vì cả 4 hồi quy đều chạy trên cùng 6.186 ô và cùng biến phụ thuộc, mức chênh $R^2$ lên tới **0,274** (0,37988 so với 0,10613) bắt nguồn hoàn toàn từ quy tắc đặt tâm. Điều này chứng minh `monocentric_r2` phản ánh hình học phân bố ánh sáng quanh điểm tham chiếu được chọn, không phải phép kiểm xác nhận cấu trúc đơn tâm hay mức độ chính xác của CBD kinh tế (trọng tâm hình học tuy không phụ thuộc NTL nhưng cũng không phải trung tâm việc làm).

![Hình G05.2: Độ phù hợp gradient trên NTL thực Bảo An 2020 theo các cách chọn tâm; dùng cùng tập ô đủ điều kiện, không có chuẩn CBD độc lập.](figures/g05_gradient.svg)

*Hình G05.2. Độ phù hợp gradient trên NTL thực Bảo An 2020 theo các cách chọn tâm; dùng cùng tập ô đủ điều kiện, không có chuẩn CBD độc lập. [Nguồn bằng chứng](evidence/g05_ntl_center/summary.json).*

**Bằng chứng đầy đủ có thể chạy lại:** [mã chương trình](g05_ntl_center_experiment.py), [đầu vào nhân tạo 625 ô](evidence/g05_ntl_center/synthetic_input.csv), [1.875 dòng kết quả cấp ô nhân tạo](evidence/g05_ntl_center/synthetic_cell_results.csv), [960 dòng mô phỏng tâm thay thế](evidence/g05_ntl_center/synthetic_replications.csv), [7.148 ID Bảo An kèm khoảng cách các tâm](evidence/g05_ntl_center/baoan_cell_results.csv), [19 phép so sánh độ dốc và R²](evidence/g05_ntl_center/center_comparison.csv), và [JSON tổng hợp kèm SHA-256](evidence/g05_ntl_center/summary.json). CI đối chiếu khớp từng byte cả 6 tệp mới.

**Phạm vi kết luận và bước tiếp theo:** Để đánh giá độ đúng kinh tế của tâm tự chọn, cần đối chiếu với tọa độ CBD, trung tâm việc làm hoặc cụm POI được xác minh độc lập vào khoảng năm 2020 (đồng thời lưu ý nhiều đô thị có cấu trúc đa tâm hoặc phi tuyến nên mô hình đơn tâm không phải lúc nào cũng phù hợp; xem [nghiên cứu về độ dốc bức xạ ban đêm và mật độ đô thị](https://doi.org/10.1057/s41599-023-01884-8)).

### Kiểm chứng G17 dưới phụ thuộc không gian

Thí nghiệm G17 gồm **hai mô phỏng nhân tạo tách biệt** (cùng một phần bổ sung đối chiếu giả thuyết không từ pixel nguồn) nhằm phân biệt ba vấn đề thường bị gộp chung: (1) lập trình đúng công thức BH (đã xác nhận ở A03), (2) tính hợp lệ biên của p-value dưới giả thuyết không, và (3) sự phụ thuộc giữa các p-value lân cận.

**Phần A: mô hình Gaussian có giả thuyết đúng/sai biết trước để đo FDR thực nghiệm và lực kiểm định.** Trên lưới 64 ô (8×8) với ma trận hàng xóm Queen hoặc Rook chuẩn hóa hàng, tạo trường Gaussian phụ thuộc không gian theo công thức $z=D^{-1/2}(I-\rho W)^{-1}\epsilon$. Bước nhân với $D^{-1/2}$ chuẩn hóa phương sai biên từng ô về đúng 1, nhờ vậy dù các ô có tương quan không gian với nhau, mỗi p-value Gaussian hai phía dưới H₀ vẫn phân phối đều hợp lệ. Thử nghiệm $\rho\in\{0; 0,5; 0,8; -0,5\}$, 400 lần lặp/cấu hình tại $\alpha=0,05$; kịch bản có tín hiệu cộng thêm 2,75 độ lệch chuẩn vào 9 ô trung tâm xác định trước (55 ô còn lại giữ nguyên H₀). Đo `FDR thực nghiệm` = trung bình tỷ lệ bác bỏ sai $V/\max(R,1)$ (quy ước $0$ nếu không bác bỏ ô nào) và `lực kiểm định` = tỷ lệ phát hiện được trong 9 ô tín hiệu; BY dùng ngưỡng $\alpha/H_{64}$ với $H_{64}=\sum_{i=1}^{64}1/i$:

| Kết quả phần A qua 8 cấu hình không gian | BH | BY |
| --- | ---: | ---: |
| FDR khi toàn bộ giả thuyết H₀ đều đúng | 0,0475 đến 0,0575 | 0,0075 đến 0,0175 |
| FDR khi có cụm chín ô tín hiệu | 0,0353 đến 0,0483 | 0,0087 đến 0,0164 |
| Lực nhận diện cụm chín ô | 0,4222 đến 0,4467 | 0,2194 đến 0,2544 |

Các khoảng ước lượng này đi kèm sai số Monte Carlo từ 400 lần lặp trong [JSON tổng hợp](evidence/g17_spatial_fdr/summary.json) (do đó mức 0,0575 đơn lẻ chưa đủ chứng minh BH vượt ngưỡng 0,05). Lưu ý $\rho$ là tham số sinh trường mô phỏng chứ không phải `spatial_ar1_persistence` của ứng dụng; kết quả cũng cho thấy BY kiểm soát chặt hơn đáng kể nhưng phải đánh đổi lực phát hiện giảm gần một nửa (từ ~0,42–0,45 xuống ~0,22–0,25) trong các cấu hình này.

**Phần B: chạy trực tiếp thuật toán hoán vị `local_moran` và `bh_reject` của ứng dụng.** Sinh trường NTL lognormal dương trên cùng lưới 8×8, chạy 999 hoán vị có điều kiện ở $\alpha=0,05$ với 24 lần lặp mỗi cấu hình. Khi $\rho=0$ (độc lập hoàn toàn, giả thuyết hoán vị không gian đúng tuyệt đối), cả BH và BY không bác bỏ ô nào ở 24/24 lượt (dù cỡ mẫu 24 lượt nhỏ chưa đủ khẳng định kiểm soát FDR chính xác). Khi tăng tương quan nền lên $\rho=0,8$ mà không chèn cụm tín hiệu riêng, BH bác bỏ ít nhất một ô ở **16/24 lượt Queen** và **1/24 lượt Rook**, còn BY không bác bỏ ô nào. **Giải thích quan trọng:** ở $\rho=0,8$, những bác bỏ của BH không tự động là "dương tính giả", bởi bản thân trường tương quan không gian mạnh đã phá vỡ giả định phân bổ ngẫu nhiên của phép hoán vị và tự tạo ra liên hệ cục bộ có thật giữa các ô liền kề; vì không định nghĩa được nhãn đúng/sai từng ô dưới bối cảnh đó, tệp JSON cố ý ghi `FDR = null`.

**Giới hạn độ phân giải p-value (p-value granularity):** Với 999 hoán vị hai phía (hiệu chỉnh +1, nhân đôi đuôi nhỏ hơn), p-value nhỏ nhất có thể đạt được là `2/(999+1) = 0,002`. Trên lưới 64 ô với $\alpha=0,05$, hạng đầu tiên ($i=1$) có ngưỡng BH là $0,05/64 \approx 0,00078 < 0,002$, nên ngay cả ô có p-value nhỏ nhất cũng không thể kích hoạt bác bỏ ở hạng 1! Hạng sớm nhất có thể đạt ngưỡng là **hạng 3** với BH và tận **hạng 13** với BY. Nút thắt rời rạc này làm giảm mạnh khả năng phát hiện ở lưới nhỏ hoặc ít hoán vị và giải thích vì sao BY không bác bỏ ô nào ở Phần B.

![Hình G17.1: FDR thực nghiệm của BH/BY với các cấu hình Gaussian toàn-null. Đây là ước lượng từ mô phỏng hữu hạn, không phải bảo đảm thực địa.](figures/g17_fdr.svg)

*Hình G17.1. FDR thực nghiệm của BH/BY với các cấu hình Gaussian toàn-null. Đây là ước lượng từ mô phỏng hữu hạn, không phải bảo đảm thực địa. [Nguồn bằng chứng](evidence/g17_spatial_fdr/summary.json).*

![Hình G17.2: Lực kiểm định BH và BY đối với chín tín hiệu Gaussian được tạo trước. Thanh khoảng biểu thị độ bất định Monte Carlo của mô phỏng hữu hạn.](figures/g17_power.svg)

*Hình G17.2. Lực kiểm định BH và BY đối với chín tín hiệu Gaussian được tạo trước. Thanh khoảng biểu thị độ bất định Monte Carlo của mô phỏng hữu hạn. [Nguồn bằng chứng](evidence/g17_spatial_fdr/summary.json).*

**Bằng chứng có thể tái lập:** [design.csv](evidence/g17_spatial_fdr/design.csv) chứa lưới và mặt nạ tín hiệu; [replicates.csv](evidence/g17_spatial_fdr/replicates.csv) chứa **6.544 bản ghi từng lượt chạy**; [summary.json](evidence/g17_spatial_fdr/summary.json) chứa kết quả, bất định và mã SHA-256. Chạy `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python validation/g17_spatial_fdr_experiment.py --verify` để tái lập từng byte.

#### G17: Hiệu chuẩn giả thuyết không cấp nguồn trên hình học raster thực

**Đại lượng và lý do kiểm chứng.** Hoán vị cấp ô kiểm định giả thuyết các giá trị ô được gán ngẫu nhiên vị trí. Nhưng khi các ô phân tích 500 m dùng chung pixel nguồn VIIRS 463 m (cơ chế ở G23), giả thuyết không **các pixel nguồn độc lập** là một phân phối tham chiếu hoàn toàn khác. Cần tách bạch độ hợp lệ của p-value theo đúng giả thuyết không đã chọn với công thức BH/BY.

**Dữ liệu, phương pháp và chuẩn đối chiếu.** Lấy cửa sổ 8×8 hoàn chỉnh đầu tiên của lưới Bảo An (64 ô lõi, phủ 102 pixel nguồn), giữ nguyên trọng số diện tích giao đã chuẩn hóa. Sinh 999 trường tham chiếu và 400 trường thử từ các pixel Gaussian độc lập (seed 171723). Tính Local I với chuẩn hóa độ lệch chuẩn mẫu và lag Queen trung bình; so sánh phân phối tham chiếu từ pixel nguồn độc lập với hoán vị láng giềng cấp ô không hoàn lại (p hai phía nhân đôi đuôi nhỏ hơn, hiệu chỉnh +1, áp raw/BH/BY ở $\alpha=0,05$).

**Kết quả.**

| Chỉ tiêu (400 trường thử, 25.600 phép kiểm cấp ô) | Hoán vị cấp ô | Tham chiếu cấp nguồn |
| --- | ---: | ---: |
| Tỷ lệ p ≤ 0,05 | 10,5547% | 5,1836% |
| Raw: số lượt có ít nhất một bác bỏ | 394 | 385 |
| BH: số lượt có ít nhất một bác bỏ | 21 | 2 |
| BY: số lượt có ít nhất một bác bỏ | 0 | 0 |
| Tỷ lệ có bác bỏ BH dưới null cấp nguồn | 5,25% | 0,5% |

**Giải thích:** Dưới giả thuyết các pixel nguồn độc lập, vì các ô 500 m dùng chung pixel nên trường giá trị ở cấp ô đã có tự tương quan sẵn; phép hoán vị cấp ô bỏ qua mối liên kết do dùng chung pixel đó nên làm tỷ lệ p biên $\le 0,05$ vọt lên **10,5547%** (gấp đôi mức danh nghĩa 5,1836% của tham chiếu đúng nguồn) và làm 21/400 trường thử có bác bỏ sau BH (5,25% thay vì 0,5%). Tuy nhiên, kết quả này không chứng minh BH sai dưới giả thuyết hoán vị cấp ô thông thường, mà nhấn mạnh cần xác định rõ giả thuyết không của nghiên cứu là gì trước khi diễn giải FDR thực địa (xem [Benjamini và Yekutieli, 2001](https://doi.org/10.1214/aos/1013699998) và [tài liệu GeoDa](https://geodacenter.github.io/workbook/6a_local_auto/lab6a.html)).

![Hình G17.3: Tần suất bác bỏ biên và tần suất có bác bỏ BH dưới null pixel nguồn mô phỏng. Hai phương pháp sử dụng giả thuyết tham chiếu khác nhau.](figures/g17_source_null.svg)

*Hình G17.3. Tần suất bác bỏ biên và tần suất có bác bỏ BH dưới null pixel nguồn mô phỏng. Hai phương pháp sử dụng giả thuyết tham chiếu khác nhau. [Nguồn bằng chứng](evidence/g20_g23_g17_raster_summary.json).*

**Bằng chứng lưu trữ.** [Chương trình null cấp nguồn](g17_source_support_null.py), [JSON kết quả và SHA-256 dữ liệu nguồn](evidence/g20_g23_g17_raster_summary.json).

### Bằng chứng mô phỏng G18 (độ nhạy chính sách số 0 và thiếu dữ liệu)

**Bối cảnh và bằng chứng thực bổ sung tại Kỳ Môn 2016.** Trước khi xem phần mô phỏng, lưu ý kiểm tra thực địa tại Kỳ Môn 2016 cho thấy toàn bộ 49 ô có NTL bằng 0 theo phân lớp gốc đều có trạng thái quan sát đầy đủ và bắt nguồn từ trung vị radiance âm bị cắt về 0 (`47/47` ô nằm trong vùng phủ nguồn khớp hoàn toàn sau căn lưới); không có ô `no_observation` nào trong 9.143 ô (xem chi tiết và giới hạn căn lưới 2020 tại [hướng dẫn bằng chứng](evidence/README-vi.md#kiểm-tra-g10g18-tại-kỳ-môn-2016-số-0-có-quan-sát)). Do thiếu ô mất quan sát thực sự, G18 dựng thí nghiệm mô phỏng có kiểm soát để đo xem việc gộp nhầm ô thiếu dữ liệu hoặc ô số 0 vào phép tính LISA làm sai lệch kết quả ra sao.

**Thiết kế mô phỏng.** Trên lưới 12×12 ô (cạnh 500 m) được gán mặt nạ quan sát biết trước gồm 106 ô dương có quan sát, 28 ô có giá trị 0 thực đo và 10 ô không có quan sát nhưng bị điền 0 theo mặc định cũ; chạy cùng Queen, 999 hoán vị có điều kiện, seed 42, BH-FDR mức $\alpha=0,05$:

| Chính sách tập mẫu và xử lý ô 0 | Ô kiểm định | HH | LL |
| --- | ---: | ---: | ---: |
| Chỉ ô NTL dương thuộc vùng có quan sát | 106 | 22 | 21 |
| Đưa thêm ô 0 thực đo trong vùng có quan sát | 134 | 21 | 17 |
| Đưa cả ô thiếu quan sát bị điền 0 vào như ô thực đo | 144 | 18 | 13 |

**Giải thích cơ chế:** Khi đưa 28 ô 0 thực đo vào, tập chuẩn hóa mở rộng và 28 ô `DARK` trước đó bước vào đồ thị láng giềng, làm **50/134 ô có dữ liệu** đổi nhãn, 45/134 ô đổi số láng giềng và 92/106 p-value so sánh được thay đổi. Nghiêm trọng hơn, khi coi nhầm 10 ô thiếu quan sát thành 0, cả 10 ô thiếu đi vào họ kiểm định (kéo theo 9/134 ô có dữ liệu thực đổi nhãn, 28/134 ô đổi số láng giềng và 112/134 p-value thay đổi **ngay trong vùng có quan sát thực sự**). Lưu ý rằng việc giữ cùng seed giữa các lần chạy có kích thước mẫu khác nhau không khóa chặt từng lượt rút ngẫu nhiên, nên một phần biến thiên p-value đến từ luồng hoán vị bên cạnh sự thay đổi quần thể; đồng thời các lần chạy kiểm soát phải cắt gọn tập quan sát chứ không truyền trực tiếp `NaN` vào `run_lisa` vì hàm Gini sẽ từ chối `NaN`. Đây là minh họa độ nhạy phương pháp chứ chưa phải ước lượng sai lệch thực địa, còn cấu hình vận hành mặc định hiện vẫn loại ô bằng 0 khỏi LISA.

![Hình G18.1: Số ô HH và LL theo ba chính sách hỗ trợ trên trường nhân tạo 12 × 12 có kiểm soát.](figures/g18_support.svg)

*Hình G18.1. Số ô HH và LL theo ba chính sách hỗ trợ trên trường nhân tạo 12 × 12 có kiểm soát. [Nguồn bằng chứng](evidence/g18_zero_support/summary.json).*

**Bằng chứng lưu trữ:** [chương trình tạo kết quả](g18_zero_support_experiment.py), [đầu vào và mặt nạ quan sát](evidence/g18_zero_support/synthetic_input.csv), [kết quả cấp ô toàn bộ](evidence/g18_zero_support/cell_comparison.csv) và [JSON tóm tắt, phiên bản thư viện, mã băm SHA-256](evidence/g18_zero_support/summary.json).

#### G10/G18: Phân biệt số 0, bức xạ âm và hỗ trợ quan sát thực tế

**Đại lượng và lý do kiểm chứng.** Một ô có NTL xuất bằng 0 trên bảng kết quả chưa chắc là vùng tối thực đo: nó có thể là pixel mang bức xạ âm bị cắt về 0, giá trị rất nhỏ bị làm tròn thành `0.0000` khi xuất CSV, hoặc một ô thiếu quan sát. Do đó cần rà soát đồng thời toàn bộ 5 bộ CSV thực tế đã xuất cùng các raster `cf_cvg` tương ứng.

**Dữ liệu, phương pháp và chuẩn đối chiếu.** Kiểm tra 5 tệp CSV (Kỳ Môn 2014, 2016, 2020; Bảo An 2020; Thượng Hải 2020) trên các trường `dq_status`, `dq_observed_fraction`, `dq_mean_valid_months`, `dq_stat_missing`, `dq_negative_fraction` và số ô bằng 0, kết hợp kiểm tra giá trị `cf_cvg` tại các pixel hữu hạn trong raster hỗ trợ Bảo An 2020 và Kỳ Môn 2016 (không coi các pixel nằm ngoài mặt nạ AOI là thiếu quan sát).

**Kết quả.**

| Địa bàn và năm | Số bản ghi CSV | Tỷ lệ hỗ trợ đầy đủ |
| --- | ---: | ---: |
| Kỳ Môn 2014 | 9.143 | 100% |
| Kỳ Môn 2016 | 9.143 | 100% |
| Kỳ Môn 2020 | 9.143 | 100% |
| Bảo An 2020 | 7.148 | 100% |
| Thượng Hải 2020 | 886 | 100% |
| Tổng | 35.463 | 100% |

Không có bản ghi nào bật cờ thiếu thống kê hay có dưới 3 tháng hợp lệ, và toàn bộ 8.909 pixel hữu hạn của Bảo An cùng 12.202 pixel hữu hạn của Kỳ Môn đều có `cf_cvg > 0`. Riêng Kỳ Môn 2016 có 56 giá trị `0.0000` trong CSV và 2.487 ô có tỷ lệ pixel âm lớn hơn 0 (con số 56 gồm 49 ô thật sự bằng 0 theo đối chiếu nguồn G18 và 7 ô dương nhỏ bị làm tròn về 0). Việc cả 5 mẫu đều có 100% hỗ trợ quan sát khẳng định cơ chế ghi nhận dữ liệu đủ hoạt động tốt, đồng thời giải thích vì sao vẫn cần tìm một cảnh VIIRS thật bị mây che thiếu quan sát để kiểm chứng chính sách xử lý `no_observation` ngoài thực địa.

![Hình G10/G18.2: Cả năm bộ CSV xuất đều báo hỗ trợ quan sát đầy đủ. Không có ca thiếu không đồng nghĩa đã kiểm chứng đúng khi hỗ trợ không đầy đủ.](figures/g10_support.svg)

*Hình G10/G18.2. Cả năm bộ CSV xuất đều báo hỗ trợ quan sát đầy đủ. Không có ca thiếu không đồng nghĩa đã kiểm chứng đúng khi hỗ trợ không đầy đủ. [Nguồn bằng chứng](evidence/g19_g29_independent_audit.json).*

**Bằng chứng lưu trữ.** [Chương trình đối chiếu CSV và mô phỏng số học](g19_g29_independent_audit.mjs), [JSON kết quả](evidence/g19_g29_independent_audit.json); [Chương trình đối chiếu raster và hình học](g20_g23_raster_audit.py), [JSON kết quả và SHA-256 dữ liệu nguồn](evidence/g20_g23_g17_raster_summary.json).

### G19: Ảnh hưởng của dữ liệu thiếu và zero-fill lên thống kê NTL

**Đại lượng và lý do kiểm chứng.** Ở tầng tạo raster và thống kê vùng, thao tác `median.unmask(0.0)` và `fillna(0.0)` biến các vị trí chưa quan sát thành giá trị 0 trong mảng chính; dù có xuất thêm cột chất lượng `dq_*`, các thống kê tổng hợp vẫn đọc trực tiếp mảng đã điền 0. Phép thử nhằm chứng minh chính sách điền 0 làm sai lệch các chỉ số ngay cả khi giá trị ở những ô quan sát được không hề thay đổi.

**Dữ liệu, phương pháp và chuẩn đối chiếu.** Xét 4 ô bằng diện tích với ô thứ ba bị thiếu quan sát: mảng điền 0 là `[10, 20, 0, 30]` và mảng chỉ tính trên ô có quan sát là `[10, 20, 30]`. Tính trung bình và Gini theo công thức cặp đôi chuẩn để cô lập đúng tác động của việc gộp hay loại ô thiếu.

**Kết quả.**

| Chính sách | Số ô | NTL trung bình | Gini |
| --- | ---: | ---: | ---: |
| Điền 0 vào ô thiếu | 4 | 15 | 0,416666667 |
| Chỉ xét ô có quan sát | 3 | 20 | 0,222222222 |

**Giải thích và bước tiếp theo:** Chỉ cần đưa thêm một ô `0` nhân tạo vào mẫu, trung bình giảm 5 đơn vị (từ 20 xuống 15) và Gini bị kéo vọt từ 0,222 lên 0,417 (gần gấp đôi) dù 3 ô thực đo không đổi. Phản ví dụ này xác nhận cơ chế gây méo thống kê khi thiếu quan sát, nhưng không cho biết giá trị thật của ô thiếu hay hướng sai lệch chung ngoài thực địa; cần kiểm tra trên một cảnh VIIRS thực bị mất quan sát để đo mức chênh cho SOL, mean, Gini, tỷ lệ ô sáng và LISA.

![Hình G19.1: Ví dụ nhân tạo các ô bằng diện tích: điền 0 vào ô thiếu làm thay đổi cả tập phân tích và thống kê tính được.](figures/g19_missing.svg)

*Hình G19.1. Ví dụ nhân tạo các ô bằng diện tích: điền 0 vào ô thiếu làm thay đổi cả tập phân tích và thống kê tính được. [Nguồn bằng chứng](evidence/g19_g29_independent_audit.json).*

**Bằng chứng lưu trữ.** [Chương trình đối chiếu CSV và mô phỏng số học](g19_g29_independent_audit.mjs), [JSON kết quả](evidence/g19_g29_independent_audit.json).

### G20: Tính toàn vẹn của lưới pixel khi ghép tile VIIRS

**Đại lượng và lý do kiểm chứng.** Hai mảnh ảnh tải về cùng hệ tọa độ và cùng kích thước pixel chưa chắc có cùng điểm gốc (affine origin). Nếu affine transform, mặt nạ hoặc giá trị ở đường nối giữa các mảnh bị lệch, thao tác ghép tile có thể làm biến dạng raster trước khi vào bước tính trung bình vùng. Phép thử này kiểm tra riêng tính bảo toàn của bước ghép tile cục bộ.

**Dữ liệu, phương pháp và chuẩn đối chiếu.** Cắt đúng raster VIIRS Median Bảo An 2020 thành bốn cửa sổ con nguyên hàng/cột giữ nguyên affine transform suy từ raster gốc, sau đó ghép lại bằng `rasterio.merge(method='first')` và so khớp từng pixel (coi hai giá trị `NaN` tương ứng là khớp).

**Kết quả.**

| Đại lượng so sánh | Kết quả |
| --- | --- |
| Kích thước mosaic (hàng × cột) | 109 × 217 |
| Affine transform và mask hữu hạn | Trùng khớp |
| Pixel hữu hạn được so | 8.909 |
| Sai khác tuyệt đối lớn nhất | 0 |
| Số pixel sai khác sau khi đồng nhất NaN | 0 |

**Phạm vi kết luận và bước tiếp theo:** Phép ghép cục bộ giữ nguyên vẹn tuyệt đối dữ liệu khi các mảnh chia chung hệ lưới gốc. Tuy nhiên, nó chưa chứng minh các yêu cầu tải tách mảnh trực tiếp từ Earth Engine qua mạng mặc nhiên có cùng lattice gốc; bước kiểm tra mở rộng cần cố định AOI, năm, sản phẩm và affine transform gốc rồi đối chiếu bản tải 1 mảnh với bản tải nhiều mảnh trực tiếp trên GEE (xem [hướng dẫn export ảnh của Earth Engine](https://developers.google.com/earth-engine/guides/exporting_images)).

![Hình G20.1: Sơ đồ phép chia và ghép tile offline đã căn chỉnh. Đây không phải đối chiếu tile tải độc lập từ Earth Engine.](figures/g20_tiles.svg)

*Hình G20.1. Sơ đồ phép chia và ghép tile offline đã căn chỉnh. Đây không phải đối chiếu tile tải độc lập từ Earth Engine. [Nguồn bằng chứng](evidence/g20_g23_g17_raster_summary.json).*

**Bằng chứng lưu trữ.** [Chương trình đối chiếu raster và hình học](g20_g23_raster_audit.py), [JSON kết quả và SHA-256 dữ liệu nguồn](evidence/g20_g23_g17_raster_summary.json).

### G26: Hỗ trợ quan sát chung trong phân tích không gian và thời gian

**Đại lượng và lý do kiểm chứng.** Các thước đo động học theo thời gian như tỷ lệ gia nhập nhóm sáng (entry), ma trận chuyển tiếp Markov hay độ trễ không gian chỉ có ý nghĩa khi so sánh trên **cùng tập vị trí có quan sát hợp lệ ở cả hai kỳ**. Nếu một ô bị mất quan sát ở kỳ đầu (`t0`) nhưng bị điền 0, rồi xuất hiện ánh sáng ở kỳ sau (`t1`), nó sẽ bị đếm nhầm là một ô mới chuyển từ tối sang sáng.

**Dữ liệu, phương pháp và chuẩn đối chiếu.** Đối chiếu mẫu minh họa `t0=[10, 0, 0, 5]` sang `t1=[10, 8, 0, 5]`, trong đó số 0 đầu tiên ở `t0` là thiếu dữ liệu còn số 0 thứ hai là quan sát thực. Song song, ghép cặp 3 năm thực tế của Kỳ Môn (2014, 2016, 2020) theo `grid_id` để kiểm tra tính khớp tọa độ tâm, diện tích và hỗ trợ quan sát.

**Kết quả.**

| Tập mẫu nhân tạo | Entry / số ô zero đầu kỳ | Tỷ lệ entry |
| --- | ---: | ---: |
| Điền 0 vào ô thiếu (cũ) | 1/2 | 50% |
| Chỉ xét ô có hỗ trợ ở cả hai kỳ | 0/1 | 0% |

| Cặp năm Kỳ Môn | ID khớp | Tâm và diện tích xuất khớp | Dương sang zero CSV | Zero CSV sang dương |
| --- | ---: | ---: | ---: | ---: |
| 2014–2016 | 9.143 | 9.143 | 56 | 0 |
| 2014–2020 | 9.143 | 9.143 | 0 | 0 |
| 2016–2020 | 9.143 | 9.143 | 0 | 56 |

**Giải thích và bước tiếp theo:** Ví dụ cho thấy điền 0 tạo ra tỷ lệ gia nhập khống 50% so với 0% thực chất khi lọc đúng tập hỗ trợ chung. Tại Kỳ Môn, toàn bộ 9.143 ô khớp tuyệt đối về ID, tọa độ tâm, diện tích xuất và đều đủ hỗ trợ quan sát; do không có ô thiếu quan sát thật qua các năm, cần bổ sung một cặp năm thực có ô mất quan sát ở ít nhất một kỳ để kiểm chứng quy trình lọc tập hỗ trợ chung và đo chênh lệch Markov/lag thực tế (báo rõ số ô và diện tích bị loại).

![Hình G26.1: Ví dụ thời gian có kiểm soát đối chiếu entry khi điền 0 và khi chỉ xét tập có hỗ trợ ở cả hai kỳ.](figures/g26_temporal.svg)

*Hình G26.1. Ví dụ thời gian có kiểm soát đối chiếu entry khi điền 0 và khi chỉ xét tập có hỗ trợ ở cả hai kỳ. [Nguồn bằng chứng](evidence/g19_g29_independent_audit.json).*

**Bằng chứng lưu trữ.** [Chương trình đối chiếu CSV và mô phỏng số học](g19_g29_independent_audit.mjs), [JSON kết quả](evidence/g19_g29_independent_audit.json).

### G11: Độ chính xác diện tích UTM so với diện tích ellipsoid

**Đại lượng và lý do kiểm chứng.** Ứng dụng tính diện tích trong hệ tọa độ chiếu UTM để lọc ô biên, gán trọng số diện tích và tính `SOL`. Do UTM không phải phép chiếu bảo toàn diện tích tuyệt đối, cần đo trực tiếp sai lệch trên các đa giác thực tế thay vì suy đoán từ kích thước lưới danh nghĩa.

**Dữ liệu, phương pháp và chuẩn đối chiếu.** Trên toàn bộ đa giác đã xuất tại Bảo An và Kỳ Môn, tính diện tích phẳng trong múi UTM khai báo và so với diện tích trắc địa chuẩn trên ellipsoid WGS84 (tính qua `pyproj.Geod` với các đoạn trắc địa giữa đỉnh) theo công thức $|A_{\mathrm{UTM}}/A_{\mathrm{geod}} - 1|$.

**Kết quả.**

| Địa bàn | Số ô | Sai lệch tương đối trung bình | Sai lệch tương đối lớn nhất |
| --- | ---: | ---: | ---: |
| Bảo An | 7.148 | 0,13057% | 0,19250% |
| Kỳ Môn | 9.143 | 0,07141% | 0,07907% |

**Giải thích và phạm vi áp dụng:** Tại hai địa bàn vĩ độ trung bình này, sai lệch diện tích phẳng UTM chỉ vào khoảng 0,07%–0,19%, đủ nhỏ cho phép tính `SOL` và sàng lọc ô lõi. Tuy nhiên con số này không áp dụng làm dung sai chung cho mọi vùng địa lý; những vùng nghiên cứu trải dài qua nhiều múi UTM, gần cực hoặc cắt đường đổi ngày vẫn cần đối chiếu trắc địa trực tiếp. (G21 bên dưới tách riêng câu hỏi trọng số diện tích khi giao pixel-đa giác.)

![Hình G11.1: Sai khác tương đối tuyệt đối trung bình và lớn nhất giữa diện tích chiếu và ellipsoid; chỉ trên hai bộ polygon xuất.](figures/g11_area.svg)

*Hình G11.1. Sai khác tương đối tuyệt đối trung bình và lớn nhất giữa diện tích chiếu và ellipsoid; chỉ trên hai bộ polygon xuất. [Nguồn bằng chứng](evidence/g20_g23_g17_raster_summary.json).*

**Bằng chứng lưu trữ.** [Chương trình đối chiếu raster và hình học](g20_g23_raster_audit.py), [JSON kết quả và SHA-256 dữ liệu nguồn](evidence/g20_g23_g17_raster_summary.json).

### G21: Trung bình raster theo diện tích góc và diện tích vật lý

**Đại lượng và lý do kiểm chứng.** Trên raster tọa độ địa lý (`EPSG:4326`), các điểm ảnh có kích thước góc (độ kinh/vĩ) bằng nhau nhưng diện tích vật lý ngoài thực địa thay đổi nhẹ theo vĩ độ. Do đó, tính trung bình vùng bằng tỷ lệ diện tích góc giao cắt không đồng nhất tuyệt đối về mặt toán học với trọng số theo diện tích vật lý thực trên ellipsoid.

**Dữ liệu, phương pháp và chuẩn đối chiếu.** Dựng đa giác từng pixel từ affine transform nguồn (Bảo An dùng VIIRS Median 2020; Kỳ Môn dùng dải `clipped_median` của `RAW_SUPPORT` 2016), giao cắt với từng đa giác ô lưới bằng phép dựng hình học chính xác (`make_valid`, `buffer(0)`, độ chính xác $10^{-11}$ độ) rồi tính trung bình có trọng số hai lần: một lần theo diện tích góc và một lần theo diện tích trắc địa ellipsoid WGS84 (loại các pixel không hữu hạn). So sánh sai khác tuyệt đối từng ô, Spearman rho và tổng `SOL` trên diện tích được hỗ trợ.

**Kết quả.**

| Chỉ tiêu | Bảo An 2020 | Kỳ Môn 2016 |
| --- | ---: | ---: |
| Ô có kết quả hữu hạn để so | 7.147 | 9.143 |
| Ô có hỗ trợ hình học ≥ 0,999 | 7.103 | 9.117 |
| Mean sai khác tuyệt đối | 0,000009862 | 0,000000114 |
| Phân vị sai khác 95% | 0,000034017 | 0,000000225 |
| Sai khác lớn nhất | 0,000299313 | 0,000018815 |
| Spearman rho | 0,9999999998 | 0,9999999993 |
| SOL dùng mean theo diện tích góc | 34.196,306051 | 115,380656 |
| SOL dùng mean theo diện tích vật lý | 34.196,307125 | 115,380622 |

**Giải thích:** Trong phạm vi một huyện hoặc quận (~vài chục km chiều bắc-nam), biến thiên hệ số cosin theo vĩ độ trong cùng một ô 500 m hầu như không đáng kể, nên hai cách lấy trọng số chỉ lệch trung bình cỡ phần triệu đơn vị radiance và tổng `SOL` toàn vùng hầu như trùng khớp. Ngưỡng 0,999 ở bảng chỉ dùng để phân tầng hỗ trợ hình học khi kiểm chứng (không phải ngưỡng chất lượng `cf_cvg` của VIIRS). Nếu mở rộng nghiên cứu ra dải vĩ độ cao hoặc vùng AOI rất lớn, cần lặp lại đối chiếu này (tham khảo thêm [exactextract operations](https://isciences.github.io/exactextract/operations.html)).

![Hình G21.1: Sai khác tuyệt đối trung bình giữa trọng số diện tích giao góc và diện tích vật lý, biểu diễn theo phần triệu đơn vị radiance.](figures/g21_weighting.svg)

*Hình G21.1. Sai khác tuyệt đối trung bình giữa trọng số diện tích giao góc và diện tích vật lý, biểu diễn theo phần triệu đơn vị radiance. [Nguồn bằng chứng](evidence/g20_g23_g17_raster_summary.json).*

**Bằng chứng lưu trữ.** [Chương trình đối chiếu raster và hình học](g20_g23_raster_audit.py), [JSON kết quả và SHA-256 dữ liệu nguồn](evidence/g20_g23_g17_raster_summary.json).

### G22/A07: Trích xuất trực tiếp, gộp ô và hiệu ứng phân vùng MAUP

**Đại lượng và lý do kiểm chứng.** Thay đổi kích thước ô lưới hoặc dịch chuyển điểm gốc lưới sẽ làm đổi ranh giới các đơn vị quan sát (hiệu ứng MAUP). Việc gộp trung bình các ô 500 m lên lưới thô hơn chỉ khớp với việc trích xuất trực tiếp từ raster khi hình học và trọng số hỗ trợ nhất quán, đồng thời bảo toàn tổng `SOL` toàn vùng không đồng nghĩa bảo toàn được ranh giới các điểm nóng HH.

**Dữ liệu, phương pháp và chuẩn đối chiếu.** Dùng hợp nhất các đa giác Bảo An làm AOI; dựng lưới UTM ở ba cỡ 1.000 m, 1.500 m và 2.000 m, mỗi cỡ thử gốc 0 và gốc dịch nửa cạnh trên cả hai trục (loại mảnh vụn $\le 0,0001\text{ m}^2$), rồi trích xuất trực tiếp từ cùng raster VIIRS 2020. Tại các lưới gốc 0 thẳng hàng, so sánh trung bình trích trực tiếp với kết quả gộp các ô 500 m có trọng số theo diện tích hỗ trợ hữu hạn (lưu ý phép đối chứng dùng trọng số theo diện tích hỗ trợ thực chứ chưa tái lập trọn vẹn trọng số block của hàm production). Ngoài ra kiểm tra định nghĩa `coarse_covered_by_fine` trên một khối mẫu gồm 4 ô bằng diện tích chứa 1 ô HH.

**Kết quả.**

| Cạnh ô (m) | Dịch gốc (m) | Số ô | Ô có raster hữu hạn |
| --- | ---: | ---: | ---: |
| 1.000 | 0 | 1.921 | 1.920 |
| 1.000 | 500 | 1.912 | 1.912 |
| 1.500 | 0 | 913 | 913 |
| 1.500 | 750 | 902 | 902 |
| 2.000 | 0 | 539 | 539 |
| 2.000 | 1.000 | 540 | 540 |

| Cạnh ô tại gốc 0 | Mean sai khác tuyệt đối (trực tiếp vs. gộp) | Sai khác lớn nhất |
| --- | ---: | ---: |
| 1.000 m | 0,000022939 | 0,000279087 |
| 1.500 m | 0,000049633 | 0,000540609 |
| 2.000 m | 0,000074602 | 0,000415689 |

**Giải thích và bước tiếp theo:** Qua cả 6 cấu hình kích thước và dịch gốc, tổng `SOL` toàn vùng ổn định trong khoảng hẹp `34.196,307188` đến `34.196,307441` (trung bình từ `20,733703468` đến `20,733703659`), còn chênh lệch giữa gộp theo diện tích hỗ trợ với trích xuất trực tiếp rất nhỏ (từ $2{,}3\times10^{-5}$ đến $7{,}5\times10^{-5}$). Tuy vậy, một khối 2×2 chứa đúng 1 ô HH sẽ cho chỉ số `coarse_covered_by_fine` (tỷ lệ block có giao bất kỳ với HH) bằng **100%**, trong khi tỷ lệ diện tích HH giao thực tế chỉ là **25%**. Do hai chỉ số đo hai khái niệm khác nhau và phép đối chiếu hiện tại chưa chạy LISA trực tiếp trên 6 lưới thô cũng như chưa đối chiếu phép gộp block production trên thực địa, cần giữ nguyên ranh giới diễn giải và thực hiện bước so sánh LISA trên từng lưới thô kèm Jaccard theo diện tích giao đa giác HH.

![Hình G22.1: Sai khác trích xuất trực tiếp và gộp theo diện tích hỗ trợ tại lưới cùng gốc, theo phần triệu đơn vị radiance. Không đo độ ổn định HH.](figures/g22_maup.svg)

*Hình G22.1. Sai khác trích xuất trực tiếp và gộp theo diện tích hỗ trợ tại lưới cùng gốc, theo phần triệu đơn vị radiance. Không đo độ ổn định HH. [Nguồn bằng chứng](evidence/g20_g23_g17_raster_summary.json).*

![Hình G22.2: Sơ đồ ví dụ các ô bằng diện tích, phân biệt block lớn có giao bất kỳ với HH và diện tích HH giao thực tế.](figures/g22_overlap.svg)

*Hình G22.2. Sơ đồ ví dụ các ô bằng diện tích, phân biệt block lớn có giao bất kỳ với HH và diện tích HH giao thực tế. [Nguồn bằng chứng](evidence/g19_g29_independent_audit.json).*

**Bằng chứng lưu trữ.** [Chương trình đối chiếu CSV và mô phỏng số học](g19_g29_independent_audit.mjs), [JSON kết quả](evidence/g19_g29_independent_audit.json); [Chương trình đối chiếu raster và hình học](g20_g23_raster_audit.py), [JSON kết quả và SHA-256 dữ liệu nguồn](evidence/g20_g23_g17_raster_summary.json).

### G23: Phụ thuộc không gian do các ô phân tích dùng chung pixel

**Đại lượng và lý do kiểm chứng.** Các ô lưới 500 m không phải là các phép đo cảm biến độc lập chỉ vì lưới đặt độ phân giải 500 m. Vì một điểm ảnh VIIRS gốc rộng khoảng 463 m thường giao cắt với nhiều ô lưới 500 m lân cận, hai ô liền kề nhận chung thông tin từ cùng pixel nguồn và tự phát sinh hiệp phương sai ngay cả khi trường pixel gốc hoàn toàn nhiễu độc lập.

**Dữ liệu, phương pháp và chuẩn đối chiếu.** Từ tỷ lệ giao diện tích góc giữa đa giác ô và pixel, lập ma trận trọng số $W$ chuẩn hóa hàng bằng 1. Khi vector pixel $x$ độc lập phương sai đơn vị, vector đầu ra theo ô $y=Wx$ có ma trận hiệp phương sai $WW^\top$; tương quan lý thuyết giữa hai ô là tích vô hướng hai hàng chia tích chuẩn Euclid. Thử nghiệm đối chứng cả trên lưới lý tưởng (400 trường 25×25 độc lập, lưới ra 24×24 thẳng hàng hoặc dịch nửa pixel cả hai trục) và trên hình học thực Bảo An (6.185 ô lõi diện tích $\ge 99\%$ danh nghĩa và hỗ trợ hình học $\ge 0,999$, 400 trường pixel Gaussian độc lập, seed 20261125), rồi tính Global Moran Rook nhị phân sau khi trừ trung bình.

**Kết quả.**

| Cấu hình | Moran trung bình | Phân vị thực nghiệm 2,5% | Phân vị thực nghiệm 97,5% |
| --- | ---: | ---: | ---: |
| Lưới lý tưởng thẳng hàng | -0,001514 | -0,060801 | 0,056433 |
| Lưới lý tưởng dịch nửa pixel | 0,496455 | 0,441207 | 0,550105 |
| Hình học thực Bảo An | 0,209232 | 0,190961 | 0,228331 |

**Giải thích và giới hạn:** Khi lưới ô khớp chính xác pixel nguồn (thẳng hàng), Moran trung bình bằng ~0 như kỳ vọng. Khi dịch nửa pixel, hai ô kề nhau chia sẻ đúng 2 trong 4 pixel nguồn đều nhau, kéo Global Moran lên gần **0,50** (0,496455). Trên hình học thực tế của Bảo An (lưới UTM 500 m cắt chéo qua lưới pixel EPSG:4326), **toàn bộ 23.900 liên kết Rook có hướng** đều dùng chung ít nhất một pixel nguồn với tương quan cặp kỳ vọng trung bình **0,230268** (phân vị 95% tới **0,415925**), tạo ra Moran nền **0,209232** ngay cả trên nhiễu trắng. Đây là lý do giao diện cảnh báo các lưới mịn dưới 1.000 m không độc lập về mặt đo lường; tuy nhiên các số liệu này là hiệu ứng hình học trên nhiễu giả lập (không phải độ lệch Moran thực địa hay PSF cảm biến, nên không dùng để trừ trực tiếp khỏi Moran quan sát; G17 mở rộng câu hỏi này sang kiểm định Local Moran).

![Hình G23.1: Global Moran trung bình và phân vị thực nghiệm 2,5%–97,5% từ 400 trường mô phỏng pixel nguồn độc lập mỗi cấu hình. Thanh khoảng không phải CI thực địa.](figures/g23_shared.svg)

*Hình G23.1. Global Moran trung bình và phân vị thực nghiệm 2,5%–97,5% từ 400 trường mô phỏng pixel nguồn độc lập mỗi cấu hình. Thanh khoảng không phải CI thực địa. [Nguồn bằng chứng](evidence/g20_g23_g17_raster_summary.json).*

![Hình G23.2: Sơ đồ hỗ trợ raster khi lưới cùng gốc và dịch nửa ô; các ô nét đứt ở cấu hình dịch gốc dùng chung pixel nguồn.](figures/g23_support_geometry.svg)

*Hình G23.2. Sơ đồ hỗ trợ raster khi lưới cùng gốc và dịch nửa ô; các ô nét đứt ở cấu hình dịch gốc dùng chung pixel nguồn. [Nguồn bằng chứng](evidence/g19_g29_independent_audit.json).*

**Bằng chứng lưu trữ.** [Chương trình đối chiếu CSV và mô phỏng số học](g19_g29_independent_audit.mjs), [JSON kết quả](evidence/g19_g29_independent_audit.json); [Chương trình đối chiếu raster và hình học](g20_g23_raster_audit.py), [JSON kết quả và SHA-256 dữ liệu nguồn](evidence/g20_g23_g17_raster_summary.json).

### G24: Đối chiếu Global Moran và độ dốc Moran scatterplot

**Đại lượng và lý do kiểm chứng.** Về mặt sách giáo khoa, độ dốc của đường hồi quy trên đồ thị Moran scatterplot trùng với Global Moran I, nhưng sự trùng khớp này **chỉ đúng** khi cả hai dùng cùng tập ô, cùng phép biến đổi dữ liệu và cùng quy tắc chuẩn hóa ma trận trọng số. Trong ứng dụng, Global Moran ở trang tổng quan tính trên toàn bộ ô với NTL gốc và trọng số Queen nhị phân, còn Moran scatterplot trong tab LISA tính trên các ô lõi dương có đủ láng giềng (`focal`) với tùy chọn biến đổi log.

**Dữ liệu, phương pháp và chuẩn đối chiếu.** Từ tọa độ tâm chiếu CSV Bảo An, Thượng Hải và Kỳ Môn năm 2020, dựng lại đồ thị Queen bằng `floor(tọa độ / 500)` để so Global Moran nhị phân toàn vùng với độ dốc OLS (có chặn) trên các ô lõi dương (và với log NTL). Tiếp theo, đối chiếu trên đúng miền dữ liệu mà đồ thị scatterplot trong `ntl/lisa_ui.py` sử dụng: lọc `members` (ô lõi $\ge 99\%$ diện tích danh nghĩa, NTL dương), chuẩn hóa theo trung bình và độ lệch chuẩn mẫu của `members`, lọc `focal` theo `minK` (1 hoặc 4), rồi tính 3 đại lượng sau bước làm tròn 4 chữ số của `run_lisa`: trung bình Local I trên `focal`, Global I với trọng số chuẩn hóa hàng trên `members` (đặt hàng không kiểm định bằng 0), và độ dốc OLS trên `focal`.

**Kết quả.**

| Địa bàn 2020 | Global I toàn ô raw | Slope lõi dương raw | Slope lõi dương log |
| --- | ---: | ---: | ---: |
| Kỳ Môn | 0,817250 | 0,800781 | 0,866488 |
| Bảo An | 0,903654 | 0,921101 | 0,962057 |
| Thượng Hải | 0,810675 | 0,802565 | 0,830273 |

| Địa bàn | minK | Biến đổi | Mean Local I | Global I (hàng không kiểm định = 0) | Slope từ cột làm tròn |
| --- | ---: | --- | ---: | ---: | ---: |
| Thượng Hải | 1 | Gốc | 0,801442 | 0,802565 | 0,802564 |
| Thượng Hải | 4 | Gốc | 0,797679 | 0,798796 | 0,800380 |
| Thượng Hải | 4 | Log | 0,821366 | 0,822517 | 0,826898 |
| Bảo An | 1 | Gốc | 0,920898 | 0,921047 | 0,921100 |
| Bảo An | 4 | Gốc | 0,916000 | 0,916148 | 0,924092 |
| Bảo An | 4 | Log | 0,952249 | 0,952403 | 0,961792 |

**Giải thích:** Khi mọi `member` đều là `focal` (Thượng Hải `minK=1`), độ dốc chưa làm tròn trùng khớp với Global I chuẩn hóa hàng tới độ chính xác số học (sai lệch `0,000001` trên bảng chỉ do làm tròn 4 chữ số cột `ntl_z_lit`, `lisa_lag_z`). `Mean Local I` nhỏ hơn nhẹ một chút vì Local I chia theo mẫu số độ lệch chuẩn mẫu $(n-1)$ thay vì $n$. Khi tăng `minK=4` và loại bớt các ô biên/ít láng giềng khỏi tập `focal`, hồi quy có hệ số chặn trên tập con `focal` không còn đồng nhất với công thức Global I chuẩn hóa trên toàn `members`. Vì vậy không được gọi nhầm độ dốc scatterplot là Global I toàn vùng hay đồng nhất với `moran_I_lit` (trung bình Local I). (Chú ý bảng tái dựng dùng làm tròn JS xấp xỉ NumPy và chưa gọi trực tiếp hàm Python production/UI Altair.)

![Hình G24.1: Mean Local I, Global I chẩn đoán chuẩn hóa hàng với hàng không kiểm định bằng 0 và slope focal tái dựng; minK = 4. Đối chiếu CSV độc lập, không phải kết quả UI trực tiếp.](figures/g24_moran.svg)

*Hình G24.1. Mean Local I, Global I chẩn đoán chuẩn hóa hàng với hàng không kiểm định bằng 0 và slope focal tái dựng; minK = 4. Đối chiếu CSV độc lập, không phải kết quả UI trực tiếp. [Nguồn bằng chứng](evidence/g24_g25_g27_estimand_reference.json).*

**Bằng chứng lưu trữ.** [Chương trình đối chiếu CSV và mô phỏng số học](g19_g29_independent_audit.mjs), [JSON kết quả](evidence/g19_g29_independent_audit.json); [Chương trình đối chiếu estimand](g24_g25_g27_estimand_reference.mjs), [JSON kết quả từng cấu hình](evidence/g24_g25_g27_estimand_reference.json).

### G25: Mẫu số diện tích của tỷ trọng High-High trên tập được kiểm định

**Đại lượng và lý do kiểm chứng.** Trong phân tích LISA, `members` là toàn bộ ô lõi sáng đủ điều kiện lập đồ thị láng giềng, còn `focal` là tập con thực sự được chạy kiểm định hoán vị sau khi lọc tối thiểu `minK` láng giềng. Nếu tên biến `hh_area_share_of_tested` mang nghĩa tỷ trọng diện tích HH trên tập *được kiểm định*, việc dùng tổng diện tích `members` thay cho `focal` ở mẫu số sẽ tạo ra độ lệch nhỏ nhưng có thể kiểm chứng.

**Dữ liệu, phương pháp và chuẩn đối chiếu.** Tái dựng tập `members` và `focal` từ CSV Kỳ Môn, Bảo An và Thượng Hải 2020 ở `minK=1` và `minK=4`. Trên Bảo An và Thượng Hải, chạy thêm bộ tham chiếu 999 mẫu hoán vị có điều kiện (seed 42 JS, BH mức 0,05) để tạo tử số HH thực tế khác 0 và chia cùng tử số diện tích HH đó cho cả hai mẫu số (`members` và `focal`) nhằm cô lập thuần túy hiệu ứng mẫu số.

**Kết quả.**

| Địa bàn 2020 | Members | Focal (minK=4) |
| --- | ---: | ---: |
| Kỳ Môn | 8.532 | 8.513 |
| Bảo An | 6.186 | 6.158 |
| Thượng Hải | 715 | 712 |

| Địa bàn | minK | Biến đổi | Ô HH (BH) | HH / members (%) | HH / focal (%) |
| --- | ---: | --- | ---: | ---: | ---: |
| Thượng Hải | 1 | Gốc | 77 | 10,7687 | 10,7687 |
| Thượng Hải | 4 | Gốc | 77 | 10,7687 | 10,8141 |
| Thượng Hải | 4 | Log | 90 | 12,5870 | 12,6400 |
| Bảo An | 1 | Gốc | 1.027 | 16,6023 | 16,6049 |
| Bảo An | 4 | Gốc | 1.042 | 16,8448 | 16,9213 |
| Bảo An | 4 | Log | 1.719 | 27,7890 | 27,9151 |

**Giải thích:** Tại Bảo An ngay cả ở `minK=1` vẫn có 1 ô đảo rời (6.186 `members` so với 6.185 `focal`, chênh 0,25 $\text{km}^2$), còn ở `minK=4` tỷ lệ diện tích `focal/members` là `0,995482857`. Với cấu hình Bảo An `minK=4` log NTL, cùng tử số `429,740468 km²` HH chia cho `1.546,441985 km²` (`members`) hoặc `1.539,456485 km²` (`focal`) tạo chênh lệch **0,1261 điểm phần trăm**. Bước tiếp theo cần xác định rõ theo tên gọi `hh_area_share_of_tested` xem ứng dụng chọn mẫu số `focal` hay đổi tên theo `members`, kết hợp thêm regression test cho vùng có nhiều đảo nhỏ.

![Hình G25.1: Quan hệ tập lồng nhau tại Bảo An 2020, log NTL và minK = 4. Kích thước hộp chỉ minh họa, hai tỷ trọng dùng cùng tử số HH.](figures/g25_denominator.svg)

*Hình G25.1. Quan hệ tập lồng nhau tại Bảo An 2020, log NTL và minK = 4. Kích thước hộp chỉ minh họa, hai tỷ trọng dùng cùng tử số HH. [Nguồn bằng chứng](evidence/g24_g25_g27_estimand_reference.json).*

**Bằng chứng lưu trữ.** [Chương trình đối chiếu CSV và mô phỏng số học](g19_g29_independent_audit.mjs), [JSON kết quả](evidence/g19_g29_independent_audit.json); [Chương trình đối chiếu estimand](g24_g25_g27_estimand_reference.mjs), [JSON kết quả raw và BH, diện tích và mẫu số](evidence/g24_g25_g27_estimand_reference.json).

### G27: Tính đồng nhất đặc tả phân tích trong panel vùng-năm

**Đại lượng và lý do kiểm chứng.** Trong `ntl/lisa_ui.py`, khóa định danh bảng panel vùng-năm (`KEY_COLS`) gồm `(iso3, region_id, year, cell_size_m)`. Khi người dùng lưu lại cùng vùng, năm và kích thước lưới nhưng thay đổi các tham số LISA (số hoán vị, `log`, `alpha`, FDR), bản ghi mới có thể ghi đè bản ghi cũ, hoặc hai năm khác nhau trong cùng một bảng panel có thể mang các đặc tả thống kê khác nhau, làm người đọc nhầm thay đổi do cách đo với biến động kinh tế thực qua các năm.

**Dữ liệu, phương pháp và chuẩn đối chiếu.** Kiểm tra tĩnh `KEY_COLS` và dựng đối chứng xung đột khóa: tạo hàng A (`CHN, reference, 2020, 500 m`, 499 hoán vị, NTL gốc, HH share gán sẵn `0,15`), hàng B cùng khóa nhưng 999 hoán vị, log NTL, HH share `0,08`, rồi thêm hàng C năm `2021`; tái hiện đúng quy tắc lọc bỏ dòng trùng khóa rồi nối bản ghi mới. (Lưu ý các giá trị HH đặt trước chỉ để phân biệt bản ghi, không phải kết quả thực tế.)

**Kết quả và bước tiếp theo.** Sau khi thêm B, hàng A bị ghi đè hoàn toàn; sau khi thêm C, bảng chỉ còn B và C dù hai dòng có thể khác đặc tả phân tích. Ngoài kiểm tra `G26` đã xác nhận tọa độ tâm và diện tích CSV Kỳ Môn khớp qua 3 năm, việc kiểm tra tính nhất quán tham số (`p_cfg_*`), hash hình học đa giác nguồn qua các năm và triển khai mã dấu vân tay cấu hình (method fingerprint) để ngăn ghép lẫn chuỗi khác phương pháp vẫn là hạng mục kỹ thuật cần hoàn thiện.

![Hình G27.1: Sơ đồ đối chứng xung đột khóa: hai đặc tả phân tích khác nhau có cùng khóa vùng-năm-lưới, nên B thay thế A.](figures/g27_panel.svg)

*Hình G27.1. Sơ đồ đối chứng xung đột khóa: hai đặc tả phân tích khác nhau có cùng khóa vùng-năm-lưới, nên B thay thế A. [Nguồn bằng chứng](evidence/g24_g25_g27_estimand_reference.json).*

**Bằng chứng lưu trữ.** [Chương trình đối chiếu CSV và mô phỏng số học](g19_g29_independent_audit.mjs), [JSON kết quả](evidence/g19_g29_independent_audit.json); [Mã tái hiện quy tắc khóa](g24_g25_g27_estimand_reference.mjs), [đầu vào và bảng kết quả đối chứng](evidence/g24_g25_g27_estimand_reference.json).

### G28: Kích thước block và độ bao phủ spatial bootstrap

**Đại lượng và lý do kiểm chứng.** Thiết lập mặc định của ứng dụng gồm block 5×5 ô và 200 lần lấy mẫu lại chỉ là tham số thuật toán, không tự bảo đảm khoảng tin cậy 95% của Spearman `rho` đạt đúng tỷ lệ bao phủ danh nghĩa 95%, nhất là khi phạm vi phụ thuộc không gian thay đổi mạnh giữa nội đô và nông thôn.

**Dữ liệu, phương pháp và chuẩn đối chiếu.** Dựng lưới vuông 20×20 ô với hai trường Gaussian chuẩn độc lập $A$ và $E$. Để tạo phụ thuộc không gian, làm trơn cả $A$ và $E$ bằng cùng kernel Gaussian (biên tuần hoàn) với độ lệch chuẩn $\sigma \in \{0, 1, 2\}$ ô ($\sigma=0$ là trường độc lập). Tạo $B = 0,6A + \sqrt{1-0,6^2}E$; do phương sai biên bằng nhau và $A, E$ độc lập, tương quan Pearson quần thể luôn bằng $0,6$, suy ra tương quan Spearman quần thể chính xác của phân phối chuẩn hai biến là $\frac{6}{\pi}\arcsin(0,6/2) = 0,581920104$. Sinh 120 cặp trường độc lập cho mỗi cấu hình (seed 271128, 200 lượt bootstrap mỗi trường), tái hiện phép chia block không chồng lấn của `block_bootstrap_rho` với cạnh block 1, 2, 4 và 5 ô (cạnh 10 ô chỉ tạo 4 block nên bị loại theo quy tắc tối thiểu 5 block của production) và đo tỷ lệ khoảng phân vị `[2,5%; 97,5%]` bao phủ được giá trị `0,581920104`.

**Kết quả.**

| Độ lệch chuẩn kernel (ô) | Block (ô) | Số block | CI chứa giá trị thật / 120 | Coverage (%) | Độ rộng CI trung bình |
| --- | ---: | ---: | ---: | ---: | ---: |
| 0 | 1 | 400 | 113 | 94,17 | 0,135668 |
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

**Giải thích và bước tiếp theo:** Khi phụ thuộc không gian tăng lên ($\sigma=2$), lấy mẫu từng ô đơn lẻ (`block=1`) cho khoảng ước lượng rất hẹp (`0,1308`) nhưng độ bao phủ tụt thê thảm xuống **25,83%** (tức sai lệch nghiêm trọng theo hướng tự tin quá mức). Dùng block mặc định 5 ô mở rộng khoảng tin cậy lên `0,4009` và kéo độ bao phủ lên **79,17%–80,00%** (tiến bộ rõ rệt nhưng vẫn thấp hơn mức danh nghĩa 95%, còn ở trường độc lập $\sigma=0$ đạt **90,83%**). Với 120 lần lặp, sai số Monte Carlo khoảng $\sqrt{c(1-c)/120}$, nên không xếp hạng block chỉ dựa trên chênh lệch vài phần trăm. Cần diễn giải khoảng tin cậy hiện có như khoảng độ nhạy mô tả có điều kiện; muốn hiệu chuẩn chặt hơn cần ước lượng phạm vi phụ thuộc thực tế từ dữ liệu (variogram/correlogram) và thử nghiệm trên hình học vùng không đều cùng hàm Python production.

![Hình G28.1: Độ bao phủ thực nghiệm của khoảng bootstrap theo cạnh block và cấu hình làm trơn Gaussian. Đường đứt nét biểu thị mức danh nghĩa 95%.](figures/g28_coverage.svg)

*Hình G28.1. Độ bao phủ thực nghiệm của khoảng bootstrap theo cạnh block và cấu hình làm trơn Gaussian. Đường đứt nét biểu thị mức danh nghĩa 95%. [Nguồn bằng chứng](evidence/g28_block_coverage_reference.json).*

![Hình G28.2: Độ rộng khoảng trung bình trong cùng thiết kế bootstrap. Khoảng hẹp không tự chứng minh độ bao phủ phù hợp.](figures/g28_width.svg)

*Hình G28.2. Độ rộng khoảng trung bình trong cùng thiết kế bootstrap. Khoảng hẹp không tự chứng minh độ bao phủ phù hợp. [Nguồn bằng chứng](evidence/g28_block_coverage_reference.json).*

**Bằng chứng lưu trữ.** [Chương trình hiệu chuẩn](g28_block_coverage_reference.py), [JSON thiết kế, coverage và độ rộng](evidence/g28_block_coverage_reference.json).

### G29: Tính tương đương của quy ước p-value trong tài liệu và production

**Đại lượng và lý do kiểm chứng.** Trong phương trình minh họa ở phần giới thiệu chung của sổ tay, p-value hai phía được viết theo dạng trị tuyệt đối $|I_i^*| \ge |I_i^{\mathrm{obs}}|$, trong khi thuật toán thực thi trong `ntl/lisa_core.py` áp dụng quy tắc nhân đôi xác suất của đuôi nhỏ hơn (`min(2 * p_one, 1)`). Hai cách viết này chỉ bằng nhau khi phân phối tham chiếu hoán vị đối xứng quanh 0; khi phân phối bị lệch, chúng có thể cho kết quả khác nhau.

**Dữ liệu, phương pháp và chuẩn đối chiếu.** Xét phản ví dụ tối giản có Local I quan sát bằng `2` và 9 giá trị mô phỏng bất đối xứng `[-5, -4, -3, -2, -1, 0, 1, 2, 3]`: quy ước trị tuyệt đối đếm 6 giá trị có độ lớn $\ge 2$, cộng 1 chia 10 ra **0,7**; quy ước nhân đôi đuôi nhỏ hơn đếm 2 giá trị ở đuôi phải ($\ge 2$), cộng 1 chia 10 được 0,3 rồi nhân đôi ra **0,6**.

**Kết quả.**

| Quy ước | p-value |
| --- | ---: |
| Trị tuyệt đối, hiệu chỉnh +1 | 0,7 |
| Nhân đôi đuôi nhỏ hơn, hiệu chỉnh +1 | 0,6 |

**Giải thích:** Phản ví dụ khẳng định hai quy ước **không tương đương về mặt số học** trên phân phối bất đối xứng (nhưng không hàm ý quy ước nào hiệu chuẩn giả thuyết không tốt hơn). Các công thức hiện hữu trong mã nguồn được giữ nguyên, và cần bảo đảm tài liệu đối chiếu đúng quy ước thực tế của từng hàm.

![Hình G29.1: Phân phối tham chiếu bất đối xứng gồm chín giá trị. Điểm xanh thỏa quy tắc trị tuyệt đối; quy ước nhân đôi đuôi nhỏ hơn cho p-value khác.](figures/g29_tails.svg)

*Hình G29.1. Phân phối tham chiếu bất đối xứng gồm chín giá trị. Điểm xanh thỏa quy tắc trị tuyệt đối; quy ước nhân đôi đuôi nhỏ hơn cho p-value khác. [Nguồn bằng chứng](evidence/g19_g29_independent_audit.json).*

**Bằng chứng lưu trữ.** [Chương trình đối chiếu CSV và mô phỏng số học](g19_g29_independent_audit.mjs), [JSON kết quả](evidence/g19_g29_independent_audit.json).

### Tiêu chí nghiệm thu kiểm chứng mới

- **G04/G05/G06:** khi bổ sung dữ liệu ngoài, phải lưu đủ nguồn dữ liệu độc lập, đơn vị không gian, công thức, seed, chỉ số so sánh, kết quả cấp ô và các bảng độ nhạy; luôn tách bạch tính đúng của đẳng thức toán học khỏi giá trị diễn giải kinh tế.
- **G17:** phải định trước cách sinh giả thuyết không và mức $\alpha$ danh nghĩa; báo cáo số phát hiện sai, FDR thực nghiệm, lực kiểm định và độ bất định qua các lần mô phỏng (hàm BH chạy đúng không tự chứng minh kiểm soát FDR cho mọi cấu trúc phụ thuộc không gian; xem [Benjamini và Yekutieli, 2001](https://doi.org/10.1214/aos/1013699998)).
- **G18:** phân biệt số 0 thực đo và ô mất quan sát bằng dải hỗ trợ A02 đã xác nhận; chỉ chạy lại đặc tả thêm ô 0 trên cảnh thiếu quan sát thực, không cần lặp lại chuẩn A03 đã hoàn thành.
- **Phần cần bổ sung của A02/A07:** chỉ chạy kiểm tra mới khi có cảnh vệ tinh thực tế bị mất quan sát (`no_observation`) hoặc bộ raster trích xuất trực tiếp trên lưới thô mới dựng; không mở lại ca Bảo An đủ quan sát hay đối chiếu V11 đã hoàn tất chỉ vì còn câu hỏi mở rộng lân cận.
- **G06:** khi mở rộng từ bootstrap có điều kiện sang mô phỏng giả thuyết không có phụ thuộc không gian, phải chọn lại ngưỡng cắt `u` và ước lượng lại `alpha` trong mỗi lượt lặp, so sánh các phân phối cạnh tranh trên cùng miền cắt và đo tần suất bác bỏ.
- **G04/G05:** đối chiếu với chuẩn kinh tế độc lập khớp thời điểm và hỗ trợ không gian (dữ liệu OSM 2026 không phải ground truth kinh tế cho năm 2020); kiểm tra tiềm năng dân số/việc làm, ma sát giao thông, độ trùng top-decile và các tâm hoạt động ngoài mẫu.
- **G03, ngữ nghĩa nhãn:** `ntl_class_label` chỉ mô tả nhóm cường độ bức xạ; không gán loại hình sử dụng đất hay mức độ phát triển kinh tế khi chưa hiệu chuẩn độc lập. Các mã nhóm số học và ngưỡng bức xạ không thay đổi theo cách diễn giải nhãn.
- **G03/G09/G13/G14:** duy trì các điều kiện về ngưỡng bức xạ, tính dừng Markov nhiều kỳ, độ lệch mốc năm GHSL và ngưỡng độ vững Jaccard trong [sổ kiểm chứng](scientific_closure_register.json).
