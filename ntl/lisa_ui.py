from __future__ import annotations
from ntl.semantics import year_quality

import json
import re

import folium
import geopandas as gpd
import numpy as np
import pandas as pd
import shapely
import streamlit as st
import altair as alt
from branca.element import MacroElement
from jinja2 import Template
from streamlit_folium import st_folium

from .formatting import fmt_p
from .performance import profile_stage
from .spacetime_labels import format_regime_summary
from .lisa_core import ALL_LABELS, DARK, EDGE, NS, SPILLOVER_RINGS, run_lisa, run_spacetime_lisa
from .scientific_validity import observation_support_screen
from .lisa_diagnostics import (
    HEAVY_WORK_LIMIT, SEED_LIST, auto_diagnostics, estimate_seconds, heavy_work_units,
    method_sensitivity, perm_power, seed_stability, tail_sensitivity,
)
from .ui_theme import compute_bounds_zoom, figure_plate, style_night_chart

COLORS = {
    "High-High": "#d7191c", "Low-Low": "#2c7bb6", "High-Low": "#fdae61", "Low-High": "#abd9e9",
    NS: "#d9d9d9", EDGE: "#8c8c8c", DARK: "#2a2a33",
}
KEY_COLS = ("iso3", "region_id", "year", "cell_size_m")


T = {
    "vi": {
        "title": "LISA & Data bridge cho hồi quy panel",
        "intro": "Phát hiện cụm ánh sáng nóng/lạnh bằng Local Moran's I và xuất biến sẵn sàng cho hồi quy panel.",
        "params": "Tham số kiểm định LISA",
        "p_stat": "Kiểm định thống kê", "p_data": "Xử lý dữ liệu", "p_cluster": "Điều kiện cụm",
        "perms": "Số hoán vị", "alpha": "Mức ý nghĩa α", "fdr": "Hiệu chỉnh FDR (Benjamini–Hochberg)",
        "log": "Dùng ln(NTL) trước khi chuẩn hóa", "thr": "Ngưỡng 'ô sáng' (nW/cm²/sr)",
        "clu": "Số ô tối thiểu của cụm HH", "nbr": "Số láng giềng tối thiểu để kiểm định",
        "submit": "Cập nhật tham số LISA",
        "h_perms": "Số lần xáo trộn ngẫu nhiên để tạo phân phối tham chiếu. Số càng cao (999) p-value càng chính xác nhưng chạy chậm hơn.",
        "h_alpha": "Ngưỡng ý nghĩa p-value để quyết định cụm không gian có thực sự tồn tại hay do ngẫu nhiên (thường dùng 0.05).",
        "h_fdr": "Cơ chế siêu khắt khe (FDR) chặn đứng việc máy tính báo động giả khi kiểm định hàng ngàn ô lưới cùng lúc.",
        "h_log": "Chuyển NTL sang dạng logarit tự nhiên (ln). Giúp giảm nhiễu cục bộ từ các ô siêu sáng (nhà máy, sân bay).",
        "h_thr": "Chỉ các ô có độ sáng lớn hơn ngưỡng này mới được đưa vào kiểm định (giúp loại bỏ hoàn toàn nhiễu vùng tối).",
        "h_clu": "Chỉ ghi nhận biến giả (Hotspot Dummy = 1) nếu phát hiện một cụm điểm nóng High-High liên tục lớn hơn số ô này.",
        "h_nbr": "Loại bỏ các ô cô lập (quá ít hàng xóm) khỏi phép kiểm định để tránh kết quả bị nhiễu do thiếu liên kết không gian.",
        "h_submit": "Áp dụng các tham số ở trên. Kết quả được lưu đệm nên đổi qua lại không tính lại nếu tham số đã chạy.",
        "pop_params": "Hướng dẫn tham số LISA",
        "pop_params_brief": "Bấm để xem giải thích chi tiết từng tham số",
        "pop_params_body": (
            "**Local Moran's I** so sánh giá trị NTL của từng ô với trung bình của các ô láng giềng (Queen, 8 hướng).\n\n"
            "- **Z-score:** NTL được chuẩn hóa chỉ trên ô sáng (μ, σ tính trên ô sáng, không biên).\n"
            "- **Hoán vị có điều kiện:** giữ nguyên giá trị ô i, rút ngẫu nhiên giá trị láng giềng để dựng phân phối null.\n"
            "- **p nhỏ nhất** = 2/(số hoán vị + 1) (kiểm định 2 phía). Nếu FDR bật mà không có ô HH nào, hãy tăng số hoán vị.\n"
            "- **FDR (BH):** điều chỉnh p-value cho nhiều phép kiểm định; thận trọng hơn nhưng ít dương tính giả.\n"
            "- **HH / LL / HL / LH:** sáng-sáng (điểm nóng), tối-tối, sáng giữa vùng tối, tối giữa vùng sáng."),
        "run": "Đang tính Local Moran's I...",
        "st_title": "Đang chạy LISA ({n:,} ô, {p} hoán vị)...",
        "st_s1": "Dựng đồ thị láng giềng Queen trên các ô sáng",
        "st_s2": "Chuẩn hóa z-score (chỉ ô sáng, loại ô biên)",
        "st_s3": "Chạy {p} hoán vị có điều kiện cho từng ô",
        "st_s4": "Hiệu chỉnh đa kiểm định và gom cụm HH",
        "st_done": "Hoàn tất LISA ",
        "degrade": "Lưới có {n:,} ô (> {c:,}). Bản đồ tự ẩn các ô NTL = 0 để tránh tràn RAM trình duyệt. "
                   "CSV vẫn giữ 100% quan sát.",
        "degrade2": "Sau khi ẩn ô tối còn {m:,} ô (> {c:,}): bản đồ chỉ vẽ {c:,} ô, ưu tiên ô có ý nghĩa LISA rồi NTL cao nhất. "
                    "CSV vẫn đầy đủ.",
        "hide0": "Ẩn ô không sáng", "hide_edge": "Ẩn ô biên bị loại",
        "h_hide0": "Chỉ ảnh hưởng bản đồ, không ảnh hưởng CSV. Bị khóa khi lưới quá lớn.",
        "h_hide_edge": "Ẩn các ô bị cắt bởi ranh giới (đã bị loại khỏi phân tích).",
        "k_hh": "Tỷ trọng diện tích HH", "k_gini": "Gini ánh sáng", "k_dum": "Dummy cụm nóng",
        "k_mi": "Moran's I (ô sáng)", "yes": "Có", "no": "Không",
        "h_k_hh": "Phần diện tích vùng nằm trong ô High-High có ý nghĩa thống kê.",
        "h_k_gini": "Bất bình đẳng ánh sáng giữa các ô đủ (gồm ô tối). 0 = đều, gần 1 = tập trung.",
        "h_k_dum": "1 nếu có ít nhất một cụm HH liên thông đạt số ô tối thiểu.",
        "h_k_mi": "Trung bình Local I của các ô được kiểm định; > 0 nghĩa là có xu hướng tụ cụm.",
        "kpi_title": "Kết quả chính",
        "fdr_warn": "Với {m:,} phép kiểm định và {p} hoán vị, p nhỏ nhất = {pf:.4f}. FDR chỉ bác bỏ được nếu có "
                    "≥ {k:,} ô đạt p tối thiểu. Hãy tăng số hoán vị nếu kết quả HH bằng 0.",
        "note_t": "Lưu ý phương pháp",
        "map_t": "Bản đồ cụm LISA",
        "comp_t": "Cơ cấu trạng thái & Moran scatterplot",
        "comp": "Cơ cấu trạng thái không gian", "cls": "Trạng thái", "cells": "Số ô", "area": "% diện tích vùng",
        "scat": "Biểu đồ phân tán Moran (Moran scatterplot)",
        "scat_help": "Trục x: z-score của ô; trục y: trung bình z của láng giềng. Độ dốc đường xu hướng ≈ Moran's I toàn cục.",
        "sx": "Z-score NTL (bản thân)", "sy": "Spatial lag z-score (hàng xóm)", "slegend": "Trạng thái",
        "no_scat": "Không đủ dữ liệu ô sáng để vẽ biểu đồ.",
        "bridge_t": "Data bridge: xuất dữ liệu cho hồi quy",
        "bridge_cap": "CSV theo ô giữ 100% quan sát. CSV panel gồm 1 dòng cho mỗi (vùng, năm, độ phân giải).",
        "dl_cell": "CSV theo ô (100% quan sát + LISA)", "dl_panel": "CSV panel (1 dòng/vùng-năm)",
        "h_dl_cell": "Mỗi dòng là một ô lưới, gồm biến NTL gốc và kết quả LISA.",
        "h_dl_panel": "Một dòng tổng hợp cho vùng-năm hiện tại, dùng làm quan sát trong hồi quy panel.",
        "add": "Thêm vùng-năm này vào bảng panel",
        "h_add": "Nếu trùng (iso3, vùng, năm, độ phân giải) thì dòng cũ sẽ được thay bằng dòng mới.",
        "added": "Đã thêm vào bảng panel.",
        "panel": "Bảng panel tích lũy", "panel_empty": "Chưa có dòng nào. Bấm “Thêm vùng-năm” để bắt đầu tích lũy.",
        "dl_all": "— toàn bộ",
        "note": "Ô tối không tham gia đồ thị láng giềng (listwise deletion); ô biên bị loại khỏi cả vai trò tâm lẫn láng giềng. "
                "Ô sáng cô lập (không có láng giềng sáng) không được kiểm định.",
        "tt": ["Ô", "NTL", "z (ô sáng)", "p giả", "Trạng thái", "Cách lõi (km)"],
    },
    "en": {
        "title": "LISA & Data bridge for panel regression",
        "intro": "Detect <strong>light hot/cold spots</strong> with Local Moran's I and export panel-regression-ready variables.",
        "params": "LISA test parameters",
        "p_stat": "Statistical test", "p_data": "Data handling", "p_cluster": "Cluster rules",
        "perms": "Permutations", "alpha": "Significance α", "fdr": "FDR correction (Benjamini–Hochberg)",
        "log": "Use ln(NTL) before standardising", "thr": "'Lit' threshold (nW/cm²/sr)",
        "clu": "Min cells per HH cluster", "nbr": "Min neighbours to be tested",
        "submit": "Update LISA parameters",
        "h_perms": "Number of random permutations for pseudo p-value. 999 gives the most precise p-value but takes longer.",
        "h_alpha": "Significance level (p-value threshold) to determine if structural clusters exist.",
        "h_fdr": "Strict multiple testing correction (Benjamini-Hochberg) to minimize False Positives.",
        "h_log": "Apply natural log (ln) to NTL before standardizing. Mitigates outliers from ultra-bright pixels.",
        "h_thr": "Only cells strictly brighter than this threshold are tested (removes dark area noise).",
        "h_clu": "Hotspot Dummy = 1 only if a contiguous High-High cluster contains at least this many cells.",
        "h_nbr": "Exclude isolated cells (few neighbors) from testing to avoid spurious spatial association.",
        "h_submit": "Apply the parameters above. Results are cached, so revisiting a parameter set does not recompute.",
        "pop_params": "LISA parameter guide",
        "pop_params_brief": "Click for a detailed explanation of each parameter",
        "pop_params_body": (
            "**Local Moran's I** compares each cell's NTL with the mean of its Queen (8-direction) neighbours.\n\n"
            "- **Z-score:** NTL is standardised on lit, non-edge cells only.\n"
            "- **Conditional permutation:** cell i is held fixed; neighbour values are drawn at random to build the null.\n"
            "- **Minimum p** = 2/(permutations + 1) (two-sided). If FDR is on and HH is empty, raise permutations.\n"
            "- **FDR (BH):** adjusts for multiple testing; more conservative, fewer false positives.\n"
            "- **HH / LL / HL / LH:** bright-bright (hotspot), dark-dark, bright among dark, dark among bright."),
        "run": "Computing Local Moran's I...",
        "st_title": "Running LISA ({n:,} cells, {p} permutations)...",
        "st_s1": "Building Queen neighbour graph on lit cells",
        "st_s2": "Standardising z-scores (lit cells only, edge cells removed)",
        "st_s3": "Running {p} conditional permutations per cell",
        "st_s4": "Multiple-testing correction and HH clustering",
        "st_done": "LISA complete ",
        "degrade": "Grid has {n:,} cells (> {c:,}). The map hides NTL = 0 cells to protect browser RAM. "
                   "The CSV keeps 100% of observations.",
        "degrade2": "After hiding dark cells {m:,} remain (> {c:,}): the map draws {c:,}, LISA-significant first, "
                    "then highest NTL. CSV stays complete.",
        "hide0": "Hide unlit cells", "hide_edge": "Hide masked edge cells",
        "h_hide0": "Map only; the CSV is unaffected. Locked for very large grids.",
        "h_hide_edge": "Hide cells clipped by the boundary (already excluded from the analysis).",
        "k_hh": "HH area share", "k_gini": "Light Gini", "k_dum": "Hotspot dummy",
        "k_mi": "Moran's I (lit cells)", "yes": "Yes", "no": "No",
        "h_k_hh": "Share of region area inside statistically significant High-High cells.",
        "h_k_gini": "Light inequality across core cells (incl. dark). 0 = even, near 1 = concentrated.",
        "h_k_dum": "1 if at least one connected HH cluster reaches the minimum cell count.",
        "h_k_mi": "Mean Local I over tested cells; > 0 indicates clustering.",
        "kpi_title": "Key results",
        "fdr_warn": "With {m:,} tests and {p} permutations the minimum pseudo p is {pf:.4f}. BH can reject only if "
                    "≥ {k:,} cells reach that floor. Raise permutations if HH is empty.",
        "note_t": "Methodology note",
        "map_t": "LISA cluster map",
        "comp_t": "Class composition & Moran scatterplot",
        "comp": "Spatial class composition", "cls": "Class", "cells": "Cells", "area": "% of region area",
        "scat": "Moran scatterplot",
        "scat_help": "x: cell z-score; y: mean z-score of neighbours. The trend-line slope ≈ global Moran's I.",
        "sx": "NTL z-score (self)", "sy": "Spatial lag z-score (neighbours)", "slegend": "Class",
        "no_scat": "Not enough lit-cell data to draw the chart.",
        "bridge_t": "Data bridge: export for regression",
        "bridge_cap": "The cell CSV keeps 100% of observations. The panel CSV has one row per (region, year, resolution).",
        "dl_cell": "Cell-level CSV (100% obs + LISA)", "dl_panel": "Panel CSV (1 row / region-year)",
        "h_dl_cell": "One row per grid cell: raw NTL variables plus LISA results.",
        "h_dl_panel": "One summary row for the current region-year, ready to use as a panel observation.",
        "add": "Add this region-year to the panel table",
        "h_add": "If (iso3, region, year, resolution) already exists, the old row is replaced.",
        "added": "Added to the panel table.",
        "panel": "Accumulated panel table", "panel_empty": "No rows yet. Click “Add region-year” to start accumulating.",
        "dl_all": "— all",
        "note": "Dark cells are excluded from the neighbour graph (listwise deletion); edge cells are removed as both centres "
                "and neighbours. Isolated lit cells (no lit neighbour) are not tested.",
        "tt": ["Cell", "NTL", "z (lit)", "pseudo p", "Class", "Dist to core (km)"],
    },
}

