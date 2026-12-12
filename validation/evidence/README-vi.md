# Hướng dẫn bằng chứng

[English](README.md) · [Tiếng Việt](README-vi.md) · [Tình trạng kiểm chứng](../README-vi.md) · [Dữ liệu và phương pháp](../../docs/README-vi.md)

Thư mục này chứa dữ liệu và kết quả dùng để kiểm tra ứng dụng. Mỗi kết quả chỉ áp dụng cho đúng địa bàn, năm, lưới và tệp đầu vào đã nêu.

## Cách phân loại bằng chứng

Repo có nhiều loại phép kiểm. Mỗi loại trả lời một câu hỏi khác nhau, vì vậy không thể gộp tất cả thành một kết luận đạt chung.

| Mức | Ý nghĩa | Ví dụ |
| --- | --- | --- |
| Có tệp và chạy lại được | Đầu vào hoặc bảng kết quả nằm trong repo và có lệnh cục bộ để kiểm tra. | A02 tại Bảo An, bảng đối chiếu Diên Khánh, kiểm thử hồi quy nhân tạo |
| Kiểm chứng lưu trữ đã hoàn tất | Phép kiểm đã hoàn tất, còn báo cáo, danh mục, mã băm và tên các đầu vào/kết quả; checkout hiện tại không bung mọi tệp nhị phân để chạy mới. | V11 ba địa bàn và GHSL tại Thượng Hải |
| Kiểm thử hợp đồng | Một ca nhỏ có kiểm soát kiểm tra công thức, cấu trúc dữ liệu, mặt nạ hoặc đường xử lý lỗi. | Gini, Moran, FDR, NoData và bộ nhớ đệm |
| Câu hỏi còn mở | Repo chưa có đủ bằng chứng để kết luận về khoa học hoặc vận hành. | Ca A02 thật sự thiếu hỗ trợ, tải Cloud nhiều phiên, giá trị đại diện kinh tế |

## Kiểm toán phát biểu khoa học

Trích dẫn, kiểm thử mã và đối chiếu thực địa là ba loại hỗ trợ khác nhau. Bảng dưới ghi loại hỗ trợ hiện có cho các nhóm phát biểu khoa học chính trong bộ hướng dẫn. Một phương pháp có cơ sở học thuật không vì thế trở thành kết quả đã kiểm chứng thực địa cho ứng dụng này.

