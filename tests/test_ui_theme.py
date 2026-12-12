from __future__ import annotations

import re

import numpy as np

from ntl.ui_theme import light_signature


def test_small_regular_light_signature_does_not_scatter_cells():
    x, y = np.meshgrid(np.arange(7) * 500.0, np.arange(5) * 500.0)
    values = np.arange(1, 36, dtype=float)

    html = light_signature(x.ravel(), y.ravel(), values)

    assert 'style="--c:7"' in html
    assert len(re.findall(r"<i\b", html)) == 35
    assert 'class="e"' not in html


def test_light_signature_keeps_empty_cells_inside_irregular_boundary():
    x = np.array([0.0, 500.0, 0.0])
    y = np.array([500.0, 500.0, 0.0])
    values = np.array([1.0, 2.0, 3.0])

    html = light_signature(x, y, values)

    assert 'style="--c:2"' in html
    assert len(re.findall(r"<i\b", html)) == 4
    assert html.count('class="e"') == 1


def test_metric_label_css_disables_truncation():
    from pathlib import Path
    theme_src = (Path(__file__).resolve().parents[1] / "ntl" / "ui_theme.py").read_text(encoding="utf-8")
    assert "white-space:normal" in theme_src
    assert "text-overflow:clip" in theme_src


def test_lisa_ui_intro_has_no_raw_markdown_and_map_has_bounds_guard():
    from pathlib import Path
    lisa_src = (Path(__file__).resolve().parents[1] / "ntl" / "lisa_ui.py").read_text(encoding="utf-8")
    assert "**light hot/cold spots**" not in lisa_src
    assert "<strong>light hot/cold spots</strong>" in lisa_src
    assert "class _FitLisaBounds" in lisa_src
    assert "ResizeObserver" in lisa_src
    assert "Number.isFinite(c0.lat)" in lisa_src