T["vi"].update({
    "flow": "**Quy trình:** ① chỉnh tham số → ② bấm *Cập nhật* → ③ đọc kết quả chính → ④ xem bản đồ cụm → ⑤ xuất dữ liệu cho hồi quy.",
    "verdict_t": "Nhận định nhanh:",
    "v_hot": "  Phát hiện **cụm điểm nóng (High-High)** liên thông từ {k} ô trở lên, chiếm **{hh:.2f}%** diện tích vùng.",
    "v_nohot": "  **Chưa có cụm điểm nóng đủ lớn** (cần ≥ {k} ô liên thông).",
    "v_frag": "Có {hh:.2f}% diện tích HH có ý nghĩa thống kê nhưng rời rạc.",
    "v_mi_pos": "  Moran's I (ô sáng) = **{mi:.3f}** > 0: các ô sáng có xu hướng **tụ cụm** trong không gian.",
    "v_mi_neg": "  Moran's I (ô sáng) = **{mi:.3f}** ≤ 0: chưa thấy xu hướng tụ cụm (ngẫu nhiên hoặc xen kẽ).",
    "v_gini": "  Gini ánh sáng = **{g:.3f}**, ánh sáng {gd}.",
    "gini_desc": ["phân bố tương đối đều", "tập trung ở mức vừa phải", "tập trung rất cao vào vài ô"],
    "guide_t": "Cách đọc bản đồ LISA",
    "map_hint": "Rê chuột vào ô để xem NTL, z-score, p giả, trạng thái và khoảng cách tới lõi cụm. Ô không có ý nghĩa (NS) và ô tối được vẽ mờ.",
    "legend_desc": {
        "HH": "Ô sáng cao nằm giữa các ô sáng cao: **điểm nóng (Hotspot)** thực sự.",
        "LL": "Ô sáng yếu (< TB vùng sáng) nằm giữa các ô sáng yếu: **điểm lạnh (Coldspot)** của vùng sáng.",
        "HL": "Ô sáng cao nằm giữa các ô sáng yếu: **điểm sáng nổi bật cục bộ** (Spatial Outlier).",
        "LH": "Ô sáng yếu nằm giữa các ô sáng cao: **vùng trũng ánh sáng** giữa khu vực phát triển.",
        "NS": "Không có ý nghĩa thống kê (không khác biệt so với phân bố ngẫu nhiên).",
        "EDGE": "Ô biên bị cắt bởi ranh giới (< 99% diện tích chuẩn), loại khỏi kiểm định.",
        "DARK": "Ô không sáng (NTL ≤ ngưỡng), tách riêng khỏi đồ thị láng giềng vùng sáng.",
    },
})
T["en"].update({
    "flow": "**Workflow:** ① adjust parameters → ② press *Update* → ③ read the key results → ④ inspect the cluster map → ⑤ export for regression.",
    "verdict_t": "Quick take:",
    "v_hot": "  Found **High-High hotspot clusters** of {k}+ connected cells, covering **{hh:.2f}%** of the region's area.",
    "v_nohot": "  **No hotspot cluster large enough** (needs ≥ {k} connected cells).",
    "v_frag": "{hh:.2f}% of the area is significant HH but fragmented.",
    "v_mi_pos": "  Moran's I (lit cells) = **{mi:.3f}** > 0: bright cells tend to **cluster** in space.",
    "v_mi_neg": "  Moran's I (lit cells) = **{mi:.3f}** ≤ 0: no clustering tendency (random or alternating).",
    "v_gini": "  Light Gini = **{g:.3f}**, light is {gd}.",
    "gini_desc": ["fairly evenly spread", "moderately concentrated", "highly concentrated in a few cells"],
    "guide_t": "How to read the LISA map",
    "map_hint": "Hover a cell for NTL, z-score, pseudo p, class and distance to the cluster core. Non-significant (NS) and dark cells are drawn faint.",
    "legend_desc": {
        "HH": "High-radiance cell surrounded by high-radiance cells: a true **hotspot**.",
        "LL": "Low-lit cell (< lit-area mean) surrounded by low-lit cells: a **cold spot** within the lit area.",
        "HL": "High-radiance cell surrounded by low-lit cells: **local bright outlier** (Spatial Outlier).",
        "LH": "Low-lit cell surrounded by high-radiance cells: **dim pocket** inside a developed zone.",
        "NS": "Not statistically significant (indistinguishable from spatial randomness).",
        "EDGE": "Border cell clipped by the boundary (< 99% standard area), excluded from testing.",
        "DARK": "Unlit cell (NTL ≤ threshold), excluded from the lit-area neighbour graph.",
    },
})

RING_COLORS = {
    "0_Treated_HH": "#d7191c",
    "1_Spillover_0_2km": "#fdae61",
    "2_Spillover_2_5km": "#fee08b",
    "3_Spillover_5_10km": "#abdda4",
    "4_Pure_Control_gt10km": "#2b83ba",
    "Edge_Masked": "#8c8c8c",
    "No_HH_Cluster": "#4a4a55",
}

T["vi"].update({
    "h_kpi_title": "4 chỉ số tổng hợp cấp vùng–năm được trích xuất tự động từ kiểm định LISA để đưa vào bảng hồi quy Panel.",
    "h_map_t": "Bản đồ mô tả cụm LISA, nhóm khoảng cách HH và tiềm năng NTL trừ kỳ vọng hoán vị. Chỉ số này chỉ dùng NTL, diện tích ô và khoảng cách địa lý, không dùng việc làm, dân số hay chi phí vận tải, nên không đo trực tiếp tiếp cận thị trường kinh tế.",
    "h_comp_t": "Phân bố tỷ trọng diện tích các trạng thái không gian và đồ thị phân tán Moran kiểm tra cấu trúc tự tương quan.",
    "h_comp": "Số lượng ô và tỷ lệ % diện tích của từng trạng thái LISA trên tổng diện tích tự nhiên của địa phương.",
    "h_fq_title": "Các chỉ số mô tả suy ra từ NTL và LISA. Chúng không phải tham số nhân quả hoặc mô hình cấu trúc đã được nhận dạng.",
    "h_ring_tbl": "Các nhóm khoảng cách Euclid tính từ tâm ô HH gần nhất. Tên mã cũ trong CSV được giữ để tương thích; không phải nhóm can thiệp hay đối chứng nhân quả.",
    "h_rdd_chart": "Đồ thị mô tả NTL theo khoảng cách có dấu tới tâm ô thuộc nhóm đối lập gần nhất. Đây không phải khoảng cách tới đường biên hình học hoặc một ước lượng Spatial RDD.",
    "donut_rdd": "Thử độ nhạy: bỏ các ô có |d| < 0,5 km",
    "h_donut_rdd": "Loại ô có khoảng cách tới tâm ô đối lập gần nhất dưới 500 m để so độ nhạy mô tả; không chứng minh đã loại hết ảnh hưởng quang học hay phụ thuộc không gian.",
    "h_st_year_t0": "Chọn năm sớm hơn năm hiện tại để tính thay đổi vị thế NTL và bảng chuyển dịch phân vị giữa hai kỳ.",
    "h_st_run_btn": "Tải ảnh vệ tinh VIIRS năm t₀ trên đúng lưới UTM hiện tại và tính vector dịch chuyển không gian 2 kỳ.",
    "h_st_shorrocks": "Chỉ số Shorrocks trên ma trận chuyển tiếp 4 phân vị, chỉ xác định khi cả bốn phân vị ban đầu đều có ô. N/A nếu có nhóm ban đầu rỗng hoặc quá ít ô đủ điều kiện; giá trị 0 nghĩa là không có chuyển nhóm khi chỉ số xác định.",
    "h_st_synergy": "Tỷ lệ diện tích vùng lõi có Δz ≥ 0 và ΔLag z ≥ 0 theo NTL chuẩn hóa riêng từng năm; không phải tăng trưởng kinh tế.",
    "h_st_shadow": "Tỷ lệ diện tích có Δz < 0 và ΔLag z ≥ 0, theo chuẩn hóa riêng từng năm; không chứng minh sự dịch chuyển nguồn lực.",
    "h_markov_hi": "Xác suất chuyển dịch giữa 4 phân vị ánh sáng (Q1→Q4) khi ô nằm cạnh các láng giềng ban đầu có độ sáng CAO (trên trung vị Lag z năm t₀).",
    "h_markov_lo": "Xác suất chuyển dịch giữa 4 phân vị ánh sáng (Q1→Q4) khi ô nằm cạnh các láng giềng ban đầu có độ sáng THẤP (dưới trung vị Lag z năm t₀).",
    "h_bridge_t": "Xuất dữ liệu vi mô (100% quan sát cấp ô) và dữ liệu vĩ mô (1 dòng/vùng-năm) phục vụ hồi quy trên Stata, R, Python.",
    "h_panel_tbl": "Bảng dữ liệu Panel tích lũy qua các lần bấm 'Thêm vùng-năm'. Khóa chính: (iso3, region_id, year, cell_size_m).",
    "map_mode_lbl": "Lớp hiển thị bản đồ",
    "map_modes": {"lisa": "Cụm LISA", "ring": "Vành đai khoảng cách HH", "ma": "Tiềm năng NTL trừ kỳ vọng"},
    "h_map_mode": "Đổi lớp bản đồ để xem các đại lượng mô tả không gian. Tiềm năng NTL trừ kỳ vọng không phải Market Access kinh tế đã được hiệu chuẩn.",
    "tt_full": ["Ô", "NTL", "z (ô sáng)", "p giả", "Trạng thái LISA", "Cách tâm NTL (km)", "Cách tâm ô đối lập (km)", "Nhóm khoảng cách HH", "Tiềm năng NTL trừ kỳ vọng"],
})

