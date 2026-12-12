# Hướng dẫn bằng chứng

[English](README.md) · [Tiếng Việt](README-vi.md) · [Tình trạng kiểm chứng](../README-vi.md) · [Dữ liệu và phương pháp](../../docs/README-vi.md)

Thư mục này lưu dữ liệu đối chiếu và kết quả thực nghiệm dùng để kiểm tra ứng dụng. Mỗi kết quả chỉ áp dụng cho đúng địa bàn, năm, kích thước lưới và tệp đầu vào đã nêu.

## Cách phân loại bằng chứng

Repo chứa nhiều dạng phép kiểm trả lời những câu hỏi khác nhau, nên cần phân loại rõ ràng thành bốn nhóm thay vì gộp chung thành một kết luận "đạt":

| Mức độ | Ý nghĩa | Ví dụ |
| --- | --- | --- |
| Có tệp sẵn và chạy lại được | Dữ liệu đầu vào hoặc bảng kết quả nằm ngay trong repo, có thể chạy lệnh kiểm tra cục bộ. | Bảo An A02, bảng đối chiếu Diên Khánh, các kịch bản mô phỏng G04–G28 |
| Kết quả thực địa lưu trữ đã hoàn tất | Phép kiểm chứng đã hoàn chỉnh kèm báo cáo, bảng kê, mã băm SHA-256 và danh tính tệp đầu vào/đầu ra; một số tệp nhị phân dung lượng lớn không bung sẵn trong checkout Git. | Kiểm chứng 3 địa bàn V11 và GHSL tại Thượng Hải |
| Kiểm thử quy ước và công thức | Ca thử nghiệm nhỏ có kiểm soát dùng để kiểm tra công thức, cấu trúc bảng, mặt nạ và luồng xử lý lỗi. | Gini, Moran, BH-FDR, NoData và giới hạn bộ nhớ đệm |
| Cần thêm dữ liệu ngoài | Phần mềm chạy đúng thiết kế, nhưng để khẳng định kết luận khoa học hoặc vận hành thực địa thì vẫn thiếu dữ liệu thực tế ngoài repo. | Cảnh VIIRS thực bị mất quan sát (`A02`), tải nhiều người dùng trên Cloud, biến kinh tế độc lập |

## Kiểm toán phát biểu khoa học

Cơ sở tài liệu học thuật, kiểm thử mã nguồn và đối chiếu dữ liệu thực địa bổ sung cho nhau nhưng không thể thay thế nhau. Một phương pháp có trích dẫn học thuật không đồng nghĩa kết quả đầu ra của ứng dụng đã qua kiểm chứng thực địa.