| Nhóm phát biểu | Cơ sở bên ngoài | Phép kiểm trong repo | Kết luận sau kiểm toán |
| --- | --- | --- | --- |
| Phép đo VIIRS và hỗ trợ quan sát | [Danh mục VIIRS của Earth Engine](https://developers.google.com/earth-engine/datasets/catalog/NOAA_VIIRS_DNB_MONTHLY_V1_VCMSLCFG) ghi `avg_rad`, `cf_cvg`, điểm ảnh 463,83 m, khả năng có bức xạ âm, độ phủ tháng không đầy đủ và ánh sáng tạm thời chưa được lọc hết trong chuỗi Phiên bản 1. | Kiểm thử cấu trúc A02 và bản xuất Bảo An kiểm tra các trường do ứng dụng tạo ra. | Đặc tính nguồn và các trường của ứng dụng có căn cứ. Bảo An là ca toàn bộ có quan sát; hỗ trợ thiếu thực tế và nhiễu ánh sáng tạm thời vẫn chưa được kiểm tra. |
| Trích xuất raster theo tỷ lệ phủ | Baston (2023), [DOI 10.5281/zenodo.11396419](https://doi.org/10.5281/zenodo.11396419), mô tả thống kê raster và đa giác có tính phần diện tích phủ. | Kiểm thử thống kê vùng xác định và đối chiếu raster Diên Khánh đã lưu kiểm tra đường triển khai. | Trọng số theo phần diện tích đã được triển khai và có một đối chiếu thực địa trong repo. Không khẳng định một mức sai số chung cho phương án tâm điểm ảnh. |
| MAUP và hỗ trợ lưới | Openshaw (1984) cùng Fotheringham và Wong (1991), [DOI 10.1068/a231025](https://doi.org/10.1068/a231025), cho thấy độ nhạy theo quy mô và cách phân vùng. | A07 kiểm tra đường gộp khối dùng trong phép thử độ vững của ứng dụng. | Lưới đều chuẩn hóa hỗ trợ không gian nhưng không loại bỏ MAUP. Bằng chứng hiện có chưa chứng minh gộp khối tương đương với trích xuất raster mới trên lưới thô. |
| Moran, LISA và kiểm định nhiều lần | Moran (1950), [DOI 10.1093/biomet/37.1-2.17](https://doi.org/10.1093/biomet/37.1-2.17); Anselin (1995), [DOI 10.1111/j.1538-4632.1995.tb00338.x](https://doi.org/10.1111/j.1538-4632.1995.tb00338.x); Benjamini và Hochberg (1995), [DOI 10.1111/j.2517-6161.1995.tb02031.x](https://doi.org/10.1111/j.2517-6161.1995.tb02031.x), cung cấp cơ sở thống kê. | Chuẩn tính tay, không gian mẫu liệt kê, kiểm thử hồi quy và đối chiếu độc lập Diên Khánh kiểm tra các phần triển khai đã chọn. | Các công thức được kiểm thử và quy tắc đã công bố có căn cứ. Cụm có ý nghĩa vẫn mô tả liên kết không gian, không phải tác động nhân quả hoặc ranh giới đô thị chính thức. |
| Ánh sáng ban đêm như biến đại diện kinh tế | Henderson và cộng sự (2012), [DOI 10.1257/aer.102.2.994](https://doi.org/10.1257/aer.102.2.994), cùng Gibson và cộng sự (2021), [DOI 10.1016/j.jdeveco.2020.102602](https://doi.org/10.1016/j.jdeveco.2020.102602), chỉ ra cả tiềm năng và giới hạn đo lường phụ thuộc bối cảnh. | Repo chưa có GDP, thu nhập, giá hoặc kết quả hộ gia đình khớp địa bàn và thời gian với các ca đã lưu. | Ứng dụng đo và mô tả bức xạ. Giá trị đại diện cho khái niệm kinh tế vẫn là câu hỏi mở; không kết quả README nào được đồng nhất NTL với GDP, phúc lợi hoặc hoạt động kinh tế nhân quả. |
| Mức đồng thuận bên ngoài với GHSL | Hồ sơ kỹ thuật JRC định nghĩa [GHS-BUILT-S](https://doi.org/10.2905/9F06F36F-4B11-47EC-ABB0-4F8B7B1D72EA) và [GHS-POP](https://doi.org/10.2905/2FF68A52-5B5B-4A22-8F40-C41DA8332CFE). | Kiểm thử bảo toàn trên lưới gốc có thể chạy lại; gói Thượng Hải đã hoàn tất được lập danh mục với raster, JSON kiểm chứng từng ô, chương trình, mã băm và báo cáo. | GHSL là biến đại diện định cư riêng, không phải chuẩn đúng cho NTL hoặc kết quả kinh tế. Kết quả Thượng Hải đã kiểm chứng nhưng chưa rõ vì cả hai khoảng rho đều chứa 0. |

## Bằng chứng hiện có

Các bộ dữ liệu và đầu ra lưu trữ được chia dưới đây thành **Bằng chứng thực địa** và **Kiểm soát nhân tạo / tham chiếu** (tên thư mục lưu trữ được giữ cố định cho kiểm tra SHA-256 trên CI).

| Nhóm | Bằng chứng | Tệp | Kết quả có căn cứ | Giới hạn |
| --- | --- | --- | --- | --- |
| Thực địa | Bảo An 2020 (nền) | [CSV 7.148 ô, JSON hiệu năng và bản tóm tắt đã kiểm tra](audit-2026-11-15/) | Mã ô không trùng; toàn bộ dòng có trạng thái đã quan sát và đủ năm trường chất lượng A02 hữu hạn. Quy trình mất 46,6687 giây (A02: 25,0028 giây). | Một lượt có dữ liệu quan sát; chưa bao phủ ca thật sự thiếu hoặc ít quan sát. |
| Thực địa | A02 sau thay đổi xử lý nhiều dải | [CSV từng ô và JSON hiệu năng](a02_post_pr27/) | Mọi giá trị trong 32 cột chung khớp bản xuất 7.148 dòng trước đó; tệp sau thêm các cột LISA. Quy trình mất 37,6479 giây (A02: 26,4623 giây). | A02 không nhanh hơn trong lượt đo này; cần thêm các lượt chạy cùng cấu hình. |
| Thực địa | Diên Khánh 2014 và 2020 | [Dữ liệu từng ô, raster tham chiếu, bảng đối chiếu độc lập và chỉ số](yanqing/README-vi.md) | Hỗ trợ kết quả VIIRS, LISA và phép tính hai mốc thời gian cho 8.333 ô. | Hai mốc năm không chứng minh xu thế hằng năm liên tục; một số raster nguồn vẫn do chủ sở hữu giữ. |
| Thực địa | Thượng Hải, Bảo An và Kỳ Môn (V11) | [Ranh giới và quy trình đối chiếu độc lập](../cross_location/README-vi.md) cùng manifest phục hồi | V11 đã hoàn tất trên 17.177 ô; manifest ghi cặp raster, CSV ứng dụng, tệp từng ô biên và mã băm. | Không phải mọi tệp nhị phân lưu trữ đều bung sẵn trong checkout (giới hạn đóng gói, không phải kiểm chứng bị treo). |
| Thực địa | Lấy lại mẫu theo khối đa nguồn | [Tổng hợp theo khối Bảo An 2020](ntl_appgrid_multisource_2020/README.md) | Ghi lại kết quả lấy mẫu khối không gian và mã băm SHA-256 nguồn trên lưới 500 m. | Chỉ kiểm tra trên một địa bàn và một năm. |
| Nhân tạo & tham chiếu | A02 và bộ G04-G28 | [Độ nhạy A02](a02/), [G04](g04_ntl_potential/), [G05](g05_ntl_center/), [G06](g06_pareto_tail/), [G17](g17_spatial_fdr/), [G18](g18_zero_support/), `g19_g29_*.json`..`g28_*.json` và `tests/` | Kiểm tra chuẩn số học, độ nhạy dữ liệu thiếu, cấu trúc, bootstrap có điều kiện, FDR dưới phụ thuộc không gian và ước lượng. | Kiểm thử nhân tạo định lượng độ nhạy và hợp đồng mã nguồn; không thay thế đối chiếu thực địa. |

## Ma trận câu hỏi kiểm toán đầy đủ

Ma trận hợp nhất này gộp đợt rà soát A01-A12, lý do chọn phương pháp, V11 và GADM vào một bảng duy nhất. Cột kết quả chỉ nêu điều mà bằng chứng được dẫn có thể hỗ trợ.

| Mã và câu hỏi khoa học | Bằng chứng sử dụng | Lý do, cách kiểm tra và điều kiện chấp nhận | Kết quả định lượng | Giới hạn |
| --- | --- | --- | --- | --- |
| A01. CI có chạy mọi tệp kiểm thử đang được duy trì không? | [Quy trình CI](../../.github/workflows/tests.yml) và [bộ kiểm thử](../../tests/) | Bảo đảm mức bao phủ thực thi qua hai tác vụ CI không bỏ sót; test đạt vẫn không bao phủ giả thuyết chưa viết test. | Khoảng trống ban đầu đã đóng khi đưa kiểm thử Không gian và Thời gian vào CI; cả hai tác vụ chạy sạch toàn bộ `tests/`. | Chỉ xác nhận đường mã trong môi trường CI; không phải phép kiểm EE trực tiếp hay tải Cloud. |
| A02. Có phân biệt được giá trị 0 đo được với thiếu hỗ trợ quan sát không? | [CSV Bảo An và tóm tắt](audit-2026-11-15/), [JSON nhân tạo](a02/synthetic_sensitivity.json), `tests/test_data_semantics.py`, `tests/test_a02_field_schema.py` | Ngăn dữ liệu thiếu bị điền 0 giả tạo bóng tối. Yêu cầu `grid_id` duy nhất, `dq_*` trong `[0,1]`, tháng `[0,12]`, trạng thái hợp logic, kèm mặt nạ thiếu nhân tạo. | Bảo An: 7.148/7.148 dòng quan sát; số tháng hợp lệ 10 đến 12 (trung bình 11,9880599727). Ca che 6 ô đổi trung bình, tỷ lệ ô 0, Gini, Global Moran, 6 nhãn LISA và 33 chế độ Không gian và Thời gian. | Bảo An không có dòng thật sự thiếu hỗ trợ; ca nhân tạo chỉ chứng minh độ nhạy. |
| A03. Công thức thống kê có khớp chuẩn tham chiếu độc lập không? | `tests/test_numerical_validation_a03.py`, `tests/test_advanced_statistics_a03b.py`, `tests/test_audit_regressions.py`, [Diên Khánh](yanqing/README-vi.md) | Mẫu nhỏ cô lập lỗi công thức; Diên Khánh kiểm tra đầu ra thực (làm tròn và seed giải thích chênh lệch). | Chuẩn tay Global Moran $1/3$; Local I $[0,45;0,15;0,15;0,45]$; BH-FDR 5% bác bỏ vị trí 2 và 4 trong $[0,2;0,01;0,04;0,001]$. Diên Khánh khớp 8.154/8.333 nhãn LISA cuối. | Kiểm thử nhỏ không xác nhận mọi hình thái; Diên Khánh dùng NTL đã làm tròn và hạt độc lập. |
| A04. Mọi đầu ra Gini có cùng quy tắc đầu vào không? | `ntl/ntl_distribution.py::gini`, các hàm gọi ứng dụng/LISA, Lorenz và kiểm thử | Oracle cặp đôi ở dung sai $10^{-12}$ bắt lỗi lọc mẫu bất nhất; buộc đầu vào âm/không hữu hạn gây `ValueError` không loại dòng. | Ca chính xác: `[5,5,5,5]` -> 0,000000; `[0,0,10,10]` -> 0,500000; `[1,2,3,4]` -> 0,250000; rỗng/toàn 0 -> 0. `-0,1`, NaN, inf gây `ValueError`. Toàn bộ CI đạt 118 kiểm thử (34 lõi + 84 còn lại). | Hợp đồng phần mềm; chính sách cắt bức xạ âm ở nguồn vẫn được theo dõi qua dải chất lượng. |
| A05. Có tái lập được môi trường phần mềm không? | `requirements.txt`, `requirements-test.txt` và quy trình CI | Kết quả phụ thuộc môi trường; ghi phiên bản Python và thư viện cùng yêu cầu chạy lại. | Kiểm thử cố định ESDA 2.10.0 và libpysal 4.15.1; CI chạy Python 3.11 và 3.13. Thư viện vận hành phần lớn chưa khóa phiên bản. | Chưa có tệp khóa đầy đủ hoặc kết quả tương đương giữa nhiều phiên bản. |
| A06. Mức liên kết giữa các phần ứng dụng đã đủ an toàn cho thay đổi chưa? | `app.py`, các mô-đun `ntl/` và bộ kiểm thử tích hợp | Kiểm thử đường dữ liệu qua ranh giới raster, lưới, thống kê, UI và CSV thay vì chỉ hàm rời. | Các phép tính lõi và nhiều đường UI đã có kiểm thử hồi quy dưới `tests/` và `ntl/`. | Phần điều phối lớn vẫn nằm trong `app.py`; chưa có bảo đảm tự động ngoài phạm vi kiểm thử. |
| A07. Gộp khối có tương đương với trích xuất raster trực tiếp trên lưới thô không? | `ntl/robustness.py`, `tests/test_robustness.py` và phương pháp nhiều địa bàn | Trung bình ô 500 m không mặc nhiên bằng dựng lại lưới 1.000 m rồi trích xuất pixel; tách rõ hai phương pháp. | Ứng dụng tính đường gộp khối và mức chồng lấn HH; G22 định lượng sai khác tham chiếu căn thẳng (`0,0000229` trung bình ở 1.000 m). | Chưa có đối chiếu thực địa chứng minh gộp khối của app bằng trích xuất trực tiếp lưới thô. |
| A08. Lượng GHSL có được bảo toàn và căn đúng với lưới không? | `ntl/ghsl_native.py`, `tests/test_ghsl_native_grid.py`, `tests/test_ghsl_computepixels.py`, manifest Thượng Hải | GHSL chứa **lượng**, không phải radiance; giữ pixel Mollweide 100 m gốc (`sum(qty × intersection/pixel_area)`) và chỉ chuyển CRS đa giác. | Tái chiếu cũ làm diện tích xây dựng tăng sai 16,51428% và dân số tăng sai 16,59686%. Sau sửa (715 ô): xây dựng rho -0,0794533, CI [-0,220123; 0,086086], AUC 0,394636; dân số rho 0,1358105, CI [-0,029628; 0,271008], AUC 0,576274. | Gói lưu trữ không bung đầy đủ trong checkout; Thượng Hải không khái quát sang địa bàn/epoch khác. |
| A09. Ngưỡng diễn giải có phải tiêu chí chấp nhận khoa học không? | `ntl/validation.py` và kết quả GHSL Thượng Hải | Spearman rho, AUC Mann-Whitney và bootstrap khối trả lời các câu hỏi khác nhau; mốc 0,4/0,6 chỉ là quy ước hiển thị. | Hai khoảng rho tại Thượng Hải đều chứa 0, chưa chứng minh quan hệ đơn điệu khác 0. | GHSL là biến bối cảnh, không phải chuẩn đúng của NTL hay biến kinh tế độc lập. |
| A10. Bộ nhớ đệm và hiệu năng có được giới hạn không? | `ntl/lisa_ui.py`, các JSON hiệu năng và kiểm thử vận hành | Tách riêng thời gian bước A02 khỏi tổng thời gian và theo dõi RSS tiến trình lấy mẫu cùng cấu hình. | Bộ nhớ đệm LISA giới hạn 5 bộ tham số. Đỉnh lấy mẫu Bảo An: 728,531 và 688,941 MiB; toàn quy trình: 46,6687 và 37,6479 giây. | RSS lấy mẫu theo tiến trình, không tách theo người dùng; chưa đo tải đồng thời trên Cloud. |
| A11. Toàn bộ quy trình có chạy từ dịch vụ trực tiếp đến tệp xuất không? | `tests/test_pipeline_integration.py`, `tests/test_ui_smoke.py`, bản xuất Bảo An và profiler | Phân biệt kiểm thử tích hợp ngoại tuyến với phép thử E2E đăng nhập Earth Engine trực tiếp kèm lỗi mạng thật. | Lượt Bảo An đã lưu thành công cả 13 công đoạn; hai bản xuất 7.148 dòng khớp toàn bộ 32 cột chung. | Bộ test không đăng nhập Earth Engine thật; chưa có phép thử E2E trực tiếp kèm tiêm lỗi. |
| A12. Tài liệu được duy trì có khớp mã và bằng chứng không? | [check_docs.mjs](../check_docs.mjs), các cặp README Anh-Việt và ma trận này | Kiểm tra tự động cặp hướng dẫn, liên kết, công thức; đọc thủ công để bảo đảm tương đương ngữ nghĩa. | 12 hướng dẫn trong 6 cặp song ngữ (cùng ghi chú đa nguồn) đạt `check_docs.mjs`. | Kiểm tra định dạng không thay thế rà soát dịch thuật hay kết luận khoa học. |
| V11. Trích xuất VIIRS độc lập có khớp ở các địa bàn khác nhau không? | [Quy trình nhiều địa bàn](../cross_location/README-vi.md), báo cáo V11 và manifest | Tính lại trung bình theo tỷ lệ giao pixel trên **cùng polygon app** ở 500 m; dung sai `0,00005` phản ánh làm tròn CSV 4 chữ số, không phải sai số cảm biến. | 17.177 ô (Thượng Hải 886, Bảo An 7.148, Kỳ Môn 9.143): 15.330/15.330 ô đầy đủ đạt; 1.846/1.847 ô cắt biên trong 0,00005 và toàn bộ trong 0,0000501. | Manifest ghi đủ đầu vào/kết quả, không phải mọi nhị phân đều bung trong checkout; đa giác biên lấy từ bản xuất app. |
| GADM. Ranh giới Trung Quốc đã biên tập có khớp bản nguồn được chọn không? | [Hướng dẫn dữ liệu và phương pháp](../../docs/README-vi.md) và `data/` | Đối chiếu `GID_x` duy nhất và loại hình hành chính với GADM 4.1 thay vì gộp theo tên hiển thị trùng nhau. | Khớp 2.420 đơn vị biên tập; loại 1 bản ghi thiếu trường hành chính; `CHN.14.10.2_1` xác định là Nam trong khi giữ tên tệp cũ. | Đối chiếu bản phát hành nguồn, không xác nhận ranh giới pháp lý hiện nay hay mọi quốc gia. |

**Quy tắc chung:** nêu **cỡ mẫu, tập ô loại trừ, dung sai, seed, phương pháp lấy mẫu, phép tính gốc, dữ liệu nguồn và ngoại lệ** trước khi dùng từ “khớp”. Không suy diễn một kết quả có p-value, khoảng tin cậy hay ý nghĩa nhân quả nếu phép kiểm không thực sự tính và hiệu chuẩn đại lượng đó.

## Kiểm tra hỗ trợ quan sát tại Bảo An

**Lý do.** A02 được bổ sung để người nghiên cứu phân biệt NTL bằng 0 do đo được với NTL bằng 0 do thiếu hỗ trợ quan sát.

**Cách kiểm tra.** Lệnh bằng chứng đọc toàn bộ CSV năm 2020, lưới 500 m. Lệnh yêu cầu 7.148 `grid_id` không trùng, `dq_status=observed`, `dq_stat_missing=false`, chính sách `legacy_zero_fill` và giá trị hữu hạn ở cả năm trường chất lượng. Các tỷ lệ phải thuộc $[0,1]$ và số tháng hợp lệ trung bình thuộc $[0,12]$.

**Kết quả.**

- 7.148/7.148 dòng đạt kiểm tra cấu trúc.
- `dq_observed_fraction` bằng 1 ở mọi dòng.
- Tỷ lệ giá trị âm, giá trị 0 đo được và ít tháng đều bằng 0 ở mọi dòng.
- Số tháng hợp lệ trung bình nằm từ 10 đến 12, trung bình 11,9880599727.
- Bản xuất sau vẫn có 7.148 dòng. Mọi giá trị trong 32 cột chung khớp hoàn toàn với bản trước; các trường bổ sung là kết quả LISA.

**Giới hạn.** Đây là trường hợp toàn bộ đều có quan sát. Kết quả xác nhận A02 có thể tạo đủ trường, nhưng chưa chứng minh một điểm ảnh thực sự thiếu hoặc ít quan sát được phân loại đúng.

## So sánh hiệu năng

**Lý do.** Thay đổi nhiều dải nhắm tới việc A02 phải duyệt raster nhiều lần. Vì vậy cần tách thời gian A02 khỏi tổng thời gian và khỏi bước dựng lưới hoặc tính NTL.

| Chỉ tiêu | Lượt trước | Lượt sau | Diễn giải |
| --- | ---: | ---: | --- |
| Toàn quy trình | 46,6687 giây | 37,6479 giây | Lượt sau ngắn hơn 9,0208 giây |
| Dựng lưới | 9,7399 giây | 5,0124 giây | Một bước khác cũng ngắn hơn |
| Trung bình vùng NTL | 9,6193 giây | 4,4589 giây | Một bước khác cũng ngắn hơn |
| Chất lượng ô A02 | 25,0028 giây | 26,4623 giây | Bước mục tiêu dài hơn 1,4595 giây trong lượt này |
| Đỉnh tiến trình lấy mẫu | 728,531 MiB | 688,941 MiB | Đỉnh lấy mẫu thấp hơn, không phải giới hạn bộ nhớ chắc chắn |

Cả hai lượt đều thành công, nhưng mỗi bên chỉ có một phép đo và hồ sơ trước không ghi mã commit. Vì vậy bằng chứng chỉ hỗ trợ kết luận “chưa chứng minh A02 tăng tốc”, không đủ để kết luận suy giảm hiệu năng chung hoặc năng lực tối đa.

## Độ nhạy với dữ liệu thiếu nhân tạo

**Lý do.** CSV Bảo An không có dòng thiếu hỗ trợ nên không cho thấy hệ quả thống kê của việc coi dữ liệu thiếu là 0.

Ca nhân tạo 36 ô che sáu ô. So với dữ liệu đầy đủ, chính sách điền 0 làm trung bình NTL đổi từ 10,9444 xuống 9,1944, tỷ lệ ô bằng 0 từ 0,0278 lên 0,1944, Gini từ 0,3054 lên 0,4289 và Global Moran Queen nhị phân từ 0,7319 xuống 0,6210. Trong ví dụ dựng sẵn, sáu nhãn LISA và 33 chế độ Không gian và Thời gian thay đổi.

Đây là phản ví dụ chẩn đoán, không phải ước lượng sai lệch ngoài thực địa. Kết quả giải thích vì sao phải xuất trường hỗ trợ quan sát và vì sao ca thiếu hỗ trợ thực vẫn là bước tiếp theo.

## Kiểm tra VIIRS và LISA tại ba địa bàn

**Câu hỏi và lý do.** Kết quả ở một địa bàn thí điểm có thể phụ thuộc hình học, phân bố độ sáng hoặc tỷ lệ ô biên. Thượng Hải, Bảo An và Kỳ Môn được chọn để đại diện cho nội đô, quận đô thị-công nghiệp có hình học nhiều phần và huyện ít đô thị hóa hơn.

**Bằng chứng.** Repo có ba ranh giới GADM, chương trình đối chiếu độc lập và hướng dẫn xuất Earth Engine trong [`validation/cross_location/`](../cross_location/). Manifest kiểm toán phục hồi còn ghi các CSV ứng dụng, raster VIIRS Thượng Hải và Kỳ Môn, bảng kết quả từng ô biên cùng các gói kiểm chứng có mã băm. Kết hợp với báo cáo đã giữ, đây là phép kiểm đã hoàn tất; checkout hiện tại chỉ không bung trực tiếp mọi tệp nhị phân.

**Cách kiểm tra và dung sai.** Raster tham chiếu được tích phân độc lập trên đa giác ô của ứng dụng. Ô đầy đủ phải khớp trong giới hạn làm tròn CSV bốn chữ số là 0,00005. Ô cắt biên không bị loại; ngưỡng phụ 0,0000501 giúp phân biệt ngưỡng đúng nghĩa với nhiễu số dấu phẩy động. Phần LISA dựng lại láng giềng Queen, Local I và BH-FDR, đồng thời giữ rõ tác động của NTL đã làm tròn và quy ước hạt Monte Carlo.

| Địa bàn | Toàn bộ ô | Ô đầy đủ | Ô cắt biên |
| --- | ---: | ---: | ---: |
| Thượng Hải | 886 | 706 | 180 |
| Bảo An | 7.148 | 6.131 | 1.017 |
| Kỳ Môn | 9.143 | 8.493 | 650 |
| Tổng | 17.177 | 15.330 | 1.847 |

Toàn bộ 15.330 ô đầy đủ đạt ngưỡng CSV. Trong số ô cắt biên, 1.846/1.847 ô đạt 0,00005. Tại Bảo An, `grid_id=628` so giá trị 18,8768 với 18,876850039; sai khác chỉ vượt ngưỡng đúng nghĩa $3,93\times10^{-8}$ và vẫn nằm trong 0,0000501.

**Giới hạn.** Đa giác cắt biên do ứng dụng xuất được dùng lại, nên phép so không tự dựng mọi ô từ ranh giới nguồn. Kết quả không xác nhận GHSL hoặc giá trị đại diện kinh tế. Bung lại toàn bộ đầu vào lưu trữ sẽ cải thiện khả năng chạy bằng một lệnh nhưng không thay đổi kết luận V11 đã hoàn tất.

## Kiểm tra GHSL tại Thượng Hải

**Câu hỏi và lý do.** Các dải diện tích xây dựng và dân số GHSL lưu lượng trên từng điểm ảnh nguồn. Nếu tái chiếu sang lưới khác rồi cộng như thể đó là lượng của điểm ảnh mới, tổng lượng có thể không được bảo toàn. Phép tính cũng có thể thất bại hoàn toàn nếu raster và đa giác không cùng hệ tọa độ.

**Bằng chứng.** Repo có cách tính đã sửa trên lưới gốc và các kiểm thử hồi quy nhân tạo. Manifest phục hồi lập danh mục gói Thượng Hải độc lập gồm raster GHSL lưới gốc và kiểu ứng dụng, JSON kiểm chứng từng ô, bản ghi SHA-256, chương trình kiểm chứng và báo cáo sau triển khai. Đây là kiểm chứng thực địa đã hoàn tất, dù checkout hiện tại không bung đầy đủ gói nhị phân.

**Cách kiểm tra.** Giữ raster GHSL 100 m trên lưới ESRI:54009, chuyển đa giác 500 m sang hệ tọa độ đó rồi cộng `lượng điểm ảnh × diện tích giao / 10.000 m²`. Chỉ dùng ô lõi có ít nhất 99% diện tích danh nghĩa. Phần tương quan dùng thứ hạng trung bình khi hòa, 200 lượt bootstrap theo khối 5 nhân 5 ô với hạt 42 và AUC một phần tư cao nhất theo Mann-Whitney.

Trước khi sửa bảo toàn lượng, vùng lõi chung tại Thượng Hải có 36.234 điểm ảnh nguồn nhưng 42.244 điểm ảnh đích. Tổng theo cách cũ làm diện tích xây dựng tăng từ 118.319.940 lên 137.859.621 m², sai 16,51428%; dân số tăng từ 11.674.618,205 lên 13.612.238,308, sai 16,59686%.

Sau khi sửa lưới gốc và hệ tọa độ, phép tính tổng hợp độc lập dùng 715 trong 886 ô:

| Chỉ tiêu | Diện tích xây dựng | Dân số |
| --- | ---: | ---: |
| Ô đủ điều kiện có proxy dương | 715 | 715 |
| Spearman rho | -0,0794533 | 0,1358105 |
| Khoảng bootstrap 95% | [-0,220123; 0,086086] | [-0,029628; 0,271008] |
| AUC một phần tư cao nhất | 0,394636 | 0,576274 |
| Mật độ GHSL trung vị | 353.036 m²/km² | 33.799 người/km² |

Rho, hai đầu khoảng và AUC tái lập các giá trị hiển thị của ứng dụng ở đúng mức làm tròn. Cả hai khoảng rho đều chứa 0, nên mẫu này chưa chứng minh mối liên hệ đơn điệu khác 0 một cách tin cậy.

**Giới hạn.** Kết quả độc lập xác nhận đúng gói và chỉ số Thượng Hải đã nêu; nó không làm hai đường Earth Engine Drive và `computePixels` đồng nhất cho mọi lượt chạy có thể có. Kết quả Thượng Hải không xác nhận Bảo An, Kỳ Môn hoặc epoch GHSL khác. GHSL không phải biến kết quả kinh tế trực tiếp.

## Kiểm tra G10/G18 tại Kỳ Môn 2016: số 0 có quan sát

**Câu hỏi:** ô NTL bằng 0 có thực sự không có ánh sáng quan sát, hay do trung vị radiance **âm** được cắt về 0? Đây là câu hỏi đo lường, khác với câu hỏi ô **không có dữ liệu** được xử lý ra sao.

**Nguồn và cấp độ độc lập:** CSV và GeoJSON ứng dụng gồm 9.143 `grid_id` năm 2016; raster nguồn GEE gồm ba band `raw_median`, `clipped_median`, `cf_cvg_total`; và GeoTIFF VIIRS 2020 chỉ cung cấp **hệ tọa độ pixel tham chiếu**. Hai đường xử lý cùng sử dụng sản phẩm NOAA `VCMSLCFG`; đây là đối chiếu xử lý nguồn, **không phải** phép đo cảm biến độc lập. Chương trình `reproduce_qimen_2016.py`, báo cáo, `metrics.json` và bảng theo ô thuộc gói dữ liệu chủ sở hữu lưu giữ, **chưa nằm trong checkout repo**; vì thế kết quả này chưa có khả năng chạy lại từ repo đơn lẻ.

**Cách tính và lý do chọn:**

1. Ở pixel nguồn, kiểm tra `clipped_median = max(raw_median, 0)` và `cf_cvg_total > 0` trên pixel hữu hạn. Cách này trực tiếp phân biệt **âm bị cắt**, **số 0 đúng bằng 0** và **không có quan sát**.
2. Dùng `rasterio.warp.reproject` với **nearest** đưa raster 2016 sang lưới pixel tọa độ tham chiếu 2020; không dùng ánh sáng năm 2020 trong phép tính. Đây là thử nghiệm **căn chỉnh gián tiếp**, không phải chứng minh lưới tải ảnh nội bộ của app năm 2016.
3. Chồng raster đã căn lên **polygon `grid_id` thực**; tính trung bình `max(raw_median,0)` và tỷ lệ pixel có `raw_median < 0` bằng diện tích giao pixel-đa giác. Báo sai số tuyệt đối, Spearman, số ô trong dung sai làm tròn `0.00005`; tách ô đầy đủ khỏi ô biên.
4. Kiểm tra `ntl_class` để phân biệt số 0 thật với giá trị NTL dương rất nhỏ bị CSV làm tròn thành `0.0000`. Dùng `dq_observed_fraction` và `dq_negative_fraction` để đối chiếu ngữ nghĩa hỗ trợ.

**Kết quả có thể phát biểu:** 12.202 pixel nguồn hợp lệ, trong đó 1.079 pixel trung vị âm, không pixel nào trung vị đúng bằng 0; các pixel hợp lệ đều có `cf_cvg_total > 0`. App có **49 ô** được phân loại NTL thật sự bằng 0, đều có `dq_observed_fraction=1` và `dq_negative_fraction=1`; thêm **7 ô** dương rất nhỏ bị làm tròn thành `0.0000`. Sau căn chỉnh, đối chiếu được **9.120/9.143** ô (Spearman **0,9988467**, MAE **0,00007570**), trong đó **8.532** ô đầy đủ có MAE **0,00002711**. Có **47/49** ô số 0 app đủ phủ raster; **47/47** cho kết quả nguồn bằng 0. **23 ô biên** không phủ bởi raster nguồn đã cắt ROI; **8 ô biên** có kết quả số 0 khác nhau.

**Điều chưa chứng minh:** không có file raster sáu band do chính app nhận trong lần chạy 2016 để xác nhận geotransform tuyệt đối; thiếu phủ ROI khác thiếu quan sát VIIRS; không có `no_observation` ở các ô app; và chưa đo sai lệch LISA do chính sách thiếu-versus-zero trên một cảnh thực thiếu quan sát. Do đó kết quả hỗ trợ **cơ chế số 0 do cắt radiance âm**, không đóng G10/G18 hoặc hiệu chuẩn FDR.

**Danh tính nguồn (SHA-256):** raster 2016 `28c8db4486455a6df1aa2f120ff1ff1d39f61336c80b90b0432e58cd79b4358e`; lưới raster 2020 `c3a209ff1e800b960f69a986b425941e958fe368fd421858bcf4405004d83f0f`; CSV app `447690688e1f648eee5b57e38eda0c82edc81680086a475baed5c224b7607e64`; GeoJSON app `4758265ca72ba9540ccb55bab1d179590e87f63c77c410cdc4a26b4940daf2c0`.

## Kiểm tra số học và tích hợp

**Lý do.** Đối chiếu thực địa có thể phát hiện lỗi đầu vào và hình học, còn chuẩn tham chiếu nhỏ giúp cô lập công thức cùng đường xử lý lỗi. Dự án cần cả hai loại.

Bộ kiểm thử số học gồm Global Moran Queen nhị phân tính tay bằng $1/3$, Local I $[0,45;0,15;0,15;0,45]$, láng giềng Queen trên lưới 2 nhân 2, Gini đối chiếu với định nghĩa sai khác tuyệt đối theo cặp, biên BH-FDR, đuôi hoán vị có điều kiện, giá trị hòa, xử lý thiếu một năm của Không gian và Thời gian cùng vòng xuất rồi đọc lại CSV. Phần raster kiểm tra đa giác cắt biên, mặt nạ, NoData, giá trị không hữu hạn và sự khác nhau giữa giữ thiếu với điền 0.

Các ca dùng kỳ vọng chính xác hoặc dung sai riêng được ghi trong tệp kiểm thử. Kiểm thử Monte Carlo đánh giá phân phối trong dung sai đã nêu, không buộc dùng cùng chuỗi số ngẫu nhiên với thư viện khác. Toàn bộ kiểm thử đạt chỉ có nghĩa các hợp đồng đã khai báo được chạy thành công, không có nghĩa mọi dữ liệu trực tiếp hoặc diễn giải khoa học đều đúng.

## Độ nhạy đặc tả đã ghi tại Diên Khánh

Danh mục kiểm toán đã khôi phục ghi nhận các báo cáo và tệp kết quả đầy đủ cho độ nhạy theo phép tổng hợp tháng, phép biến đổi, loại trọng số và kích thước lưới. Phần tóm tắt được giữ lại ở đây vì chúng trả lời câu hỏi diễn giải khoa học khác với kiểm tra mã cơ bản. Chương trình gốc và toàn bộ bảng từng ô chưa nằm trong repo hiện tại, nên đây là kết quả đã ghi nhưng chưa thể chạy lại công khai đầy đủ, không phải phép tính mới của nhánh này.

### Trung vị năm và trung bình năm

Với cùng 8.333 ô, hình học và quy tắc LISA, thay tổng hợp tháng năm 2020 từ trung vị năm sang trung bình năm làm NTL trung bình không trọng số tăng từ 1,4137188 lên 1,4754449, tương đương 4,366%. Gini đổi từ 0,6809244 lên 0,6861015 và Global Moran Queen nhị phân từ 0,914128499 lên 0,914558970. Số ô HH có ý nghĩa đổi từ 370 lên 385 và LL từ 2.510 xuống 2.499; Jaccard HH và LL lần lượt là 0,96104 và 0,96201. Trung vị giữ mặt nạ và trung vị điền 0 giống nhau tại toàn bộ 30.814 điểm ảnh của raster này, nên mẫu không có dữ liệu thiếu cần thiết để kiểm tra A02 ngoài thực địa.

### Dữ liệu thô, chặn P99 và log

Mọi đặc tả dùng cùng 7.733 ô tham gia, trọng số Queen, 999 hoán vị có điều kiện không hoàn lại, hạt 42, p-value hai đuôi tính cả trường hợp hòa và BH-FDR ở mức 0,05.

| Kết quả | NTL thô | Chặn P99 | Log NTL |
| --- | ---: | ---: | ---: |
| Số ô HH | 370 | 457 | 1.050 |
| Số ô LL | 2.510 | 2.510 | 2.441 |
| Toàn bộ ô có ý nghĩa sau FDR | 2.880 | 2.967 | 3.491 |
| Tỷ lệ diện tích HH | 4,617% | 5,702% | 13,102% |
| Độ lệch đầu vào | 6,312 | 4,905 | 1,928 |

Jaccard HH giữa dữ liệu thô và P99 là 0,809628; giữa dữ liệu thô và log là 0,352381. Cả 370 ô HH thô vẫn là HH ở hai đặc tả thay thế, vì vậy mức chồng lấn thô-log thấp là do log bổ sung 680 ô sáng vừa phải, không phải thay thế lõi ban đầu. Phép biến đổi làm đổi thang phân tích; nó không chỉ là lựa chọn hiển thị, và kết quả này chưa quyết định thang nào dự báo tốt nhất một biến kinh tế độc lập.

### Queen, Rook và độ phân giải lưới

| Đặc tả | Số ô lưới | Số ô kiểm định | HH | LL | Tỷ lệ diện tích HH |
| --- | ---: | ---: | ---: | ---: | ---: |
| Queen 500 m | 8.333 | 7.733 | 370 | 2.510 | 4,6169% |
| Rook 500 m | 8.333 | 7.733 | 187 | 906 | 2,3334% |
| Queen 1.000 m | 2.162 | 1.865 | 92 | 562 | 4,5919% |
| Rook 1.000 m | 2.162 | 1.865 | 46 | 210 | 2,2960% |

Tại 500 m, Jaccard HH giữa Queen và Rook là 0,5054. Giữa lưới 500 m và lưới 1.000 m được dựng mới, Jaccard theo diện tích HH là 0,6547 với Queen và 0,6864 với Rook. Vì vậy tổng diện tích HH gần nhau không đồng nghĩa ranh giới điểm nóng ổn định. Các số liệu này thuộc phép dựng lưới thô độc lập trong nghiên cứu lưu trữ; chúng không chứng minh chẩn đoán gộp khối riêng của ứng dụng tương đương về số học.

Danh tính báo cáo và tệp kết quả nằm trong [danh mục 118 bản ghi](audit-2026-11-15/recovered-originals/SPATIAL_APP_AUDIT_FILE_MANIFEST_2026-11-15.csv). Muốn công bố rộng hơn cần khôi phục đúng chương trình, tệp chỉ số và đầu vào đã nêu, không chỉ sao chép các số tóm tắt này.

## Cách kiểm tra
Chạy từ thư mục gốc của repo:

```sh
node validation/audit_public_evidence.mjs --check-result
node validation/check_docs.mjs
python -m pytest -q tests
```

Lệnh đầu kiểm tra CSV Bảo An, bản tóm tắt hiệu năng và các danh mục bằng chứng đã lưu. Lệnh tài liệu kiểm tra các cặp hướng dẫn Anh–Việt cùng liên kết. Bộ Python kiểm tra hợp đồng của ứng dụng; không tải dữ liệu vệ tinh mới.