T["en"].update({
    "h_kpi_title": "4 region-year summary indicators extracted from LISA for macro panel regressions.",
    "h_map_t": "Descriptive map of LISA clusters, HH distances and permutation-centered NTL potential. This index uses NTL, cell area and geographic distances only, not jobs, population or measured transport costs; it is not verified economic market access.",
    "h_comp_t": "Area share breakdown across spatial classes and Moran scatterplot diagnosing spatial autocorrelation.",
    "h_comp": "Cell count and area share (%) of each LISA class relative to total locality area.",
    "h_fq_title": "Descriptive NTL and LISA-derived indicators, not identified causal effects or validated structural parameters.",
    "h_ring_tbl": "Distance groups use Euclidean distance to the nearest HH cell center. Historical CSV codes are retained for compatibility; no causal treatment or control is established.",
    "h_rdd_chart": "Descriptive NTL profile against signed distance to the nearest opposite-group cell center, not a geometric border distance or a Spatial RDD estimate.",
    "donut_rdd": "Sensitivity: omit cells with |d| < 0.5 km",
    "h_donut_rdd": "Omits cells within 500 m of an opposite-group cell center for descriptive sensitivity only; it does not establish removal of blooming or spatial dependence.",
    "h_st_year_t0": "Select a strictly earlier year for two-period NTL relative-position changes and quartile transitions.",
    "h_st_run_btn": "Fetch base-year t₀ VIIRS raster on the current UTM grid and compute two-period spatial dynamics.",
    "h_st_shorrocks": "Four-quartile Shorrocks mobility, defined only if all four initial quartiles contain cells. N/A if an initial quartile is empty or too few cells qualify; zero means no transitions when the index is defined.",
    "h_st_synergy": "Core-area share with both Δz ≥ 0 and ΔLag z ≥ 0 in year-standardized NTL, not economic growth.",
    "h_st_shadow": "Share of core area with Δz < 0 and ΔLag z ≥ 0 under year-specific standardization; not evidence of resource diversion.",
    "h_markov_hi": "Transition probability matrix across 4 light quartiles (Q1→Q4) conditioned on HIGH initial neighbor brightness (above median Lag z at t₀).",
    "h_markov_lo": "Transition probability matrix across 4 light quartiles (Q1→Q4) conditioned on LOW initial neighbor brightness (below median Lag z at t₀).",
    "h_bridge_t": "Export micro cell-level CSVs (100% observations) and macro region-year panel rows for Stata, R, and Python.",
    "h_panel_tbl": "Accumulated panel table across 'Add region-year' clicks. Primary key: (iso3, region_id, year, cell_size_m).",
    "map_mode_lbl": "Map display layer",
    "map_modes": {"lisa": "LISA Clusters", "ring": "HH distance groups", "ma": "Centered NTL potential"},
    "h_map_mode": "Switch descriptive map layers. Centered NTL potential is not economically calibrated market access.",
    "tt_full": ["Cell", "NTL", "z (lit)", "pseudo p", "LISA Class", "Dist to NTL center (km)", "Dist to opposite-group cell (km)", "HH distance group", "Centered NTL potential"],
})

_CSS = """
<style>
@keyframes lisaUp{from{opacity:0;transform:translateY(12px)}to{opacity:1;transform:none}}
.lisa-hero{padding:2px 0 4px;color:#9aa0aa;font-size:.95rem;animation:lisaUp .5s both}
div[data-testid="stMetric"]{background:rgba(127,127,140,.07);border:1px solid rgba(127,127,140,.22);
  border-radius:12px;padding:10px 14px;transition:transform .18s ease,border-color .18s ease;animation:lisaUp .5s both}
div[data-testid="stMetric"]:hover{transform:translateY(-3px);border-color:rgba(255,183,3,.6)}
div[data-testid="stMetricValue"]{font-weight:700}
.lisa-leg{display:grid;grid-template-columns:repeat(auto-fit,minmax(250px,1fr));gap:10px}
.lisa-li{display:flex;gap:10px;align-items:flex-start;border:1px solid rgba(127,127,140,.22);border-radius:12px;
  padding:9px 12px;background:rgba(127,127,140,.06);transition:transform .18s ease,border-color .18s ease;animation:lisaUp .5s both}
.lisa-li:hover{transform:translateY(-2px);border-color:rgba(255,183,3,.55)}
.lisa-li i{width:16px;height:16px;border-radius:4px;flex:none;margin-top:2px;border:1px solid rgba(127,127,140,.6)}
.lisa-li b{display:block;font-size:.88rem}.lisa-li span{font-size:.8rem;opacity:.8;line-height:1.4}
@media (prefers-reduced-motion:reduce){*{animation:none!important;transition:none!important}}
</style>
"""

LISA_MAP_CSS = """
<style>
@keyframes ntFadeIn{from{opacity:0}to{opacity:1}}
@keyframes ntSlideUp{from{opacity:0;transform:translateY(16px)}to{opacity:1;transform:none}}
.leaflet-container{animation:ntFadeIn .8s both}
.lisa-legend{position:fixed;bottom:24px;left:12px;z-index:9999;background:rgba(10,10,14,.86);color:#fff;padding:8px 11px;
  border-radius:10px;border:1px solid rgba(255,255,255,.18);font:12px Inter,Arial,sans-serif;animation:ntSlideUp .7s .5s both}
.lisa-legend div{margin-top:3px;white-space:nowrap}
.lisa-legend span{width:12px;height:12px;display:inline-block;margin-right:7px;border:1px solid rgba(255,255,255,.4);
  vertical-align:-2px;border-radius:3px}
@media (prefers-reduced-motion:reduce){.leaflet-container,.lisa-legend{animation:none!important}}
</style>
"""

_CLS_KEY = {"High-High": "HH", "Low-Low": "LL", "High-Low": "HL", "Low-High": "LH", NS: "NS", EDGE: "EDGE", DARK: "DARK"}


def _legend(lang):
    items = "".join(f'<div><span style="background:{COLORS[k]}"></span>{k}</div>' for k in ALL_LABELS)
    return f'<div class="lisa-legend">{items}</div>'


def _legend_guide_html(L):
    def _b(t):
        return re.sub(r"\*\*(.+?)\*\*", r"<b>\1</b>", t)
    cards = "".join(
        f'<div class="lisa-li" style="animation-delay:{0.05 * i:.2f}s"><i style="background:{COLORS[k]}"></i>'
        f'<div><b>{k}</b><span>{_b(L["legend_desc"].get(_CLS_KEY.get(k, ""), ""))}</span></div></div>'
        for i, k in enumerate(ALL_LABELS))
    return f'<div class="lisa-leg">{cards}</div>'


class _FitLisaBounds(MacroElement):
    """Fit the LISA Folium map to ``bounds`` once its iframe/tab container is visible."""

    _template = Template(
        """
        {% macro script(this, kwargs) %}
        (function () {
            var map = {{ this._parent.get_name() }};
            var B = {{ this.b }};
            var c = map.getContainer();
            var user = false;
            ['mousedown', 'touchstart', 'wheel'].forEach(function (ev) {
                c.addEventListener(ev, function () { user = true; }, {passive: true});
            });
            function fit() {
                if (user || !c || c.clientWidth < 100 || c.clientHeight < 100) { return; }
                map.invalidateSize({animate: false});
                var z = map.getBoundsZoom(B, false);
                if (!Number.isFinite(z) || z < 2) { return; }
                map.fitBounds(B, {animate: false});
            }
            fit();
            if (window.ResizeObserver) { new ResizeObserver(fit).observe(c); }
            if (window.IntersectionObserver) {
                new IntersectionObserver(function (es) {
                    if (es.some(function (e) { return e.isIntersecting; })) { fit(); }
                }, {threshold: 0.05}).observe(c);
            }
            window.addEventListener('load', fit);
            window.addEventListener('resize', fit);
            [150, 500, 1200, 2500].forEach(function (t) { setTimeout(fit, t); });
        })();
        {% endmacro %}
        """
    )

    def __init__(self, bounds):
        super().__init__()
        self._name = "FitLisaBounds"
        self.b = json.dumps(bounds)


class _LisaIntro(MacroElement):
    _template = Template(
        """
        {% macro script(this, kwargs) %}
        (function () {
            var map = {{ this._parent.get_name() }};
            var layer = {{ this.layer.get_name() }};
            var C = {{ this.cfg }};
            if (!C.on) { return; }
            if (window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches) { return; }
            var started = false;
            var c = map.getContainer();
            function runIntro() {
                if (started || !c || c.clientWidth < 100 || c.clientHeight < 100) { return; }
                map.invalidateSize({animate: false});
                if (Array.isArray(C.bounds) && C.bounds.length === 2) {
                    var zb = map.getBoundsZoom(C.bounds, false);
                    if (Number.isFinite(zb) && zb >= 2) {
                        map.fitBounds(C.bounds, {animate: false});
                    }
                }
                var c0 = map.getCenter(), z0 = map.getZoom();
                if (!c0 || !Number.isFinite(c0.lat) || !Number.isFinite(c0.lng) || !Number.isFinite(z0)) { return; }
                started = true;
                var items = [];
                layer.eachLayer(function (l) { if (l.getBounds) { items.push(l); } });
                var N = items.length;
                var ripple = !!C.ripple && N > 0 && N <= C.max;
                if (C.fly) { map.setView(c0, Math.max(z0 - 2, 1), {animate: false}); }
                var base = [], dist = [], last = [], i, d, o, ctr, dx, dy, dmax = 1e-12;
                if (ripple) {
                    for (i = 0; i < N; i++) {
                        o = items[i].options;
                        ctr = items[i].getBounds().getCenter();
                        dx = ctr.lng - C.cx; dy = ctr.lat - C.cy;
                        d = (Number.isFinite(dx) && Number.isFinite(dy)) ? Math.sqrt(dx * dx + dy * dy) : 0;
                        base.push([o.fillOpacity == null ? 0.2 : o.fillOpacity, o.opacity == null ? 1 : o.opacity]);
                        dist.push(d); last.push(0);
                        if (d > dmax) { dmax = d; }
                    }
                    for (i = 0; i < N; i++) {
                        dist[i] = dist[i] / dmax;
                        items[i].setStyle({fillOpacity: 0, opacity: 0});
                    }
                }
                setTimeout(function () {
                    if (C.fly) { map.flyTo(c0, z0, {duration: 1.7, easeLinearity: 0.25}); }
                    if (!ripple) { return; }
                    var t0 = null;
                    function step(ts) {
                        if (t0 === null) { t0 = ts; }
                        var t = Math.min(1, (ts - t0) / C.dur), j, p;
                        for (j = 0; j < N; j++) {
                            p = (t - 0.55 * dist[j]) / 0.45;
                            p = p < 0 ? 0 : (p > 1 ? 1 : p);
                            p = p * p * (3 - 2 * p);
                            if (t >= 1) { p = 1; }
                            if (p !== last[j]) {
                                last[j] = p;
                                items[j].setStyle({fillOpacity: base[j][0] * p, opacity: base[j][1] * p});
                            }
                        }
                        if (t < 1) { requestAnimationFrame(step); }
                    }
                    requestAnimationFrame(step);
                }, 350);
            }
            runIntro();
            if (window.ResizeObserver && !started) {
                var ro = new ResizeObserver(function () {
                    runIntro();
                    if (started) { ro.disconnect(); }
                });
                ro.observe(c);
            }
            [150, 500, 1200].forEach(function (t) { setTimeout(runIntro, t); });
        })();
        {% endmacro %}
        """
    )

    def __init__(self, layer, cfg):
        super().__init__()
        self._name = "LisaIntro"
        self.layer = layer
        self.cfg = json.dumps(cfg)