| Nhóm phát biểu | Cơ sở bên ngoài | Phép kiểm trong repo | Kết luận phù hợp |
| --- | --- | --- | --- |
| Phép đo VIIRS và hỗ trợ quan sát | [Danh mục VIIRS của Earth Engine](https://developers.google.com/earth-engine/datasets/catalog/NOAA_VIIRS_DNB_MONTHLY_V1_VCMSLCFG) ghi nhận `avg_rad`, `cf_cvg`, điểm ảnh ~463,83 m, khả năng có bức xạ âm, độ phủ tháng không đồng đều và ánh sáng tạm thời chưa lọc hết trong chuỗi Phiên bản 1. | Kiểm thử cấu trúc A02 và bản xuất Bảo An xác nhận các trường `dq_*` do ứng dụng tạo ra. | **Đã đối chiếu thực địa (ca đủ quan sát):** đặc tính nguồn và các cột chất lượng hoạt động đúng; ca thiếu quan sát thực sự và nhiễu ánh sáng tạm thời vẫn cần thêm dữ liệu ngoài. |
| Trích xuất raster theo tỷ lệ phủ | Baston (2023), [DOI 10.5281/zenodo.11396419](https://doi.org/10.5281/zenodo.11396419), chuẩn hóa thống kê vùng đa giác có tính phần diện tích giao. | Kiểm thử thống kê vùng xác định và đối chiếu raster 8.333 ô tại Diên Khánh. | **Đã đối chiếu thực địa:** trích xuất theo phần diện tích giao đã được triển khai chuẩn xác; không suy rộng một mức sai số chung cho phương pháp lấy tâm điểm ảnh. |
| MAUP và kích thước lưới | Openshaw (1984) và Fotheringham & Wong (1991), [DOI 10.1068/a231025](https://doi.org/10.1068/a231025), chứng minh kết quả phụ thuộc quy mô và ranh giới phân vùng. | Mô-đun `robustness.py` (A07) và thực nghiệm G22 tại Bảo An. | **Chỉ mang tính mô tả:** lưới đều chuẩn hóa diện tích ô nhưng không triệt tiêu MAUP; bằng chứng hiện có chưa chứng minh gộp khối từ 500 m tương đương với trích xuất trực tiếp trên lưới thô. |
| Moran, LISA và kiểm định nhiều lần | Moran (1950), [DOI 10.1093/biomet/37.1-2.17](https://doi.org/10.1093/biomet/37.1-2.17); Anselin (1995), [DOI 10.1111/j.1538-4632.1995.tb00338.x](https://doi.org/10.1111/j.1538-4632.1995.tb00338.x); Benjamini & Hochberg (1995), [DOI 10.1111/j.2517-6161.1995.tb02031.x](https://doi.org/10.1111/j.2517-6161.1995.tb02031.x). | Chuẩn tính tay, không gian mẫu liệt kê, kiểm thử hồi quy và đối chiếu độc lập 8.333 ô tại Diên Khánh. | **Đã xác nhận (mã & toán học):** các công thức và quy tắc nhãn hoạt động đúng; cụm có ý nghĩa chỉ mô tả liên kết không gian chứ không phải tác động nhân quả hay ranh giới đô thị chính thức. |
| Ánh sáng ban đêm làm biến đại diện kinh tế | Henderson và cộng sự (2012), [DOI 10.1257/aer.102.2.994](https://doi.org/10.1257/aer.102.2.994), và Gibson và cộng sự (2021), [DOI 10.1016/j.jdeveco.2020.102602](https://doi.org/10.1016/j.jdeveco.2020.102602), chỉ rõ cả giá trị đại diện lẫn sai số đo lường theo bối cảnh. | Repo chưa có dữ liệu GDP, thu nhập, giá cả hay việc làm hộ gia đình khớp theo ô cho các địa bàn lưu trữ. | **Chỉ mang tính mô tả:** ứng dụng đo bức xạ ban đêm và cấu trúc cụm; tính đại diện kinh tế cần dữ liệu ngoài và không được đánh đồng NTL với GDP hay phúc lợi. |
| Đối chiếu ngoài với GHSL | Bộ dữ liệu JRC [GHS-BUILT-S](https://doi.org/10.2905/9F06F36F-4B11-47EC-ABB0-4F8B7B1D72EA) và [GHS-POP](https://doi.org/10.2905/2FF68A52-5B5B-4A22-8F40-C41DA8332CFE). | Kiểm thử bảo toàn tổng lượng trên lưới gốc 100 m và gói đối chiếu Thượng Hải đã hoàn tất. | **Đã đối chiếu thực địa:** phép tính lưới gốc tái lập đúng số liệu giao diện; GHSL vẫn chỉ là biến bối cảnh và mẫu Thượng Hải chưa cho thấy tương quan rõ rệt (khoảng `rho` chứa 0). |

## Bằng chứng hiện có

Các tệp lưu trữ được chia thành hai nhóm **Thực địa** và **Mô phỏng & tham chiếu** (tên thư mục gốc được giữ nguyên để hệ thống CI kiểm tra khớp SHA-256).

| Nhóm | Bằng chứng | Tệp | Kết quả có căn cứ | Giới hạn |
| --- | --- | --- | --- | --- |
| Thực địa | Bảo An 2020 (bản nền) | [CSV 7.148 ô, JSON hiệu năng và bản tóm tắt](audit-2026-11-15/) | Mã ô `grid_id` không trùng; 100% dòng ở trạng thái `observed` và đủ 5 trường chất lượng A02 hữu hạn. Toàn quy trình chạy 46,6687 s (A02: 25,0028 s). | Toàn bộ ô đều có quan sát; chưa bao phủ ca thật sự thiếu hoặc ít quan sát. |
| Thực địa | A02 sau thay đổi xử lý nhiều dải | [CSV từng ô và JSON hiệu năng](a02_post_pr27/) | Toàn bộ giá trị trong 32 cột chung khớp 100% với bản xuất 7.148 dòng trước đó; tệp sau bổ sung thêm cột LISA. Toàn quy trình chạy 37,6479 s (A02: 26,4623 s). | Bước A02 không nhanh hơn trong lượt đo đơn lẻ này; cần thêm các lượt chạy cùng cấu hình. |
| Thực địa | Diên Khánh 2014 và 2020 | [Dữ liệu ô, raster tham chiếu, bảng đối chiếu và chỉ số](yanqing/README-vi.md) | Kiểm chứng kết quả VIIRS, LISA và biến động hai mốc trên 8.333 ô. | Hai mốc năm không chứng minh xu thế hằng năm liên tục; một số raster chiến dịch do chủ sở hữu giữ ngoài repo. |
| Thực địa | Thượng Hải, Bảo An và Kỳ Môn (V11) | [Ranh giới và quy trình đối chiếu](../cross_location/README-vi.md) cùng manifest phục hồi | Đối chiếu hoàn tất 17.177 ô kèm raster nguồn, CSV ứng dụng, tệp từng ô biên và mã băm SHA-256. | Không phải mọi tệp nhị phân lớn đều bung sẵn trong checkout Git này (giới hạn đóng gói, không phải kiểm chứng chưa hoàn tất). |
| Thực địa | Lấy mẫu khối đa nguồn 2020 | [Tổng hợp theo khối Bảo An](ntl_appgrid_multisource_2020/README.md) | Ghi nhận bảng tổng hợp lấy mẫu khối không gian đa nguồn và mã băm SHA-256 trên lưới 500 m. | Giới hạn tại một địa bàn và một năm. |
| Mô phỏng & tham chiếu | Ca kiểm soát nhân tạo và bộ G04–G28 | [A02](a02/), [G04](g04_ntl_potential/), [G05](g05_ntl_center/), [G06](g06_pareto_tail/), [G17](g17_spatial_fdr/), [G18](g18_zero_support/), `g19_g29_*.json`..`g28_*.json` | Kiểm tra quy ước công thức, độ nhạy thiếu dữ liệu, tâm LISA, bootstrap và FDR dưới phụ thuộc không gian. | Kiểm thử mô phỏng đo cơ chế và độ nhạy, không thay thế đối chiếu thực địa mới. |

## Vì sao cần các phép kiểm này

| Câu hỏi | Lý do | Bằng chứng sử dụng |
| --- | --- | --- |
| Có phân biệt được giá trị 0 đo được với trường hợp thiếu quan sát không? | Đầu ra cũ điền NTL thiếu bằng 0. Nếu không có trường hỗ trợ riêng, vùng tối thực sự và vùng bị mất dữ liệu vệ tinh sẽ bị nhầm với nhau. | Các cột A02 tại Bảo An, ca thiếu dữ liệu mô phỏng và kiểm thử cấu trúc |
| Thay đổi xử lý nhiều dải có làm đổi giá trị cũ không? | Tối ưu hiệu năng chỉ được chấp nhận khi toàn bộ giá trị NTL và định danh ô giữ nguyên hoàn toàn. | Bản xuất Bảo An 32 cột trước đó và bản xuất sau có thêm cột LISA |
| Bước A02 có thực sự nhanh hơn không? | Tổng thời gian toàn quy trình ngắn hơn chưa đủ chứng minh riêng bước A02 đã cải thiện, vì thời gian có thể giảm ở bước khác. | JSON thời gian từng công đoạn trước và sau thay đổi |
| Kết quả trích xuất raster có khớp tham chiếu độc lập không? | Công thức đúng vẫn có thể cho kết quả sai nếu dùng nhầm raster nguồn, phép chiếu, mặt nạ hoặc hình học ô. | Đối chiếu raster và đa giác tại Diên Khánh cùng quy trình ba địa bàn V11 |
| Local Moran và FDR có khớp khi tính độc lập không? | Cách dựng hàng xóm, làm tròn CSV, hạt hoán vị và quy tắc đếm hai đuôi có thể làm thay đổi nhãn có ý nghĩa. | Đối chiếu LISA từng ô tại Diên Khánh và kiểm thử hồi quy của repo |

## Giải thích lựa chọn phương pháp cho từng kiểm toán A01-A12

Ma trận kết quả phía dưới cho biết **đã quan sát được gì**. Bảng này giải thích thêm **vì sao phương pháp được chọn trả lời đúng câu hỏi kiểm toán**, loại sai sót nào được phát hiện và ranh giới suy rộng:

| Mã | Phương pháp và chuẩn đối chiếu | Lý do chọn và cách đọc |
| --- | --- | --- |
| A01 | Đối chiếu cây `tests/` được phân công cho hai job CI, bảo đảm không bỏ sót hoặc lặp tệp và cả hai job cùng thành công. | Đây là phép kiểm **mức bao phủ thực thi**, không đo chân lý khoa học; 100% test đang có chạy xanh vẫn có thể thiếu giả thuyết chưa viết test. |
| A02 | Kiểm tra tính duy nhất `grid_id`, tỷ lệ `dq_*` trong `[0,1]`, số tháng trong `[0,12]`, trạng thái quan sát hợp logic; đồng thời che mất dữ liệu trong mô phỏng để đo biến động thống kê. | Dữ liệu thiếu bị điền 0 dễ giả dạng vùng tối. Mẫu Bảo An xác minh cấu trúc và trường hợp đủ quan sát; mô phỏng cho thấy độ nhạy của thống kê phía sau. |
| A03 | Dùng đáp án tính tay Global Moran (`1/3`), Local I trên lưới nhỏ, hàng xóm Queen, không gian mẫu liệt kê và bộ p cố định cho BH; đối chiếu lại độc lập trên Diên Khánh. | Mẫu nhỏ tính tay cô lập lỗi công thức; Diên Khánh kiểm tra dữ liệu thực. Chênh lệch nhãn LISA nhỏ có thể do làm tròn CSV hoặc hạt hoán vị chứ không tự động là lỗi mã. |
| A04 | So hàm Gini với `sum_i sum_j |x_i-x_j|/(2 n^2 mean(x))` trên mẫu hữu hạn không âm ở sai số `1e-12`; buộc đầu vào âm hoặc không hữu hạn phải báo lỗi. | Đây là một **chuẩn đối chiếu toán học độc lập**, giúp phát hiện ngay nếu các nhánh khác nhau dùng công thức Gini lệch nhau hoặc âm thầm loại dữ liệu lỗi; không thay thế việc cắt bức xạ âm ở tầng đo. |
| A05 | Ghi nhận Python, phiên bản thư viện thống kê, tệp phụ thuộc và điều kiện chạy lại. | Kết quả số học phụ thuộc phiên bản thư viện; cố định một vài gói kiểm thử chưa đồng nghĩa khóa chặt toàn bộ môi trường vận hành dài hạn. |
| A06 | Kiểm thử luồng dữ liệu nối liền raster, lưới, thống kê, giao diện và CSV thay vì chỉ test hàm rời rạc. | Lỗi thực tế hay phát sinh ở khớp nối giữa các mô-đun; dù vậy test tích hợp chưa phủ hết mọi nhánh giao diện trong `app.py`. |
| A07 | Tách bạch đường gộp khối MAUP từ ô 500 m với việc dựng lại lưới 1.000 m mới rồi trích xuất raster trực tiếp. | Trung bình của các ô 500 m (nhất là tại ô cắt biên) không mặc nhiên bằng trung bình pixel trên đa giác 1.000 m mới dựng; cần phép so cùng dữ liệu mới khẳng định tương đương. |
| A08 | Giữ nguyên tổng lượng GHSL trên điểm ảnh 100 m hệ Mollweide: `sum(quantity_pixel × area_intersection / area_pixel)`, chia diện tích ô lấy mật độ rồi tính rho, AUC và bootstrap theo khối. | GHSL lưu **tổng lượng**, không phải mật độ; tái chiếu sang lưới mới rồi cộng thô làm phình sai tổng lượng. Sửa đúng số học bảo toàn lượng không biến GHSL thành thước đo kinh tế độc lập. |
| A09 | Dùng Spearman rho cho quan hệ đơn điệu, AUC Mann-Whitney cho khả năng phân tách nhóm sáng cao nhất và block bootstrap để xét phụ thuộc không gian. | Rho đo thứ hạng, AUC đo độ tách nhóm; các mốc màu 0,4/0,6 chỉ là quy ước hiển thị. Nếu khoảng tin cậy của rho chứa 0, chưa đủ chứng cứ khẳng định liên hệ khác 0. |
| A10 | Tách thời gian chạy (`wall time`) theo từng công đoạn và đo RSS tiến trình trên các lượt cùng cấu hình. | Tổng thời gian giảm có thể do bước dựng lưới hay I/O thay vì riêng A02; RSS lấy mẫu phản ánh tiến trình máy chủ chứ không đo giới hạn chịu tải nhiều người dùng đồng thời. |
| A11 | Kết hợp kiểm thử tích hợp có kiểm soát, smoke test giao diện, đối chiếu CSV thực tế và bảng ghi thời gian từng bước. | Kiểm thử luồng phần mềm ngoại tuyến khác với phép thử trực tiếp có đăng nhập Earth Engine và sự cố mạng thật. |
| A12 | Tự động kiểm tra liên kết, đủ cặp song ngữ, dấu công thức toán học và ký tự cấm; kết hợp đọc duyệt thủ công sự tương đương lập luận. | Liên kết hợp lệ không tự chứng minh công thức đúng hay bản dịch chính xác về mặt học thuật. |
| V11 | Tính lại trung bình raster theo tỷ lệ giao điểm ảnh trên **đúng đa giác của app** tại 3 địa bàn, lưu sai khác từng `grid_id` theo nhóm ô đầy đủ và ô cắt biên. | Dung sai `0,00005` xuất phát từ việc CSV làm tròn 4 chữ số thập phân chứ không phải sai số cảm biến. Hai nhánh đều dùng NOAA VIIRS nên đây là đối chiếu quy trình xử lý, không phải phép đo vệ tinh độc lập. |
| GADM | Đối chiếu mã GID, loại hình hành chính, hình học và bản đồ ánh xạ với GADM 4.1; nối dữ liệu theo GID thay vì tên hiển thị. | Ngăn lỗi gộp nhầm các đơn vị hành chính trùng tên ở khác tỉnh/cấp; khớp với một bản phát hành GADM không đồng nghĩa chứng nhận biên giới pháp lý hiện hành. |

**Quy tắc chung:** luôn nêu rõ **cỡ mẫu, tập ô loại trừ, dung sai, seed, phương pháp lấy mẫu, phép tính gốc, dữ liệu nguồn và các ngoại lệ** trước khi dùng từ "khớp". Không suy diễn một kết quả mang p-value, khoảng tin cậy hay ý nghĩa nhân quả nếu phép kiểm không thực sự ước lượng và hiệu chuẩn đại lượng đó.

## Ma trận câu hỏi kiểm toán đầy đủ

Ma trận này hợp nhất đợt rà soát kỹ thuật `A01-A12` và các kiểm chứng thực địa về sau (`V11`, `GADM`). Cột kết quả chỉ nêu điều mà bằng chứng được dẫn chứng trực tiếp hỗ trợ.

| Mã và câu hỏi khoa học | Bằng chứng sử dụng | Cách kiểm tra và điều kiện chấp nhận | Kết quả định lượng | Giới hạn |
| --- | --- | --- | --- | --- |
| A01. CI có chạy mọi tệp kiểm thử đang được duy trì không? | [Quy trình CI](../../.github/workflows/tests.yml) và [bộ kiểm thử](../../tests/) | Job lõi chạy hai tệp thống kê nhẹ; job thứ hai chạy toàn bộ phần còn lại của `tests/` (chỉ loại trừ đúng hai tệp đã chạy ở job lõi). Cả hai job phải thành công. | Khoảng trống bỏ sót kiểm thử Không-Thời gian trước đây đã được khắc phục; kết quả chạy xanh trên nhánh hiện tại là bằng chứng thực thi (không giữ con số cũ 54 lên 61 do bộ test đã mở rộng). | CI chỉ xác nhận các nhánh mã chạy ổn định trong môi trường cài đặt của nó, chưa phải bài thử Earth Engine trực tiếp hay tải Cloud nhiều phiên. |
| A02. Có phân biệt được giá trị 0 đo được với thiếu hỗ trợ quan sát không? | [CSV Bảo An và bản tóm tắt](audit-2026-11-15/), [JSON mô phỏng](a02/synthetic_sensitivity.json), `tests/test_data_semantics.py` và `tests/test_a02_field_schema.py` | Yêu cầu `grid_id` duy nhất, trạng thái và chính sách rõ ràng, 5 trường chất lượng hữu hạn nằm trong miền hợp lệ; dùng ca thiếu dữ liệu có kiểm soát để đo tác động của việc điền 0. | Bảo An: 7.148/7.148 dòng đạt chuẩn `observed`; số tháng hợp lệ từ 10 đến 12 (trung bình 11,9880599727). Ca che 6 ô mô phỏng làm đổi mean, tỷ lệ ô 0, Gini, Global Moran, 6 nhãn LISA và 33 chế độ Không-Thời gian. | Bảo An không có dòng thật sự thiếu quan sát; ca mô phỏng đo độ nhạy chứ không ước lượng sai lệch thực địa. |
| A03. Công thức thống kê có khớp chuẩn tham chiếu độc lập không? | `tests/test_numerical_validation_a03.py`, `tests/test_advanced_statistics_a03b.py`, `tests/test_audit_regressions.py` và [bằng chứng Diên Khánh](yanqing/README-vi.md) | So Gini với công thức cặp đôi; so Global Moran Queen nhị phân với chuỗi 4 ô tính tay; kiểm tra Local I, Queen 2×2, BH-FDR và hoán vị có điều kiện; đối chiếu độc lập trên Diên Khánh. | Chuẩn tính tay Global Moran = $1/3$; Local I = $[0,45;0,15;0,15;0,45]$; BH-FDR 5% bác bỏ vị trí 2 và 4 trong $[0,2;0,01;0,04;0,001]$. Diên Khánh khớp 8.154/8.333 nhãn LISA cuối. | Bài mẫu nhỏ không đại diện cho mọi hình thái không gian; chênh lệch tại Diên Khánh phát sinh từ NTL làm tròn 4 chữ số trong CSV và seed hoán vị độc lập. |
| A04. Mọi đầu ra Gini có cùng quy tắc đầu vào không? | Hàm dùng chung `ntl/ntl_distribution.py::gini`, các nơi gọi trong app/LISA, đường Lorenz và kiểm thử số học | So mẫu hữu hạn không âm với công thức cặp đôi ở sai số $10^{-12}$; buộc đầu vào âm hoặc không hữu hạn báo lỗi mà không âm thầm loại dòng. | `[5,5,5,5]` -> 0,000000; `[0,0,10,10]` -> 0,500000; `[1,2,3,4]` -> 0,250000; rỗng/toàn 0 -> 0. Ba ca lỗi `-0,1`, NaN và vô cực đều báo `ValueError`. Toàn bộ CI đạt 34 test lõi và 84 test còn lại (tổng 118). | Đây là quy tắc nhập liệu của hàm Gini, không quyết định chính sách đo lường cắt bức xạ âm trước đó (vốn vẫn lưu ở `dq_*`). |
| A05. Có tái lập được môi trường phần mềm không? | `requirements.txt`, `requirements-test.txt` và quy trình CI | Ghi phiên bản Python và thư viện khoa học trong CI và quá trình tạo bằng chứng. | Môi trường kiểm thử cố định ESDA 2.10.0 và libpysal 4.15.1; CI chạy trên Python 3.11 và 3.13; phần lớn thư viện trong `requirements.txt` chưa cố định chặt. | Chưa có tệp khóa (lockfile) đầy đủ; một lượt CI đạt chưa bảo đảm tái lập tuyệt đối qua nhiều năm khi các gói nền nâng cấp. |
| A06. Mức liên kết giữa các phần ứng dụng đã đủ an toàn cho thay đổi chưa? | `app.py`, các mô-đun trong `ntl/` và bộ kiểm thử tích hợp | Dùng kiểm thử hồi quy tích hợp qua ranh giới raster, lưới, thống kê, giao diện và CSV. | Các thuật toán lõi nằm gọn trong `ntl/` kèm kiểm thử hồi quy và tích hợp. | Phần điều phối giao diện lớn vẫn nằm trong `app.py`; chưa phủ hết mọi tương tác ngoài phạm vi bộ test. |
| A07. Gộp khối có tương đương trích xuất raster trực tiếp trên lưới thô không? | `ntl/robustness.py`, `tests/test_robustness.py` và phương pháp nhiều địa bàn | Phân biệt gộp trung bình các ô 500 m thành khối với dựng lại lưới 1.000 m mới rồi trích xuất raster trực tiếp. | Ứng dụng tính đúng đường gộp khối và độ chồng lấn HH theo thiết kế; G22 đo chênh lệch trung bình 0,0000229 ở lưới 1.000 m gốc 0. | Chưa có đối chiếu thực địa chứng minh hàm gộp khối của production trùng hoàn toàn với trích xuất trực tiếp trên lưới thô mới. |
| A08. Lượng GHSL có được bảo toàn và căn đúng với lưới không? | `ntl/ghsl_native.py`, `tests/test_ghsl_native_grid.py`, `tests/test_ghsl_computepixels.py` và gói Thượng Hải trong manifest phục hồi | Giữ tổng lượng trên lưới gốc 100 m Mollweide, chuyển đa giác sang hệ đó, cộng theo tỷ lệ giao, từ chối vùng không phủ rồi tính rho, block bootstrap và AUC trên ô lõi. | Phép tái chiếu cũ tại Thượng Hải làm diện tích xây dựng phình sai 16,51428% và dân số phình sai 16,59686%. Sau sửa (715 ô Thượng Hải): xây dựng rho -0,0794533, khoảng [-0,220123; 0,086086], AUC 0,394636; dân số rho 0,1358105, khoảng [-0,029628; 0,271008], AUC 0,576274. | Gói nhị phân không bung đầy đủ trong checkout hiện tại; kết quả Thượng Hải không khái quát sang Bảo An, Kỳ Môn hay epoch khác. |
| A09. Ngưỡng diễn giải có phải tiêu chí chấp nhận khoa học không? | `ntl/validation.py` và kết quả GHSL Thượng Hải | Tính rho, khoảng block bootstrap và AUC top 25%; xem mốc 0,4 và 0,6 là quy ước hiển thị trực quan. | Cả hai khoảng tin cậy của `rho` tại Thượng Hải đều chứa 0, nên chưa chứng minh quan hệ đơn điệu khác 0. | GHSL là biến bối cảnh chứ không phải chuẩn đúng của ánh sáng ban đêm hay biến kinh tế độc lập; AUC chỉ mang tính mô tả. |
| A10. Bộ nhớ đệm và hiệu năng có được giới hạn không? | `ntl/lisa_ui.py`, các JSON hiệu năng và kiểm thử vận hành | Giới hạn bộ nhớ đệm trong phiên, đo thời gian từng bước và RSS tiến trình trên lượt cùng cấu hình. | Cache LISA giới hạn 5 bộ tham số; đỉnh RSS lấy mẫu tại Bảo An là 728,531 và 688,941 MiB (thời gian toàn quy trình 46,6687 s và 37,6479 s). | RSS phản ánh tiến trình máy chủ; chưa đo tải đồng thời nhiều người dùng trên Cloud. |
| A11. Toàn bộ quy trình có chạy từ dịch vụ trực tiếp đến tệp xuất không? | `tests/test_pipeline_integration.py`, `tests/test_ui_smoke.py`, bản xuất Bảo An và JSON hiệu năng | Kết hợp test tích hợp có kiểm soát (raster sang vùng, LISA, CSV) với đối chiếu CSV thực và profiler 13 bước. | Lượt Bảo An lưu thành công đủ 13 công đoạn; hai bản xuất 7.148 dòng khớp 100% ở 32 cột chung. | Bộ test tự động không đăng nhập Earth Engine thật để giả lập lỗi mạng trực tiếp. |
| A12. Tài liệu song ngữ có khớp mã nguồn và bằng chứng không? | [Chương trình kiểm tra tài liệu](../check_docs.mjs), các cặp README Anh–Việt và ma trận này | Tự động kiểm tra cặp hướng dẫn, liên kết nội bộ, dấu công thức toán học và ký tự cấm; nối mọi số liệu tới bằng chứng hoặc ghi rõ phần thiếu. | Toàn bộ 13 tài liệu Markdown vượt qua kiểm tra `check_docs.mjs` trên nhánh này. | Kiểm tra liên kết và định dạng không chứng minh bản dịch tương đương hoàn toàn về ngữ nghĩa hay lập luận khoa học; vẫn cần đọc duyệt thủ công. |
| V11. Trích xuất VIIRS độc lập có khớp ở các địa bàn khác nhau không? | [Quy trình nhiều địa bàn](../cross_location/README-vi.md), báo cáo V11 và manifest phục hồi | Tích phân raster Earth Engine độc lập trên đúng đa giác 500 m của app; ô đầy đủ kiểm theo dung sai làm tròn 4 chữ số `0,00005`; giữ và báo cáo riêng ô cắt biên. | Thượng Hải 886, Bảo An 7.148 và Kỳ Môn 9.143 (tổng 17.177 ô). Toàn bộ 15.330/15.330 ô đầy đủ đạt; 1.846/1.847 ô cắt biên trong 0,00005 và 100% trong 0,0000501. | Không bung sẵn mọi tệp nhị phân lớn trong checkout; đa giác cắt biên dùng lại từ bản xuất của app chứ không dựng lại hoàn toàn từ ranh giới gốc. |
| GADM. Ranh giới Trung Quốc đã biên tập có khớp bản nguồn không? | [Hướng dẫn dữ liệu và phương pháp](../../docs/README-vi.md) và `data/` | Đối chiếu từng mã định danh GID, loại hình hành chính và hình học với GADM 4.1; nối dữ liệu theo GID thay vì tên hiển thị. | Khớp 2.420 đơn vị biên tập; loại 1 bản ghi nguồn thiếu trường hành chính; `CHN.14.10.2_1` được nhận diện đúng là Nam trong khi vẫn giữ tên tệp cũ để tương thích. | Chỉ là đối chiếu với một bản phát hành nguồn cho Trung Quốc, không xác nhận biên giới pháp lý hiện nay trên toàn cầu. |

## Kiểm tra hỗ trợ quan sát tại Bảo An

**Lý do.** Bổ sung các trường A02 (`dq_*`) để người nghiên cứu phân biệt được ô có NTL = 0 do thực sự tối với ô bằng 0 do thiếu dữ liệu quan sát vệ tinh.

**Cách kiểm tra.** Chương trình đọc toàn bộ 7.148 dòng CSV Bảo An năm 2020 (lưới 500 m), yêu cầu `grid_id` không trùng, `dq_status=observed`, `dq_stat_missing=false`, chính sách `legacy_zero_fill`, cả 5 trường chất lượng hữu hạn, tỷ lệ thuộc $[0,1]$ và số tháng hợp lệ trung bình thuộc $[0,12]$.

**Kết quả.**
- 7.148/7.148 dòng đạt toàn bộ kiểm tra cấu trúc.
- `dq_observed_fraction = 1` ở mọi ô; tỷ lệ pixel âm, giá trị 0 đo được và ít tháng đều bằng 0.
- Số tháng có quan sát hợp lệ từ 10 đến 12 tháng, trung bình **11,9880599727**.
- Bản xuất lần sau vẫn giữ nguyên 7.148 dòng và khớp 100% giá trị trong 32 cột chung với bản trước; các trường bổ sung là kết quả LISA.

**Giới hạn.** Vì toàn bộ 7.148 ô tại Bảo An đều có đủ quan sát, phép kiểm này khẳng định quy trình ghi nhận trường A02 hoạt động chuẩn xác trong trường hợp đủ dữ liệu, nhưng chưa thử nghiệm được trường hợp một điểm ảnh bị mất hoặc thiếu quan sát thực sự ngoài thực địa.

## So sánh hiệu năng

**Lý do.** Thay đổi đọc nhiều dải cùng lúc nhắm tới việc giảm số lần A02 phải duyệt raster. Cần tách riêng thời gian bước `a02.cell_quality` khỏi tổng thời gian quy trình (vốn chịu ảnh hưởng bởi bước dựng lưới hay I/O) để đánh giá đúng hiệu quả.

| Chỉ tiêu | Lượt trước | Lượt sau | Diễn giải |
| --- | ---: | ---: | --- |
| Toàn quy trình | 46,6687 giây | 37,6479 giây | Tổng thời gian ngắn hơn 9,0208 giây |
| Dựng lưới | 9,7399 giây | 5,0124 giây | Thời gian giảm ở một bước khác |
| Trung bình vùng NTL | 9,6193 giây | 4,4589 giây | Thời gian giảm ở một bước khác |
| Chất lượng ô A02 | 25,0028 giây | 26,4623 giây | Bước mục tiêu dài hơn 1,4595 giây trong lượt đo này |
| Đỉnh tiến trình lấy mẫu | 728,531 MiB | 688,941 MiB | Đỉnh lấy mẫu thấp hơn, không phải giới hạn RAM chắc chắn |

**Giải thích và giới hạn.** Cả hai lượt đều chạy thành công, nhưng mỗi bên chỉ là một phép đo đơn lẻ và hồ sơ trước không ghi mã commit. Việc tổng thời gian rút ngắn chủ yếu đến từ bước dựng lưới và NTL chứ không phải A02, nên chỉ có thể kết luận "chưa chứng minh được A02 tăng tốc" chứ chưa đủ cơ sở kết luận suy giảm hiệu năng chung hay sức chứa tối đa.

## Độ nhạy với dữ liệu thiếu nhân tạo

**Lý do.** Do tệp Bảo An không có ô thiếu hỗ trợ, cần một thí nghiệm có kiểm soát để đo xem việc điền 0 vào ô mất quan sát tác động ra sao tới các chỉ số phía sau.

**Kết quả và giải thích.** Trên ví dụ mô phỏng 36 ô khi che mất quan sát ở 6 ô, chính sách điền 0 làm trung bình NTL giảm từ **10,9444** xuống **9,1944**, tỷ lệ ô bằng 0 tăng vọt từ **0,0278** lên **0,1944**, Gini tăng từ **0,3054** lên **0,4289**, Global Moran Queen nhị phân giảm từ **0,7319** xuống **0,6210**, đồng thời làm đổi 6 nhãn LISA và 33 chế độ Không-Thời gian. Đây là phản ví dụ chẩn đoán cơ chế (không phải ước lượng sai lệch ngoài thực địa), giải thích trực tiếp vì sao phải xuất kèm trường hỗ trợ quan sát `dq_*` và tìm thêm cảnh thiếu dữ liệu thực tế.

## Kiểm tra VIIRS và LISA tại ba địa bàn

**Câu hỏi và lý do.** Kết quả trên một địa bàn thí điểm duy nhất có thể phụ thuộc vào hình dạng ranh giới, tỷ lệ ô cắt biên hoặc dải độ sáng riêng của vùng đó. Thượng Hải, Bảo An và Kỳ Môn được chọn để đại diện cho ba hình thái tương phản: lõi nội đô dày đặc, quận đô thị-công nghiệp nhiều mảnh rời và huyện ít đô thị hóa hơn.

**Bằng chứng.** Repo lưu ba bộ ranh giới GADM, chương trình đối chiếu độc lập và hướng dẫn xuất Earth Engine tại [`validation/cross_location/`](../cross_location/), kết hợp với manifest kiểm toán phục hồi liệt kê CSV ứng dụng, raster VIIRS Thượng Hải/Kỳ Môn, bảng sai số từng ô biên và mã băm SHA-256 (một số tệp nhị phân lớn không bung sẵn trong checkout Git).

**Cách kiểm tra và dung sai.** Raster tham chiếu được tích phân độc lập trên đúng đa giác ô của ứng dụng ở lưới 500 m. Ô đầy đủ đối chiếu theo dung sai làm tròn CSV 4 chữ số (`0,00005`); ô cắt biên được giữ lại và áp thêm ngưỡng kiểm tra phụ `0,0000501` để phân biệt sai số thực với nhiễu làm tròn dấu phẩy động ở ranh giới chính xác `0,00005`. Phần LISA tái dựng hàng xóm Queen, Local I và BH-FDR trên NTL đã làm tròn và hạt Monte Carlo độc lập.

| Địa bàn | Toàn bộ ô | Ô đầy đủ | Ô cắt biên |
| --- | ---: | ---: | ---: |
| Thượng Hải | 886 | 706 | 180 |
| Bảo An | 7.148 | 6.131 | 1.017 |
| Kỳ Môn | 9.143 | 8.493 | 650 |
| Tổng | 17.177 | 15.330 | 1.847 |

**Kết quả và giới hạn.** Toàn bộ 15.330 ô đầy đủ đạt ngưỡng CSV. Trong 1.847 ô cắt biên, 1.846 ô nằm trong `0,00005`; ô duy nhất vượt nhẹ là `grid_id=628` tại Bảo An (`18,8768` so với `18,876850039`, vượt đúng ngưỡng $3,93\times10^{-8}$ và vẫn nằm trong `0,0000501`). Lưu ý rằng phép đối chiếu dùng lại đa giác cắt biên từ bản xuất ứng dụng nên chưa tự dựng lại hình học ô từ ranh giới gốc, và kết quả khớp VIIRS không tự chứng nhận GHSL hay ý nghĩa kinh tế.

## Kiểm tra GHSL tại Thượng Hải

**Câu hỏi và lý do.** Hai dải diện tích xây dựng và dân số GHSL lưu **tổng lượng** trên từng điểm ảnh nguồn 100 m hệ Mollweide (`ESRI:54009`). Nếu tái chiếu sang lưới khác rồi cộng như thể đó là lượng của điểm ảnh đích mới, tổng lượng sẽ bị tạo ra hoặc mất đi tùy vào tỷ lệ thay đổi số điểm ảnh; phép tính cũng có thể hỏng hoàn toàn nếu raster và đa giác lệch hệ tọa độ.

**Bằng chứng.** Repo lưu mã nguồn đã sửa trên lưới gốc và các test hồi quy bảo toàn tổng lượng; manifest phục hồi liệt kê gói Thượng Hải độc lập gồm raster lưới gốc và kiểu ứng dụng, JSON từng ô, mã băm SHA-256, chương trình kiểm chứng và báo cáo sau triển khai.

**Cách kiểm tra và giải thích sai số trước/sau sửa.** Giữ nguyên raster GHSL 100 m trên `ESRI:54009`, chuyển đa giác 500 m sang hệ tọa độ đó rồi cộng `lượng điểm ảnh × diện tích giao / 10.000 m²` trên các ô lõi có $\ge 99\%$ diện tích danh nghĩa. Tương quan dùng Spearman (trung bình hạng khi hòa), 200 lượt bootstrap theo khối 5×5 ô (seed 42) và AUC một phần tư cao nhất (Mann-Whitney). Trước khi sửa, vùng lõi Thượng Hải bị tái chiếu biến **36.234 điểm ảnh nguồn** thành **42.244 điểm ảnh đích**, làm diện tích xây dựng tăng sai **16,51428%** (từ `118.319.940` lên `137.859.621 m²`) và dân số tăng sai **16,59686%** (từ `11.674.618,205` lên `13.612.238,308` người). Sau khi sửa bảo toàn lượng trên 715/886 ô lõi đủ điều kiện:

| Chỉ tiêu | Diện tích xây dựng | Dân số |
| --- | ---: | ---: |
| Ô đủ điều kiện có proxy dương | 715 | 715 |
| Spearman rho | -0,0794533 | 0,1358105 |
| Khoảng bootstrap 95% | [-0,220123; 0,086086] | [-0,029628; 0,271008] |
| AUC một phần tư cao nhất | 0,394636 | 0,576274 |
| Mật độ GHSL trung vị | 353.036 m²/km² | 33.799 người/km² |

**Giới hạn.** Các con số trên tái lập chính xác chỉ số hiển thị của ứng dụng; vì cả hai khoảng tin cậy của `rho` đều chứa 0, mẫu nội đô Thượng Hải năm 2020 không chứng minh được mối liên hệ đơn điệu khác 0 giữa NTL và hai biến GHSL này. Kết quả cũng không tự động đồng nhất hai nhánh Earth Engine Drive với `computePixels`, không khái quát sang Bảo An, Kỳ Môn hoặc epoch khác, và GHSL không phải biến kết quả kinh tế trực tiếp.

## Kiểm tra G10/G18 tại Kỳ Môn 2016: số 0 có quan sát

**Câu hỏi:** Một ô có NTL = 0 tại Kỳ Môn năm 2016 phản ánh một điểm ảnh thực sự bằng 0, một pixel có trung vị bức xạ **âm** hợp lệ bị cắt về 0, hay do **thiếu hỗ trợ quan sát**? Đây là ba cơ chế đo lường khác hẳn nhau.

**Nguồn dữ liệu và mức độ độc lập:** Gồm CSV và GeoJSON 9.143 ô của app năm 2016; raster nguồn GEE có 3 dải `raw_median`, `clipped_median`, `cf_cvg_total`; và GeoTIFF VIIRS 2020 chỉ mượn làm **hệ lưới tọa độ pixel tham chiếu** (không dùng ánh sáng năm 2020). Do cả hai nhánh cùng dùng sản phẩm NOAA `VCMSLCFG`, đây là phép đối chiếu xử lý nguồn chứ **không phải** cảm biến độc lập; đồng thời script `reproduce_qimen_2016.py`, báo cáo và bảng từng ô do chủ sở hữu giữ ngoài repo nên chưa chạy lại trực tiếp từ checkout đơn lẻ.

**Cách tính và lý do chọn từng bước:**

1. Trên từng pixel nguồn hữu hạn, kiểm tra đồng thời `clipped_median = max(raw_median, 0)` và `cf_cvg_total > 0` để tách bạch trực tiếp **giá trị âm bị cắt**, **số 0 đúng bằng 0** và **thiếu quan sát**.
2. Dùng `rasterio.warp.reproject` (`nearest`) đưa raster 2016 sang lưới tọa độ 2020 nhằm kiểm tra **căn chỉnh gián tiếp** (lưu ý bước này không thay cho file raster 6 dải nội bộ gốc năm 2016 của app).
3. Giao cắt pixel đã căn với đúng **đa giác `grid_id` của app**, tính trung bình `max(raw_median, 0)` và tỷ lệ diện tích pixel có `raw_median < 0`, báo cáo MAE, Spearman và tỷ lệ khớp trong dung sai làm tròn `0,00005` tách riêng ô đầy đủ và ô biên.
4. Dùng cột `ntl_class` để tách **49 ô thực sự bằng 0** khỏi những ô dương rất nhỏ bị làm tròn thành `0.0000` khi xuất CSV, và đối chiếu bằng `dq_observed_fraction`, `dq_negative_fraction`.

**Kết quả và giải thích:** Trong 12.202 pixel nguồn hợp lệ (tất cả đều có `cf_cvg_total > 0`), có **1.079 pixel mang trung vị âm** và không có pixel nào bằng đúng 0. Trên ứng dụng, có **49 ô** được phân lớp thực sự bằng 0 (100% mang `dq_observed_fraction=1` và `dq_negative_fraction=1`), cùng **7 ô dương rất nhỏ** bị làm tròn thành `0.0000`. Sau khi căn lưới, **9.120/9.143** ô đối chiếu được (Spearman **0,9988467**, MAE **0,00007570**; riêng **8.532** ô đầy đủ có MAE **0,00002711**). Trong 47/49 ô số 0 nằm trọn trong vùng phủ nguồn, **47/47 ô khớp hoàn toàn giá trị 0 từ nguồn** (23 ô biên nằm ngoài vùng nguồn đã cắt ROI và 8 ô biên có phân loại số 0 khác nhau do hiệu ứng ranh giới/căn chỉnh).

**Điều chưa chứng minh:** Chưa còn raster 6 dải do app tải trực tiếp năm 2016 để kiểm chứng geotransform tuyệt đối; vùng bị cắt ngoài ROI không phải thiếu quan sát VIIRS; mẫu Kỳ Môn 2016 không có ô `no_observation` nào, và chưa đo được sai lệch LISA trên cảnh thật mất quan sát. Kết quả xác nhận **cơ chế số 0 do cắt bức xạ âm**, còn kiểm nghiệm thực địa đầy đủ cho G10/G18 vẫn cần cảnh bị mây che mất quan sát.

**Mã băm SHA-256 đầu vào:** raster 2016 `28c8db4486455a6df1aa2f120ff1ff1d39f61336c80b90b0432e58cd79b4358e`; lưới raster 2020 `c3a209ff1e800b960f69a986b425941e958fe368fd421858bcf4405004d83f0f`; CSV app `447690688e1f648eee5b57e38eda0c82edc81680086a475baed5c224b7607e64`; GeoJSON app `4758265ca72ba9540ccb55bab1d179590e87f63c77c410cdc4a26b4940daf2c0`.

## Kiểm tra số học và tích hợp

**Lý do.** Đối chiếu thực địa giúp phát hiện lỗi dữ liệu đầu vào và hình học ngoài thực tế, còn các bài toán mẫu nhỏ biết trước đáp án giúp cô lập lỗi công thức và luồng xử lý ngoại lệ; dự án cần song song cả hai loại.

**Phạm vi kiểm thử:** Bộ kiểm thử tự động bao phủ Global Moran Queen nhị phân tính tay ($1/3$), Local I ($[0,45;0,15;0,15;0,45]$), láng giềng Queen lưới 2×2, Gini đối chiếu công thức cặp đôi, biên BH-FDR, đuôi hoán vị có điều kiện và giá trị hòa, xử lý năm thiếu trong Không-Thời gian, vòng xuất/đọc lại CSV, cũng như đa giác cắt biên, mặt nạ NoData, giá trị không hữu hạn và tách biệt giữ thiếu với điền 0 ở tầng raster.

**Cách đọc kết quả:** Các ca tất định kiểm tra đúng tới giá trị chính xác hoặc dung sai khai báo; kiểm thử Monte Carlo đánh giá phân phối trong dung sai thiết kế chứ không ép trùng chuỗi ngẫu nhiên giữa các thư viện. Toàn bộ bộ test đạt cho biết các quy ước mã nguồn chạy đúng như thiết kế, không tự động chứng nhận mọi dữ liệu trực tiếp hay diễn giải kinh tế đều đúng.

## Độ nhạy đặc tả đã ghi tại Diên Khánh

Danh mục kiểm toán phục hồi lưu các báo cáo khảo sát độ nhạy tại Diên Khánh (8.333 ô) khi thay đổi phép tổng hợp tháng, phép biến đổi dữ liệu, ma trận trọng số và độ phân giải lưới. Phần tóm tắt được giữ lại tại đây vì nó trả lời những câu hỏi **diễn giải khoa học** khác với kiểm tra đúng/sai của mã nguồn (do chương trình gốc và toàn bộ bảng từng ô chưa nằm trong checkout này nên đây là kết quả đã ghi từ lưu trữ, không phải phép tính mới chạy lại trên nhánh).

### Trung vị năm và trung bình năm

Giữ nguyên 8.333 ô, hình học và cấu hình LISA của năm 2020, việc đổi phép tổng hợp tháng từ trung vị sang trung bình làm NTL trung bình không trọng số tăng từ **1,4137188** lên **1,4754449** (+4,366%), Gini đổi từ **0,6809244** lên **0,6861015** và Global Moran Queen nhị phân từ **0,914128499** lên **0,914558970**. Số ô HH tăng từ 370 lên 385 và LL từ 2.510 xuống 2.499 (chỉ số Jaccard tương ứng là **0,96104** cho HH và **0,96201** cho LL). Trên toàn bộ **30.814 điểm ảnh** của raster này, trung vị giữ mặt nạ và trung vị điền 0 hoàn toàn giống nhau, chứng tỏ mẫu Diên Khánh không chứa dữ liệu thiếu để kiểm nghiệm A02 ngoài thực địa.

### Dữ liệu thô, chặn P99 và log

Trên cùng 7.733 ô tham gia (Queen, 999 hoán vị có điều kiện không hoàn lại, seed 42, p-value hai đuôi tính cả trường hợp hòa và BH-FDR ở mức 0,05):

| Kết quả | NTL thô | Chặn P99 | Log NTL |
| --- | ---: | ---: | ---: |
| Số ô HH | 370 | 457 | 1.050 |
| Số ô LL | 2.510 | 2.510 | 2.441 |
| Toàn bộ ô có ý nghĩa sau FDR | 2.880 | 2.967 | 3.491 |
| Tỷ lệ diện tích HH | 4,617% | 5,702% | 13,102% |
| Độ lệch (skewness) đầu vào | 6,312 | 4,905 | 1,928 |

**Giải thích:** Jaccard tập HH giữa thô và P99 là **0,809628**, giữa thô và log là **0,352381**. Điều quan trọng là **toàn bộ 370 ô HH thô đều giữ nguyên trạng thái HH ở cả hai đặc tả thay thế**; mức chồng lấn thô-log thấp (0,35) không phải do log làm dịch chuyển lõi sáng cũ, mà do log nén độ lệch (từ 6,312 xuống 1,928) nên bổ sung thêm **680 ô sáng vừa phải** vào nhóm HH. Như vậy phép biến đổi thay đổi thang đo phân tích chứ không chỉ là tùy chọn hiển thị, và không có kết quả nào ở đây tự quyết định thang đo nào dự báo tốt hơn một biến kinh tế độc lập.

### Queen, Rook và độ phân giải lưới

| Đặc tả | Số ô lưới | Số ô kiểm định | HH | LL | Tỷ lệ diện tích HH |
| --- | ---: | ---: | ---: | ---: | ---: |
| Queen 500 m | 8.333 | 7.733 | 370 | 2.510 | 4,6169% |
| Rook 500 m | 8.333 | 7.733 | 187 | 906 | 2,3334% |
| Queen 1.000 m | 2.162 | 1.865 | 92 | 562 | 4,5919% |
| Rook 1.000 m | 2.162 | 1.865 | 46 | 210 | 2,2960% |

**Giải thích:** Tại độ phân giải 500 m, Jaccard HH giữa Queen và Rook chỉ đạt **0,5054**. Giữa lưới 500 m và lưới 1.000 m dựng mới, dù tổng tỷ lệ diện tích HH gần như giữ nguyên (4,6169% so với 4,5919% ở Queen), Jaccard theo diện tích giao thực tế của cụm HH chỉ đạt **0,6547** (Queen) và **0,6864** (Rook). Nói cách khác, tổng tỷ lệ điểm nóng xấp xỉ nhau không bảo đảm ranh giới vị trí điểm nóng trùng khít. Các con số 1.000 m này thuộc phép dựng lưới thô trực tiếp trong nghiên cứu lưu trữ, không mặc nhiên chứng minh hàm gộp khối của ứng dụng tương đương về số học.

Danh tính đầy đủ báo cáo và tệp kết quả nằm trong [danh mục 118 bản ghi](audit-2026-11-15/recovered-originals/SPATIAL_APP_AUDIT_FILE_MANIFEST_2026-11-15.csv); công bố rộng hơn đòi hỏi khôi phục đúng chương trình và đầu vào gốc chứ không chỉ trích dẫn lại các con số tóm tắt này.

## Cách kiểm tra

Chạy từ thư mục gốc của repo:

```sh
node validation/audit_public_evidence.mjs --check-result
node validation/check_docs.mjs
python -m pytest -q tests
```

Lệnh đầu kiểm tra CSV Bảo An, bản tóm tắt hiệu năng và các danh mục bằng chứng đã lưu; lệnh thứ hai kiểm tra các cặp hướng dẫn Anh–Việt và liên kết; bộ kiểm thử Python kiểm tra các quy ước tính toán và giao diện của ứng dụng mà không tải dữ liệu vệ tinh mới.