def _popover(brief, title, body):
    try:
        pop = st.popover("❓", help=brief)
    except TypeError:
        pop = st.popover("❓")
    with pop:
        st.markdown(f"**{title}**")
        st.markdown(body)


def _pin(cfg_cls, **kw):
    try:
        return cfg_cls(pinned=True, **kw)
    except TypeError:
        return cfg_cls(**kw)


_LEVEL_LABEL = {"ok": ("Tốt", "OK"), "warn": ("Cần lưu ý", "Warning"), "info": ("Thông tin", "Info")}
_LEVEL_ICON = {"ok": "✅", "warn": "⚠️", "info": "ℹ️"}
_DIAG_FIFO = 5


def _fifo_put(cache, key, value, cap):
    if key not in cache and len(cache) >= cap:
        cache.pop(next(iter(cache)))
    cache[key] = value


def _num(v, fmt="{:.3f}"):
    try:
        return fmt.format(v) if np.isfinite(v) else "N/A"
    except (TypeError, ValueError):
        return "N/A"


def _diag_line(it, vi):

    k, v = it["key"], it["vals"]
    prefix = f"{_LEVEL_ICON[it['level']]} **{_LEVEL_LABEL[it['level']][0 if vi else 1]}:**"
    if k == "perm":
        if not v["applies"]:
            return f"{prefix} " + ("**Số hoán vị / FDR:** FDR đang tắt nên không áp dụng." if vi
                               else "**Permutations / FDR:** FDR is off, not applicable.")
        base = (f"**Số hoán vị / FDR:** {v['m']:,} ô kiểm định, p nhỏ nhất = {v['p_floor']:.4f}; FDR cần ≥ "
                f"{v['min_hits']:,} ô chạm mức sàn ({v['ratio'] * 100:.0f}% số ô kiểm định)." if vi else
                f"**Permutations / FDR:** {v['m']:,} tested cells, minimum p = {v['p_floor']:.4f}; BH needs ≥ "
                f"{v['min_hits']:,} cells at the floor ({v['ratio'] * 100:.0f}% of tested cells).")
        if v["auto_from"] is not None:
            base += (f" Đã tự nâng số hoán vị từ {v['auto_from']} lên {v['perms']} vì tổ hợp ban đầu bất khả thi."
                     if vi else f" Permutations auto-raised from {v['auto_from']} to {v['perms']}: the original setting was infeasible.")
        elif (v["infeasible"] or v["risky"]) and v["suggested_perms"]:
            base += (f" Hãy tăng số hoán vị lên {v['suggested_perms']} hoặc nới α." if vi
                     else f" Raise permutations to {v['suggested_perms']} or relax α.")
        elif v["infeasible"] or v["risky"]:
            base += (" Hãy nới α hoặc tắt FDR." if vi else " Relax α or turn FDR off.")
        return f"{prefix} {base}"
    if k == "hill":
        if not np.isfinite(v["alpha"]):
            return f"{prefix} " + ("**Đuôi Pareto:** không đủ ô sáng (cần ≥ 15) hoặc đuôi không phân tán để ước lượng." if vi
                               else "**Pareto tail:** not enough lit cells (≥ 15 needed) or no tail dispersion.")
        t = (f"**Đuôi Pareto:** α = {v['alpha']:.2f} ± {v['se']:.2f} (CI95 {v['ci_lo']:.2f}–{v['ci_hi']:.2f}, k = {v['k']}); "
             f"KS p = {v['ks_p']:.3f}." if vi else
             f"**Pareto tail:** α = {v['alpha']:.2f} ± {v['se']:.2f} (95% CI {v['ci_lo']:.2f}–{v['ci_hi']:.2f}, k = {v['k']}); "
             f"KS p = {v['ks_p']:.3f}.")
        # The existing diagnostic uses an approximate KS reference despite
        # fitting alpha on the same tail. The G06 audit provides a separate
        # conditional refit bootstrap but does not change historical exports.
        if v["power_law_ok"] is False:
            t += (" KS xấp xỉ không ủng hộ Pareto ở ngưỡng này." if vi
                  else " The approximate KS check does not support Pareto at this cutoff.")
        t += (" Đây là p-value KS xấp xỉ, chưa hiệu chỉnh việc ước lượng lại α và phụ thuộc không gian; không phải xác nhận phân phối Pareto."
              if vi else
              " This is an approximate KS p-value, not corrected for alpha refitting or spatial dependence; it does not certify a Pareto law.")
        if v["k"] < 20:
            t += " Mẫu đuôi nhỏ (k < 20), sai số rất lớn." if vi else " Small tail sample (k < 20), very wide error."
        return f"{prefix} {t}"
    if k == "primacy":
        if not np.isfinite(v["primacy"]):
            return f"{prefix} " + ("**Thống trị cụm đầu:** chưa có cụm HH đủ lớn." if vi else "**Cluster primacy:** no sufficiently large HH cluster.")
        t = (f"**Thống trị cụm đầu:** {v['n_clusters']} cụm HH, tỷ số = {v['primacy']:.2f}." if vi
             else f"**Cluster primacy:** {v['n_clusters']} HH clusters, ratio = {v['primacy']:.2f}.")
        if v["multipolar"]:
            t += (" Địa phương đa cực: tâm CBD có thể nhảy giữa các lần chạy; hãy cố định tâm theo năm gốc t₀ khi phân tích chuỗi thời gian."
                  if vi else " Multipolar locality: the CBD centre may jump between runs; fix it at base year t₀ for time series.")
        return f"{prefix} {t}"
    if k == "resid":
        if not np.isfinite(v["I"]):
            return f"{prefix} " + ("**Phần dư độ dốc đô thị:** không đủ dữ liệu." if vi else "**Urban-gradient residuals:** not enough data.")
        pt = fmt_p(v["p"], v.get("perms"), prefix=True) if v["perm_done"] else ("(không tính p-value vì lưới lớn)" if vi else "(no p-value: large grid)")
        t = f"**Phần dư độ dốc đô thị:** Moran's I = {v['I']:.3f}, {pt}." if vi else f"**Urban-gradient residuals:** Moran's I = {v['I']:.3f}, {pt}."
        if not v["perm_done"]:
            t += (" Chỉ số I là mô tả: không chạy hoán vị, nên I > 0,3 không phải kết luận có ý nghĩa thống kê."
                  if vi else
                  " I is descriptive: no permutations were run, so I > 0.3 cannot establish statistical significance.")
        elif v["flag"]:
            t += (" Có bằng chứng tự tương quan theo phép hoán vị được nêu; không tự suy ra R² bị thổi phồng."
                  if vi else
                  " Permutation evidence of residual autocorrelation is present; this alone does not prove R² is inflated.")
        return f"{prefix} {t}"
    # dark
    t = (f"**Ô tối:** {v['share'] * 100:.0f}% số ô lõi có NTL = 0." if vi else f"**Dark cells:** {v['share'] * 100:.0f}% of core cells have NTL = 0.")
    if v["flag"]:
        t += (" Tỷ lệ cao: ln(1+NTL) nhạy với đơn vị đo; nên chạy thêm PPML (Chen & Roth, 2024)." if vi
              else " High share: ln(1+NTL) is scale-sensitive; also run PPML (Chen & Roth, 2024).")
    return f"{prefix} {t}"




_fragment = getattr(st, "fragment", None) or (lambda f: f)


def _collect_export(ckey):

    ss = st.session_state
    a = ss.get("_diag_cache", {}).get(ckey)
    export = dict(a["export"]) if a else {}
    h = ss.get("_diag_heavy", {})
    r = h.get((ckey, "seed"))
    if r:
        export["hh_share_seed_sd"] = round(r["sd"], 6)
    r = h.get((ckey, "meth"))
    if r:
        export["hh_jaccard_raw_winsor"] = round(r["jaccard_raw_winsor"], 4)
        export["hh_jaccard_raw_log"] = round(r["jaccard_raw_log"], 4)
    r = h.get((ckey, "tail"))
    if r:
        export["pareto_alpha_tail_spread"] = round(r["spread"], 4) if np.isfinite(r["spread"]) else float("nan")
    return export


def _grid_centroids(res: dict, grid_utm):
    if "cent_utm_x" in res and "cent_utm_y" in res:
        return res["cent_utm_x"], res["cent_utm_y"]
    cent = grid_utm.geometry.centroid
    return cent.x.to_numpy(), cent.y.to_numpy()


@_fragment
def _render_diagnostics(*, lang, ckey, out, grid_utm, size, perms, alpha, fdr, use_log, thr,
                        min_clu, min_nbr, perm_auto_from, cx=None, cy=None):

    vi = lang != "en"
    cdf, rm = out.cell_df, out.region_metrics
    if cx is None or cy is None:
        cent = grid_utm.geometry.centroid
        cx, cy = cent.x.to_numpy(), cent.y.to_numpy()

    acache = st.session_state.setdefault("_diag_cache", {})
    if ckey not in acache:
        _fifo_put(acache, ckey, auto_diagnostics(
            cx, cy, grid_utm["ntl_mean"].to_numpy(float),
            grid_utm["area_km2"].to_numpy(float), size, cdf, rm, perms, alpha, fdr, perm_auto_from), _DIAG_FIFO)
    auto = acache[ckey]
    n_warn = auto["n_warn"]
    title = "Kiểm định độ tin cậy" if vi else "Reliability diagnostics"
    if n_warn:
        title += f" · ⚠️ {n_warn} " + ("cảnh báo" if vi else "warning(s)")
    else:
        title += " · ✅"

    with st.expander(title, expanded=bool(n_warn)):
        st.caption("Các kiểm tra nhẹ chạy tự động theo từng lần cập nhật LISA; kiểm định nặng chỉ chạy khi bạn bấm nút."
                   if vi else "Light checks run automatically on every LISA update; heavy tests run only when you press a button.")
        st.subheader("Kiểm tra tự động" if vi else "Automatic checks",
                     help=("Năm kiểm tra nhẹ: đủ hoán vị cho FDR, độ tin cậy đuôi Pareto (SE Hill, KS), thống trị cụm đầu, "
                           "tự tương quan phần dư độ dốc và tỷ lệ ô tối." if vi else
                           "Five light checks: permutation adequacy for FDR, Pareto tail reliability (Hill SE, KS), cluster primacy, "
                           "gradient-residual autocorrelation and dark-cell share."))
        st.markdown("\n\n".join(_diag_line(it, vi) for it in auto["items"]))

        st.markdown("---")
        st.subheader("Kiểm định nặng (chạy khi bấm nút)" if vi else "Heavy tests (on demand)",
                     help=("Các kiểm định này chạy lại LISA nhiều lần nên chỉ chạy khi bạn bấm nút. Kết quả được lưu đệm theo bộ tham số hiện tại: "
                           "bấm lại sẽ hiện ngay kết quả đã có, đổi tham số rồi Cập nhật LISA thì mới tính lại." if vi else
                           "These tests re-run LISA several times, so they run only on demand. Results are cached per current parameter set: "
                           "pressing again shows the stored result; change parameters and update LISA to recompute."))
        m = int(rm["n_cells_tested"])
        n_seed = len(SEED_LIST)
        base_kw = dict(
            cx=cx, cy=cy,
            ntl=grid_utm["ntl_mean"].to_numpy(float), area_km2=grid_utm["area_km2"].to_numpy(float),
            cell_size_m=size, lit_threshold=thr, edge_tol=0.99, perms=perms, alpha=alpha, fdr=fdr,
            log_transform=use_log, min_neighbors=min_nbr, min_cluster_cells=min_clu,
        ) if m > 0 else None
        hcache = st.session_state.setdefault("_diag_heavy", {})

        w_seed, w_meth = heavy_work_units(m, perms, n_seed), heavy_work_units(m, perms, 2)
        too_big = max(w_seed, w_meth) > HEAVY_WORK_LIMIT
        st.caption((f"Ước tính thô trên máy yếu: seed ≈ {estimate_seconds(m, perms, n_seed):.0f}s, "
                    f"so sánh phương pháp ≈ {estimate_seconds(m, perms, 2):.0f}s. Kết quả được lưu đệm."
                    if vi else f"Rough estimate on a weak machine: seeds ≈ {estimate_seconds(m, perms, n_seed):.0f}s, "
                    f"method comparison ≈ {estimate_seconds(m, perms, 2):.0f}s. Results are cached."))
        if too_big:
            st.warning("Vùng quá lớn cho kiểm định nặng: hãy tăng kích thước ô hoặc giảm số hoán vị." if vi
                       else "Area too large for heavy tests: use a coarser cell size or fewer permutations.")

        def _done(kind):
            return (ckey, kind) in hcache

        def _lbl(txt, kind):
            return ("✅ " if _done(kind) else "▶ ") + txt

        b1, b2, b3 = st.columns(3)
        run_seed = b1.button(_lbl(f"Ổn định theo seed ({n_seed} lần)" if vi else f"Seed stability ({n_seed} runs)", "seed"),
                             key="dg_btn_seed", disabled=too_big or base_kw is None, use_container_width=True,
                             help=(f"Chạy lại LISA với {n_seed} seed khác nhau, đo độ lệch chuẩn của hh_area_share. Nếu sd > 0,5% thì nên dùng 999 hoán vị."
                                   if vi else f"Re-runs LISA with {n_seed} seeds and reports the sd of hh_area_share. If sd > 0.5%, use 999 permutations."))
        run_meth = b2.button(_lbl("So sánh thô / P99 / ln" if vi else "Raw vs P99 vs ln", "meth"), key="dg_btn_meth",
                             disabled=too_big or base_kw is None, use_container_width=True,
                             help=("Đo hệ số Jaccard của tập ô High-High giữa dữ liệu thô, cắt P99 và ln(1+NTL). Jaccard thấp nghĩa là cụm HH bị ô dị thường chi phối."
                                   if vi else "Jaccard of the High-High cell set across raw, P99-winsorized and ln(1+NTL). Low values mean outliers drive the HH set."))
        run_tail = b3.button(_lbl("Độ nhạy tail_frac" if vi else "tail_frac sensitivity", "tail"), key="dg_btn_tail",
                             use_container_width=True,
                             help=("Ước lượng Hill α trên 5%, 10%, 15% ô sáng nhất. Chênh lệch α nhỏ chỉ là độ nhạy mô tả, không chứng minh dữ liệu có phân phối Pareto." if vi
                                   else "Hill α at the top 5%, 10%, 15% brightest cells. Small variation is descriptive, not proof of a Pareto distribution."))

        def _progress(label):
            bar = st.progress(0.0, text=label)

            def cb(f, txt):
                bar.progress(min(1.0, f), text=f"{label}: {txt}")
            cb.bar = bar
            return cb

        def _go(kind, label_vi, label_en, fn):

            if (ckey, kind) in hcache:
                st.toast(("Đã có kết quả lưu đệm cho: " if vi else "Cached result already available: ") + (label_vi if vi else label_en), icon="✅")
                return
            prog = _progress(label_vi if vi else label_en)
            _fifo_put(hcache, (ckey, kind), fn(prog), 12)
            prog.bar.empty()
            st.toast(("Hoàn tất: " if vi else "Done: ") + (label_vi if vi else label_en), icon="✅")
            st.rerun()

        if run_seed:
            _go("seed", "ổn định theo seed", "seed stability", lambda pg: seed_stability(base_kw, progress=pg))
        if run_meth:
            _go("meth", "so sánh thô / P99 / ln", "raw vs P99 vs ln", lambda pg: method_sensitivity(
                base_kw, (cdf["lisa_class"] == "High-High").to_numpy(), use_log, progress=pg))
        if run_tail:
            _go("tail", "độ nhạy tail_frac", "tail_frac sensitivity", lambda pg: tail_sensitivity(
                grid_utm["ntl_mean"].to_numpy(float), ~cdf["is_edge_masked"].to_numpy().astype(bool),
                cdf["is_dark"].to_numpy() == 0))

        r = hcache.get((ckey, "seed"))
        if r:
            st.markdown("**" + ("Kết quả: ổn định theo seed" if vi else "Result: seed stability") + "**")
            c1, c2 = st.columns(2)
            c1.metric("sd(hh_area_share) qua các seed" if vi else "sd(hh_area_share) across seeds", f"{r['sd'] * 100:.3f}%",
                      help="Ngưỡng ổn định: 0,5%." if vi else "Stability threshold: 0.5%.")
            c2.metric("hh_area_share trung bình" if vi else "Mean hh_area_share", f"{r['mean'] * 100:.2f}%",
                      help="Trung bình tỷ trọng diện tích HH qua các seed." if vi else "Mean HH area share across seeds.")
            if r["unstable"]:
                st.warning("Kết quả đổi nhãn theo seed" + (": hãy tăng số hoán vị lên 999." if r["recommend_999"] else ".")
                           if vi else "Labels change with the seed" + (": raise permutations to 999." if r["recommend_999"] else "."))
            else:
                st.success("Ổn định theo seed (sd ≤ 0,5%)." if vi else "Stable across seeds (sd ≤ 0.5%).")
        r = hcache.get((ckey, "meth"))
        if r:
            st.markdown("**" + ("Kết quả: so sánh thô / P99 / ln" if vi else "Result: raw vs P99 vs ln") + "**")
            c1, c2, c3 = st.columns(3)
            _jh = ("Jaccard = |giao| / |hợp| của hai tập ô HH; 1 = trùng hoàn toàn." if vi
                   else "Jaccard = |intersection| / |union| of two HH sets; 1 = identical.")
            c1.metric("Jaccard thô so với P99" if vi else "Jaccard raw vs. P99", f"{r['jaccard_raw_winsor']:.3f}", help=_jh)
            c2.metric("Jaccard thô so với ln" if vi else "Jaccard raw vs. ln", f"{r['jaccard_raw_log']:.3f}", help=_jh)
            c3.metric("Jaccard P99 so với ln" if vi else "Jaccard P99 vs. ln", f"{r['jaccard_winsor_log']:.3f}", help=_jh)
            st.caption((f"Số ô HH: thô {r['n_hh']['raw']:,} · P99 {r['n_hh']['winsor']:,} · ln {r['n_hh']['log']:,}. "
                        "Jaccard thấp nghĩa là cụm HH nhạy với ô dị thường."
                        if vi else f"HH cells: raw {r['n_hh']['raw']:,} · P99 {r['n_hh']['winsor']:,} · ln {r['n_hh']['log']:,}. "
                        "Low Jaccard means the HH set is sensitive to outliers."))
        r = hcache.get((ckey, "tail"))
        if r:
            rows = [{"tail_frac": f"{x['tail_frac']:.0%}", "k": x["k"], "α": _num(x["alpha"], "{:.2f}"),
                     "SE": _num(x["se"], "{:.2f}"), "KS p": _num(x["ks_p"], "{:.3f}")} for x in r["rows"]]
            st.markdown("**" + ("Kết quả: độ nhạy tail_frac" if vi else "Result: tail_frac sensitivity") + "**")
            st.dataframe(pd.DataFrame(rows), hide_index=True, use_container_width=True)
            st.caption((f"Biên độ α giữa các ngưỡng cắt: {_num(r['spread'], '{:.2f}')} (chỉ đo độ nhạy của ước lượng)." 
                        if vi else f"α range across tail fractions: {_num(r['spread'], '{:.2f}')} (small = stable tail)."))



def render_lisa_tab(res, grid_utm, export_df, *, lang="vi", region_id="region", region_label="",
                    render_cap=30_000, basemap="CartoDB positron",
                    fetch_year_ntl_fn=None, available_years=None):
    L = T["en" if lang == "en" else "vi"]
    size, yr = int(res["size"]), int(res["year"])
    n = len(grid_utm)

    st.caption(
        "Các chỉ số vẫn dùng chính sách điền 0 hiện hành. CSV có cờ dq_ để phân biệt thiếu quan sát, "
        "zero quan sát và radiance âm bị cắt; unknown nghĩa là chưa có bằng chứng coverage."
        if lang == "vi" else
        "Metrics retain the legacy zero-fill policy. CSV dq_ fields distinguish missing observations, "
        "observed zeros and clipped negative radiance; unknown means coverage is not established."
    )
    support_audit = observation_support_screen(grid_utm)
    if support_audit["n_support_issues"]:
        count = support_audit["n_support_issues"]
        st.warning(
            (f"ĐÁNH GIÁ HỖ TRỢ QUAN SÁT (G10/G18): {count:,}/{n:,} ô có metadata chưa xác minh, "
             "không có quan sát, chỉ được quan sát một phần hoặc dưới ngưỡng số tháng mô tả. "
             "LISA phía dưới vẫn dùng chính sách legacy; không suy luận rằng các ô điền 0 là tối đã đo.")
            if lang == "vi" else
            (f"OBSERVATION-SUPPORT SCREEN (G10/G18): {count:,}/{n:,} cells have unknown support, "
             "missing observations, partial coverage or few valid monthly composites. "
             "LISA still uses legacy zero-fill; filled zeros are not verified dark locations.")
        )
    else:
        st.caption(
            "A02: không thấy cờ hỗ trợ bất thường theo quy tắc mô tả, chưa phải kiểm chứng khoa học thực địa."
            if lang == "vi" else
            "A02: no support flags under the descriptive screen; this is not field validation."
        )

    st.markdown(_CSS, unsafe_allow_html=True)
    h1c, h2c = st.columns([12, 1], vertical_alignment="center")
    h1c.subheader(L["title"])
    with h2c:
        _popover(L["pop_params_brief"], L["pop_params"], L["pop_params_body"])
    st.markdown(f'<div class="lisa-hero">{L["intro"]}</div>', unsafe_allow_html=True)
    st.caption(L["flow"])


    with st.expander(L["params"], expanded=True):
        with st.form(key="lisa_params_form"):
            c1, c2, c3, c4 = st.columns(4)
            perms = c1.selectbox(L["perms"], [199, 499, 999], index=1, help=L["h_perms"])
            alpha = c2.selectbox(L["alpha"], [0.05, 0.01], index=0, help=L["h_alpha"])
            fdr = c3.toggle(L["fdr"], value=True, help=L["h_fdr"])
            use_log = c4.toggle(L["log"], value=False, help=L["h_log"])

            c5, c6, c7 = st.columns(3)
            thr = c5.number_input(L["thr"], min_value=0.0, max_value=5.0, value=0.0, step=0.1, help=L["h_thr"])
            min_clu = c6.slider(L["clu"], 1, 30, 4, help=L["h_clu"])
            min_nbr = c7.slider(L["nbr"], 1, 4, 1, help=L["h_nbr"])

            submit_lisa = st.form_submit_button(L["submit"], type="primary", help=L["h_submit"])



    perm_auto_from = None
    _ar0 = grid_utm["area_km2"].to_numpy(float)
    _nt0 = grid_utm["ntl_mean"].to_numpy(float)
    _m_est = int(((_nt0 > thr) & ~(_ar0 < 0.99 * (size / 1000.0) ** 2)).sum())
    _pw0 = perm_power(_m_est, int(perms), float(alpha), bool(fdr))
    if fdr:
        st.caption(
            "G17: BH-FDR được áp dụng cho pseudo p-value hoán vị có điều kiện. "
            "Chưa xác nhận giả thuyết không, điều kiện phụ thuộc p-value hoặc bảo đảm FDR thực địa."
            if lang == "vi" else
            "G17: BH-FDR is applied to conditional-permutation pseudo p-values. "
            "The field null, p-value dependence assumptions and actual FDR guarantee are not validated."
        )
    if _pw0["infeasible"] and perms < 999:
        perm_auto_from, perms = int(perms), 999
        st.info((f"Tổ hợp {perm_auto_from} hoán vị với α = {alpha} khiến FDR không thể bác bỏ ô nào; đã tự nâng lên 999 hoán vị."
                 if lang != "en" else
                 f"{perm_auto_from} permutations with α = {alpha} make BH unable to reject anything; auto-raised to 999."))
    cent_x, cent_y = _grid_centroids(res, grid_utm)
    ckey = ("conditional-wor-esda-v2", res["ts"], size, perms, alpha, fdr, use_log, thr, min_clu, min_nbr)
    cache = st.session_state.setdefault("_lisa_cache", {})
    just_computed = ckey not in cache
    if ckey not in cache:
        if len(cache) >= 5:
            cache.pop(next(iter(cache)))
        meta = {"iso3": res["iso3"], "region_id": region_id, "region_label": region_label, "year": yr}
        with st.status(L["st_title"].format(n=n, p=perms), expanded=True) as status:
            st.write("1. " + L["st_s1"])
            st.write("2. " + L["st_s2"])
            st.write("3. " + L["st_s3"].format(p=perms))
            st.write("4. " + L["st_s4"])
            with profile_stage(res.get("perf_monitor"), "lisa.local_moran"):
                cache[ckey] = run_lisa(
                    cent_x, cent_y, grid_utm["ntl_mean"].to_numpy(float),
                    grid_utm["area_km2"].to_numpy(float), size, lit_threshold=thr, edge_tol=0.99,
                    perms=perms, alpha=alpha, fdr=fdr, log_transform=use_log, min_neighbors=min_nbr,
                    min_cluster_cells=min_clu, meta=meta)
            status.update(label=L["st_done"], state="complete", expanded=False)

    out = cache[ckey]
    cdf, rm = out.cell_df, out.region_metrics

    st.divider()
    st.markdown(f"#### {L['kpi_title']}", help=L["h_kpi_title"])
    k1, k2, k3, k4 = st.columns(4)
    k1.metric(L["k_hh"], f"{rm['hh_area_share'] * 100:.2f}%", help=L["h_k_hh"])
    k2.metric(L["k_gini"], f"{rm['gini_ntl_core_all']:.3f}", help=L["h_k_gini"])
    k3.metric(L["k_dum"], L["yes"] if rm["hotspot_dummy"] else L["no"], help=L["h_k_dum"])
    k4.metric(L["k_mi"], f"{rm['moran_I_lit']:.3f}", help=L["h_k_mi"])
    if fdr and rm["n_cells_tested"] and rm["hh_area_share"] == 0:
        st.warning(L["fdr_warn"].format(m=rm["n_cells_tested"], p=perms, pf=rm["p_floor"], k=rm["fdr_min_hits_needed"]))
    _hh_pct = float(rm["hh_area_share"]) * 100
    _mi = float(rm["moran_I_lit"])
    _g = float(rm["gini_ntl_core_all"])
    _lines = []
    if rm["hotspot_dummy"]:
        _lines.append(L["v_hot"].format(k=min_clu, hh=_hh_pct))
    else:
        _lines.append(L["v_nohot"].format(k=min_clu) + (L["v_frag"].format(hh=_hh_pct) if _hh_pct > 0 else ""))
    if np.isfinite(_mi):
        _lines.append((L["v_mi_pos"] if _mi > 0 else L["v_mi_neg"]).format(mi=_mi))
    if np.isfinite(_g):
        _lines.append(L["v_gini"].format(g=_g, gd=L["gini_desc"][0 if _g < 0.4 else (1 if _g < 0.6 else 2)]))
    with st.container(border=True):
        st.markdown(f"**{L['verdict_t']}**")
        st.markdown("\n\n".join(_lines))
    with st.expander(L["note_t"]):
        st.caption(L["note"])

    _render_diagnostics(
        lang=lang, ckey=ckey, out=out, grid_utm=grid_utm, size=size, perms=perms, alpha=alpha, fdr=fdr,
        use_log=use_log, thr=thr, min_clu=min_clu, min_nbr=min_nbr, perm_auto_from=perm_auto_from,
        cx=cent_x, cy=cent_y)
    try:
        from .robustness_ui import collect_robustness_export, render_robustness
        render_robustness(
            lang=lang, ckey=ckey, out=out, grid_utm=grid_utm, size=size, perms=perms, alpha=alpha, fdr=fdr,
            use_log=use_log, thr=thr, min_clu=min_clu, min_nbr=min_nbr, year=yr,
            fetch_year_ntl_fn=fetch_year_ntl_fn, available_years=available_years)
        rob_cols = collect_robustness_export(ckey)
    except Exception as e:  # noqa: BLE001
        st.warning(f"Không hiển thị được khối kiểm định độ vững: {e}")
        rob_cols = {}
    try:
        from .quality_ui import collect_quality_export
        dq_cols = {**res.get("provenance", {}), **collect_quality_export(res["ts"])}
    except Exception:  # noqa: BLE001
        dq_cols = {}
    rm_full = {**rm, **_collect_export(ckey), **rob_cols, **dq_cols}
    rm_full.update({
        "science_observation_screen": support_audit["status"],
        "science_n_support_issues": support_audit["n_support_issues"],
        "science_n_unknown_support": support_audit["n_unknown"],
        "science_n_no_observation": support_audit["n_no_observation"],
        "science_n_low_months": support_audit["n_low_months"],
        "science_fdr_field_calibrated": 0,
    })


    st.divider()
    st.markdown(f"#### {L['map_t']}", help=L["h_map_t"])
    forced = n > render_cap
    h0, h1, h2 = st.columns([2.2, 1.1, 1.1])
    map_mode = h0.radio(
        L["map_mode_lbl"], ["lisa", "ring", "ma"], horizontal=True,
        format_func=lambda k: L["map_modes"][k], key="lisa_map_mode", help=L["h_map_mode"],
    )
    hide0 = h1.toggle(L["hide0"], value=False, key="lisa_hide0", disabled=forced, help=L["h_hide0"]) or forced
    hide_edge = h2.toggle(L["hide_edge"], value=False, key="lisa_hide_edge", help=L["h_hide_edge"])
    if forced:
        st.warning(L["degrade"].format(n=n, c=render_cap))
    st.caption(L["map_hint"])

    show = np.ones(n, dtype=bool)
    if hide0:
        show &= cdf["is_dark"].to_numpy() == 0
    if hide_edge:
        show &= cdf["is_edge_masked"].to_numpy() == 0
    idx = np.flatnonzero(show)
    if idx.size > render_cap:
        st.info(L["degrade2"].format(m=idx.size, c=render_cap))
        prio = np.lexsort((-grid_utm["ntl_mean"].to_numpy()[idx], -out.sig_mask[idx].astype(int)))
        idx = idx[prio[:render_cap]]

    if "grid_wgs_disp" in res:
        sub = res["grid_wgs_disp"].iloc[idx]
    else:
        sub = gpd.GeoSeries(grid_utm.geometry.iloc[idx].values, crs=grid_utm.crs).to_crs(4326)
        try:
            sub = gpd.GeoSeries(shapely.set_precision(np.asarray(sub.values), 1e-6), crs=4326)
        except Exception:  # noqa: BLE001
            pass
    lab = cdf["lisa_class"].to_numpy()[idx]
    dist_arr = cdf.get("dist_to_core_km", pd.Series(np.zeros(len(cdf)))).to_numpy()
    sdist_arr = cdf.get("signed_dist_hh_km", pd.Series(np.zeros(len(cdf)))).to_numpy(float)
    ring_arr_map = cdf.get("spillover_ring", pd.Series(["N/A"] * len(cdf))).to_numpy()
    rma_arr_map = cdf.get("recentered_market_access", pd.Series(np.zeros(len(cdf)))).to_numpy(float)

    if map_mode == "ring":
        col_list = [RING_COLORS.get(str(x), "#8c8c8c") for x in ring_arr_map[idx]]
    elif map_mode == "ma":
        sub_ma = rma_arr_map[idx]
        lim = float(np.nanpercentile(np.abs(sub_ma), 95)) if np.isfinite(sub_ma).any() else 1.0
        lim = max(lim, 1e-6)
        col_list = [
            "#8c8c8c" if not np.isfinite(v) else (
                "#d7191c" if v > 0.35 * lim else ("#fdae61" if v > 0.05 * lim else (
                    "#f7f7f7" if v >= -0.05 * lim else ("#abd9e9" if v >= -0.35 * lim else "#2c7bb6")
                ))
            )
            for v in sub_ma
        ]
    else:
        col_list = [COLORS[x] for x in lab]

    gj = gpd.GeoDataFrame({
        "c": [f"#{int(i)}" for i in grid_utm["grid_id"].to_numpy()[idx]],
        "v": np.round(grid_utm["ntl_mean"].to_numpy()[idx], 2),
        "z": np.round(cdf["ntl_z_lit"].to_numpy()[idx], 2),
        "p": np.round(cdf["lisa_p_sim"].to_numpy()[idx], 4),
        "k": lab,
        "d": np.round(dist_arr[idx], 2),
        "sd": np.round(sdist_arr[idx], 2),
        "rg": ring_arr_map[idx],
        "ma": np.round(rma_arr_map[idx], 2),
        "col": col_list,
    }, geometry=sub.values, crs=4326)

    minx, miny, maxx, maxy = res["boundary_wgs"].total_bounds
    if not np.isfinite([minx, miny, maxx, maxy]).all():
        minx, miny, maxx, maxy = gj.total_bounds
    has_bounds = bool(np.isfinite([minx, miny, maxx, maxy]).all())
    center_lat = float((miny + maxy) / 2) if has_bounds else 0.0
    center_lon = float((minx + maxx) / 2) if has_bounds else 0.0
    fit_b = [[float(miny), float(minx)], [float(maxy), float(maxx)]] if has_bounds else None
    init_zoom = compute_bounds_zoom(minx, miny, maxx, maxy, width_px=900, height_px=640) if has_bounds else 10

    m = folium.Map(
        location=[center_lat, center_lon],
        zoom_start=init_zoom,
        min_zoom=2,
        tiles="https://server.arcgisonline.com/ArcGIS/rest/services/Canvas/World_Dark_Gray_Base/MapServer/tile/{z}/{y}/{x}",
        attr="Esri",
        control_scale=True,
        prefer_canvas=True,
        no_wrap=True,
        max_zoom=16,
    )
    if fit_b is not None:
        _FitLisaBounds(fit_b).add_to(m)

    lisa_layer = folium.GeoJson(
        gj, name="LISA",
        style_function=lambda f: {
            "fillColor": f["properties"]["col"], "color": f["properties"]["col"],
            "weight": 0.4, "fillOpacity": 0.15 if (map_mode == "lisa" and f["properties"]["k"] in (NS, DARK)) else 0.82
        },
        tooltip=folium.GeoJsonTooltip(
            fields=["c", "v", "z", "p", "k", "d", "sd", "rg", "ma"],
            aliases=L["tt_full"],
            sticky=False,
        ),
    )
    lisa_layer.add_to(m)
    folium.GeoJson(res["boundary_wgs"], interactive=False,
                   style_function=lambda _: {"fill": False, "color": "#222", "weight": 1.5}).add_to(m)
    m.get_root().header.add_child(folium.Element(LISA_MAP_CSS))
    _LisaIntro(lisa_layer, {
        "on": True, "fly": bool(just_computed), "ripple": bool(just_computed), "max": 9000, "dur": 1500,
        "cx": center_lon, "cy": center_lat, "bounds": fit_b,
    }).add_to(m)
    m.get_root().html.add_child(folium.Element(_legend(lang)))
    figure_plate(
        "PLATE II",
        "Phân cụm không gian Local Moran's I (LISA)" if lang != "en" else "Local Moran's I Spatial Clusters (LISA)",
        f"Queen · {perms} perms · {'BH-FDR' if fdr else 'Uncorrected'} α={alpha:g}",
    )
    import streamlit.components.v1 as components
    components.html(m.get_root().render(), height=640)
    with st.expander(L["guide_t"], expanded=False):
        st.markdown(_legend_guide_html(L), unsafe_allow_html=True)


    st.divider()
    st.markdown(f"#### {L['comp_t']}", help=L["h_comp_t"])
    area = grid_utm["area_km2"].to_numpy(float)
    labs = cdf["lisa_class"].to_numpy()
    comp = pd.DataFrame({
        L["cls"]: list(ALL_LABELS),
        L["cells"]: [int((labs == k).sum()) for k in ALL_LABELS],
        L["area"]: [round(float(area[labs == k].sum() / area.sum() * 100), 2) for k in ALL_LABELS],
    })

    col_tab, col_chart = st.columns([1, 1.5])

    with col_tab:
        with st.container(border=True):
            st.markdown(f"**{L['comp']}**", help=L["h_comp"])
            st.dataframe(
                comp, hide_index=True, use_container_width=True,
                column_config={
                    L["cls"]: _pin(st.column_config.TextColumn, label=L["cls"]),
                    L["cells"]: st.column_config.NumberColumn(L["cells"], format="%d"),
                    L["area"]: st.column_config.ProgressColumn(L["area"], min_value=0, max_value=100, format="%.2f%%"),
                })

    with col_chart:
        with st.container(border=True):
            st.markdown(f"**{L['scat']}**", help=L["scat_help"])
            plot_df = cdf[cdf['ntl_z_lit'].notna() & cdf['lisa_lag_z'].notna()].copy()

            if not plot_df.empty:
                scatter = alt.Chart(plot_df).mark_circle(size=45, opacity=0.7).encode(
                    x=alt.X('ntl_z_lit:Q', title=L["sx"]),
                    y=alt.Y('lisa_lag_z:Q', title=L["sy"]),
                    color=alt.Color('lisa_class:N',
                                    scale=alt.Scale(domain=list(COLORS.keys()), range=list(COLORS.values())),
                                    legend=alt.Legend(title=L["slegend"])),
                    tooltip=[
                        alt.Tooltip('lisa_class:N', title='LISA'),
                        alt.Tooltip('ntl_z_lit:Q', title='Z-score'),
                        alt.Tooltip('lisa_lag_z:Q', title='Lag Z-score')
                    ]
                )
                hline = alt.Chart(pd.DataFrame({'y': [0]})).mark_rule(color='#626c7e', strokeDash=[3, 3], opacity=0.65).encode(y='y:Q')
                vline = alt.Chart(pd.DataFrame({'x': [0]})).mark_rule(color='#626c7e', strokeDash=[3, 3], opacity=0.65).encode(x='x:Q')
                trend = scatter.transform_regression('ntl_z_lit', 'lisa_lag_z').mark_line(color='#f2b450', size=2)

                chart = style_night_chart((scatter + hline + vline + trend).interactive().properties(height=320))
                st.altair_chart(chart, use_container_width=True, theme=None)
            else:
                st.info(L["no_scat"])

    st.divider()
    is_vi = (lang != "en")
    st.markdown(
        "#### Chỉ số không gian mô tả bổ sung"
        if is_vi else
        "#### Additional descriptive spatial indicators",
        help=L["h_fq_title"],
    )

    fq1, fq2, fq3, fq4 = st.columns(4)
    _pa = rm.get("pareto_alpha_top10", float("nan"))
    _ug = rm.get("urban_gradient_decay", float("nan"))
    _mr2 = rm.get("monocentric_r2", float("nan"))
    _ar1 = rm.get("spatial_ar1_persistence", float("nan"))

    fq1.metric(
        "Pareto α (Top 10% Lights)" if is_vi else "Pareto α (Top 10% Tail)",
        f"{_pa:.2f}" if np.isfinite(_pa) else "N/A",
        help=("Số mũ Hill trên Top 10% ô sáng (Bluhm & Krause, 2022). Càng gần 1.0 nghĩa là đuôi cực trị càng dày (siêu tập trung ở lõi đỉnh)."
              if is_vi else "Hill tail exponent on top 10% lit cells (Bluhm & Krause, 2022). Closer to 1.0 indicates extreme upper-tail concentration."),
    )
    fq2.metric(
        "Độ dốc NTL theo khoảng cách γ (km⁻¹)" if is_vi else "NTL Distance Gradient γ (km⁻¹)",
        f"{_ug:.4f}" if np.isfinite(_ug) else "N/A",
        help=("Độ dốc WLS của ln(1+NTL) theo khoảng cách tới tâm được suy ra từ NTL; chưa chứng minh là độ dốc mật độ kinh tế."
              if is_vi else "Area-weighted WLS slope of ln(1+NTL) against distance from an NTL-derived center, not a verified economic-density gradient."),
    )
    fq3.metric(
        "R² theo khoảng cách tới một tâm NTL" if is_vi else "Single-center NTL fit (R²)",
        f"{_mr2 * 100:.1f}%" if np.isfinite(_mr2) else "N/A",
        help=("R² mô tả của hồi quy ln(1+NTL) theo khoảng cách tới tâm suy ra từ NTL; không đủ để kết luận đô thị đơn tâm hay đa cực."
              if is_vi else "Descriptive R² of ln(1+NTL) regressed on distance from an NTL-derived center; it does not establish monocentric or polycentric urban structure."),
    )
    fq4.metric(
        "Tương quan NTL và trễ không gian" if is_vi else "NTL–spatial-lag correlation",
        f"{_ar1:.3f}" if np.isfinite(_ar1) else "N/A",
        help=("Tương quan Pearson Corr(z, Wz) trong cùng một năm. Không phải hệ số SAR/AR(1) và không phải kiểm định nghiệm đơn vị không gian."
              if is_vi else "Pearson Corr(z, Wz) in one cross-section. This is neither a fitted SAR/AR(1) parameter nor a spatial unit-root test."),
    )

    col_ring, col_rdd = st.columns([1.05, 1.45])
    with col_ring:
        with st.container(border=True):
            st.markdown(
                "**Các nhóm khoảng cách quanh ô HH**"
                if is_vi else
                "**HH-centered distance groups**",
                help=L["h_ring_tbl"],
            )
            ring_arr = cdf["spillover_ring"].to_numpy()
            ntl_arr = grid_utm["ntl_mean"].to_numpy(float)
            rec_ma_arr = cdf["recentered_market_access"].to_numpy(float)
            ring_rows = []
            for rg_code in SPILLOVER_RINGS:
                m_r = ring_arr == rg_code
                ring_rows.append({
                    ("Vành đai tiếp xúc" if is_vi else "Exposure Ring"): rg_code,
                    ("Số ô" if is_vi else "Cells"): int(m_r.sum()),
                    ("% Diện tích" if is_vi else "% Area"): round(float(area[m_r].sum() / max(area.sum(), 1e-12) * 100), 1),
                    ("NTL TB" if is_vi else "Mean NTL"): round(float(ntl_arr[m_r].mean()), 2) if m_r.any() else 0.0,
                    ("Tiềm năng NTL trừ kỳ vọng" if is_vi else "Centered NTL potential"): round(float(np.nanmean(rec_ma_arr[m_r])), 2) if m_r.any() and np.isfinite(rec_ma_arr[m_r]).any() else 0.0,
                })
            st.dataframe(pd.DataFrame(ring_rows), hide_index=True, use_container_width=True)

    with col_rdd:
        with st.container(border=True):
            st.markdown(
                "**Hồ sơ NTL theo khoảng cách có dấu**"
                if is_vi else
                "**Descriptive NTL profile by signed cell-center distance**",
                help=L["h_rdd_chart"],
            )
            donut_on = st.toggle(L["donut_rdd"], value=False, key="lisa_donut_rdd", help=L["h_donut_rdd"])
            rdd_df = pd.DataFrame({
                "signed_d": cdf["signed_dist_hh_km"].to_numpy(float),
                "ln_ntl": np.log1p(np.maximum(grid_utm["ntl_mean"].to_numpy(float), 0.0)),
                "ring": cdf["spillover_ring"].to_numpy(),
            }).dropna()
            rdd_df = rdd_df[rdd_df["ring"] != "Edge_Masked"]
            if donut_on:
                rdd_df = rdd_df[rdd_df["signed_d"].abs() >= 0.5]
            if not rdd_df.empty and len(rdd_df) >= 10:
                rdd_df["bin_d"] = (np.round(rdd_df["signed_d"] * 2.0) / 2.0)
                binned_rdd = (
                    rdd_df.groupby("bin_d", as_index=False)
                    .agg(mean_ln_ntl=("ln_ntl", "mean"), cells=("ln_ntl", "size"))
                    .query("cells >= 2 and bin_d >= -10 and bin_d <= 15")
                )
                pts_chart = alt.Chart(binned_rdd).mark_line(point=alt.OverlayMarkDef(color="#f2b450", size=44), color="#f2b450", strokeWidth=2.2).encode(
                    x=alt.X("bin_d:Q", title=("Khoảng cách có dấu tới tâm ô đối lập (km) [<0: HH | >0: ngoài HH]"
                                              if is_vi else "Signed distance to nearest opposite-group cell center (km) [<0: HH | >0: non-HH]")),
                    y=alt.Y("mean_ln_ntl:Q", title="Mean ln(1 + NTL)"),
                    tooltip=[
                        alt.Tooltip("bin_d:Q", title="Signed Dist (km)", format=".1f"),
                        alt.Tooltip("mean_ln_ntl:Q", title="Mean ln(1+NTL)", format=".3f"),
                        alt.Tooltip("cells:Q", title="Cells"),
                    ],
                )
                zero_rule = alt.Chart(pd.DataFrame({"x": [0.0]})).mark_rule(
                    color="#a7dbff", strokeDash=[5, 4], strokeWidth=1.8
                ).encode(x="x:Q")
                st.altair_chart(style_night_chart((pts_chart + zero_rule).interactive().properties(height=265)), use_container_width=True, theme=None)
            else:
                st.info("Chưa đủ quan sát để vẽ hồ sơ NTL theo khoảng cách." if is_vi else "Not enough observations for the NTL distance profile.")

    if fetch_year_ntl_fn is not None and available_years:
        other_years = sorted({int(y) for y in available_years if int(y) < yr})
        if other_years:
            with st.expander(
                f"Động học Không – Thời gian & Ma trận Spatial Markov (So sánh năm đối chiếu t₀ → {yr})"
                if is_vi else
                f"Dynamic Space-Time LISA & Spatial Markov Matrix (Compare base year t₀ → {yr})",
                expanded=False,
            ):
                st.caption(
                    "Phân tích thay đổi vị thế ánh sáng tương đối: Δz và ΔLag z, trong đó z được chuẩn hóa riêng "
                    "cho mỗi năm từ ln(1 + NTL); đồng thời tính ma trận chuyển dịch Spatial Markov "
                    "(Rey, Arribas-Bel, & Wolf, 2023; Borusyak et al., 2024)."
                    if is_vi else
                    "Analyzes relative light-position changes (Δz, ΔLag z), using year-specific standardization "
                    "of ln(1 + NTL), and computes spatially conditioned Markov transitions "
                    "(Rey, Arribas-Bel, & Wolf, 2023; Borusyak et al., 2024)."
                )
                sc1, sc2 = st.columns([2, 1])
                default_idx = 0
                year_t0 = sc1.selectbox(
                    "Chọn năm gốc đối chiếu (t₀)" if is_vi else "Select comparison base year (t₀)",
                    other_years, index=default_idx, key="st_lisa_year_t0", help=L["h_st_year_t0"],
                )
                run_st_btn = sc2.button(
                    f"Chạy Động học ({year_t0} → {yr})" if is_vi else f"Run Dynamics ({year_t0} → {yr})",
                    type="primary", use_container_width=True, key="btn_run_spacetime", help=L["h_st_run_btn"],
                )
                st_cache = st.session_state.setdefault("_spacetime_cache", {})
                st_key = (res["ts"], size, int(year_t0), int(yr), "semantics_v3")
                if run_st_btn and st_key not in st_cache:
                    with st.spinner(f"Đang tải ảnh VIIRS năm {year_t0} và tính Space-Time LISA..." if is_vi
                                    else f"Fetching {year_t0} VIIRS raster and computing Space-Time LISA..."):
                        t0_result = fetch_year_ntl_fn(int(year_t0))
                        t0_quality = year_quality(t0_result, year_t0) if isinstance(t0_result, pd.DataFrame) else pd.DataFrame()
                        ntl_t0_arr = t0_result["ntl_mean"].to_numpy(float) if isinstance(t0_result, pd.DataFrame) else t0_result
                        st_cache[st_key] = run_spacetime_lisa(
                            cent_x, cent_y,
                            ntl_t0_arr, grid_utm["ntl_mean"].to_numpy(float),
                            grid_utm["area_km2"].to_numpy(float), size,
                            year_t0=int(year_t0), year_t1=int(yr),
                        )
                    st_cache[st_key].st_cell_df = pd.concat([st_cache[st_key].st_cell_df.reset_index(drop=True), t0_quality, year_quality(grid_utm.reset_index(drop=True), yr)], axis=1)
                if st_key in st_cache:
                    st_out = st_cache[st_key]
                    sm = st_out.metrics
                    m1, m2, m3 = st.columns(3)
                    m1.metric(
                        "Chỉ số dịch chuyển Shorrocks" if is_vi else "Shorrocks Mobility Index",
                        f"{sm['shorrocks_mobility']:.3f}" if np.isfinite(sm["shorrocks_mobility"]) else "N/A",
                        help=L["h_st_shorrocks"],
                    )
                    if sm.get("shorrocks_status") == "undefined_empty_initial_quartile":
                        empty_q = ", ".join(sm["shorrocks_missing_initial_quartiles"])
                        st.warning(
                            (f"Không tính Shorrocks: phân vị ban đầu {empty_q} không có ô; "
                             "hàng 0% trong bảng chuyển tiếp là nhóm nguồn rỗng, không phải xác suất chuyển tiếp bằng 0.")
                            if is_vi else
                            (f"Shorrocks is undefined: initial quartile(s) {empty_q} contain no cells; "
                             "zero rows in the transition tables indicate absent source groups, not zero transition probability.")
                        )
                    m2.metric(
                        "Vị thế cùng tăng (Δz+, ΔLag+)" if is_vi else "Joint Relative-Position Increase",
                        f"{sm['synergistic_growth_pct']:.1f}%",
                        help=L["h_st_synergy"],
                    )
                    m3.metric(
                        "Vị thế ô giảm, láng giềng tăng" if is_vi else "Opposing Relative-Position Change",
                        f"{sm['agglomeration_shadow_pct']:.1f}%",
                        help=L["h_st_shadow"],
                    )
                    n1, n2, n3 = st.columns(3)
                    n1.metric("Extensive: tối → sáng" if is_vi else "Extensive: dark → lit",
                              _num(sm["extensive_entry_pct"], "{:.1f}%"),
                              help=("Tỷ lệ ô tối ở t₀ trở nên sáng ở t₁ (biên độ rộng)." if is_vi
                                    else "Share of cells dark at t₀ that are lit at t₁ (extensive margin)."))
                    n2.metric("Extensive: sáng → tối" if is_vi else "Extensive: lit → dark",
                              _num(sm["extensive_exit_pct"], "{:.1f}%"),
                              help=("Tỷ lệ ô sáng ở t₀ trở nên tối ở t₁." if is_vi
                                    else "Share of cells lit at t₀ that are dark at t₁."))
                    n3.metric("Intensive: Δln NTL (sáng cả 2 kỳ)" if is_vi else "Intensive: Δln NTL (lit both periods)",
                              _num(sm["intensive_mean_dln_ntl"]),
                              help=(f"Tăng trưởng trung bình của ln(NTL) trên {sm['n_both_lit']:,} ô sáng ở cả hai kỳ (biên độ sâu)." if is_vi
                                    else f"Mean ln(NTL) growth over {sm['n_both_lit']:,} cells lit in both periods (intensive margin)."))
                    st.caption(
                        "**Lưu ý diễn giải:** Bốn chế độ mô tả hướng thay đổi của Z-score chuẩn hóa riêng từng năm "
                        "và trung bình Z-score láng giềng, **không phải** biến động NTL tuyệt đối hoặc tăng/giảm kinh tế. "
                        "Chỉ gán chế độ khi độ dài vector √(Δz² + ΔLag z²) ≥ 0,05; đây là **ngưỡng mô tả**, "
                        "không phải kiểm định ý nghĩa thống kê hay FDR. Mã nhóm trong CSV giữ nguyên để tương thích."
                        if is_vi else
                        "**Interpretation:** The four regimes describe directions of change in year-standardized "
                        "NTL Z-scores and neighboring Z-score lags—not absolute light or economic growth/decline. "
                        "Regimes require vector length √(Δz² + ΔLag z²) ≥ 0.05, a **descriptive threshold**, "
                        "not a significance test or FDR result. Raw regime codes remain unchanged in CSV exports."
                    )
                    st.dataframe(
                        format_regime_summary(st_out.regime_summary, lang="vi" if is_vi else "en"),
                        hide_index=True,
                        use_container_width=True,
                    )
                    mc1, mc2 = st.columns(2)
                    with mc1:
                        st.markdown(
                            "**Chuyển dịch phân vị 2 kỳ: lân cận ban đầu cao (%)**"
                            if is_vi else "**Two-period quartile transitions: initially high neighbor context (%)**",
                            help=L["h_markov_hi"],
                        )
                        st.dataframe(st_out.markov_high_lag, use_container_width=True)
                    with mc2:
                        st.markdown(
                            "**Chuyển dịch phân vị 2 kỳ: lân cận ban đầu thấp (%)**"
                            if is_vi else "**Two-period quartile transitions: initially low neighbor context (%)**",
                            help=L["h_markov_lo"],
                        )
                        st.dataframe(st_out.markov_low_lag, use_container_width=True)

                    _bad_rows = [nm for nm in ("markov_all", "markov_high_lag", "markov_low_lag")
                                 if np.any((getattr(st_out, nm).sum(axis=1) > 0) &
                                           (np.abs(getattr(st_out, nm).sum(axis=1) - 100.0) > 0.2))]
                    if _bad_rows:
                        st.warning(("Tổng hàng ma trận Markov lệch 100% quá 0,2%: " if is_vi else
                                    "Markov matrix row sums deviate from 100% by more than 0.2%: ") + ", ".join(_bad_rows))
                    st_full_csv = pd.concat([export_df.reset_index(drop=True), cdf.reset_index(drop=True), st_out.st_cell_df.reset_index(drop=True)], axis=1)
                    st.download_button(
                        f"Tải CSV Sai phân Không – Thời gian ({year_t0}_{yr}_spacetime_cells.csv)"
                        if is_vi else f"Download Space-Time First-Difference CSV ({year_t0}_{yr})",
                        st_full_csv.to_csv(index=False).encode("utf-8-sig"),
                        file_name=f"{region_id}_{year_t0}_{yr}_{size}m_spacetime_cells.csv",
                        mime="text/csv",
                        use_container_width=True,
                    )

    st.divider()
    st.markdown(f"#### {L['bridge_t']}", help=L["h_bridge_t"])
    st.caption(L["bridge_cap"])
    full = pd.concat([export_df.reset_index(drop=True), cdf.reset_index(drop=True)], axis=1)
    panel_row = pd.DataFrame([rm_full])
    slug = f"{region_id}_{yr}_{size}m"
    d1, d2, d3 = st.columns(3)
    d1.download_button(L["dl_cell"], full.to_csv(index=False).encode("utf-8-sig"),
                       file_name=f"{slug}_lisa_cells.csv", mime="text/csv", type="primary",
                       help=L["h_dl_cell"], use_container_width=True)
    d2.download_button(L["dl_panel"], panel_row.to_csv(index=False).encode("utf-8-sig"),
                       file_name=f"{slug}_panel_row.csv", mime="text/csv",
                       help=L["h_dl_panel"], use_container_width=True)
    if d3.button(L["add"], key="lisa_add_panel", help=L["h_add"], use_container_width=True):
        rows = st.session_state.setdefault("panel_rows", [])
        key = tuple(rm[c] for c in KEY_COLS)
        rows[:] = [r for r in rows if tuple(r[c] for c in KEY_COLS) != key] + [dict(rm_full)]
        st.toast(L["added"])

    rows = st.session_state.get("panel_rows", [])
    with st.container(border=True):
        if rows:
            pdf = pd.DataFrame(rows).sort_values(["iso3", "region_id", "year", "cell_size_m"])
            st.markdown(f"**{L['panel']}** ({len(pdf)})", help=L["h_panel_tbl"])
            st.dataframe(
                pdf, hide_index=True, use_container_width=True,
                column_config={
                    "iso3": _pin(st.column_config.TextColumn, label="iso3"),
                    "region_id": _pin(st.column_config.TextColumn, label="region_id"),
                    "year": st.column_config.NumberColumn("year", format="%d"),
                    "hh_area_share": st.column_config.ProgressColumn("hh_area_share", min_value=0, max_value=1, format="%.3f"),
                    "lit_area_share": st.column_config.ProgressColumn("lit_area_share", min_value=0, max_value=1, format="%.3f"),
                })
            st.download_button(L["dl_panel"] + L["dl_all"], pdf.to_csv(index=False).encode("utf-8-sig"),
                               file_name="ntl_lisa_panel.csv", mime="text/csv", key="lisa_dl_all",
                               help=L["h_dl_panel"])
        else:
            st.markdown(f"**{L['panel']}**", help=L["h_panel_tbl"])
            st.caption(L["panel_empty"])
    return out
