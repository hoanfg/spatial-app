import html as html_lib
import inspect  # noqa: F401
import gettext
import json
import math
import os
import re
import unicodedata
from datetime import datetime, timezone
from time import perf_counter

import altair as alt
import branca.colormap as cm
import ee
import folium
import geopandas as gpd
import numpy as np
from ntl.zonal import read_valid_band, zonal_mean_multiband, zonal_stat
from ntl.semantics import (
    QUALITY_BANDS, annual_image_with_quality, cell_quality, finalize_quality_frame, quality_raster_schema,
)
from ntl.scientific_validity import utm_applicability_screen
from ntl.ee_extra import download_tiled_geotiff, tile_bboxes
from ntl.performance import PerformanceRecorder, measured_call, render_performance_panel
import pandas as pd
import shapely
import streamlit as st
from branca.element import MacroElement
from folium.plugins import Fullscreen, MiniMap, MousePosition
from jinja2 import Template
from streamlit_folium import st_folium

from ntl.data_quality import PIPELINE_PROVENANCE, cell_report, raster_report
from ntl.formatting import fmt_p
from ntl.ntl_distribution import gini, hist_share_df, lorenz_df, radial_df, ranksize_df

try:
    import pycountry
except Exception:  # pragma: no cover
    pycountry = None

st.set_page_config(page_title="NTL Spatial econometrics", page_icon=None, layout="wide", initial_sidebar_state="collapsed")

MAINTENANCE_MODE = False

if MAINTENANCE_MODE:
    st.markdown(
"""
<div style="max-width: 720px; margin: 40px auto; padding: 30px; background: rgba(255,255,255,0.03); border: 1px solid rgba(255,255,255,0.1); border-radius: 16px; font-family: -apple-system, BlinkMacSystemFont, sans-serif;">
<div style="display: flex; align-items: center; gap: 12px; margin-bottom: 15px;">
<div>
<h2 style="margin: 0; font-size: 1.6rem; color: #fff;">Spatial Econometrics Platform</h2>
<span style="font-size: 0.85rem; color: #aab0bb;">Nighttime Lights (NTL) Analytical Engine</span>
</div>
</div>
<div style="display: inline-block; background: rgba(0, 229, 255, 0.1); border: 1px solid rgba(0, 229, 255, 0.4); color: #00e5ff; padding: 4px 12px; border-radius: 20px; font-size: 0.8rem; font-weight: 600; margin-bottom: 20px;">
● ACTIVE R&D / METHODOLOGY REFACTORING
</div>
<p style="color: #cbd5e1; line-height: 1.6; font-size: 0.95rem;">
The interactive extractor is temporarily paused while we restructure the core econometric framework (upgrading spatial contiguity matrix standards, controlling for MAUP bias, and refining local spatial panel estimators).
</p>
<div style="margin: 25px 0; padding: 16px; background: rgba(0,0,0,0.25); border-radius: 10px; border-left: 3px solid #ffb703;">
<div style="font-size: 0.85rem; font-weight: 700; color: #ffd166; margin-bottom: 8px;">CURRENT MILESTONES:</div>
<div style="font-size: 0.85rem; color: #94a3b8; line-height: 1.8;">
 <b>Phase 1:</b> VIIRS Nighttime Lights Cloud-to-Local Extraction (~463m)<br>
 <b>Phase 2:</b> Spatial Weights & Econometric Methodology Upgrade (Current focus)<br>
 <b>Phase 3:</b> Public UI Relaunch & Empirical Documentation (Post-Exam / Late 2026)
</div>
</div>
<p style="font-size: 0.85rem; color: #64748b; margin-bottom: 25px;">
Hệ thống đang tạm ngừng giao diện để hoàn thiện phương pháp luận kinh tế lượng không gian. Dự án vẫn được bảo trì và phát triển tích cực trong khuôn khổ nghiên cứu học thuật.
</p>
<div style="display: flex; gap: 12px; flex-wrap: wrap;">
<a href="https://github.com/hoanfg/spatial-app" target="_blank" style="text-decoration: none; background: #238636; color: #fff; padding: 8px 18px; border-radius: 6px; font-size: 0.85rem; font-weight: 600;">
 Follow on GitHub (Get Notified)
</a>
<a href="https://github.com/hoanfg/spatial-app/issues" target="_blank" style="text-decoration: none; background: rgba(255,255,255,0.08); color: #cbd5e1; padding: 8px 18px; border-radius: 6px; font-size: 0.85rem; font-weight: 500;">
 Open an Issue / Inquiry
</a>
</div>
</div>
""",
        unsafe_allow_html=True,
    )
    st.stop()

DATA_ROOT = os.environ.get("NTL_DATA_ROOT", "data")
GEE_DATASET = "NOAA/VIIRS/DNB/MONTHLY_V1/VCMSLCFG"
GEE_SCALE_M = 463.83          # Native VIIRS resolution, approximately 15 arc-seconds
MAX_CELLS = 150_000           # Server-side grid-cell limit
RENDER_CAP = 30_000           # Browser rendering limit
MORAN_MIN_CELLS = 30
MORAN_PERMS = 199
YEARS = list(range(2014, 2026))

TILE_DARK = "https://server.arcgisonline.com/ArcGIS/rest/services/Canvas/World_Dark_Gray_Base/MapServer/tile/{z}/{y}/{x}"
TILE_SAT = "https://server.arcgisonline.com/ArcGIS/rest/services/World_Imagery/MapServer/tile/{z}/{y}/{x}"
TILE_LIGHT = "https://server.arcgisonline.com/ArcGIS/rest/services/Canvas/World_Light_Gray_Base/MapServer/tile/{z}/{y}/{x}"
TILE_STREET = "https://server.arcgisonline.com/ArcGIS/rest/services/World_Street_Map/MapServer/tile/{z}/{y}/{x}"

# Descriptive radiance-band thresholds (nW/cm²/sr), not economic classifications
THRESHOLDS = [40, 15, 5]  # >=40, >=15, >=5, >0, ==0

# Radiance bands run from brightest (0) to unlit (4); local ranks run from top (0) to unlit (3)
CLASS_COLORS = ["#ffffff", "#ffe14d", "#ff9f1a", "#b34700", "#3d3d46"]
CLASS_TEXT_COLORS = ["#111111", "#111111", "#111111", "#ffffff", "#ffffff"]
LOCAL_COLORS = ["#ffb703", "#6c7a89", "#2b6cb0", "#2a2a33"]


# Display names
COUNTRY_NAMES = {
    "VNM": ("Việt Nam", "Vietnam"), "THA": ("Thái Lan", "Thailand"), "LAO": ("Lào", "Laos"),
    "KHM": ("Campuchia", "Cambodia"), "MMR": ("Myanmar", "Myanmar"), "MYS": ("Malaysia", "Malaysia"),
    "SGP": ("Singapore", "Singapore"), "IDN": ("Indonesia", "Indonesia"), "PHL": ("Philippines", "Philippines"),
    "BRN": ("Brunei", "Brunei"), "TLS": ("Đông Timor", "Timor-Leste"),
    "CHN": ("Trung Quốc", "China"), "TWN": ("Đài Loan", "Taiwan"), "HKG": ("Hồng Kông", "Hong Kong"),
    "MAC": ("Ma Cao", "Macau"), "JPN": ("Nhật Bản", "Japan"), "KOR": ("Hàn Quốc", "South Korea"),
    "PRK": ("Triều Tiên", "North Korea"), "MNG": ("Mông Cổ", "Mongolia"),
    "IND": ("Ấn Độ", "India"), "PAK": ("Pakistan", "Pakistan"), "BGD": ("Bangladesh", "Bangladesh"),
    "LKA": ("Sri Lanka", "Sri Lanka"), "NPL": ("Nepal", "Nepal"), "BTN": ("Bhutan", "Bhutan"),
    "MDV": ("Maldives", "Maldives"), "AFG": ("Afghanistan", "Afghanistan"),
    "KAZ": ("Kazakhstan", "Kazakhstan"), "UZB": ("Uzbekistan", "Uzbekistan"),
    "AUS": ("Úc", "Australia"), "NZL": ("New Zealand", "New Zealand"),
    "USA": ("Hoa Kỳ", "United States"), "CAN": ("Canada", "Canada"), "MEX": ("Mexico", "Mexico"),
    "BRA": ("Brazil", "Brazil"), "ARG": ("Argentina", "Argentina"), "CHL": ("Chile", "Chile"),
    "COL": ("Colombia", "Colombia"), "PER": ("Peru", "Peru"), "VEN": ("Venezuela", "Venezuela"),
    "CUB": ("Cuba", "Cuba"), "SRB": ("Serbia", "Serbia"), "BLR": ("Belarus", "Belarus"), "SVK": ("Slovakia", "Slovakia"),
    "GBR": ("Vương quốc Anh", "United Kingdom"), "IRL": ("Ireland", "Ireland"), "FRA": ("Pháp", "France"),
    "DEU": ("Đức", "Germany"), "ITA": ("Ý", "Italy"), "ESP": ("Tây Ban Nha", "Spain"),
    "PRT": ("Bồ Đào Nha", "Portugal"), "NLD": ("Hà Lan", "Netherlands"), "BEL": ("Bỉ", "Belgium"),
    "CHE": ("Thụy Sĩ", "Switzerland"), "AUT": ("Áo", "Austria"), "POL": ("Ba Lan", "Poland"),
    "CZE": ("Cộng hòa Séc", "Czechia"), "HUN": ("Hungary", "Hungary"), "ROU": ("Romania", "Romania"),
    "BGR": ("Bulgaria", "Bulgaria"), "GRC": ("Hy Lạp", "Greece"), "TUR": ("Thổ Nhĩ Kỳ", "Türkiye"),
    "RUS": ("Nga", "Russia"), "UKR": ("Ukraine", "Ukraine"), "SWE": ("Thụy Điển", "Sweden"),
    "NOR": ("Na Uy", "Norway"), "DNK": ("Đan Mạch", "Denmark"), "FIN": ("Phần Lan", "Finland"),
    "ISL": ("Iceland", "Iceland"), "HRV": ("Croatia", "Croatia"), "LUX": ("Luxembourg", "Luxembourg"),
    "SAU": ("Ả Rập Xê Út", "Saudi Arabia"), "ARE": ("Các Tiểu vương quốc Ả Rập Thống nhất", "United Arab Emirates"),
    "QAT": ("Qatar", "Qatar"), "ISR": ("Israel", "Israel"), "IRN": ("Iran", "Iran"), "IRQ": ("Iraq", "Iraq"),
    "EGY": ("Ai Cập", "Egypt"), "ZAF": ("Nam Phi", "South Africa"), "NGA": ("Nigeria", "Nigeria"),
    "KEN": ("Kenya", "Kenya"), "ETH": ("Ethiopia", "Ethiopia"), "MAR": ("Ma Rốc", "Morocco"),
    "DZA": ("Algeria", "Algeria"), "GHA": ("Ghana", "Ghana"), "TZA": ("Tanzania", "Tanzania"),
}
CHINA_PROVINCES = {
    "Anhui": "An Huy", "Beijing": "Bắc Kinh", "Chongqing": "Trùng Khánh", "Fujian": "Phúc Kiến", "Gansu": "Cam Túc",
    "Guangdong": "Quảng Đông", "Guangxi": "Quảng Tây", "Guangxi Zhuang": "Quảng Tây", "Guizhou": "Quý Châu",
    "Hainan": "Hải Nam", "Hebei": "Hà Bắc", "Heilongjiang": "Hắc Long Giang", "Henan": "Hà Nam", "Hubei": "Hồ Bắc",
    "Hunan": "Hồ Nam", "Jiangsu": "Giang Tô", "Jiangxi": "Giang Tây", "Jilin": "Cát Lâm", "Liaoning": "Liêu Ninh",
    "Nei Mongol": "Nội Mông", "Inner Mongolia": "Nội Mông", "Ningxia": "Ninh Hạ", "Ningxia Hui": "Ninh Hạ",
    "Qinghai": "Thanh Hải", "Shaanxi": "Thiểm Tây", "Shandong": "Sơn Đông", "Shanghai": "Thượng Hải",
    "Shanxi": "Sơn Tây", "Sichuan": "Tứ Xuyên", "Tianjin": "Thiên Tân", "Xinjiang": "Tân Cương",
    "Xinjiang Uygur": "Tân Cương", "Xizang": "Tây Tạng", "Tibet": "Tây Tạng", "Yunnan": "Vân Nam",
    "Zhejiang": "Chiết Giang", "Hong Kong": "Hồng Kông", "Macao": "Ma Cao", "Macau": "Ma Cao", "Taiwan": "Đài Loan",
}

@st.cache_data(show_spinner=False)
def load_china_districts():

    dict_path = os.path.join(DATA_ROOT, "china_districts_hanzi.json")
    try:
        with open(dict_path, "r", encoding="utf-8") as f:
            raw = json.load(f)
    except FileNotFoundError:
        raw = {}
    folded = {}
    for k, v in raw.items():
        s = unicodedata.normalize("NFD", str(k))
        s = "".join(c for c in s if unicodedata.category(c) != "Mn")
        fk = s.replace("đ", "d").replace("Đ", "D").casefold().strip()
        folded[fk] = v
    return raw, folded


CHINA_DISTRICTS, CHINA_DISTRICTS_FOLD = load_china_districts()

COUNTY_SUFFIXES = {
    "district", "county", "town", "city", "municipality", "urban", "rural",
    "ward", "commune", "subdistrict", "borough", "prefecture", "regency",
    "authority", "unitary", "metropolitan", "independent", "autonomous",
    "banner", "league", "parish", "division", "department", "council", "area",
}


def _nfc(s):

    return unicodedata.normalize("NFC", str(s))


def _fold(s):

    s = unicodedata.normalize("NFD", str(s))
    s = "".join(c for c in s if unicodedata.category(c) != "Mn")
    return s.replace("đ", "d").replace("Đ", "D").casefold()


def _natkey(s):
    parts = re.split(r"(\d+)", _fold(s))
    return [int(p) if i % 2 else p for i, p in enumerate(parts)]


def iso3_of(folder):
    m = re.match(r"^([A-Za-z]{3})(?=[_\W]|$)", folder)
    return m.group(1).upper() if m else None


def _is_valid_iso(iso):
    if not iso:
        return False
    if iso in COUNTRY_NAMES:
        return True
    if pycountry is not None:
        try:
            return pycountry.countries.get(alpha_3=iso) is not None
        except Exception:  # noqa: BLE001
            return False
    return False


def resolve_iso(folder, dataset=None):
    iso = iso3_of(folder)
    if _is_valid_iso(iso):
        return iso
    if dataset:
        m = re.match(r"^gadm\d*_([A-Za-z]{3})(?:_|$)", dataset, re.I)
        if m and _is_valid_iso(m.group(1).upper()):
            return m.group(1).upper()
    want = _fold(clean_state(folder))
    for code, (vi_name, en_name) in COUNTRY_NAMES.items():
        if want in (_fold(vi_name), _fold(en_name)):
            return code
    if pycountry is not None:
        try:
            return pycountry.countries.lookup(clean_state(folder)).alpha_3
        except Exception:  # noqa: BLE001
            pass
    return ""


@st.cache_data(show_spinner=False, ttl=30)
def _name_overrides(root):

    try:
        with open(os.path.join(root, "country_names.json"), encoding="utf-8") as fh:
            raw = json.load(fh)
    except Exception:  # noqa: BLE001
        return {}
    out = {}
    if isinstance(raw, dict):
        for k, v in raw.items():
            if isinstance(v, dict):
                out[str(k).upper()] = {lg: _nfc(v[lg]) for lg in ("vi", "en") if v.get(lg)}
    return out


def _pycountry_vi(c):

    try:
        t = gettext.translation("iso3166-1", pycountry.LOCALES_DIR, languages=["vi"])
        s = t.gettext(c.name)
        return s if s and s != c.name else None
    except Exception:  # noqa: BLE001
        return None


def country_name(info, lang="vi"):

    iso, folder = info.get("iso3", ""), info.get("folder", "")
    ov = _name_overrides(DATA_ROOT)
    for k in (iso, str(folder).upper()):
        if k and lang in ov.get(k, {}):
            return ov[k][lang]
    if iso in COUNTRY_NAMES:
        return COUNTRY_NAMES[iso][0 if lang == "vi" else 1]
    if iso and pycountry is not None:
        try:
            c = pycountry.countries.get(alpha_3=iso)
            if c:
                en = getattr(c, "common_name", None) or c.name
                return (_pycountry_vi(c) or en) if lang == "vi" else en
        except Exception:  # noqa: BLE001
            pass
    return clean_state(folder) if folder else iso


def country_label(key, lang="vi"):
    info = COUNTRIES.get(key) or {"folder": str(key).split("/")[-1], "iso3": ""}
    return country_name(info, lang)


def _split_camel(s):
    out = []
    for i, ch in enumerate(s):
        if i and ch.isupper() and s[i - 1].islower():
            out.append(" ")
        out.append(ch)
    return "".join(out)


def clean_county(name, iso="", lang="vi"):

    if iso != "CHN" or lang != "vi" or not CHINA_DISTRICTS:
        return name


    suffix_paren = ""
    base_name = str(name).strip()
    m_paren = re.match(r"^(.+?)\s*(\([^)]+\))$", base_name)
    if m_paren:
        base_name, suffix_paren = m_paren.group(1).strip(), " " + m_paren.group(2)

    if base_name in CHINA_DISTRICTS:
        return CHINA_DISTRICTS[base_name] + suffix_paren

    cleaned_stem = re.sub(
        r"\s+(City|District|County|Prefecture|Autonomous County|Autonomous Prefecture|Banner|Autonomous Banner)$",
        "",
        base_name,
        flags=re.IGNORECASE,
    ).strip()
    if cleaned_stem in CHINA_DISTRICTS:
        return CHINA_DISTRICTS[cleaned_stem] + suffix_paren

    hit = CHINA_DISTRICTS_FOLD.get(_fold(cleaned_stem))
    if hit:
        return hit + suffix_paren

    return name


def clean_state(folder, iso="", lang="vi"):
    """
    Chuẩn hóa tên tỉnh / địa khu:
    - Tách CamelCase trên từng thành phần ngăn cách bởi dấu '_'.
    - Với Trung Quốc (iso='CHN'): tách Tỉnh (NAME_1) và Địa khu (NAME_2) từ cấu trúc 'Zhejiang_Jinhua'.
    """
    tokens = [_split_camel(t) for t in _nfc(folder).replace("_", " ").split() if t]
    clean = re.sub(r"\s+", " ", " ".join(tokens)).strip()

    if iso == "CHN":
        words = clean.split()
        for k in range(min(3, len(words)), 0, -1):
            prov_en = " ".join(words[:k])
            if prov_en in CHINA_PROVINCES:
                prov_vi = CHINA_PROVINCES[prov_en]
                pref_en = " ".join(words[k:]).strip()
                if not pref_en:
                    return prov_vi if lang == "vi" else prov_en
                if lang == "vi":
                    pref_vi = clean_county(pref_en, iso="CHN", lang="vi")
                    return f"{prov_vi} · {pref_vi}"
                return f"{prov_en} · {pref_en}"

    return clean


def split_county(stem, state_name):

    tokens = [t for tok in _nfc(stem).replace("_", " ").split() for t in _split_camel(tok).split()]
    if tokens and len(tokens[0]) == 3 and tokens[0].isalpha() and tokens[0].isupper():
        tokens = tokens[1:]
    st_tokens = state_name.split()
    n = len(st_tokens)
    if n and len(tokens) > n and [_fold(t) for t in tokens[:n]] == [_fold(t) for t in st_tokens]:
        tokens = tokens[n:]
    removed = []
    while len(tokens) > 1 and _fold(tokens[-1]) in COUNTY_SUFFIXES:
        if _fold(tokens[-1]) == "city" and len(tokens) >= 2 and _fold(tokens[-2]) == "of":
            break
        removed.insert(0, tokens.pop())
    name = " ".join(tokens) if tokens else _nfc(stem).replace("_", " ")
    return name, " ".join(removed)


def subdirs(path):
    if not os.path.isdir(path):
        return []
    return sorted(
        (d for d in os.listdir(path)
         if not d.startswith((".", "__")) and os.path.isdir(os.path.join(path, d))),
        key=_natkey,
    )


def _dir_has_geojson(p):
    try:
        return any(f.lower().endswith(".geojson") for f in os.listdir(p))
    except OSError:
        return False


def _is_country_dir(p):

    return any(_dir_has_geojson(os.path.join(p, s)) for s in subdirs(p))


@st.cache_data(show_spinner=False, ttl=30)
def discover_countries(root):
    out = {}

    def add(path, dataset):
        folder = os.path.basename(path)
        key = "/".join(x for x in (dataset, folder) if x)
        out[key] = {"key": key, "path": path, "folder": folder, "dataset": dataset or "",
                    "iso3": resolve_iso(folder, dataset)}

    for d in subdirs(root):
        p = os.path.join(root, d)
        if _is_country_dir(p):
            add(p, None)
        else:
            for c in subdirs(p):
                cp = os.path.join(p, c)
                if _is_country_dir(cp):
                    add(cp, d)
    return out


COUNTRIES = discover_countries(DATA_ROOT)


@st.cache_data(show_spinner=False, ttl=30)
def list_counties(country_path, state):
    p = os.path.join(country_path, state)
    if not os.path.isdir(p):
        return {}
    state_name = clean_state(state)
    ext = ".geojson"
    base = []
    for f in os.listdir(p):
        if f.lower().endswith(ext):
            stem = f[: -len(ext)]
            name, removed = split_county(stem, state_name)
            base.append((f, stem, name, removed))
    counts = {}
    for _, _, name, _ in base:
        counts[_fold(name)] = counts.get(_fold(name), 0) + 1
    out = {}
    for f, stem, name, removed in base:
        label = name
        if counts[_fold(name)] > 1:
            label = f"{name} ({removed})" if removed else f"{name} ({_nfc(stem).replace('_', ' ')})"
        while label in out.values():
            label += " ·"
        out[f] = label
    return dict(sorted(out.items(), key=lambda kv: _natkey(kv[1])))







_PLACE_ALIASES_TXT = """
Roma = Rome, Rô-ma, La Mã
Milano = Milan, Mi-lan
Torino = Turin
Firenze = Florence
Napoli = Naples
Venezia = Venice
Genova = Genoa
Padova = Padua
Mantova = Mantua
Lombardia = Lombardy
Toscana = Tuscany
Piemonte = Piedmont
Sicilia = Sicily
Sardegna = Sardinia
Puglia = Apulia
Paris = Pa-ri, Ba Lê
Bretagne = Brittany
Normandie = Normandy
Bourgogne = Burgundy
Île-de-France = Ile de France, Vùng Paris
München = Munich, Munchen, Mu-ních
Köln = Cologne, Koln
Nürnberg = Nuremberg
Hannover = Hanover
Bayern = Bavaria
Sachsen = Saxony
Niedersachsen = Lower Saxony
Nordrhein-Westfalen = North Rhine-Westphalia
Rheinland-Pfalz = Rhineland-Palatinate
Hessen = Hesse
Thüringen = Thuringia
Berlin = Béc-lin, Bá Linh
Wien = Vienna, Viên
Steiermark = Styria
Kärnten = Carinthia
Tirol = Tyrol
Niederösterreich = Lower Austria
Oberösterreich = Upper Austria
Sevilla = Seville
Zaragoza = Saragossa
Cataluña = Catalonia, Catalunya
Andalucía = Andalusia
Lisboa = Lisbon, Lít-bon
Madrid = Ma-đrít
Den Haag = The Hague, s-Gravenhage
Zuid-Holland = South Holland
Noord-Holland = North Holland
Amsterdam = Am-xtéc-đam
Bruxelles = Brussels, Brussel, Bruy-xen
Antwerpen = Antwerp
Gent = Ghent
Brugge = Bruges
Liège = Liege, Luik
Genève = Geneva, Geneve
Zürich = Zurich
Bern = Berne
Basel = Basle
Praha = Prague, Pra-ha
Plzeň = Pilsen, Plzen
Warszawa = Warsaw, Vác-sa-va
Kraków = Krakow, Cracow
Gdańsk = Danzig, Gdansk
Wrocław = Breslau, Wroclaw
Poznań = Posen
București = Bucharest, Bucuresti
Athína = Athens, Athina, A-ten
Thessaloníki = Thessaloniki, Salonica
Moskva = Moscow, Mát-xcơ-va, Mạc Tư Khoa
Sankt-Peterburg = Saint Petersburg, St Petersburg
Kyiv = Kiev
Odesa = Odessa
Kharkiv = Kharkov
Lviv = Lvov
İstanbul = Istanbul
København = Copenhagen
Göteborg = Gothenburg, Goteborg
London = Luân Đôn
Hà Nội = Hanoi
Hồ Chí Minh = Ho Chi Minh City, Saigon, Sài Gòn, TPHCM
Bangkok = Krung Thep, Băng Cốc
Beijing = Peking, Bắc Kinh
Shanghai = Thượng Hải
Guangzhou = Canton, Quảng Châu
Shenzhen = Thâm Quyến
Chengdu = Thành Đô
Chongqing = Trùng Khánh
Wuhan = Vũ Hán
Xi'an = Xian, Tây An
Nanjing = Nanking, Nam Kinh
Hangzhou = Hàng Châu
Tianjin = Thiên Tân
Hong Kong = Hồng Kông
Tokyo = Tōkyō, Đông Kinh
Seoul = Sơ-un
"""


def _load_place_aliases(root):

    pairs = {}
    for line in _PLACE_ALIASES_TXT.splitlines():
        if "=" in line:
            k, v = line.split("=", 1)
            pairs.setdefault(k.strip(), []).extend(x.strip() for x in v.split(",") if x.strip())
    try:
        with open(os.path.join(root, "place_aliases.json"), encoding="utf-8") as fh:
            extra = json.load(fh)
        if isinstance(extra, dict):
            for k, v in extra.items():
                pairs.setdefault(str(k).strip(), []).extend(str(x).strip() for x in (v if isinstance(v, list) else [v]) if str(x).strip())
    except Exception:  # noqa: BLE001
        pass
    out = {}
    for k, alts in pairs.items():
        fk = _fold(k).replace("-", " ").strip()
        txt = " ".join(f"{_fold(a)} {_fold(a).replace('-', ' ')}" for a in alts)
        out[fk] = (out.get(fk, "") + " " + txt).strip()
    return out


def _alias_text(names_fold, aliases):

    w = names_fold.replace("-", " ").split()
    found = []
    for n in range(1, 5):
        for i in range(len(w) - n + 1):
            hit = aliases.get(" ".join(w[i:i + n]))
            if hit:
                found.append(hit)
    return " ".join(found)


@st.cache_resource(show_spinner=False, ttl=3600)
def locality_index(root):

    recs = []
    aliases = _load_place_aliases(root)
    for ckey, info in COUNTRIES.items():
        iso, cpath = info["iso3"], info["path"]
        c_fold = _fold(f"{country_name(info, 'vi')} {country_name(info, 'en')} {iso} {info.get('folder', '')}")
        for sf in subdirs(cpath):
            if not _dir_has_geojson(os.path.join(cpath, sf)):
                continue
            s_fold = _fold(f"{clean_state(sf, iso, 'vi')} {clean_state(sf, iso, 'en')} {sf.replace('_', ' ')}")
            s_fold = f"{s_fold} {_alias_text(s_fold, aliases)}".strip()
            recs.append((ckey, sf, None, "", f"{s_fold} {c_fold}", s_fold))
            for cf, lab in list_counties(cpath, sf).items():
                nm = _fold(f"{lab} {clean_county(lab, iso, 'vi')} {clean_county(lab, iso, 'en')}")
                nm = f"{nm} {_alias_text(nm, aliases)}".strip()
                recs.append((ckey, sf, cf, lab, f"{nm} {s_fold} {c_fold}", nm))
    return recs


def _md_esc(t):
    return re.sub(r"([*_`\[\]])", r"\\\1", str(t))


def search_localities(query, lang="vi", limit=6, offset=0):

    toks = [t for t in _fold(query).split() if t]
    if not toks:
        return [], 0
    joined, first = " ".join(toks), toks[0]
    hits = []
    for rec in locality_index(DATA_ROOT):
        blob = rec[4]
        if not all(t in blob for t in toks):
            continue
        nm = rec[5]
        outside = sum(1 for t in toks if t not in nm)
        base = 0 if f" {joined} " in f" {nm} " else 1 if nm.startswith(first) else 2 if first in nm else 3
        hits.append((outside * 2 + base + (0.5 if rec[2] is None else 0), len(nm), rec))
    hits.sort(key=lambda h: (h[0], h[1]))
    out = []
    for _, _, (ckey, sf, cf, raw, _b, _n) in hits[offset:offset + limit]:
        iso = COUNTRIES[ckey]["iso3"]
        c_nm, s_nm = country_label(ckey, lang), clean_state(sf, iso=iso, lang=lang)
        if cf:
            name = clean_county(raw, iso=iso, lang=lang)
            label = (f"**{_md_esc(name)}** thuộc {_md_esc(s_nm)}, {_md_esc(c_nm)}" if lang == "vi"
                     else f"**{_md_esc(name)}** is in {_md_esc(s_nm)}, {_md_esc(c_nm)}")
        else:
            label = (f"**{_md_esc(s_nm)}** (tỉnh / vùng) thuộc {_md_esc(c_nm)}" if lang == "vi"
                     else f"**{_md_esc(s_nm)}** (province / region) in {_md_esc(c_nm)}")
        out.append({"label": label, "ckey": ckey, "state": sf, "cfile": cf})
    return out, len(hits)


def _loc_page_step(delta):
    st.session_state["loc_page"] = max(0, st.session_state.get("loc_page", 0) + delta)


def _pick_locality(ckey, state, cfile):
    st.session_state["_sel_country"] = ckey
    st.session_state["_sel_state"] = state
    st.session_state["_sel_county"] = cfile
    for lg in ("vi", "en"):
        st.session_state[f"sb_opt_country::{lg}"] = ckey
        st.session_state[f"sb_opt_state::{lg}::{ckey}"] = state
        ck = f"sb_opt_county::{lg}::{ckey}::{state}"
        if cfile:
            st.session_state[ck] = cfile
        else:
            st.session_state.pop(ck, None)
    st.session_state["loc_q"] = ""
    st.session_state["loc_page"] = 0


def slugify(s):
    return re.sub(r"[^A-Za-z0-9]+", "_", _fold(s)).strip("_") or "area"
# END NAMES



TEXT = {
    "vi": {
        "title": "Công cụ trích xuất ánh sáng ban đêm (NTL)",
        "subtitle": "Thiết kế cho kinh tế lượng không gian",
        "sb_spatial": "1. Tham số không gian",
        "country": "Quốc gia",
        "state": "Bang / Tỉnh / Thành phố",
        "county": "Quận / Hạt",
        "sb_analytic": "2. Tham số phân tích",
        "cell": "Độ phân giải lưới (mét)",
        "year": "Năm phân tích",
        "run": "Chạy phân tích",
        "no_data": "Không tìm thấy dữ liệu trong `{d}`. Hãy tạo cấu trúc: quốc gia/tỉnh/huyện.geojson.",
        "no_state": "Quốc gia này chưa có thư mục tỉnh/thành.",
        "no_county": "Tỉnh/thành này chưa có file .geojson.",
        "gee_fail": "Khởi tạo Google Earth Engine thất bại",
        "idle": "Chọn địa phương, độ phân giải, năm ở bảng điều khiển phía trên rồi bấm **Chạy phân tích**.",
        "st1": "Trạm 1/3 · Đang dựng lưới {s} m và cắt theo ranh giới...",
        "st2": "Trạm 2/3 · Đang tải ảnh vệ tinh VIIRS từ Google Earth Engine (có thể mất vài chục giây)...",
        "st2_tiles": "Trạm 2/3 · Đang tải VIIRS theo {n} mảnh dự kiến; mảnh quá lớn sẽ tự chia tiếp...",
        "st3": "Trạm 3/3 · Đang tính NTL trung bình theo tỷ lệ phủ điểm ảnh cho từng ô...",
        "st4": "Hoàn tất ",
        "ok1": "Đã tạo {n:,} ô lưới ({s}m), UTM EPSG:{e}.",
        "ok2": "Đã tải raster NTL năm {y}.",
        "ok3": "Hoàn tất trích xuất thống kê vùng.",
        "err_cells": "Lưới có ~{n:,} ô, vượt trần {m:,}. Hãy chọn độ phân giải thô hơn hoặc địa phương nhỏ hơn.",
        "err_empty": "Không có ảnh VIIRS nào cho khu vực/năm {y}.",
        "err_http": "Tải raster thất bại (HTTP {c}) sau khi tự chia mảnh. Hãy thử lại; nếu lỗi lặp lại, chọn vùng nhỏ hơn.",
        "err_stage": "Lỗi tại {s}",
        "m_cells": "Số ô lưới",
        "m_mean": "NTL trung bình",
        "m_max": "NTL cao nhất",
        "m_sol": "Tổng ánh sáng (SOL)",
        "m_area": "Tổng diện tích",
        "m_lit": "Ô có ánh sáng",
        "tab_map": "Bản đồ",
        "tab_data": "Dữ liệu",
        "tab_guide": "Hướng dẫn đọc",
        "caption": "Cường độ ánh sáng ban đêm ({y}) - nW/cm²/sr",

        "color_mode": "Chế độ màu",
        "color_names": {"ntl": "Cường độ NTL", "class": "Khoảng cường độ NTL", "local": "Vị thế nội bộ"},
        "scale": "Thang màu (chế độ NTL)",
        "scale_names": {"linear": "Tuyến tính", "sqrt": "Căn bậc hai", "log": "Logarit"},
        "opacity": "Độ đậm ô lưới",
        "hide0": "Ẩn ô không sáng",
        "hl": "Viền Top 10",
        "borders": "Viền ô lưới",
        "mask": "Làm tối ngoài ranh giới",
        "tile_dark": "Nền tối",
        "tile_sat": "Vệ tinh",
        "tile_light": "Nền sáng",
        "tile_street": "Đường phố",
        "layer_grid": "Lưới NTL",
        "layer_bound": "Ranh giới",
        "layer_top": "Top 10 điểm sáng",
        "layer_mask": "Vùng ngoài ranh giới",
        "render_cap": "Địa phương có {n:,} ô; bản đồ chỉ vẽ {c:,} ô sáng nhất để trình duyệt chạy mượt.",
        "legend_class": "Nhóm cường độ NTL",
        "legend_local": "Vị thế nội bộ (Local)",
        "p_mean": "TB",
        "p_max": "Cao nhất",
        "p_lit": "Ô sáng",

        "tt": {"cell": "Ô", "area": "Diện tích đo lường", "ratio": "So với TB địa phương",
               "rank": "Thứ hạng sáng", "pct": "Phân vị", "share": "Tỷ trọng tổng ánh sáng",
               "z": "Độ lệch chuẩn (z)", "sol": "Tổng ánh sáng ô (SOL)", "xy": "Tâm ô (lat, lon)",
               "econ": "Nhóm cường độ NTL (toàn cục)", "local": "Vị thế nội bộ (Local)"},
        "short": ["Rất sáng", "Sáng cao", "Sáng vừa", "Sáng thấp", "Không sáng"],
        "dev": ["NTL ≥ 40 (rất sáng)", "15 ≤ NTL < 40 (sáng cao)",
                "5 ≤ NTL < 15 (sáng vừa)", "0 < NTL < 5 (sáng thấp)",
                "NTL = 0 (không sáng hoặc thiếu quan sát, xem dq_)"],

        "rank": ["Top 25% NTL của địa phương", "Nhóm NTL trung gian",
                 "Bottom 25% NTL của địa phương", "Không có tín hiệu NTL dương"],

        "sec_take": "Nhận định nhanh",
        "take": [
            " **Điểm sáng nhất:** ô **#{gid}** (lat {lat:.4f}, lon {lon:.4f}) có NTL = **{mx:.2f}**, "
            "gấp **{ratio:.1f}×** mức trung bình (theo diện tích) của địa phương.",
            " **Độ tập trung:** 10% ô sáng nhất chứa **{top10:.1f}%** tổng ánh sáng; Gini = **{gini:.2f}**, {gdesc}.",
            " **Không gian tối:** {lit:.0f}% số ô có ánh sáng; {dark:.1f}% diện tích không có tín hiệu NTL.",
            " **Tự tương quan không gian:** Moran's I = **{mi:.3f}** ({mp}), {mdesc}.",
            " **Chất lượng mẫu:** {border:,}/{n:,} ô là ô biên (bị cắt theo ranh giới), nên dùng `area_km2` làm "
            "trọng số hoặc lọc bằng `is_border_cell`.",
        ],
        "gdesc": ["ánh sáng phân bố khá đồng đều", "mức tập trung vừa phải", "ánh sáng tập trung rất cao vào vài ô lõi"],
        "mdesc": ["ánh sáng có tự tương quan không gian dương trong phép kiểm này; cần chẩn đoán riêng trước khi chọn mô hình",
                  "chưa thấy cụm không gian có ý nghĩa thống kê",
                  "có dấu hiệu phân bố xen kẽ (tự tương quan âm) có ý nghĩa thống kê"],
        "sec_overview": "Thông tin chung",
        "sec_stats": "Thống kê phân bố ánh sáng",
        "sec_spatial": "Tự tương quan không gian (Moran's I)",
        "mi_I": "Moran's I",
        "mi_E": "Kỳ vọng E[I]",
        "mi_p": "p-value (hoán vị)",
        "mi_k": "Láng giềng TB (queen)",
        "mi_note": "Trọng số kề nhau kiểu Queen (8 hướng) trên lưới đều, kiểm định giả thuyết bằng {k} hoán vị ngẫu nhiên. "
                   "I > 0: ô sáng nằm cạnh ô sáng (cụm); I ≈ 0: ngẫu nhiên; I < 0: xen kẽ.",
        "mi_na": f"Chưa đủ dữ liệu để tính Moran's I (cần ≥ {MORAN_MIN_CELLS} ô và NTL có biến thiên).",
        "sec_class": "Cơ cấu theo khoảng cường độ NTL",
        "sec_hist": "Phân bố số ô theo cường độ NTL",
        "sec_top": "Top 10 ô sáng nhất",
        "sec_full": "Xem bảng đầy đủ (tối đa 5.000 dòng sáng nhất)",
        "sec_meta": "Phương pháp & siêu dữ liệu",
        "sec_dict": "Từ điển dữ liệu (các cột trong CSV)",
        "sec_dl": "Tải dữ liệu",
        "ov_cols": ["Chỉ tiêu", "Giá trị"],
        "ov_rows": ["Địa phương", "Mã quốc gia (ISO3)", "Năm / Độ phân giải lưới", "Số ô lưới (ô đủ / ô biên)",
                    "Tổng diện tích", "Tâm địa phương (lat, lon)", "Hệ tọa độ lưới", "Thời điểm xử lý"],
        "stat_cols": ["Chỉ số", "Giá trị"],
        "stat_rows": ["Trung bình (theo diện tích)", "Trung bình (đơn giản)", "Trung vị", "Độ lệch chuẩn",
                      "Hệ số biến thiên (CV)", "Độ lệch phân phối (skewness)",
                      "Nhỏ nhất", "P25", "P75", "P90", "P99", "Lớn nhất",
                      "Hệ số Gini (bất bình đẳng ánh sáng)", "Tỷ lệ ô có ánh sáng",
                      "Tỷ trọng SOL của 10% ô sáng nhất"],
        "cls_cols": ["Nhóm", "Ngưỡng NTL", "Số ô", "% ô", "% diện tích", "% tổng ánh sáng"],
        "dict_cols": ["Cột", "Ý nghĩa"],
        "hist_x": "Khoảng NTL (nW/cm²/sr)",
        "hist_y": "Số ô",
        "hist_bins": ["0 (không sáng)", "0-1", "1-2", "2-5", "5-10", "10-15", "15-25", "25-40", "40-80", "80+"],
        "meta_cols": ["Mục", "Mô tả"],
        "meta_rows": ["Nguồn ảnh", "Chỉ số (band)", "Cách tổng hợp", "Độ phân giải gốc", "Lưới phân tích",
                      "Hệ tọa độ lưới", "Điểm ảnh VIIRS mỗi ô", "Ranh giới hành chính", "Phương pháp zonal"],
        "meta_vals": [
            "NOAA VIIRS DNB hàng tháng, hiệu chỉnh ánh sáng tạp (`{ds}`)",
            "`avg_rad` (bức xạ trung bình, nW/cm²/sr)",
            "Trung vị các ảnh tháng (đã lọc mây cf_cvg > 0) của năm {y}; giá trị rỗng/âm = 0",
            "~463 m (15 arc-giây)",
            "{s} × {s} m, căn theo bội số {s} m trong hệ UTM",
            "EPSG:{e} (UTM)",
            "~{px} điểm ảnh/ô",
            "GADM 4.1",
            "`exactextract`: trung bình có trọng số theo tỷ lệ phủ điểm ảnh",
        ],
        "quality_warn": "Lưới {s} m xấp xỉ 1-2 điểm ảnh VIIRS (~{px}/ô): các ô liền kề không độc lập về mặt thông tin. "
                        "Với hồi quy, nên dùng lưới ≥ 1000 m hoặc kiểm soát tự tương quan không gian.",
        "download": "Tải CSV (hồi quy không gian)",
        "prep_geo": "Chuẩn bị tệp GeoJSON (cho QGIS/GeoPandas)",
        "download_geo": "Tải GeoJSON",
        "csv_note": "CSV gồm mã địa phương, tọa độ tâm ô (WGS84 & UTM), diện tích, NTL, SOL, hạng, phân vị, z-score, "
                    "tỷ trọng, nhóm bức xạ NTL (1 = sáng nhất, 5 = không sáng) và cờ ô biên.",
        "guide_title": "###  Hướng dẫn đọc dữ liệu",
        "g_tab_cols": ["Nhóm", "Ngưỡng NTL (nW/cm²/sr)", "Diễn giải"],
        "g_code_title": "Ví dụ dùng CSV trong hồi quy và kiểm tra tự tương quan không gian",
        "err_tiff": "GEE trả về dữ liệu rác không phải GeoTIFF. Vui lòng thử lại.",
    },
    "en": {
        "title": "Nighttime lights (NTL) extraction engine",
        "subtitle": "Built for Spatial econometrics",
        "sb_spatial": "1. Spatial parameters",
        "country": "Country",
        "state": "State / Province",
        "county": "District",
        "sb_analytic": "2. Analytical parameters",
        "cell": "Grid resolution (meters)",
        "year": "Analysis year",
        "run": "Execute pipeline",
        "no_data": "No data found in `{d}`. Create the structure: country/state/county.geojson.",
        "no_state": "This country has no province/city folders.",
        "no_county": "This province/city has no .geojson files.",
        "gee_fail": "Google Earth Engine initialization failed",
        "idle": "Pick a locality, resolution and year in the control panel above, then press **Execute Pipeline**.",
        "st1": "Station 1/3 · Building {s} m grid and clipping to boundary...",
        "st2": "Station 2/3 · Downloading VIIRS imagery from Google Earth Engine (may take a while)...",
        "st2_tiles": "Station 2/3 · Downloading {n} planned VIIRS tile(s); oversized tiles split automatically...",
        "st3": "Station 3/3 · Computing coverage-weighted NTL for every cell...",
        "st4": "Done ",
        "ok1": "Generated {n:,} grid cells ({s}m), UTM EPSG:{e}.",
        "ok2": "NTL raster for {y} fetched.",
        "ok3": "Zonal statistics extraction complete.",
        "err_cells": "Grid has ~{n:,} cells, above the {m:,} cap. Use a coarser resolution or a smaller area.",
        "err_empty": "No VIIRS imagery for this area/year {y}.",
        "err_http": "Raster download failed (HTTP {c}) after automatic tiling. Retry; if it recurs, choose a smaller area.",
        "err_stage": "Error at {s}",
        "m_cells": "Grid cells",
        "m_mean": "Mean NTL",
        "m_max": "Max NTL",
        "m_sol": "Sum of Lights (SOL)",
        "m_area": "Total area",
        "m_lit": "Lit cells",
        "tab_map": "Map",
        "tab_data": "Data",
        "tab_guide": "Reading Guide",
        "caption": "Nighttime Lights Intensity ({y}) - nW/cm²/sr",
        "color_mode": "Color mode",
        "color_names": {"ntl": "NTL intensity", "class": "NTL intensity band", "local": "Local standing"},
        "scale": "Color scale (NTL mode)",
        "scale_names": {"linear": "Linear", "sqrt": "Square root", "log": "Logarithmic"},
        "opacity": "Cell opacity",
        "hide0": "Hide unlit cells",
        "hl": "Outline Top 10",
        "borders": "Cell borders",
        "mask": "Dim outside boundary",
        "tile_dark": "Dark base",
        "tile_sat": "Satellite",
        "tile_light": "Light base",
        "tile_street": "Streets",
        "layer_grid": "NTL grid",
        "layer_bound": "Boundary",
        "layer_top": "Top 10 hotspots",
        "layer_mask": "Outside boundary",
        "render_cap": "This area has {n:,} cells; the map draws only the {c:,} brightest to keep the browser smooth",
        "legend_class": "NTL radiance band",
        "legend_local": "Local standing",
        "p_mean": "Mean",
        "p_max": "Max",
        "p_lit": "Lit",
        "tt": {"cell": "Cell", "area": "Survey area", "ratio": "Versus area average",
               "rank": "Brightness rank", "pct": "Percentile", "share": "Share of total light",
               "z": "Std. deviations (z)", "sol": "Cell sum of lights (SOL)", "xy": "Centroid (lat, lon)",
               "econ": "NTL radiance band (global)", "local": "Internal status (Local)"},
        "short": ["Very bright", "High light", "Medium light", "Low light", "Unlit"],
        "dev": ["NTL ≥ 40 (very bright)", "15 ≤ NTL < 40 (high radiance)",
                "5 ≤ NTL < 15 (medium radiance)", "0 < NTL < 5 (low radiance)",
                "NTL = 0 (unlit or unsupported, see dq_)"],
        "rank": ["Top 25% locality NTL", "Intermediate locality NTL",
                 "Bottom 25% locality NTL", "No positive NTL signal"],
        "sec_take": "Quick takeaways",
        "take": [
            " **Brightest spot:** cell **#{gid}** (lat {lat:.4f}, lon {lon:.4f}) has NTL = **{mx:.2f}**, "
            "**{ratio:.1f}×** the (area-weighted) locality average.",
            " **Concentration:** the brightest 10% of cells hold **{top10:.1f}%** of all light; Gini = **{gini:.2f}**, {gdesc}.",
            " **Dark space:** {lit:.0f}% of cells are lit; {dark:.1f}% of the area has no NTL signal.",
            " **Spatial autocorrelation:** Moran's I = **{mi:.3f}** ({mp}), {mdesc}.",
            " **Sample quality:** {border:,}/{n:,} cells are border cells (clipped by the boundary), use `area_km2` "
            "as a weight or filter with `is_border_cell`.",
        ],
        "gdesc": ["fairly even light distribution", "moderate concentration", "light is extremely concentrated in a few core cells"],
        "mdesc": ["positive spatial dependence in this test; model choice requires separate diagnostics",
                  "no statistically significant spatial clustering",
                  "significant alternating pattern (negative autocorrelation)"],
        "sec_overview": "Overview",
        "sec_stats": "Light distribution statistics",
        "sec_spatial": "Spatial autocorrelation (Moran's I)",
        "mi_I": "Moran's I",
        "mi_E": "Expected E[I]",
        "mi_p": "p-value (permutation)",
        "mi_k": "Avg. neighbours (queen)",
        "mi_note": "Queen contiguity (8 directions) on the regular grid; significance from {k} random permutations. "
                   "I > 0: bright cells sit next to bright cells (clusters); I ≈ 0: random; I < 0: alternating.",
        "mi_na": f"Not enough data for Moran's I (needs ≥ {MORAN_MIN_CELLS} cells and variation in NTL).",
        "sec_class": "Breakdown by NTL radiance band",
        "sec_hist": "Number of cells by NTL intensity",
        "sec_top": "Top 10 brightest cells",
        "sec_full": "Show full table (up to 5,000 brightest rows)",
        "sec_meta": "Method & metadata",
        "sec_dict": "Data dictionary (CSV columns)",
        "sec_dl": "Downloads",
        "ov_cols": ["Item", "Value"],
        "ov_rows": ["Locality", "Country code (ISO3)", "Year / Grid resolution", "Grid cells (full / border)",
                    "Total area", "Locality centre (lat, lon)", "Grid CRS", "Processed at"],
        "stat_cols": ["Statistic", "Value"],
        "stat_rows": ["Mean (area-weighted)", "Mean (simple)", "Median", "Std. deviation",
                      "Coefficient of variation (CV)", "Skewness",
                      "Minimum", "P25", "P75", "P90", "P99", "Maximum",
                      "Gini coefficient (light inequality)", "Share of lit cells",
                      "SOL share of brightest 10% of cells"],
        "cls_cols": ["Class", "NTL threshold", "Cells", "% cells", "% area", "% of total light"],
        "dict_cols": ["Column", "Meaning"],
        "hist_x": "NTL range (nW/cm²/sr)",
        "hist_y": "Cells",
        "hist_bins": ["0 (unlit)", "0-1", "1-2", "2-5", "5-10", "10-15", "15-25", "25-40", "40-80", "80+"],
        "meta_cols": ["Item", "Description"],
        "meta_rows": ["Imagery source", "Band", "Aggregation", "Native resolution", "Analysis grid",
                      "Grid CRS", "VIIRS pixels per cell", "Administrative boundary", "Zonal method"],
        "meta_vals": [
            "NOAA VIIRS DNB monthly, stray-light corrected (`{ds}`)",
            "`avg_rad` (mean radiance, nW/cm²/sr)",
            "Median of cloud-free (cf_cvg > 0) monthly composites of {y}; nodata/negatives = 0",
            "~463 m (15 arc-seconds)",
            "{s} × {s} m, snapped to multiples of {s} m in UTM",
            "EPSG:{e} (UTM)",
            "~{px} pixels/cell",
            "GADM 4.1",
            "`exactextract`: mean weighted by fractional pixel coverage",
        ],
        "quality_warn": "A {s} m grid is about 1-2 VIIRS pixels (~{px}/cell): neighbouring cells are not informationally independent. "
                        "For regressions prefer a grid ≥ 1000 m or control for spatial autocorrelation.",
        "download": "Download CSV (spatial econometrics)",
        "prep_geo": "Prepare GeoJSON file (for QGIS/GeoPandas)",
        "download_geo": "Download GeoJSON",
        "csv_note": "CSV has locality codes, cell centroids (WGS84 & UTM), area, NTL, SOL, rank, percentile, z-score, "
                    "share, NTL radiance band (1 = brightest, 5 = unlit) and a border-cell flag.",
        "guide_title": "###  Reading guide (for analysts / investors / researchers)",
        "g_tab_cols": ["Class", "NTL threshold (nW/cm²/sr)", "Interpretation"],
        "g_code_title": "Example: using the CSV in a regression and testing spatial autocorrelation",
        "err_tiff": "GEE returned invalid non-GeoTIFF data. Please try again.",
    },
}

DATA_DICT = [
    ("country", "Tên quốc gia (tiếng Anh)", "Country name (English)"),
    ("iso3", "Mã quốc gia ISO 3 ký tự", "3-letter ISO country code"),
    ("province", "Bang / Tỉnh / Thành phố", "State / Province / City"),
    ("district", "Quận / Huyện", "District"),
    ("grid_id", "ID ô lưới, duy nhất trong tệp và trùng với số hiển thị ở đầu dò bản đồ",
     "Grid cell ID, unique in the file and identical to the map tooltip"),
    ("year", "Năm phân tích (trung vị 12 tháng)", "Analysis year (median of monthly composites)"),
    ("cell_size_m", "Cạnh ô lưới (mét)", "Grid cell side (metres)"),
    ("centroid_lon / centroid_lat", "Tọa độ tâm ô, WGS84 (độ)", "Cell centroid, WGS84 (degrees)"),
    ("centroid_x_epsg{E} / centroid_y_epsg{E}", "Tọa độ tâm ô trong UTM (mét), dùng tính khoảng cách/ma trận trọng số",
     "Cell centroid in UTM (metres), use for distances / spatial weights"),
    ("area_km2", "Diện tích thực của ô sau khi cắt theo ranh giới (km²)", "True cell area after clipping (km²)"),
    ("is_border_cell", "1 = ô biên bị cắt nhỏ hơn ô đầy đủ; 0 = ô đầy đủ", "1 = clipped border cell; 0 = full cell"),
    ("ntl_mean", "NTL trung bình, trọng số theo tỷ lệ phủ điểm ảnh (nW/cm²/sr)",
     "Mean NTL weighted by fractional pixel coverage (nW/cm²/sr)"),
    ("ntl_sol", "Tổng ánh sáng của ô = ntl_mean × area_km2", "Sum of lights of the cell = ntl_mean × area_km2"),
    ("ntl_log", "ln(1 + ntl_mean), biến thường dùng trong hồi quy", "ln(1 + ntl_mean), common regression variable"),
    ("ntl_zscore", "Điểm chuẩn hóa z so với các ô cùng địa phương", "Z-score relative to cells in the same locality"),
    ("ntl_rank", "Thứ hạng sáng (1 = sáng nhất)", "Brightness rank (1 = brightest)"),
    ("ntl_pctile", "Phân vị 0-100", "Percentile 0-100"),
    ("ntl_vs_mean", "Tỷ lệ so với trung bình (theo diện tích) của địa phương", "Ratio to the locality's area-weighted mean"),
    ("sol_share_pct", "% tổng ánh sáng (SOL) của địa phương nằm trong ô", "% of the locality's total SOL located in the cell"),
    ("ntl_class", "Nhóm cường độ NTL 1-5 (ngưỡng mô tả, chưa hiệu chuẩn kinh tế)", "NTL intensity band 1-5 (descriptive, not economically calibrated)"),
    ("ntl_class_label", "Nhãn nhóm cường độ NTL (tiếng Anh)", "NTL radiance band label (English)"),
    ("ntl_local_grp", "Vị thế nội bộ: 1 = Top 25%, 2 = giữa, 3 = Bottom 25%, 4 = không sáng",
     "Local standing: 1 = Top 25%, 2 = middle, 3 = Bottom 25%, 4 = unlit"),
]

GUIDE = {
    "vi": [
        ("1. NTL là gì và đo bằng gì?",
         "*\t**NTL (Nighttime Lights)** là ánh sáng phát ra ban đêm, vệ tinh **VIIRS/DNB** (NOAA) đo hằng tháng.\n"
         "*\t**Đơn vị:** nW/cm²/sr (nano-watt trên cm² trên steradian) là *bức xạ*, không phải số bóng đèn.\n"
         "*\t**Dữ liệu dùng:** `avg_rad` của sản phẩm đã hiệu chỉnh ánh sáng tạp. Với năm **{y}**, công cụ lấy **trung vị** các ảnh tháng để giảm nhiễu mây, trăng, cháy rừng.\n"
         "*\t**Vì sao liên quan kinh tế?** Đô thị sáng hơn thường có mật độ dân cư, thương mại, công nghiệp và hạ tầng cao hơn, nên NTL là *biến đại diện (proxy)* cho hoạt động kinh tế, đặc biệt ở nơi thiếu số liệu GDP chi tiết.\n"
         "*\t**Mốc bức xạ mô tả:** < 1 rất yếu; 5-15 vừa; 15-40 cao; ≥ 40 rất cao. Không suy ra loại đất hoặc hoạt động kinh tế từ ngưỡng."),
        ("2. Cách đọc bản đồ",
         "*\t**Chế độ màu (3 loại):**\n"
         "  *\t*Cường độ NTL*: thang liên tục từ đen → nâu → cam → vàng → trắng. Càng sáng càng nhiều ánh sáng.\n"
         "  *\t*Nhóm bức xạ NTL*: tô 5 màu theo các mốc bức xạ cố định (rất cao, cao, vừa, thấp, không sáng). Có thể so giá trị ngưỡng giữa các địa phương, không đồng nhất với mức phát triển kinh tế.\n"
         "  *\t*Vị thế nội bộ*: Top 25% (vàng cam), giữa (xám), Bottom 25% (xanh), không sáng (đen). Phù hợp để thấy **điểm nóng/vùng trũng trong cùng địa phương**.\n"
         "*\t**Thang màu (chỉ cho chế độ NTL):** *Tuyến tính* giữ đúng tỷ lệ nhưng vùng ven đô dễ tối; *Căn bậc hai* và *Logarit* kéo sáng vùng thấp để thấy cấu trúc đô thị. Chú ý chú giải: mốc màu thay đổi theo thang.\n"
         "*\t**Độ đậm / Ẩn ô không sáng / Viền ô lưới:** chỉnh để nhìn rõ nền bản đồ bên dưới hoặc nhìn rõ từng ô vuông.\n"
         "*\t**Làm tối ngoài ranh giới:** phủ lớp tối lên vùng ngoài địa phương để mắt tập trung vào khu vực phân tích.\n"
         "*\t**Viền Top 10:** viền xanh lơ quanh 10 ô có NTL cao nhất (không phải cụm LISA).\n"
         "*\t**Bảng thông tin góc trái trên:** tên địa phương, năm, độ phân giải, NTL trung bình/cao nhất, tỷ lệ ô sáng.\n"
         "*\t**Nút lớp (góc phải):** đổi nền *Tối / Vệ tinh / Sáng / Đường phố*, bật/tắt lưới, ranh giới, lớp làm tối. Có nút toàn màn hình, tọa độ chuột và bản đồ nhỏ."),
        ("3. Cách đọc Đầu dò (tooltip)",
         "Rê chuột vào một ô, đầu dò hiện theo thứ tự từ trên xuống:\n"
         "*\t**Tiêu đề:** `Ô #ID` và **huy hiệu nhóm bức xạ NTL** (màu tương ứng bảng ngưỡng). Dòng nhỏ bên dưới là địa phương và năm.\n"
         "*\t**Số lớn + thanh màu:** cường độ NTL của ô; độ dài thanh = tỷ lệ so với ô sáng nhất của địa phương.\n"
         "*\t**Diện tích đo lường:** ô sát ranh giới bị cắt nên nhỏ hơn ô đầy đủ, khi hồi quy nên dùng diện tích làm trọng số.\n"
         "*\t**So với TB địa phương:** 2.0× nghĩa là sáng gấp đôi trung bình (theo diện tích) của địa phương.\n"
         "*\t**Thứ hạng / Phân vị:** #1 là ô sáng nhất; P90 nghĩa là sáng hơn 90% số ô.\n"
         "*\t**Tỷ trọng tổng ánh sáng:** phần trăm tổng SOL của địa phương nằm trong ô này.\n"
         "*\t**Độ lệch chuẩn (z):** +2 σ nghĩa là cao hơn trung bình ô 2 độ lệch chuẩn (dễ so sánh giữa các vùng).\n"
         "*\t**Tổng ánh sáng ô (SOL):** NTL × diện tích, dùng khi cộng gộp ô để tính cho cả vùng.\n"
         "*\t**Tâm ô (lat, lon):** tọa độ để tra cứu trên Google Maps hoặc ghép dữ liệu khác.\n"
         "*\t**Hai dòng cuối:** *Nhóm bức xạ NTL (toàn cục)*: nhóm theo ngưỡng bức xạ cố định, chưa hiệu chuẩn kinh tế; *Vị thế nội bộ (Local)*, Top 25% / trung bình / Bottom 25% so với các ô còn lại **trong cùng địa phương**."),
        ("4. Bảng ngưỡng phân loại (Global)", "__TABLE__"),
        ("5. Cách đọc tab Dữ liệu",
         "*\t**Nhận định nhanh:** tóm tắt tự động ô sáng nhất, độ tập trung ánh sáng, vùng tối và tự tương quan không gian.\n"
         "*\t**Hệ số Gini:** 0 = ánh sáng phân bố đều; gần 1 = tập trung vào vài ô. Gini cao không tự xác nhận cấu trúc đô thị đơn tâm.\n"
         "*\t**Tỷ trọng SOL của 10% ô sáng nhất:** càng cao càng tập trung vào một nhóm nhỏ ô sáng.\n"
         "*\t**CV và skewness:** CV lớn = chênh lệch mạnh giữa các ô; skewness dương lớn = đuôi phải dài (vài ô cực sáng) → cân nhắc dùng `ntl_log`.\n"
         "*\t**Moran's I:** đo ánh sáng có **tụ thành cụm** hay không. I dương có ý nghĩa cho thấy NTL tụ cụm theo W đã chọn; không tự kết luận sai số OLS tương quan hay chỉ định một mô hình hồi quy cụ thể.\n"
         "*\t**Cơ cấu nhóm / Histogram / Top 10:** cho biết bao nhiêu % ô, diện tích và ánh sáng thuộc từng nhóm bức xạ NTL.\n"
         "*\t**Từ điển dữ liệu:** giải thích từng cột trong CSV tải về."),
        ("6. MAUP và vì sao dùng lưới",
         "*\t**MAUP** (Modifiable Areal Unit Problem): kết quả thống kê đổi khi đổi cách vẽ ranh giới. Phường/xã to nhỏ rất khác nhau nên dễ gây thiên lệch.\n"
         "*\t**Lưới đều {s}×{s} m** cho đơn vị không gian thống nhất; lưới căn theo bội số {s} m nên **ghép được giữa các địa phương**.\n"
         "*\t**Đánh đổi:** lưới càng mịn thì càng nhiều ô nhưng thông tin gốc không tăng thêm (VIIRS ~463 m). Lưới ≥ 1000 m thường ổn hơn cho hồi quy; thử nhiều độ phân giải để kiểm tra độ vững (robustness)."),
        ("7. Dùng CSV trong nghiên cứu", "__CODE__"),
        ("8. Hạn chế cần biết",
         "*\tNTL là **proxy**, không phải GDP: khu công nghiệp nặng, đèn chiếu sáng công cộng dày, sân bay, cảng có thể sáng hơn mức hoạt động kinh tế thực.\n"
         "*\tNông thôn/khu thương mại ít đèn (hoặc dùng điện ít) có thể bị **đánh giá thấp**.\n"
         "*\t**Hiệu ứng lan sáng (blooming):** ánh sáng tràn sang mặt nước/ô lân cận.\n"
         "*\t**Giá trị âm** do nhiễu cảm biến đã đưa về 0. Ngưỡng phân loại là **tham khảo**, không phải chuẩn chính thức.\n"
         "*\tÔ biên nhỏ hơn ô đầy đủ → dùng `area_km2` để lọc hoặc đặt trọng số, hoặc lọc `is_border_cell == 0`.\n"
         "*\tKhi so sánh nhiều năm, nhớ rằng ảnh VIIRS đổi hiệu chuẩn/phiên bản theo thời gian; nên dùng sai phân hoặc hiệu ứng cố định theo năm.")
    ],
    "en": [
        ("1. What is NTL and how is it measured?",
         "*\t**NTL (Nighttime Lights)** is light emitted at night, measured monthly by the NOAA **VIIRS/DNB** satellite sensor.\n"
         "*\t**Unit:** nW/cm²/sr (nanowatts per cm² per steradian), a *radiance*, not a count of lamps.\n"
         "*\t**Data used:** `avg_rad` from the stray-light-corrected product. For **{y}** the tool takes the **median** of monthly images to damp clouds, moonlight and fires.\n"
         "*\t**Why economics?** Brighter places usually have more people, commerce, industry and infrastructure, so NTL is a *proxy* for economic activity, especially where granular GDP data are missing.\n"
         "*\t**Descriptive radiance ranges:** < 1 very low; 5-15 medium; 15-40 high; ≥ 40 very high. No land-use or economic function is inferred from thresholds."),
        ("2. Reading the map",
         "*\t**Color modes (3):**\n"
         "  *\t*NTL intensity*: continuous scale black → brown → orange → yellow → white. Brighter = more light.\n"
         "  *\t*NTL radiance band*: 5 discrete colors from fixed radiance cutoffs (very high, high, medium, low, unlit). These are comparable radiance ranges, not calibrated economic classes.\n"
         "  *\t*Local standing*: Top 25% (amber), middle (grey), Bottom 25% (blue), unlit (black). Best for spotting **hotspots/coldspots within one locality**.\n"
         "*\t**Color scale (NTL mode only):** *Linear* keeps true proportions but peri-urban areas look dark; *Square root* and *Logarithmic* lift low values to reveal urban structure. Check the legend: color stops move with the scale.\n"
         "*\t**Opacity / Hide unlit cells / Cell borders:** adjust to see the base map or to see each square.\n"
         "*\t**Dim outside boundary:** darkens everything outside the locality so the eye stays on the study area.\n"
         "*\t**Outline Top 10:** cyan outlines around the 10 highest-NTL cells (not LISA hotspots).\n"
         "*\t**Top-left info panel:** locality, year, resolution, mean/max NTL and share of lit cells.\n"
         "*\t**Layer control (top right):** switch *Dark / Satellite / Light / Streets* base maps, toggle grid, boundary and the dim layer. Fullscreen, mouse coordinates and a mini-map are included."),
        ("3. Reading the tooltip",
         "Hover over a cell; the tooltip shows, top to bottom:\n"
         "*\t**Header:** `Cell #ID` and an **NTL radiance-band badge** (color matches the threshold table). The small line below is locality and year.\n"
         "*\t**Big number + color bar:** the cell's NTL; bar length = ratio to the locality's brightest cell.\n"
         "*\t**Survey area:** cells on the border are clipped and smaller than full cells, use area as a weight in regressions.\n"
         "*\t**Versus area average:** 2.0× means twice the (area-weighted) average of the locality.\n"
         "*\t**Rank / Percentile:** #1 is the brightest cell; P90 means brighter than 90% of cells.\n"
         "*\t**Share of total light:** percent of the locality's total SOL located in this cell.\n"
         "*\t**Std. deviations (z):** +2 σ means two standard deviations above the cell mean (comparable across areas).\n"
         "*\t**Cell SOL:** NTL × area, used when summing cells up to larger regions.\n"
         "*\t**Centroid (lat, lon):** to look the place up or join other data.\n"
         "*\t**Last two lines:** *NTL radiance band (global)*: fixed radiance cutoffs without economic calibration; *Internal status (Local)*: Top 25% / average / Bottom 25% relative to other cells **in the same locality**."),
        ("4. Classification thresholds (Global)", "__TABLE__"),
        ("5. Reading the Data tab",
         "*\t**Quick takeaways:** automatic summary of the brightest cell, light concentration, dark space and spatial autocorrelation.\n"
         "*\t**Gini coefficient:** 0 = evenly distributed light; near 1 = concentrated in a few cells. High Gini alone does not identify monocentricity.\n"
         "*\t**SOL share of the brightest 10% of cells:** the higher, the more concentrated among the brightest cells.\n"
         "*\t**CV and skewness:** large CV = strong differences between cells; large positive skewness = long right tail (a few extremely bright cells) → consider `ntl_log`.\n"
         "*\t**Moran's I:** tests whether light is **spatially clustered**. Positive significant I indicates clustering of NTL under the specified W, not necessarily autocorrelated OLS residuals or a required model choice.\n"
         "*\t**Class breakdown / Histogram / Top 10:** show what % of cells, area and light fall in each NTL radiance band.\n"
         "*\t**Data dictionary:** explains every column of the downloadable CSV."),
        ("6. MAUP and why a grid",
         "*\t**MAUP** (Modifiable Areal Unit Problem): statistical results change when boundaries are redrawn. Wards/communes vary wildly in size, creating bias.\n"
         "*\tA **{s}×{s} m grid** gives uniform spatial units; it is snapped to multiples of {s} m so it **can be merged across localities**.\n"
         "*\t**Trade-off:** a finer grid has more cells but no extra information (VIIRS ~463 m). Grids ≥ 1000 m are usually safer for regressions; test several resolutions for robustness."),
        ("7. Using the CSV in research", "__CODE__"),
        ("8. Limitations to keep in mind",
         "*\tNTL is a **proxy**, not GDP: heavy industry, dense public lighting, airports and ports can be brighter than their economic activity.\n"
         "*\tRural or low-light commercial areas can be **under-estimated**.\n"
         "*\t**Blooming:** light spills onto water or neighbouring cells.\n"
         "*\t**Negative values** from sensor noise are set to 0. Class thresholds are **indicative**, not an official standard.\n"
         "*\tBorder cells are smaller than full cells → filter or weight with `area_km2`, or keep `is_border_cell == 0`.\n"
         "*\tWhen comparing years, remember VIIRS calibration/versions change over time; use first differences or year fixed effects.")
    ]
}

CLASS_NOTES = {
    "vi": ["NTL từ 40 trở lên; không suy ra chức năng đất hoặc mức phát triển",
           "NTL từ 15 đến dưới 40; chỉ là nhóm bức xạ",
           "NTL từ 5 đến dưới 15; chỉ là nhóm bức xạ",
           "NTL trên 0 đến dưới 5; có thể gồm nhiều kiểu sử dụng đất",
           "NTL bằng 0; cần xem cờ hỗ trợ quan sát dq_"],
    "en": ["NTL 40 or higher; land use and development are not inferred",
           "NTL 15 to below 40; radiance grouping only",
           "NTL 5 to below 15; radiance grouping only",
           "NTL above 0 to below 5; may span different land uses",
           "NTL zero; inspect dq_ observation support"],
}
THRESH_TEXT = [">= 40", "15 - 40", "5 - 15", "> 0 - 5", "0"]

CODE_SNIPPET = '''# Python (pandas + statsmodels + libpysal/esda)
import pandas as pd
import statsmodels.formula.api as smf

df = pd.read_csv("your_file.csv")

df = df[df["is_border_cell"] == 0]

merged = df.merge(your_data, on="grid_id")
res = smf.wls("ln_outcome ~ ntl_log", data=merged,
              weights=merged["area_km2"]).fit(cov_type="HC1")
print(res.summary())


import libpysal
from esda.moran import Moran
xy = merged[["centroid_x_epsg32648", "centroid_y_epsg32648"]].to_numpy()
w = libpysal.weights.KNN.from_array(xy, k=8)
w.transform = "r"
print(Moran(res.resid.to_numpy(), w).I)

* Stata:  gen ln_ntl = ln(ntl_mean + 1)
*         reg ln_outcome ln_ntl [aweight = area_km2], vce(robust)
'''

LANG = "en"

_bar_brand, _bar_lang = st.columns([5, 3])
with _bar_lang:
    lang_choice = st.radio(" Language / Ngôn ngữ", ["English", "Tiếng Việt"], key="lang_choice",
                           horizontal=True, label_visibility="collapsed",
                           help="Switch interface language / Đổi ngôn ngữ giao diện")
LANG = "vi" if lang_choice == "Tiếng Việt" else "en"
L = TEXT[LANG]


def fill(text, **kw):
    for k, v in kw.items():
        text = text.replace("{" + k + "}", str(v))
    return text


def sx(fn, *args, **kwargs):
    try:
        return fn(*args, width="stretch", **kwargs)
    except Exception:  # noqa: BLE001
        return fn(*args, use_container_width=True, **kwargs)

HELP = {
    "vi": {
        "country": "Quốc gia chứa dữ liệu ranh giới (tự quét từ thư mục data/). Thêm quốc gia mới chỉ cần thả thư mục vào đó.",
        "state": "Tỉnh/Thành phố. Danh sách đổi theo quốc gia đã chọn.",
        "county": "Quận/Huyện cần phân tích. Mỗi file .geojson là một địa phương.",
        "cell": "Cạnh ô lưới phân tích (m). Lưới mịn tạo nhiều ô hơn nhưng không đổi độ phân giải VIIRS gốc (~463 m) hay kích thước yêu cầu tải; vùng lớn được tải theo các mảnh tự động. Ô < 1000 m không độc lập thông tin.",
        "year": "Năm lấy trung vị 12 ảnh tháng VIIRS để giảm nhiễu mây, trăng, cháy.",
        "run": "Chạy 3 trạm: tạo lưới → tải ảnh vệ tinh → tính thống kê vùng. Kết quả được giữ lại khi bạn đổi tab.",
        "lang": "Đổi ngôn ngữ giao diện, không ảnh hưởng dữ liệu.",
        "color_mode": "NTL: thang liên tục. Nhóm bức xạ NTL: ngưỡng cố định. Vị thế nội bộ: so với các ô cùng địa phương.",
        "scale": "Tuyến tính giữ tỷ lệ thật; căn bậc hai/logarit kéo sáng vùng ánh sáng thấp. Chỉ dùng ở chế độ NTL.",
        "opacity": "Độ đậm màu của ô lưới trên nền bản đồ.",
        "hide0": "Ẩn ô NTL = 0 để thấy rõ nền bản đồ.",
        "hl": "Viền nét đứt quanh 10 ô sáng nhất (điểm nóng).",
        "borders": "Hiện đường viền từng ô vuông.",
        "mask": "Phủ tối vùng ngoài ranh giới để tập trung vào địa phương.",
    },
    "en": {
        "country": "Country holding the boundary data (auto-scanned from the data/ folder). To add one, just drop its folder there.",
        "state": "Province/City. The list follows the selected country.",
        "county": "District to analyse. Each .geojson file is one locality.",
        "cell": "Analysis-grid side (m). A finer grid creates more cells but does not change native VIIRS resolution (~463 m) or the source download size; large areas are downloaded in automatic tiles. Cells < 1000 m are not informationally independent.",
        "year": "Year whose 12 monthly VIIRS composites are median-aggregated to damp clouds, moonlight and fires.",
        "run": "Runs 3 stations: grid → satellite download → zonal statistics. Results persist when you switch tabs.",
        "lang": "Switches the interface language only; data is unaffected.",
        "color_mode": "NTL: continuous scale. NTL radiance band: fixed thresholds. Local standing: relative to cells in the same locality.",
        "scale": "Linear keeps true proportions; sqrt/log lift low-light areas. Only used in NTL mode.",
        "opacity": "Fill opacity of grid cells over the base map.",
        "hide0": "Hide NTL = 0 cells to see the base map.",
        "hl": "Dashed outline around the 10 brightest cells (hotspots).",
        "borders": "Show each square's outline.",
        "mask": "Darken everything outside the boundary to focus on the locality.",
    },
}
HELP["vi"].update({
    "sec_take": "Tóm tắt tự động 5 phát hiện chính về điểm sáng cực đại, độ tập trung Gini, vùng tối và tự tương quan không gian.",
    "sec_stats": "Bảng thống kê mô tả phân phối bức xạ NTL cấp ô lưới (trung bình trọng số diện tích, phân vị, CV, skewness, Gini).",
    "sec_spatial": "Kiểm định Moran's I toàn cục với ma trận tiếp xúc Queen (8 hướng) để chẩn đoán sự phụ thuộc không gian.",
    "sec_class": "Phân rã số lượng ô, diện tích và tổng ánh sáng (SOL) theo 5 ngưỡng phân loại kinh tế toàn cầu.",
    "sec_hist": "Biểu đồ tần suất số lượng ô lưới theo 10 khoảng cường độ bức xạ NTL.",
    "sec_top": "Danh sách 10 ô lưới có cường độ bức xạ cao nhất địa phương kèm tọa độ tâm.",
    "sec_dl": "Xuất tệp CSV cấp ô lưới chuẩn hóa cho Stata/R/Python hoặc tệp hình học GeoJSON cho QGIS.",
})
HELP["en"].update({
    "sec_take": "Automated summary of 5 key findings on peak brightness, Gini concentration, unlit area, and spatial autocorrelation.",
    "sec_stats": "Descriptive statistics of cell-level NTL distribution (area-weighted mean, percentiles, CV, skewness, Gini).",
    "sec_spatial": "Global Moran's I test using Queen contiguity (8 directions) to diagnose spatial dependence.",
    "sec_class": "Breakdown of cell count, area, and Sum of Lights (SOL) across 5 global economic radiance thresholds.",
    "sec_hist": "Frequency distribution of grid cells across 10 NTL radiance intervals.",
    "sec_top": "Top 10 brightest grid cells in the locality with centroid coordinates.",
    "sec_dl": "Export regression-ready cell-level CSV for Stata/R/Python or GeoJSON geometry for QGIS.",
})
H = HELP[LANG]

APP_CSS = """
<style>
.block-container{padding-top:1.6rem}
div[data-testid="stMetric"]{background:rgba(127,127,140,.07);border:1px solid rgba(127,127,140,.22);
  border-radius:12px;padding:10px 14px}
div[data-testid="stMetricValue"]{font-weight:700}
section[data-testid="stSidebar"] hr{margin:.6rem 0}
</style>
"""
st.markdown(APP_CSS, unsafe_allow_html=True)

# Fall back to the basic Streamlit interface if the optional theme is unavailable.
try:
    import sys as _sys
    _sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    from ntl import ui_theme as _ui_theme  # noqa: E402
    if not (hasattr(_ui_theme, "_field_html") and hasattr(_ui_theme, "deck_label")):
        raise ImportError("ui_theme.py outdated")
    from ntl.ui_theme import (  # noqa: E402
        compute_bounds_zoom, deck_label, empty_state, enable_fx, figure_plate, hero, inject_theme,
        place_banner, sidebar_brand, specimen_card, style_night_chart,
    )
except Exception:  # noqa: BLE001
    def compute_bounds_zoom(*_args, **_kwargs): return 10

    def style_night_chart(chart): return chart

    def figure_plate(tag, title, meta=""): pass

    def specimen_card(plate_id, coord, name, desc, pattern="polycentric"): pass

    def inject_theme(): pass

    def enable_fx(): pass

    def hero(title, subtitle, facts=None, chips=None, *, lang="en"):
        st.title(title)
        st.markdown(subtitle)

    def empty_state(title, hint, steps):
        st.info(hint)

    def place_banner(place, facts, signature=None, coord=None):
        st.markdown(f"#### {place}")
        st.caption(" · ".join(f"{f[0]} {f[1]}" if isinstance(f, (tuple, list)) else str(f) for f in facts))

    def sidebar_brand(title, subtitle): pass

    def deck_label(n, text): st.markdown(f"**{n}. {text}**")


def fit_bounds_on_load(m, bounds):
    """Fit a Folium map to ``bounds`` once the iframe has a usable size.

    Automatic fitting stops as soon as the user drags, scrolls, or touches the map.
    """
    class _FitOnLoad(MacroElement):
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

        def __init__(self, b):
            super().__init__()
            self._name = "FitOnLoad"
            self.b = json.dumps(b)

    try:
        _FitOnLoad([[float(bounds[0][0]), float(bounds[0][1])],
                    [float(bounds[1][0]), float(bounds[1][1])]]).add_to(m)
    except Exception:  # noqa: BLE001
        pass


inject_theme()
enable_fx()

@st.cache_resource(show_spinner=False)
def init_gee():
    """Initialize Earth Engine once per server session and return ``(ok, message)``."""
    try:
        if "ee_credentials" in st.secrets:
            sec = st.secrets["ee_credentials"]
            private_key = str(sec["private_key"])
            if "\\n" in private_key:
                private_key = private_key.replace("\\n", "\n")
            credentials = ee.ServiceAccountCredentials(sec["client_email"], key_data=private_key)
            ee.Initialize(credentials, project=sec["project_id"])
        else:
            ee.Initialize()
        return True, ""
    except Exception as e:  # noqa: BLE001
        return False, str(e)


gee_ok, gee_msg = init_gee()
if not gee_ok:
    st.error(f"{L['gee_fail']}: {gee_msg}")


def get_dynamic_utm_crs(lon: float, lat: float) -> int:
    zone = min(60, max(1, math.floor((lon + 180) / 6) + 1))
    return (32600 if lat >= 0 else 32700) + zone


def union_geoms(gdf):
    geoms = gdf.geometry
    return geoms.union_all() if hasattr(geoms, "union_all") else geoms.unary_union


def _keep_polygonal_geoms(geoms):
    """Extract only polygonal parts, matching gpd.clip(..., keep_geom_type=True)."""
    out = np.empty(len(geoms), dtype=object)
    for idx, geom in enumerate(geoms):
        if geom is None or geom.is_empty:
            out[idx] = None
            continue
        gtype = geom.geom_type
        if gtype in ("Polygon", "MultiPolygon"):
            out[idx] = geom
        elif gtype == "GeometryCollection":
            polys = [p for p in geom.geoms if p.geom_type in ("Polygon", "MultiPolygon") and not p.is_empty]
            if not polys:
                out[idx] = None
            elif len(polys) == 1:
                out[idx] = polys[0]
            else:
                out[idx] = shapely.unary_union(polys)
        else:
            out[idx] = None
    return out


def build_grid(boundary_utm: gpd.GeoDataFrame, size: int):
    """Build a globally aligned grid and pad the boundary by one cell."""
    minx, miny, maxx, maxy = boundary_utm.total_bounds
    x0, y0 = math.floor(minx / size) * size - size, math.floor(miny / size) * size - size
    xs = np.arange(x0, maxx + 2 * size, size)
    ys = np.arange(y0, maxy + 2 * size, size)
    n_est = len(xs) * len(ys)
    if n_est > MAX_CELLS * 4:
        raise ValueError(L["err_cells"].format(n=n_est, m=MAX_CELLS * 4))
    xx, yy = np.meshgrid(xs, ys)
    xx, yy = xx.ravel(), yy.ravel()
    cells = shapely.box(xx, yy, xx + size, yy + size)
    bgeom = union_geoms(boundary_utm)
    shapely.prepare(bgeom)
    hit = shapely.intersects(bgeom, cells)
    cells = cells[hit]
    if len(cells) == 0:
        return gpd.GeoDataFrame({"grid_id": np.empty(0, dtype=np.int64), "area_km2": np.empty(0, dtype=float)},
                                geometry=[], crs=boundary_utm.crs)
    inside = shapely.contains_properly(bgeom, cells)
    geoms = np.empty(len(cells), dtype=object)
    geoms[inside] = cells[inside]
    if not inside.all():
        border_raw = shapely.intersection(cells[~inside], bgeom)
        geoms[~inside] = _keep_polygonal_geoms(border_raw)
    valid = np.array([g is not None and not g.is_empty for g in geoms], dtype=bool)
    geoms = geoms[valid]
    areas = shapely.area(geoms) / 1e6
    pos = areas > 0
    geoms = geoms[pos]
    areas = areas[pos]
    if len(geoms) > MAX_CELLS:
        raise ValueError(L["err_cells"].format(n=len(geoms), m=MAX_CELLS))
    return gpd.GeoDataFrame(
        {"grid_id": np.arange(len(geoms), dtype=np.int64), "area_km2": areas},
        geometry=geoms,
        crs=boundary_utm.crs,
    )


# Estimate grid size before clipping so an oversized request cannot exhaust the server.
FUSE_WARN_RATIO = 0.70        # Warn at 70% of MAX_CELLS but still allow the run
FUSE_BORDER_FACTOR = 0.65     # Approximate clipped border cells from perimeter and cell size
CELL_SIZE_STEPS = list(range(500, 5001, 500))


def estimate_grid_cells(bounds, area_km2: float, perimeter_km: float, size: int) -> dict:
    """Estimate clipped and bounding-box cell counts before building the grid."""
    minx, miny, maxx, maxy = bounds
    x0 = math.floor(minx / size) * size - size
    y0 = math.floor(miny / size) * size - size
    nx = max(1, math.ceil((maxx + 2 * size - x0) / size))
    ny = max(1, math.ceil((maxy + 2 * size - y0) / size))
    cell_km = size / 1000.0
    n_clip = area_km2 / (cell_km ** 2) + FUSE_BORDER_FACTOR * perimeter_km / cell_km
    n_bbox = nx * ny
    blocked = (n_clip >= MAX_CELLS) or (n_bbox > MAX_CELLS * 4)
    slow = (not blocked) and (n_clip >= MAX_CELLS * FUSE_WARN_RATIO or n_bbox > MAX_CELLS * 2)
    return {"n_clip": int(round(n_clip)), "n_bbox": int(n_bbox), "blocked": bool(blocked), "slow": bool(slow)}


def suggest_cell_size(bounds, area_km2: float, perimeter_km: float, current: int):
    """Return the smallest larger cell size that stays below the grid limit."""
    for sz in CELL_SIZE_STEPS:
        if sz <= current:
            continue
        if not estimate_grid_cells(bounds, area_km2, perimeter_km, sz)["blocked"]:
            return sz
    return None


@st.cache_data(show_spinner=False, max_entries=64)
def boundary_stats(path: str, mtime: float):
    """Read a boundary and return its UTM bounds, area, and perimeter."""
    try:
        b = gpd.read_file(path)
        if b.crs is None:
            b = b.set_crs(epsg=4326)
        b = b[b.geometry.notna() & ~b.geometry.is_empty]
        b = b[b.geometry.type.isin(["Polygon", "MultiPolygon", "GeometryCollection"])]
        if b.empty:
            return None
        b = gpd.GeoDataFrame(geometry=b.geometry.make_valid(), crs=b.crs)
        wgs = gpd.GeoDataFrame(geometry=[union_geoms(b.to_crs(4326))], crs=4326)
        x0, y0, x1, y1 = wgs.total_bounds
        utm = wgs.to_crs(epsg=get_dynamic_utm_crs((x0 + x1) / 2, (y0 + y1) / 2))
        geom = utm.geometry.iloc[0]
        return {
            "bounds": tuple(float(v) for v in utm.total_bounds),
            "area_km2": float(geom.area / 1e6),
            "perimeter_km": float(geom.length / 1000.0),
        }
    except Exception:  # noqa: BLE001
        return None


@st.cache_data(show_spinner=False, ttl=3600, max_entries=8)
def fetch_ntl_raster(bbox: tuple, year_id: int, semantics_version: int = 4) -> bytes:
    """Download a cloud-screened annual-median NTL GeoTIFF for a WGS84 bounding box."""
    minx, miny, maxx, maxy = bbox
    roi = ee.Geometry.Rectangle([minx, miny, maxx, maxy])
    col = (
        ee.ImageCollection(GEE_DATASET)
        .filterDate(f"{year_id}-01-01", f"{year_id + 1}-01-01")
        .filterBounds(roi)
    )
    if col.size().getInfo() == 0:
        raise LookupError("EMPTY")

    def _mask_cloud_free(img):
        # Exclude pixels with no cloud-free observations.
        return img.select("avg_rad").updateMask(img.select("cf_cvg").gt(0))

    img = annual_image_with_quality(col.map(_mask_cloud_free), roi)
    return download_tiled_geotiff(ee, img, bbox, GEE_SCALE_M, band_count=6)


def class_codes(values: np.ndarray) -> np.ndarray:

    t1, t2, t3 = THRESHOLDS
    return np.select([values >= t1, values >= t2, values >= t3, values > 0], [0, 1, 2, 3], default=4)


def morans_i(grid: gpd.GeoDataFrame, values: np.ndarray, size: int, perms: int = MORAN_PERMS):

    n = len(values)
    if n < MORAN_MIN_CELLS:
        return None
    x = np.asarray(values, dtype=float)
    z = x - x.mean()
    denom = float(z @ z)
    if denom <= 1e-12:
        return None
    cent = grid.geometry.centroid
    ix = np.floor((cent.x.to_numpy() + 1e-6) / size).astype("int64")
    iy = np.floor((cent.y.to_numpy() + 1e-6) / size).astype("int64")
    ix -= ix.min() - 1
    iy -= iy.min() - 1
    height = int(iy.max()) + 3
    key = ix * height + iy
    order = np.argsort(key)
    sk = key[order]
    src, dst = [], []
    for dx in (-1, 0, 1):
        for dy in (-1, 0, 1):
            if dx == 0 and dy == 0:
                continue
            nk = key + dx * height + dy
            pos = np.minimum(np.searchsorted(sk, nk), len(sk) - 1)
            ok = sk[pos] == nk
            src.append(np.flatnonzero(ok))
            dst.append(order[pos[ok]])
    src, dst = np.concatenate(src), np.concatenate(dst)
    w_sum = len(src)
    if w_sum == 0:
        return None
    obs = (n / w_sum) * float(np.sum(z[src] * z[dst])) / denom
    rng = np.random.default_rng(42)
    sims = np.empty(perms)
    for b in range(perms):
        zp = rng.permutation(z)
        sims[b] = (n / w_sum) * float(np.sum(zp[src] * zp[dst])) / denom
    expected = -1.0 / (n - 1)
    p = (1 + int(np.sum(np.abs(sims - expected) >= abs(obs - expected)))) / (perms + 1)
    return {"I": float(obs), "E": float(expected), "p": float(p), "k": w_sum / n, "perms": perms}


def make_colormap(mode: str, vmax: float, caption: str):
    import inspect

    colors = ["#000000", "#4a1a00", "#b34700", "#ffaa00", "#ffee55", "#ffffff"]
    t = np.linspace(0, 1, len(colors))
    if mode == "linear":
        idx = vmax * t
    elif mode == "sqrt":
        idx = vmax * t ** 2
    else:
        idx = np.expm1(t * np.log1p(vmax))
    idx = np.maximum.accumulate(idx + np.arange(len(idx)) * 1e-9)
    idx[0], idx[-1] = 0.0, vmax
    kwargs = {}
    if vmax > 0 and "tick_labels" in inspect.signature(cm.LinearColormap.__init__).parameters:
        kwargs["tick_labels"] = [round(float(vmax * k / 4), 2) for k in range(5)]
    cmap = cm.LinearColormap(
        colors=colors, index=[float(v) for v in idx], vmin=0.0, vmax=vmax, **kwargs
    )
    cmap.caption = caption
    return cmap



class RichTooltip(MacroElement):
    _template = Template(
        """
        {% macro script(this, kwargs) %}
        (function () {
            var layer = {{ this.layer.get_name() }};
            var T = {{ this.cfg }};
            var esc = function (s) {
                return String(s).replace(/[&<>"]/g, function (c) {
                    return {'&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;'}[c];
                });
            };
            var row = function (k, v) {
                return '<div class="nt-r"><span>' + k + '</span><b>' + v + '</b></div>';
            };
            layer.bindTooltip(function (lyr) {
                var p = lyr.feature.properties;
                var col = T.cc[p.c], lcol = T.lc[p.l];
                var pct = Math.max(0, Math.min(100, p.v / T.vmax * 100));
                var z = (p.z >= 0 ? '+' : '') + p.z.toFixed(2) + ' \u03c3';
                return '<div class="nt">'
                    + '<div class="nt-h"><span>' + T.t.cell + ' #' + p.g + '</span>'
                    + '<span class="nt-badge" style="background:' + col + ';color:' + T.tc[p.c] + '">' + esc(T.short[p.c]) + '</span></div>'
                    + '<div class="nt-sub">' + esc(T.place) + ' \u00b7 ' + T.year + '</div>'
                    + '<div class="nt-v"><b>' + p.v.toFixed(2) + '</b><small>' + T.unit + '</small></div>'
                    + '<div class="nt-bar"><i style="width:' + pct.toFixed(1) + '%;background:' + col + '"></i></div>'
                    + row(T.t.area, p.a.toFixed(3) + ' km\u00b2')
                    + row(T.t.ratio, p.r.toFixed(2) + '\u00d7')
                    + row(T.t.rank, '#' + p.k + ' / ' + T.n)
                    + row(T.t.pct, 'P' + Math.round(p.p))
                    + row(T.t.share, p.s.toFixed(3) + '%')
                    + row(T.t.z, z)
                    + row(T.t.sol, p.o.toFixed(3))
                    + row(T.t.xy, p.y.toFixed(4) + ', ' + p.x.toFixed(4))
                    + '<div class="nt-sec">' + T.t.econ + '</div>'
                    + '<div class="nt-f"><i style="background:' + col + '"></i>' + esc(T.dev[p.c]) + '</div>'
                    + '<div class="nt-sec">' + T.t.local + '</div>'
                    + '<div class="nt-f"><i style="background:' + lcol + '"></i>' + esc(T.rank[p.l]) + '</div>'
                    + '</div>';
            }, {sticky: true, direction: 'auto', opacity: 1, className: 'nt-tip'});
        })();
        {% endmacro %}
        """
    )

    def __init__(self, layer, cfg):
        super().__init__()
        self._name = "RichTooltip"
        self.layer = layer
        self.cfg = json.dumps(cfg, ensure_ascii=False)


MAP_CSS = """
<style>
.leaflet-tooltip.nt-tip{background:rgba(10,10,14,.96);color:#fff;border:1px solid #5a5a66;border-radius:10px;
  padding:0;box-shadow:0 6px 22px rgba(0,0,0,.7);font-family:Inter,Arial,sans-serif;white-space:normal}
.leaflet-tooltip.nt-tip:before{display:none}
.nt{min-width:250px;padding:11px 13px 10px}
.nt-h{display:flex;justify-content:space-between;align-items:center;gap:10px;font-size:12.5px;font-weight:700}
.nt-badge{font-size:10.5px;font-weight:700;padding:2px 8px;border-radius:999px;letter-spacing:.2px}
.nt-sub{font-size:11px;color:#9aa0aa;margin:3px 0 6px}
.nt-v{display:flex;align-items:baseline;gap:6px}
.nt-v b{font-size:27px;line-height:1.1;color:#ffd166}
.nt-v small{font-size:10.5px;color:#9aa0aa}
.nt-bar{height:5px;border-radius:3px;background:#2a2a33;margin:5px 0 8px;overflow:hidden}
.nt-bar i{display:block;height:100%;border-radius:3px}
.nt-r{display:flex;justify-content:space-between;gap:16px;font-size:12px;padding:2px 0;border-bottom:1px solid rgba(255,255,255,.07)}
.nt-r span{color:#aab0bb}
.nt-r b{font-weight:600;color:#fff;text-align:right}
.nt-sec{font-size:9.5px;letter-spacing:.8px;text-transform:uppercase;color:#7d8490;margin-top:9px}
.nt-f{display:flex;align-items:center;gap:7px;font-size:12px;margin-top:3px;color:#ececf2}
.nt-f i{width:9px;height:9px;border-radius:50%;flex:none;border:1px solid rgba(255,255,255,.35)}
.nt-panel{position:absolute;top:10px;left:56px;z-index:9998;pointer-events:none;background:rgba(10,10,14,.84);
  color:#fff;border:1px solid rgba(255,255,255,.18);border-radius:10px;padding:8px 13px;
  font:12px Inter,Arial,sans-serif;backdrop-filter:blur(4px);max-width:60%}
.nt-panel .t{font-size:13.5px;font-weight:700;margin-bottom:2px}
.nt-panel .s{color:#aab0bb}
.nt-panel b{color:#ffd166}
.nt-legend{position:absolute;bottom:34px;left:10px;z-index:9998;pointer-events:none;background:rgba(10,10,14,.84);
  color:#fff;border:1px solid rgba(255,255,255,.18);border-radius:10px;padding:8px 12px;font:12px Inter,Arial,sans-serif}
.nt-legend .t{font-weight:700;margin-bottom:5px}
.nt-legend div.i{margin-top:3px;white-space:nowrap}
.nt-legend i{display:inline-block;width:12px;height:12px;border-radius:3px;margin-right:7px;vertical-align:-2px;
  border:1px solid rgba(255,255,255,.35)}

.legend.leaflet-control{background:rgba(10,10,14,.88)!important;padding:9px 16px 2px!important;border-radius:12px!important;
  border:1px solid rgba(255,255,255,.16)!important;box-shadow:0 6px 20px rgba(0,0,0,.5);margin:10px!important}
.legend.leaflet-control text{fill:#e9eef8!important;font:11px Inter,Arial,sans-serif!important}
.legend.leaflet-control text.caption{display:none}

@media (max-width:620px){
  .legend.leaflet-control{transform:scale(.72);transform-origin:top right;margin:4px!important}
  .nt-panel{max-width:42%;padding:6px 9px;font-size:11px;top:8px}
  .nt-panel .t{font-size:12px}
  .nt-panel > div:nth-child(n+3){display:none}
  .nt-legend{font-size:11px;padding:6px 9px;max-width:60%}
  .nt-legend div.i{white-space:normal}
}
.legend.leaflet-control .tick line,.legend.leaflet-control .domain{stroke:rgba(255,255,255,.5)!important}
.legend.leaflet-control:after{display:block;color:#fff;font:600 11.5px Inter,Arial,sans-serif;padding:0 0 9px}

.leaflet-bar{border:1px solid rgba(255,255,255,.16)!important;border-radius:10px!important;
  box-shadow:0 4px 14px rgba(0,0,0,.5)!important;overflow:hidden}
.leaflet-bar a,.leaflet-bar a.leaflet-disabled{background-color:rgba(10,10,14,.9)!important;color:#e9eef8!important;
  border-bottom:1px solid rgba(255,255,255,.12)!important}
.leaflet-bar a:hover{background-color:rgba(242,169,59,.22)!important;color:#F2A93B!important}
.leaflet-bar a.leaflet-disabled{color:#5b6475!important}
.leaflet-control-fullscreen a{background-color:#f3f4f8!important;filter:invert(1)}
.leaflet-control-layers{background:rgba(10,10,14,.9)!important;color:#e9eef8!important;border-radius:10px!important;
  border:1px solid rgba(255,255,255,.16)!important;box-shadow:0 4px 14px rgba(0,0,0,.5)!important}
.leaflet-control-layers-toggle{filter:invert(1)}
.leaflet-control-layers-expanded{padding:8px 12px!important;font:12px Inter,Arial,sans-serif}
.leaflet-control-mouseposition{background:rgba(10,10,14,.88)!important;color:#cfd6e6!important;
  border:1px solid rgba(255,255,255,.14);border-radius:8px;padding:3px 9px!important;font:11px Inter,Arial,sans-serif;
  box-shadow:none!important}
.leaflet-control-scale-line{background:rgba(10,10,14,.8)!important;color:#cfd6e6!important;
  border-color:rgba(255,255,255,.55)!important;text-shadow:none!important;font:10.5px Inter,Arial,sans-serif}
.leaflet-control-attribution{background:rgba(10,10,14,.8)!important;color:#9aa6bf!important}
.leaflet-control-attribution a{color:#F2A93B!important}
</style>
"""


CLIP_SCRIPT = """
<script>
(function () {
  function mark() {
    var t = document.querySelectorAll('.legend.leaflet-control .tick text');
    if (!t.length) { return false; }
    var last = t[t.length - 1];
    if (last.textContent.indexOf('\u2265') !== 0) { last.textContent = '\u2265 ' + last.textContent; }
    return true;
  }
  var n = 0, iv = setInterval(function () { if (mark() || ++n > 40) { clearInterval(iv); } }, 150);
})();
</script>
"""


def legend_html(title, items):
    rows = "".join(
        f'<div class="i"><i style="background:{c}"></i>{html_lib.escape(t)}</div>' for c, t in items
    )
    return f'<div class="nt-legend"><div class="t">{html_lib.escape(title)}</div>{rows}</div>'


# 5. SIDEBAR (CASCADING)
_hero_sub = (
    "Công cụ kinh tế lượng không gian mã nguồn mở đo lường hoạt động đô thị từ bức xạ vệ tinh NOAA VIIRS, "
    "phân cụm Local Moran's I và động lực không - thời gian."
    if LANG == "vi"
    else "An open spatial econometrics engine measuring urban activity from NOAA VIIRS orbital radiance, "
         "Local Moran's I clusters, and space-time dynamics."
)
hero(
    L["title"], _hero_sub,
    facts=[
        ("Ảnh vệ tinh" if LANG == "vi" else "Satellite imagery", f"VIIRS, {GEE_SCALE_M:g} m"),
        ("Kiểm định" if LANG == "vi" else "Tests", "Moran's I, LISA"),
        ("Hiệu chỉnh" if LANG == "vi" else "Correction", "FDR Benjamini-Hochberg"),
        ("Ranh giới" if LANG == "vi" else "Boundaries", "GADM 4.1"),
    ],
    lang=LANG,
)

with _bar_brand:
    sidebar_brand("NTL Spatial", "Spatial econometrics" if LANG == "en" else "Kinh tế lượng không gian")


_deck = st.container(border=True)
with _deck:
    if not COUNTRIES:
        st.error(L["no_data"].format(d=DATA_ROOT))
        st.stop()

    _cmd_header = st.empty()
    _row_top = st.columns([6.0, 1.5, 2.5], vertical_alignment="center")
    with _row_top[0]:
        _q = st.text_input(
            "Tra cứu địa phương" if LANG == "vi" else "Find a place", key="loc_q", label_visibility="collapsed",
            placeholder=("Tra cứu nhanh: gõ tên thành phố, huyện hoặc tỉnh (vd: Hà Nội, Paris, Thành Đô) rồi nhấn Enter"
                         if LANG == "vi" else
                         "Quick find: type a city, district or province (e.g. Hanoi, Paris, Chengdu) and press Enter"),
        )
    with _row_top[1]:
        year = st.selectbox(L["year"], YEARS, index=len(YEARS) - 2, help=H["year"], label_visibility="collapsed")
    _run_slot = _row_top[2].empty()

    if _q.strip():
        _PAGE = 6
        if st.session_state.get("loc_q_prev") != _q:
            st.session_state["loc_q_prev"] = _q
            st.session_state["loc_page"] = 0
        with st.spinner("Đang lập chỉ mục địa phương..." if LANG == "vi" else "Indexing places..."):
            _, _n_hits = search_localities(_q, LANG, limit=1)
            _pages = max(1, -(-_n_hits // _PAGE))
            _page = min(max(0, st.session_state.get("loc_page", 0)), _pages - 1)
            st.session_state["loc_page"] = _page
            _hits, _ = search_localities(_q, LANG, limit=_PAGE, offset=_page * _PAGE)
        if not _hits:
            st.caption(("Không tìm thấy địa phương nào khớp. Thử bỏ dấu hoặc viết tên tiếng Anh."
                        if LANG == "vi" else "No matching place. Try another spelling or the English name."))
        else:
            _nv, _nc, _nn = st.columns([1, 6, 1], vertical_alignment="center") if _pages > 1 else (None, st.container(), None)
            with _nc:
                st.caption((f"Tìm thấy {_n_hits:,} kết quả" if LANG == "vi" else f"{_n_hits:,} result(s)")
                           + (f" · trang {_page + 1}/{_pages}" if LANG == "vi" else f" · page {_page + 1}/{_pages}")
                           + (" · bấm vào dòng để chọn" if LANG == "vi" else " · click a row to select"))
            if _pages > 1:
                _nv.button("‹", key="srch_nav_prev", on_click=_loc_page_step, args=(-1,), disabled=_page == 0,
                           help="Trang trước" if LANG == "vi" else "Previous page")
                _nn.button("›", key="srch_nav_next", on_click=_loc_page_step, args=(1,), disabled=_page >= _pages - 1,
                           help="Trang sau" if LANG == "vi" else "Next page")
            for _i, _h in enumerate(_hits):
                sx(st.button, _h["label"], key=f"srch_hit_{_i}", on_click=_pick_locality,
                   args=(_h["ckey"], _h["state"], _h["cfile"]))

    country_keys = sorted(COUNTRIES.keys(), key=lambda k: _natkey(country_label(k, LANG)))
    c_wkey = f"sb_opt_country::{LANG}"
    lang_switched = st.session_state.get("_prev_lang") != LANG
    if lang_switched:
        st.session_state["_prev_lang"] = LANG
        if st.session_state.get("_sel_country") in country_keys:
            st.session_state[c_wkey] = st.session_state["_sel_country"]
    if st.session_state.get(c_wkey) not in country_keys:
        canon_c = st.session_state.get("_sel_country")
        st.session_state[c_wkey] = canon_c if canon_c in country_keys else country_keys[0]

    _loc = st.columns(3, vertical_alignment="bottom")
    sel_country = _loc[0].selectbox(
        L["country"], country_keys, format_func=lambda k: country_label(k, LANG),
        key=c_wkey, help=H["country"],
    )
    st.session_state["_sel_country"] = sel_country
    c_info = COUNTRIES[sel_country]
    country_path = c_info["path"]
    sel_iso = c_info["iso3"]

    states = sorted(
        (s for s in subdirs(country_path) if _dir_has_geojson(os.path.join(country_path, s))),
        key=lambda s: _natkey(clean_state(s, iso=sel_iso, lang=LANG)),
    )
    if not states:
        st.warning(L["no_state"])
        st.stop()

    s_wkey = f"sb_opt_state::{LANG}::{sel_country}"
    if lang_switched and st.session_state.get("_sel_state") in states:
        st.session_state[s_wkey] = st.session_state["_sel_state"]
    if st.session_state.get(s_wkey) not in states:
        canon_s = st.session_state.get("_sel_state")
        st.session_state[s_wkey] = canon_s if canon_s in states else states[0]
    sel_state = _loc[1].selectbox(
        L["state"], states,
        format_func=lambda s: clean_state(s, iso=sel_iso, lang=LANG),
        key=s_wkey, help=H["state"],
    )
    st.session_state["_sel_state"] = sel_state

    counties = list_counties(country_path, sel_state)
    if not counties:
        st.warning(L["no_county"])
        st.stop()

    county_files_sorted = sorted(
        counties.keys(),
        key=lambda f: _natkey(clean_county(counties[f], iso=sel_iso, lang=LANG)),
    )
    f_wkey = f"sb_opt_county::{LANG}::{sel_country}::{sel_state}"
    if lang_switched and st.session_state.get("_sel_county") in county_files_sorted:
        st.session_state[f_wkey] = st.session_state["_sel_county"]
    if st.session_state.get(f_wkey) not in county_files_sorted:
        canon_f = st.session_state.get("_sel_county")
        st.session_state[f_wkey] = canon_f if canon_f in county_files_sorted else county_files_sorted[0]
    sel_county_file = _loc[2].selectbox(
        L["county"], county_files_sorted,
        format_func=lambda f: clean_county(counties[f], iso=sel_iso, lang=LANG),
        key=f_wkey, help=H["county"],
    )
    st.session_state["_sel_county"] = sel_county_file
    raw_county_label = counties[sel_county_file]
    sel_county = clean_county(raw_county_label, iso=sel_iso, lang=LANG)
    file_path = os.path.join(country_path, sel_state, sel_county_file)

    _p1, _p2 = st.columns([4, 1.3], vertical_alignment="bottom")
    with _p1:
        cell_size = st.slider(L["cell"], min_value=500, max_value=5000, value=500, step=500, help=H["cell"])
        if cell_size < 1000:
            st.caption(("Lưới < 1000 m: các ô liền kề không độc lập." if LANG == "vi"
                        else "Grid < 1000 m: neighbouring cells are not independent."))
    with _p2:
        if st.button("Quét lại dữ liệu" if LANG == "vi" else "Rescan data", key="rescan_data",
                     help=("Cập nhật danh sách sau khi thêm quốc gia/tỉnh/huyện mới vào thư mục dữ liệu."
                           if LANG == "vi" else "Refresh the lists after adding a new country/province/district to the data folder.")):
            discover_countries.clear()
            list_counties.clear()
            _name_overrides.clear()
            load_china_districts.clear()
            locality_index.clear()
            st.rerun()

    _active_path = f"{country_label(sel_country, LANG)} / {clean_state(sel_state, iso=sel_iso, lang=LANG)} / {sel_county}"
    _cmd_header.markdown(
        f'<div class="ntl-cmd ntl-cmd-meta">'
        f'<span>{"BẢNG LỆNH QUỸ ĐẠO" if LANG == "vi" else "OBSERVATORY COMMAND BAR"}</span>'
        f'<span class="ntl-cmd-path">{html_lib.escape(_active_path)} · <b>{cell_size:,} m</b> · <b>{year}</b></span>'
        f'</div>',
        unsafe_allow_html=True,
    )

    _msgs = st.container()
    fuse_blocked = False
    try:
        _mt = os.path.getmtime(file_path)
    except OSError:
        _mt = 0.0
    with _msgs:
        with st.spinner("Đang kiểm tra quy mô vùng..." if LANG == "vi" else "Checking area size..."):
            _bs = boundary_stats(file_path, _mt)
        if _bs:
            _est = estimate_grid_cells(_bs["bounds"], _bs["area_km2"], _bs["perimeter_km"], cell_size)
            _a = _bs["area_km2"]
            if _est["blocked"]:
                fuse_blocked = True
                _alt = suggest_cell_size(_bs["bounds"], _a, _bs["perimeter_km"], cell_size)
                if LANG == "vi":
                    _hint = (f"Hãy tăng kích thước ô lên **≥ {_alt:,} m** (hoặc chọn địa phương nhỏ hơn)."
                             if _alt else "Ngay cả ô lớn nhất (5.000 m) vẫn vượt trần, hãy chọn địa phương nhỏ hơn.")
                    st.error(
                        f"**Vùng quá lớn cho lưới {cell_size:,} m.** Diện tích {_a:,.0f} km² ≈ **{_est['n_clip']:,} ô**, "
                        f"vượt/chạm trần {MAX_CELLS:,} ô, chạy tiếp có thể treo máy chủ. {_hint}")
                else:
                    _hint = (f"Raise the cell size to **≥ {_alt:,} m** (or pick a smaller locality)."
                             if _alt else "Even the largest cell (5,000 m) exceeds the cap, pick a smaller locality.")
                    st.error(
                        f"**Area too large for a {cell_size:,} m grid.** {_a:,.0f} km² ≈ **{_est['n_clip']:,} cells**, "
                        f"at/above the {MAX_CELLS:,}-cell cap, running could hang the server. {_hint}")
            elif _est["slow"]:
                st.warning(
                    (f"Vùng lớn: ≈ {_est['n_clip']:,}/{MAX_CELLS:,} ô ({_a:,.0f} km²). Vẫn chạy được nhưng sẽ chậm; "
                     "cân nhắc tăng kích thước ô." if LANG == "vi" else
                     f"Large area: ≈ {_est['n_clip']:,}/{MAX_CELLS:,} cells ({_a:,.0f} km²). It will run but slowly; "
                     "consider a larger cell size."))
            else:
                st.caption((f"{_a:,.0f} km² ≈ {_est['n_clip']:,} ô (trần {MAX_CELLS:,})" if LANG == "vi"
                            else f"{_a:,.0f} km² ≈ {_est['n_clip']:,} cells (cap {MAX_CELLS:,})"))

    with _run_slot:
        run_btn = sx(st.button, L["run"], type="primary", disabled=(not gee_ok) or fuse_blocked, help=H["run"])
    if not gee_ok:
        st.caption(("Chưa kết nối Google Earth Engine." if LANG == "vi" else "Google Earth Engine not connected."))



def run_pipeline():
    monitor = PerformanceRecorder()
    st.session_state["_last_perf_monitor"] = monitor

    stage = "Station 1"
    with st.status(L["st1"].format(s=cell_size), expanded=True) as status:
        try:

            boundary = measured_call(monitor, "boundary.load", gpd.read_file, file_path)
            if boundary.crs is None:
                boundary = boundary.set_crs(epsg=4326)
            boundary = boundary[boundary.geometry.notna() & ~boundary.geometry.is_empty]
            boundary["geometry"] = boundary.geometry.make_valid()
            boundary = boundary[boundary.geometry.type.isin(["Polygon", "MultiPolygon", "GeometryCollection"])]
            boundary = boundary.explode(index_parts=False)
            boundary = boundary[boundary.geometry.type.isin(["Polygon", "MultiPolygon"])]
            if boundary.empty:
                raise ValueError("Boundary has no polygon geometry.")
            boundary_wgs = gpd.GeoDataFrame(geometry=[union_geoms(boundary.to_crs(4326))], crs=4326)
            del boundary

            bx0, by0, bx1, by1 = boundary_wgs.total_bounds
            utm_scope = utm_applicability_screen((bx0, by0, bx1, by1))
            if utm_scope["unsupported"]:
                raise ValueError(
                    f"G11: Geographic bounds ({utm_scope['status']}) are outside the scientifically "
                    "supported single-UTM workflow; select a more local region."
                )
            if utm_scope["requires_geodesic_validation"]:
                st.warning(
                    "G11: Vùng quá rộng cho một phép chiếu UTM duy nhất; diện tích/khoảng cách "
                    "phải được đối chiếu trắc địa trước khi suy luận khoa học."
                    if LANG == "vi" else
                    "G11: Extent is broad for one UTM zone; geodesic area/distance "
                    "validation is required before scientific interpretation."
                )
            epsg = get_dynamic_utm_crs((bx0 + bx1) / 2, (by0 + by1) / 2)
            boundary_utm = boundary_wgs.to_crs(epsg=epsg)

            grid = measured_call(monitor, "grid.build", build_grid, boundary_utm, cell_size)
            del boundary_utm
            st.write(L["ok1"].format(n=len(grid), s=cell_size, e=epsg))


            stage = "Station 2"
            grid_wgs = grid.to_crs(epsg=4326)
            gx0, gy0, gx1, gy1 = grid_wgs.total_bounds
            pad = 0.005
            bbox = (round(gx0 - pad, 5), round(gy0 - pad, 5), round(gx1 + pad, 5), round(gy1 + pad, 5))
            _download_tiles = len(tile_bboxes(bbox, GEE_SCALE_M, band_count=6))
            status.update(label=L["st2_tiles"].format(n=_download_tiles))
            tif_bytes = measured_call(monitor, "ntl.ee_download", fetch_ntl_raster, bbox, year_id=int(year))
            st.write(L["ok2"].format(y=year))


            stage = "Station 3"
            status.update(label=L["st3"])

            from rasterio.io import MemoryFile

            with MemoryFile(tif_bytes) as mf, mf.open() as src:
                orig_dtype = src.dtypes[0]
                arr = read_valid_band(src, clip_negative=False)
            raster_q = raster_report(arr)  # report missing pixels before clipping valid negatives
            del arr
            st.write(f"Raster dtype gốc: {orig_dtype} → float32")

            a02_started = perf_counter()
            schema_info = quality_raster_schema(tif_bytes, trusted_producer=True)
            schema_s = round(perf_counter() - a02_started, 4)

            if schema_info["supported"]:
                a02_timings = {
                    "schema_validation_s": schema_s,
                    "schema_status": schema_info["status"],
                    "grid_cells": len(grid),
                }
                extracted = measured_call(
                    monitor,
                    "ntl.zonal_mean",
                    zonal_mean_multiband,
                    tif_bytes,
                    grid_wgs,
                    bands=(1, 2, 3, 4, 5, 6),
                    names=("ntl_mean",) + QUALITY_BANDS,
                    clip_bands=(1,),
                    timings=a02_timings,
                )
                ntl_raw = pd.to_numeric(extracted["ntl_mean"], errors="coerce")
                dq_missing = ~np.isfinite(ntl_raw)
                n_stat_nan = int(dq_missing.sum())
                n_merge_miss = 0
                grid["dq_stat_missing"] = dq_missing.to_numpy(dtype=bool)
                grid["ntl_mean"] = ntl_raw.fillna(0.0).clip(lower=0.0).to_numpy(dtype=float)
                cell_q = cell_report(len(grid), n_stat_nan, n_merge_miss, grid["ntl_mean"].to_numpy())
                q_only = extracted[list(QUALITY_BANDS)].copy()
                q_started = perf_counter()
                quality = measured_call(
                    monitor, "a02.cell_quality", finalize_quality_frame, q_only, schema_info,
                )
                a02_timings["quality_status_s"] = round(perf_counter() - q_started, 4)
                monitor.attach_details("a02.cell_quality", a02_timings)
            else:
                ntl_raw = measured_call(
                    monitor, "ntl.zonal_mean", zonal_stat,
                    tif_bytes, grid_wgs, stat="mean", clip_negative=True, fill_missing=None, band=1,
                )
                dq_missing = ~np.isfinite(ntl_raw)
                n_stat_nan = int(dq_missing.sum())
                n_merge_miss = 0
                grid["dq_stat_missing"] = dq_missing.to_numpy(dtype=bool)
                grid["ntl_mean"] = ntl_raw.fillna(0.0).clip(lower=0.0).to_numpy(dtype=float)
                cell_q = cell_report(len(grid), n_stat_nan, n_merge_miss, grid["ntl_mean"].to_numpy())
                a02_timings = {
                    "schema_validation_s": schema_s,
                    "schema_status": schema_info["status"],
                    "grid_cells": len(grid),
                }
                q_nan = pd.DataFrame(np.nan, index=range(len(grid)), columns=QUALITY_BANDS)
                quality = measured_call(
                    monitor, "a02.cell_quality", finalize_quality_frame, q_nan, schema_info,
                )
                monitor.attach_details("a02.cell_quality", a02_timings)

            raster_q["quality_band_schema"] = quality.attrs["quality_raster_schema"]
            grid = pd.concat([grid.reset_index(drop=True), quality], axis=1)

            status.update(label="Trạm 3/3 · Đang tính Moran's I toàn cục (hoán vị)..." if LANG == "vi"
                          else "Station 3/3 · Computing global Moran's I (permutations)...")

            try:  # Moran's I
                moran = measured_call(monitor, "ntl.global_moran", morans_i,
                                      grid, grid["ntl_mean"].to_numpy(dtype=float), cell_size)
            except Exception:  # noqa: BLE001
                moran = None
            st.write(L["ok3"])

            cent_utm = grid.geometry.centroid
            cent_wgs = gpd.GeoSeries(cent_utm, crs=grid.crs).to_crs(epsg=4326)
            grid_wgs_geom = gpd.GeoSeries(grid_wgs.geometry.values, crs=4326)
            try:
                grid_wgs_disp = gpd.GeoSeries(
                    shapely.set_precision(np.asarray(grid_wgs_geom.values), 1e-6), crs=4326,
                )
            except Exception:  # noqa: BLE001
                grid_wgs_disp = grid_wgs_geom

            status.update(label=L["st4"], state="complete", expanded=False)
        except LookupError:
            status.update(state="error")
            st.error(L["err_empty"].format(y=year))
            monitor.finish_pipeline(success=False)
            return None
        except ConnectionError as e:
            status.update(state="error")
            st.error(L["err_http"].format(c=str(e).split(":")[-1]))
            monitor.finish_pipeline(success=False)
            return None
        except Exception as e:  # noqa: BLE001
            status.update(state="error")
            st.error(f"{L['err_stage'].format(s=stage)}: {e}")
            monitor.finish_pipeline(success=False)
            return None

    monitor.finish_pipeline(success=True)
    return {
        "perf_monitor": monitor,
        "grid_utm": grid,
        "grid_wgs_geom": grid_wgs_geom,
        "grid_wgs_disp": grid_wgs_disp,
        "cent_utm_x": cent_utm.x.to_numpy(),
        "cent_utm_y": cent_utm.y.to_numpy(),
        "lon_c": cent_wgs.x.to_numpy(),
        "lat_c": cent_wgs.y.to_numpy(),
         "boundary_wgs": boundary_wgs,
         "epsg": epsg,
         "country_raw": sel_country,
         "country_names": {"vi": country_label(sel_country, "vi"), "en": country_label(sel_country, "en")},
         "state_raw": sel_state,
         "state_names": {
             "vi": clean_state(sel_state, iso=sel_iso, lang="vi"),
             "en": clean_state(sel_state, iso=sel_iso, lang="en"),
         },
         "state_name": clean_state(sel_state, iso=sel_iso, lang=LANG),
         "district_raw": raw_county_label,
         "district_names": {
             "vi": clean_county(raw_county_label, iso=sel_iso, lang="vi"),
             "en": clean_county(raw_county_label, iso=sel_iso, lang="en"),
         },
         "district": sel_county,
         "iso3": sel_iso,
         "size": cell_size,
         "year": int(year),
         "moran": moran,
         "data_quality": {"raster": raster_q, "cells": cell_q},
         "provenance": {"ntl_dataset": GEE_DATASET, "ntl_scale_m": GEE_SCALE_M,
                        "utm_scope_status": utm_scope["status"], **PIPELINE_PROVENANCE},
         "tif_bytes": tif_bytes,
         "ts": datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M UTC"),
    }


if run_btn and not fuse_blocked:
    st.session_state["result"] = run_pipeline()
    if st.session_state["result"]:
        st.toast(L["st4"])

res = st.session_state.get("result")
if not res:
    if st.session_state.get("_last_perf_monitor") is not None:
        render_performance_panel(st.session_state["_last_perf_monitor"], lang=LANG)
    st.markdown(
        '<div class="ntl-flow-strip">'
        f'<span><b>01</b>{"Chọn ranh giới GADM v4.1" if LANG == "vi" else "Select GADM v4.1 boundary"}</span>'
        f'<span><b>02</b>{"Trích xuất VIIRS & A02 trong RAM" if LANG == "vi" else "Extract VIIRS & A02 in RAM"}</span>'
        f'<span><b>03</b>{"Kiểm định LISA (999 perms + BH-FDR)" if LANG == "vi" else "Run LISA (999 perms + BH-FDR)"}</span>'
        f'<span><b>04</b>{"Xuất CSV / GeoJSON tái lập" if LANG == "vi" else "Export reproducible CSV / GeoJSON"}</span>'
        '</div>',
        unsafe_allow_html=True,
    )
    st.stop()


grid_utm = res["grid_utm"].reset_index(drop=True)
size, yr, epsg = res["size"], res["year"], res["epsg"]
_cn = res.get("country_names") or {lg: country_label(res["country_raw"], lg) for lg in ("vi", "en")}
country_disp = _cn[LANG]
state_disp = res.get("state_names", {}).get(LANG, res["state_name"])
district = res.get("district_names", {}).get(LANG, res["district"])
place = f"{country_disp} / {state_disp} / {district}"

n = len(grid_utm)
ntl = grid_utm["ntl_mean"].to_numpy(dtype=float)
area = grid_utm["area_km2"].to_numpy(dtype=float)
sol_cell = ntl * area
sol = float(sol_cell.sum())
w_mean = float(np.average(ntl, weights=area)) if area.sum() > 0 else 0.0
ser = pd.Series(ntl)
rank = ser.rank(method="min", ascending=False).astype(int).to_numpy()
pctile = (ser.rank(pct=True, method="average") * 100).round(1).to_numpy()
ratio = ntl / w_mean if w_mean > 0 else np.zeros(n)
share = sol_cell / sol * 100 if sol > 0 else np.zeros(n)
codes = class_codes(ntl)
q25, q75 = float(np.quantile(ntl, 0.25)), float(np.quantile(ntl, 0.75))
std_ntl = float(ntl.std())
zscore = (ntl - ntl.mean()) / std_ntl if std_ntl > 0 else np.zeros(n)
local_codes = np.select([ntl <= 0, ntl >= q75, ntl <= q25], [3, 0, 2], default=1)
is_border = area < 0.99 * (size / 1000.0) ** 2
px_per_cell = round((size / GEE_SCALE_M) ** 2, 1)

lit_ntl = ntl[ntl > 0]

if len(lit_ntl) > 10:

    vmax_dynamic = float(np.quantile(lit_ntl, 0.99))
else:
    vmax_dynamic = float(ntl.max())


vmax = vmax_dynamic if vmax_dynamic > 0.1 else 1.0

if "cent_utm_x" in res and "cent_utm_y" in res and "lon_c" in res and "lat_c" in res:
    cent_utm_x, cent_utm_y = res["cent_utm_x"], res["cent_utm_y"]
    lon_c, lat_c = res["lon_c"], res["lat_c"]
else:
    cent_utm = grid_utm.geometry.centroid
    cent_wgs = gpd.GeoSeries(cent_utm, crs=grid_utm.crs).to_crs(epsg=4326)
    cent_utm_x, cent_utm_y = cent_utm.x.to_numpy(), cent_utm.y.to_numpy()
    lon_c, lat_c = cent_wgs.x.to_numpy(), cent_wgs.y.to_numpy()

if "grid_wgs_disp" in res:
    grid_wgs_disp = res["grid_wgs_disp"]
else:
    _wgs_tmp = gpd.GeoSeries(grid_utm.to_crs(epsg=4326).geometry.values, crs=4326)
    try:
        grid_wgs_disp = gpd.GeoSeries(shapely.set_precision(np.asarray(_wgs_tmp.values), 1e-6), crs=4326)
    except Exception:  # noqa: BLE001
        grid_wgs_disp = _wgs_tmp

st.divider()
with st.container(border=True):
    place_banner(place, [
        ("Năm" if LANG == "vi" else "Year", str(yr)),
        ("Ô lưới" if LANG == "vi" else "Cell size", f"{size} m"),
        ("Hệ tọa độ" if LANG == "vi" else "CRS", f"EPSG:{epsg}"),
        ("Điểm ảnh mỗi ô" if LANG == "vi" else "Pixels per cell", f"{px_per_cell}"),
    ], signature=(cent_utm_x, cent_utm_y, ntl),
       coord=(float(np.mean(lat_c)), float(np.mean(lon_c))))
    c1, c2, c3, c4, c5, c6 = st.columns(6)
    c1.metric(L["m_cells"], f"{n:,}", help="Tổng số ô lưới sau khi cắt theo ranh giới." if LANG == "vi" else "Total grid cells after clipping.")
    c2.metric(L["m_mean"], f"{w_mean:.2f}", help="NTL trung bình có trọng số diện tích (nW/cm²/sr)." if LANG == "vi" else "Area-weighted mean NTL (nW/cm²/sr).")
    c3.metric(L["m_max"], f"{ntl.max():.2f}", help="Giá trị NTL của ô sáng nhất." if LANG == "vi" else "NTL of the brightest cell.")
    c4.metric(L["m_sol"], f"{sol:,.1f}", help="SOL = Σ(NTL × diện tích). Tổng ánh sáng của địa phương." if LANG == "vi" else "SOL = Σ(NTL × area). Total light of the locality.")
    c5.metric(L["m_area"], f"{area.sum():,.1f} km²", help="Tổng diện tích các ô sau khi cắt." if LANG == "vi" else "Total area of clipped cells.")
    c6.metric(L["m_lit"], f"{(ntl > 0).mean() * 100:.0f}%", help="Tỷ lệ ô có NTL > 0." if LANG == "vi" else "Share of cells with NTL > 0.")
st.write("")

split_view = st.toggle(
    "⫼ " + ("Xem song song Bản đồ | Dữ liệu" if LANG == "vi" else "Side-by-side Map | Data"),
    value=False, key="split_view",
    help=("Hiện bản đồ và dữ liệu cạnh nhau trong cùng một tab; bản đồ được ghim khi cuộn phần dữ liệu. "
          if LANG == "vi" else
          "Shows the map and the data next to each other in one tab; the map stays pinned while you scroll the data. "),
)
if split_view:
    _tab_ids = ["split", "lisa", "guide"]
    _tab_labels = {
        "split": "⫼ " + L["tab_map"] + " | " + L["tab_data"],
        "lisa": "LISA · Panel",
        "guide": L["tab_guide"],
    }
    if st.session_state.get("active_main_tab") not in _tab_ids:
        st.session_state["active_main_tab"] = "split"
else:
    _tab_ids = ["map", "data", "lisa", "guide"]
    _tab_labels = {
        "map": L["tab_map"],
        "data": L["tab_data"],
        "lisa": "LISA · Panel",
        "guide": L["tab_guide"],
    }
    if st.session_state.get("active_main_tab") not in _tab_ids:
        st.session_state["active_main_tab"] = "map"

with st.container(key="main_nav_tabs"):
    _active_tab = st.radio(
        "Main sections",
        _tab_ids,
        format_func=lambda k: _tab_labels[k],
        key="active_main_tab",
        horizontal=True,
        label_visibility="collapsed",
    )

_tab_body = st.container(key="main_tab_panel")
if split_view and _active_tab == "split":
    with _tab_body:
        _col_map, _col_data = st.columns(2, gap="medium")
    tab_map = _col_map
    tab_data = _col_data
    _col_map.markdown('<span class="split-map-anchor"></span>', unsafe_allow_html=True)
    st.markdown(
        """<style>

        [data-testid="stMainBlockContainer"], .block-container{max-width:min(97vw,1800px)!important}

        div[data-testid="stColumn"]:has(.split-map-anchor), div[data-testid="column"]:has(.split-map-anchor){
          position:sticky!important;top:3.6rem;align-self:flex-start!important;
          max-height:calc(100vh - 4.2rem);overflow-y:auto;overflow-x:hidden}

        [data-testid="stMetricValue"] > div, [data-testid="stMetricLabel"] p, [data-testid="stMetricLabel"] > div{
          white-space:normal!important;overflow:visible!important;text-overflow:clip!important}
        [data-testid="stMetricValue"]{font-size:clamp(1.1rem,1.9vw,1.9rem)!important}
        @media (max-width:900px){
          div[data-testid="stColumn"]:has(.split-map-anchor), div[data-testid="column"]:has(.split-map-anchor){
            position:static!important;max-height:none;overflow:visible}}
        </style>""",
        unsafe_allow_html=True,
    )
else:
    tab_map = _tab_body
    tab_data = _tab_body
tab_lisa = _tab_body
tab_guide = _tab_body


if _active_tab in ("map", "split"):
  with tab_map:
    with st.expander(("Tùy chỉnh hiển thị bản đồ" if LANG == "vi" else "Map display options"), expanded=True):
        cA, cB, cC = st.columns([2.4, 2.4, 2])
        color_mode = cA.radio(
            L["color_mode"], ["ntl", "class", "local"], index=0, horizontal=True,
            format_func=lambda k: L["color_names"][k], key="color_mode", help=H["color_mode"],
        )
        scale_mode = cB.radio(
            L["scale"], ["linear", "sqrt", "log"], index=1, horizontal=True,
            format_func=lambda k: L["scale_names"][k], key="scale_mode",
            disabled=(color_mode != "ntl"), help=H["scale"],
        )
        opacity = cC.slider(L["opacity"], 0.3, 1.0, 0.85, 0.05, key="opacity", help=H["opacity"])

        st.divider()
        cD, cE, cF, cG = st.columns(4)
        hide0 = cD.toggle(L["hide0"], value=False, key="hide0", help=H["hide0"])
        hl_top = cE.toggle(L["hl"], value=True, key="hl_top", help=H["hl"])
        borders = cF.toggle(L["borders"], value=False, key="borders", help=H["borders"])
        mask_on = cG.toggle(L["mask"], value=True, key="mask_on", help=H["mask"])


    v_disp = np.round(ntl, 3)
    map_idx = np.flatnonzero(v_disp > 0) if hide0 else np.arange(n, dtype=np.int64)
    if map_idx.size > RENDER_CAP:
        st.warning(L["render_cap"].format(n=int(map_idx.size), c=RENDER_CAP))
        part = np.argpartition(v_disp[map_idx], -RENDER_CAP)[-RENDER_CAP:]
        map_idx = map_idx[part[np.argsort(v_disp[map_idx[part]])[::-1]]]

    geo = gpd.GeoDataFrame(
        {
            "g": grid_utm["grid_id"].to_numpy(dtype="int32")[map_idx],
            "a": np.round(area[map_idx], 4).astype("float32"),
            "v": v_disp[map_idx].astype("float32"),
            "o": np.round(sol_cell[map_idx], 3).astype("float32"),
            "r": np.round(ratio[map_idx], 2).astype("float32"),
            "k": rank[map_idx].astype("int32"),
            "p": np.round(pctile[map_idx], 1).astype("float32"),
            "s": np.round(share[map_idx], 4).astype("float32"),
            "z": np.round(zscore[map_idx], 2).astype("float32"),
            "c": codes[map_idx].astype("int32"),
            "l": local_codes[map_idx].astype("int32"),
            "y": np.round(lat_c[map_idx], 5).astype("float32"),
            "x": np.round(lon_c[map_idx], 5).astype("float32"),
        },
        geometry=grid_wgs_disp.iloc[map_idx].values,
        crs=4326,
    )

    bw = res["boundary_wgs"]
    bminx, bminy, bmaxx, bmaxy = bw.total_bounds
    init_center = [float((bminy + bmaxy) / 2), float((bminx + bmaxx) / 2)]
    init_zoom = compute_bounds_zoom(bminx, bminy, bmaxx, bmaxy, width_px=900, height_px=680)
    m = folium.Map(
        location=init_center,
        zoom_start=init_zoom, min_zoom=2, tiles=None, control_scale=True, prefer_canvas=True,
    )
    folium.TileLayer(tiles=TILE_DARK, attr="Esri, HERE, Garmin", name=L["tile_dark"], show=True).add_to(m)
    folium.TileLayer(tiles=TILE_SAT, attr="Esri, Maxar, Earthstar Geographics", name=L["tile_sat"], show=False).add_to(m)
    folium.TileLayer(tiles=TILE_LIGHT, attr="Esri, HERE, Garmin", name=L["tile_light"], show=False).add_to(m)
    folium.TileLayer(tiles=TILE_STREET, attr="Esri, HERE, Garmin, OpenStreetMap contributors",
                     name=L["tile_street"], show=False).add_to(m)
    m.get_root().header.add_child(folium.Element(MAP_CSS))

    colormap = make_colormap(scale_mode, vmax, L["caption"].format(y=yr))
    m.get_root().header.add_child(folium.Element(
        "<style>.legend.leaflet-control:after{content:"+ json.dumps(L["caption"].format(y=yr), ensure_ascii=False) + "}</style>"))

    def style_fn(feature):
        p = feature["properties"]
        v = min(max(float(p.get("v") or 0.0), 0.0), vmax)
        if color_mode == "class":
            fill_c = CLASS_COLORS[int(p.get("c", 4))]
            fo = 0.18 if v <= 0 else opacity
        elif color_mode == "local":
            fill_c = LOCAL_COLORS[int(p.get("l", 3))]
            fo = 0.18 if v <= 0 else opacity
        else:
            fill_c = colormap(v)
            if v <= 0:
                fo = 0.10
            elif v < vmax * 0.02:
                fo = opacity * 0.55
            else:
                fo = opacity
        if borders:
            return {"fillColor": fill_c, "color": "#3a3a44", "weight": 0.5, "opacity": 0.9, "fillOpacity": fo}

        return {"fillColor": fill_c, "color": fill_c, "weight": 0.6, "opacity": min(fo, 0.9), "fillOpacity": fo}


    bclean = bw[bw.geometry.type.isin(["Polygon", "MultiPolygon"])]
    if mask_on:
        try:
            outside = shapely.make_valid(shapely.box(-180, -85, 180, 85).difference(union_geoms(bclean)))
            mgroup = folium.FeatureGroup(name=L["layer_mask"], show=True)
            folium.GeoJson(
                gpd.GeoDataFrame(geometry=[outside], crs=4326), interactive=False,
                style_function=lambda _: {"fillColor": "#000000", "fillOpacity": 0.55, "weight": 0, "opacity": 0},
            ).add_to(mgroup)
            mgroup.add_to(m)
        except Exception:  # noqa: BLE001
            pass

    grid_layer = folium.GeoJson(
        geo[["g", "a", "v", "o", "r", "k", "p", "s", "z", "c", "l", "y", "x", "geometry"]],
        name=L["layer_grid"],
        style_function=style_fn,
        highlight_function=lambda f: {"weight": 2.4, "color": "#00e5ff", "opacity": 1, "fillOpacity": 0.97},
    )
    grid_layer.add_to(m)

    tooltip_cfg = {
        "t": L["tt"], "n": f"{n:,}", "vmax": vmax, "place": district, "year": yr, "unit": "nW/cm²/sr",
        "cc": CLASS_COLORS, "tc": CLASS_TEXT_COLORS, "lc": LOCAL_COLORS,
        "short": L["short"], "dev": L["dev"], "rank": L["rank"],
    }
    RichTooltip(grid_layer, tooltip_cfg).add_to(m)
    fit_bounds_on_load(m, [[bminy, bminx], [bmaxy, bmaxx]])

    if hl_top and ntl.max() > 0:
        top_k_n = min(10, len(ntl))
        top_pos = np.argpartition(ntl, -top_k_n)[-top_k_n:]
        top_pos = top_pos[np.argsort(ntl[top_pos])[::-1]]
        top_geo = gpd.GeoDataFrame(geometry=grid_wgs_disp.iloc[top_pos].values, crs=4326)
        folium.GeoJson(
            top_geo, name=L["layer_top"], interactive=False,
            style_function=lambda _: {"fill": False, "color": "#00e5ff", "weight": 2.6, "dashArray": "5 4"},
        ).add_to(m)


    bgroup = folium.FeatureGroup(name=L["layer_bound"], show=True)
    folium.GeoJson(bclean, interactive=False,
                   style_function=lambda _: {"fill": False, "color": "#ffffff", "weight": 9, "opacity": 0.12}).add_to(bgroup)
    folium.GeoJson(bclean, interactive=False,
                   style_function=lambda _: {"fill": False, "color": "#ffffff", "weight": 2.2, "opacity": 1}).add_to(bgroup)
    bgroup.add_to(m)


    if color_mode == "ntl":
        colormap.add_to(m)
        if float(ntl.max()) > vmax + 1e-9:
            m.get_root().html.add_child(folium.Element(CLIP_SCRIPT))
    elif color_mode == "class":
        items = [(CLASS_COLORS[i], f"{THRESH_TEXT[i]} · {L['short'][i]}") for i in range(5)]
        m.get_root().html.add_child(folium.Element(legend_html(L["legend_class"], items)))
    else:
        order = [0, 1, 2, 3]
        items = [(LOCAL_COLORS[i], L["rank"][i].split(" (")[0]) for i in order]
        m.get_root().html.add_child(folium.Element(legend_html(L["legend_local"], items)))


    panel = (
        f'<div class="nt-panel"><div class="t">{html_lib.escape(district)}</div>'
        f'<div class="s">{html_lib.escape(country_disp)} / {html_lib.escape(state_disp)}</div>'
        f'<div class="s">{yr} · {size} m · {n:,} {"ô" if LANG == "vi" else "cells"}</div>'
        f'<div>{L["p_mean"]} <b>{w_mean:.2f}</b> · {L["p_max"]} <b>{ntl.max():.2f}</b> · '
        f'{L["p_lit"]} <b>{(ntl > 0).mean() * 100:.0f}%</b></div></div>'
    )
    m.get_root().html.add_child(folium.Element(panel))

    Fullscreen(position="topleft").add_to(m)
    MousePosition(position="bottomleft", num_digits=5, prefix="Lat/Lon").add_to(m)
    MiniMap(toggle_display=True, minimized=True, position="bottomright", tile_layer="CartoDB dark_matter").add_to(m)
    folium.LayerControl(collapsed=True, position="topright").add_to(m)

    map_key = (f"ntl_map_{LANG}_{color_mode}_{scale_mode}_{opacity}_{hide0}_{hl_top}_{borders}_{mask_on}_"
               f"{res['ts']}")
    figure_plate(
        "PLATE I",
        "Bức xạ ánh sáng ban đêm VIIRS" if LANG == "vi" else "VIIRS Nighttime Radiance",
        f"{yr} · {size:,} m UTM · EPSG:{epsg}",
    )
    try:
        st_folium(
            m, use_container_width=True, height=680,
            center=init_center, zoom=init_zoom, returned_objects=[], key=map_key,
        )
    except TypeError:
        try:
            st_folium(m, height=680, center=init_center, zoom=init_zoom, returned_objects=[], key=map_key)
        except TypeError:
            st_folium(m, height=680, returned_objects=[], key=map_key)


export_df = pd.DataFrame(
    {
        "iso3": res["iso3"],
        "country": _cn["en"],
        "province": state_disp,
        "district": district,
        "grid_id": grid_utm["grid_id"].to_numpy(dtype="int64"),
        "year": yr,
        "cell_size_m": size,
        "centroid_lon": np.round(lon_c, 6),
        "centroid_lat": np.round(lat_c, 6),
        f"centroid_x_epsg{epsg}": np.round(cent_utm_x, 1),
        f"centroid_y_epsg{epsg}": np.round(cent_utm_y, 1),
        "area_km2": np.round(area, 6),
        "is_border_cell": is_border.astype(int),
        "ntl_mean": np.round(ntl, 4),
        "ntl_sol": np.round(sol_cell, 4),
        "ntl_log": np.round(np.log1p(ntl), 6),
        "ntl_zscore": np.round(zscore, 4),
        "ntl_rank": rank,
        "ntl_pctile": pctile,
        "ntl_vs_mean": np.round(ratio, 4),
        "sol_share_pct": np.round(share, 5),
        "ntl_class": codes + 1,
        "ntl_class_label": np.array(TEXT["en"]["dev"])[codes],
        "ntl_local_grp": local_codes + 1,
    }
)

export_df = pd.concat([export_df, grid_utm.filter(regex=r"^dq_").reset_index(drop=True)], axis=1)

top10_n = max(1, int(math.ceil(n * 0.10)))
top10_share = float(np.sort(sol_cell)[::-1][:top10_n].sum() / sol * 100) if sol > 0 else 0.0
gini_v = gini(sol_cell)
lit_share = float((ntl > 0).mean() * 100)
dark_area = float(area[ntl <= 0].sum() / max(area.sum(), 1e-12) * 100)
cv = std_ntl / ntl.mean() if ntl.mean() > 0 else 0.0
skew = float(ser.skew()) if n > 2 and std_ntl > 0 else 0.0
moran = res.get("moran")

if _active_tab in ("data", "split"):
  with tab_data:
    st.caption(L["csv_note"])
    if size < 1000:
        st.warning(L["quality_warn"].format(s=size, px=px_per_cell))


    with st.container(border=True):
        st.subheader(L["sec_take"], help=H["sec_take"])
        imax = int(np.argmax(ntl))
        gdesc = L["gdesc"][0 if gini_v < 0.4 else (1 if gini_v < 0.6 else 2)]
        take_lines = [
            L["take"][0].format(gid=int(grid_utm["grid_id"].iloc[imax]), lat=lat_c[imax], lon=lon_c[imax],
                                mx=float(ntl[imax]), ratio=float(ratio[imax])),
            L["take"][1].format(top10=top10_share, gini=gini_v, gdesc=gdesc),
            L["take"][2].format(lit=lit_share, dark=dark_area),
        ]
        if moran:
            if moran["p"] < 0.05 and moran["I"] > moran["E"]:
                mdesc = L["mdesc"][0]
            elif moran["p"] < 0.05:
                mdesc = L["mdesc"][2]
            else:
                mdesc = L["mdesc"][1]
            take_lines.append(L["take"][3].format(mi=moran["I"], mp=fmt_p(moran["p"], moran.get("perms"), prefix=True), mdesc=mdesc))
        take_lines.append(L["take"][4].format(border=int(is_border.sum()), n=n))
        st.info("\n\n".join(take_lines))

    try:
        from ntl.quality_ui import render_quality_panel
        render_quality_panel(res=res, grid_utm=grid_utm, lang=LANG, ee=ee, dataset=GEE_DATASET, scale_m=GEE_SCALE_M)
    except Exception as e:  # noqa: BLE001
        st.warning(f"Không hiển thị được khối chất lượng dữ liệu: {e}")

    col_l, col_r = st.columns(2)


    with col_l:
        with st.expander(L["sec_overview"], expanded=False):
            bcx, bcy = (bminx + bmaxx) / 2, (bminy + bmaxy) / 2
            ov_vals = [
                place, res["iso3"] or "-", f"{yr} / {size} m",
                f"{n:,} ({n - int(is_border.sum()):,} / {int(is_border.sum()):,})",
                f"{area.sum():,.2f} km²", f"{bcy:.4f}, {bcx:.4f}", f"EPSG:{epsg} (UTM)", res["ts"],
            ]
            sx(st.dataframe, pd.DataFrame({L["ov_cols"][0]: L["ov_rows"], L["ov_cols"][1]: ov_vals}), hide_index=True)


    with col_r:
        st.subheader(L["sec_stats"], help=H["sec_stats"])
        stat_vals = [
            f"{w_mean:.3f}", f"{ntl.mean():.3f}", f"{np.median(ntl):.3f}", f"{std_ntl:.3f}",
            f"{cv:.2f}", f"{skew:.2f}",
            f"{ntl.min():.3f}", f"{q25:.3f}", f"{q75:.3f}",
            f"{np.quantile(ntl, 0.90):.3f}", f"{np.quantile(ntl, 0.99):.3f}", f"{ntl.max():.3f}",
            f"{gini_v:.3f}", f"{lit_share:.1f}%", f"{top10_share:.1f}%",
        ]
        sx(st.dataframe,
           pd.DataFrame({L["stat_cols"][0]: L["stat_rows"], L["stat_cols"][1]: stat_vals}),
           hide_index=True, height=320)

    # Moran's I
    st.subheader(L["sec_spatial"], help=H["sec_spatial"])
    if moran:
        k1, k2, k3, k4 = st.columns(4)
        k1.metric(L["mi_I"], f"{moran['I']:.3f}", help="Moran's I toàn cục: >0 tụ cụm, ≈0 ngẫu nhiên, <0 xen kẽ." if LANG == "vi" else "Global Moran's I: >0 clustered, ≈0 random, <0 alternating.")
        k2.metric(L["mi_E"], f"{moran['E']:.4f}", help="Giá trị kỳ vọng khi ngẫu nhiên hoàn toàn = −1/(n−1)." if LANG == "vi" else "Expected value under randomness = −1/(n−1).")
        k3.metric(L["mi_p"], fmt_p(moran["p"], moran.get("perms")),
                  help=("p-value giả từ hoán vị; < 0,05 là có ý nghĩa. Dấu ≤ nghĩa là chạm mức sàn 1/(số hoán vị+1): "
                        "tăng số hoán vị nếu cần p chính xác hơn." if LANG == "vi" else
                        "Permutation pseudo p-value; < 0.05 is significant. '≤' means it hit the floor 1/(permutations+1): "
                        "raise the permutations for a finer p."))
        k4.metric(L["mi_k"], f"{moran['k']:.2f}", help="Số láng giềng Queen trung bình mỗi ô (tối đa 8)." if LANG == "vi" else "Average Queen neighbours per cell (max 8).")
        st.caption(L["mi_note"].format(k=moran["perms"]))
    else:
        st.caption(L["mi_na"])


    st.subheader(L["sec_class"], help=H["sec_class"])
    cls = (
        pd.DataFrame({"code": codes, "area": area, "sol": sol_cell})
        .groupby("code").agg(cells=("area", "size"), area=("area", "sum"), sol=("sol", "sum"))
        .reindex(range(5), fill_value=0)
    )
    tot_area = max(area.sum(), 1e-12)
    cls_tbl = pd.DataFrame(
        {
            L["cls_cols"][0]: L["dev"],
            L["cls_cols"][1]: THRESH_TEXT,
            L["cls_cols"][2]: cls["cells"].astype(int).to_numpy(),
            L["cls_cols"][3]: np.round(cls["cells"].to_numpy() / n * 100, 1),
            L["cls_cols"][4]: np.round(cls["area"].to_numpy() / tot_area * 100, 1),
            L["cls_cols"][5]: np.round(cls["sol"].to_numpy() / sol * 100 if sol > 0 else np.zeros(5), 1),
        }
    )
    sx(
        st.dataframe, cls_tbl, hide_index=True,
        column_config={
            L["cls_cols"][3]: st.column_config.ProgressColumn(L["cls_cols"][3], min_value=0, max_value=100, format="%.1f%%"),
            L["cls_cols"][4]: st.column_config.ProgressColumn(L["cls_cols"][4], min_value=0, max_value=100, format="%.1f%%"),
            L["cls_cols"][5]: st.column_config.ProgressColumn(L["cls_cols"][5], min_value=0, max_value=100, format="%.1f%%"),
        },
    )

    # Histogram
    st.subheader(L["sec_hist"], help=H["sec_hist"])
    edges = [-0.001, 0, 1, 2, 5, 10, 15, 25, 40, 80, np.inf]
    binned = pd.cut(ntl, bins=edges, labels=L["hist_bins"]).value_counts()
    hist_df = pd.DataFrame({"bin": list(L["hist_bins"]), "cells": [int(binned.get(b, 0)) for b in L["hist_bins"]]})
    _vi = LANG == "vi"
    _lbl_cells = "% số ô" if _vi else "% of cells"
    _lbl_sol = "% tổng ánh sáng" if _vi else "% of total light"
    try:
        _hs = hist_share_df(ntl, area, edges, list(L["hist_bins"]))
        _hs["series"] = _hs["series"].map({"cells": _lbl_cells, "sol": _lbl_sol})
        chart = (
            alt.Chart(_hs)
            .mark_bar(cornerRadiusTopLeft=2, cornerRadiusTopRight=2)
            .encode(
                x=alt.X("bin:N", sort=list(L["hist_bins"]), title=L["hist_x"], axis=alt.Axis(labelAngle=0)),
                xOffset=alt.XOffset("series:N"),
                y=alt.Y("pct:Q", title="%"),
                color=alt.Color("series:N", title=None, scale=alt.Scale(domain=[_lbl_cells, _lbl_sol], range=["#f2b450", "#a7dbff"])),
                tooltip=[alt.Tooltip("bin:N", title=L["hist_x"]), alt.Tooltip("series:N", title=""),
                         alt.Tooltip("pct:Q", title="%", format=".1f")],
            )
            .properties(height=280)
        )
    except Exception:
        chart = (
            alt.Chart(hist_df)
            .mark_bar(color="#f2b450", cornerRadiusTopLeft=2, cornerRadiusTopRight=2)
            .encode(
                x=alt.X("bin:N", sort=list(L["hist_bins"]), title=L["hist_x"], axis=alt.Axis(labelAngle=0)),
                y=alt.Y("cells:Q", title=L["hist_y"]),
                tooltip=[alt.Tooltip("bin:N", title=L["hist_x"]), alt.Tooltip("cells:Q", title=L["hist_y"], format=",")],
            )
            .properties(height=280)
        )
    sx(st.altair_chart, style_night_chart(chart), theme=None)
    st.caption("Cột cam: tỷ lệ số ô; cột xanh: tỷ lệ tổng ánh sáng. Khi cột xanh cao hơn cột cam ở khoảng NTL cao, ánh sáng tập trung vào ít ô."
               if _vi else "Orange: share of cells; blue: share of total light. Where blue exceeds orange at high NTL, light is concentrated in few cells.")


    with st.expander(("Phân tích phân phối: Lorenz, rank–size, hồ sơ khoảng cách" if _vi
                              else "Distribution analysis: Lorenz, rank–size, distance profile"), expanded=False):
        _cent = grid_utm.geometry.centroid
        _tabs_d = st.tabs(["Lorenz", "Rank–size", "Hồ sơ khoảng cách" if _vi else "Distance profile"])

        with _tabs_d[0]:
            _lz, _g = lorenz_df(sol_cell)
            _diag = pd.DataFrame({"cum_cells": [0.0, 1.0], "cum_sol": [0.0, 1.0]})
            _ch = (
                alt.Chart(_lz).mark_area(
                    line={"color": "#f2b450", "strokeWidth": 2.3},
                    color=alt.Gradient(
                        gradient="linear",
                        stops=[
                            alt.GradientStop(color="rgba(242, 180, 80, 0.24)", offset=0),
                            alt.GradientStop(color="rgba(242, 180, 80, 0.01)", offset=1),
                        ],
                        x1=1, x2=1, y1=0, y2=1,
                    ),
                ).encode(
                    x=alt.X("cum_cells:Q", title="Tỷ lệ ô tích lũy (từ tối đến sáng)" if _vi else "Cumulative share of cells (dark to bright)",
                            scale=alt.Scale(domain=[0, 1]), axis=alt.Axis(format="%")),
                    y=alt.Y("cum_sol:Q", title="Tỷ lệ tổng ánh sáng tích lũy" if _vi else "Cumulative share of total light",
                            scale=alt.Scale(domain=[0, 1]), axis=alt.Axis(format="%")),
                    tooltip=[alt.Tooltip("cum_cells:Q", format=".1%"), alt.Tooltip("cum_sol:Q", format=".1%")],
                )
                + alt.Chart(_diag).mark_line(color="#626c7e", strokeDash=[5, 4]).encode(x="cum_cells:Q", y="cum_sol:Q")
            ).properties(height=300)
            sx(st.altair_chart, style_night_chart(_ch), theme=None)
            st.caption((f"Gini = {_g:.3f}. Đường đứt là bình đẳng tuyệt đối; đường cong càng lõm sâu thì ánh sáng càng tập trung. "
                        f"10% ô sáng nhất giữ {top10_share:.1f}% tổng ánh sáng."
                        if _vi else f"Gini = {_g:.3f}. The dashed line is perfect equality; the deeper the curve, the more concentrated the light. "
                        f"The brightest 10% of cells hold {top10_share:.1f}% of total light."))

        with _tabs_d[1]:
            _pts, _fit, _info = ranksize_df(ntl, ~is_border)
            if len(_pts) == 0:
                st.caption("Không có ô sáng vùng lõi." if _vi else "No lit core cells.")
            else:
                _base = alt.Chart(_pts).mark_circle(color="#f2b450", size=34, opacity=0.78).encode(
                    x=alt.X("rank:Q", title="Hạng (1 = sáng nhất)" if _vi else "Rank (1 = brightest)", scale=alt.Scale(type="log")),
                    y=alt.Y("ntl:Q", title="NTL (nW/cm²/sr)", scale=alt.Scale(type="log")),
                    tooltip=[alt.Tooltip("rank:Q", title="rank"), alt.Tooltip("ntl:Q", title="NTL", format=".2f")],
                )
                if _info is not None and len(_fit):
                    _ln = alt.Chart(_fit).mark_line(color="#a7dbff", strokeWidth=2).encode(x="rank:Q", y="fit:Q")
                    _ch = (_base + _ln).properties(height=300)
                else:
                    _ch = _base.properties(height=300)
                sx(st.altair_chart, style_night_chart(_ch), theme=None)
                if _info is not None:
                    st.caption((f"Đường xanh là đuôi Pareto của {_info['k']} ô sáng nhất: α = {_info['alpha']:.2f}. "
                                "Điểm cam nằm sát đường xanh nghĩa là đuôi giống luật lũy thừa; đuôi cong xuống thì α kém tin cậy "
                                "(kiểm định KS và SE nằm ở tab LISA)."
                                if _vi else f"The blue line is the Pareto tail of the {_info['k']} brightest cells: α = {_info['alpha']:.2f}. "
                                "Points hugging the line mean a power-law-like tail; a bending tail means α is unreliable "
                                "(KS test and SE are in the LISA tab)."))
                else:
                    st.caption("Cần ít nhất 15 ô sáng vùng lõi và đuôi không đồng hạng để ước lượng α." if _vi
                               else "At least 15 lit core cells and a non-tied tail are needed to estimate α.")

        with _tabs_d[2]:
            _w = max(0.5, size / 1000.0)
            _rd = radial_df(_cent.x.to_numpy(), _cent.y.to_numpy(), ntl, area, width_km=_w)
            if len(_rd) < 2:
                st.caption("Không đủ ô để vẽ hồ sơ." if _vi else "Not enough cells for a profile.")
            else:
                _ch = alt.Chart(_rd).mark_area(
                    line={"color": "#f2b450", "strokeWidth": 2.3},
                    point=alt.OverlayMarkDef(color="#f2b450", filled=True, size=42),
                    color=alt.Gradient(
                        gradient="linear",
                        stops=[
                            alt.GradientStop(color="rgba(242, 180, 80, 0.20)", offset=0),
                            alt.GradientStop(color="rgba(242, 180, 80, 0.0)", offset=1),
                        ],
                        x1=1, x2=1, y1=0, y2=1,
                    ),
                ).encode(
                    x=alt.X("dist_km:Q", title="Khoảng cách tới ô sáng nhất (km)" if _vi else "Distance from brightest cell (km)"),
                    y=alt.Y("mean_ntl:Q", title="NTL trung bình (trọng số diện tích)" if _vi else "Area-weighted mean NTL"),
                    tooltip=[alt.Tooltip("dist_km:Q", format=".1f", title="km"), alt.Tooltip("mean_ntl:Q", format=".2f", title="NTL"),
                             alt.Tooltip("cells:Q", title="cells")],
                ).properties(height=300)
                sx(st.altair_chart, style_night_chart(_ch), theme=None)
                st.caption((f"Vòng rộng {_w:g} km quanh ô sáng nhất. Đường giảm đều là mẫu đơn tâm; nhiều đỉnh phụ gợi ý nhiều cực "
                            "(xem Thống trị cụm đầu ở tab LISA)."
                            if _vi else f"Rings of {_w:g} km around the brightest cell. A steady decline suggests a monocentric pattern; "
                            "secondary peaks suggest several poles (see cluster primacy in the LISA tab)."))

    # Top 10
    st.subheader(L["sec_top"], help=H["sec_top"])
    top_cols = ["grid_id", "centroid_lon", "centroid_lat", "area_km2", "ntl_mean", "ntl_vs_mean",
                "sol_share_pct", "ntl_rank", "ntl_class"]
    top_cfg = {
        "grid_id": st.column_config.NumberColumn("grid_id", format="%d", pinned=True),
        "centroid_lon": st.column_config.NumberColumn("lon", format="%.5f"),
        "centroid_lat": st.column_config.NumberColumn("lat", format="%.5f"),
        "area_km2": st.column_config.NumberColumn("area_km2", format="%.3f"),
        "ntl_mean": st.column_config.ProgressColumn("ntl_mean", min_value=0, max_value=float(vmax), format="%.2f"),
        "ntl_vs_mean": st.column_config.NumberColumn("× vs TB", format="%.2f×"),
        "sol_share_pct": st.column_config.ProgressColumn("sol_share_pct", min_value=0,
                              max_value=float(max(export_df["sol_share_pct"].max(), 1e-9)), format="%.3f%%"),
        "ntl_rank": st.column_config.NumberColumn("rank", format="#%d"),
        "ntl_class": st.column_config.NumberColumn("class", format="%d"),
    }
    sx(st.dataframe, export_df.nlargest(10, "ntl_mean")[top_cols], hide_index=True, column_config=top_cfg)

    with st.expander(L["sec_full"]):
        full_cfg = {
            "grid_id": st.column_config.NumberColumn("grid_id", format="%d", pinned=True),
            "ntl_mean": st.column_config.ProgressColumn("ntl_mean", min_value=0, max_value=float(vmax), format="%.2f"),
            "ntl_pctile": st.column_config.ProgressColumn("ntl_pctile", min_value=0, max_value=100, format="P%.0f"),
        }
        sx(st.dataframe, export_df.sort_values("ntl_mean", ascending=False).head(5000),
           hide_index=True, column_config=full_cfg)


    with st.expander(L["sec_meta"]):
        meta_vals = [fill(v, ds=GEE_DATASET, y=yr, s=size, e=epsg, px=px_per_cell) for v in L["meta_vals"]]
        sx(st.dataframe, pd.DataFrame({L["meta_cols"][0]: L["meta_rows"], L["meta_cols"][1]: meta_vals}), hide_index=True)


    with st.expander(L["sec_dict"]):
        li = 1 if LANG == "vi" else 2
        dd = pd.DataFrame(
            {
                L["dict_cols"][0]: [fill(r[0], E=epsg) for r in DATA_DICT],
                L["dict_cols"][1]: [r[li] for r in DATA_DICT],
            }
        )
        sx(st.dataframe, dd, hide_index=True)


    st.subheader(L["sec_dl"], help=H["sec_dl"])
    slug = f"{slugify(district)}_NTL_{yr}_{size}m"
    d1, d2 = st.columns(2)
    with d1:
        sx(
            st.download_button,
            label=L["download"],
            data=export_df.to_csv(index=False).encode("utf-8-sig"),
            file_name=f"{slug}.csv",
            mime="text/csv",
            type="primary",
            help="CSV theo ô, đủ cột cho hồi quy không gian (xem Từ điển dữ liệu)." if LANG == "vi" else "Cell-level CSV with all regression-ready columns (see Data dictionary)."
        )
    with d2:
        if st.toggle(L["prep_geo"], key="prep_geo", help="Dựng GeoJSON mất vài giây nên chỉ làm khi bạn bật." if LANG == "vi" else "Building GeoJSON takes a few seconds, so it only runs when enabled."):
            _geom_wgs = res.get("grid_wgs_geom")
            if _geom_wgs is None:
                _geom_wgs = gpd.GeoSeries(grid_utm.to_crs(epsg=4326).geometry.values, crs=4326)
            geo_gdf = gpd.GeoDataFrame(export_df, geometry=_geom_wgs.values, crs=4326)
            sx(
                st.download_button,
                label=L["download_geo"],
                data=geo_gdf.to_json().encode("utf-8"),
                file_name=f"{slug}.geojson",
                mime="application/geo+json",
            )


if _active_tab == "guide":
  with tab_guide:
    _guide_items = GUIDE[LANG]
    _g_toc, _g_body = st.columns([2.5, 7.5], gap="large")
    with _g_toc:
        st.markdown(
            f'<div class="ntl-spec-kicker" style="margin-bottom:8px;">{"MỤC LỤC CHUYÊN KHẢO" if LANG == "vi" else "FIELD NOTES INDEX"}</div>',
            unsafe_allow_html=True,
        )
        _g_idx = st.radio(
            "Guide chapter",
            list(range(len(_guide_items))),
            format_func=lambda idx: f"{idx + 1:02d} · {re.sub(r'^\\d+\\.\\s*', '', _guide_items[idx][0])}",
            key=f"guide_chapter::{LANG}",
            label_visibility="collapsed",
        )
    with _g_body:
        _g_title, _g_content = _guide_items[_g_idx]
        _g_clean_title = re.sub(r"^\d+\.\s*", "", _g_title)
        st.markdown(
            f'<div class="ntl-monograph">'
            f'<div class="ntl-mono-num">{_g_idx + 1:02d}</div>'
            f'<div class="ntl-mono-h">{html_lib.escape(_g_clean_title)}</div>'
            f'</div>',
            unsafe_allow_html=True,
        )
        if _g_content == "__TABLE__":
            gt = pd.DataFrame(
                {
                    L["g_tab_cols"][0]: L["dev"],
                    L["g_tab_cols"][1]: THRESH_TEXT,
                    L["g_tab_cols"][2]: CLASS_NOTES[LANG],
                }
            )
            sx(st.dataframe, gt, hide_index=True)
        elif _g_content == "__CODE__":
            st.caption(L["g_code_title"])
            st.code(CODE_SNIPPET, language="python")
        else:
            st.markdown(fill(_g_content, y=yr, s=size))
        if "MAUP" in _g_title and size < 1000:
            st.warning(L["quality_warn"].format(s=size, px=px_per_cell))


# 11. TAB LISA (DATA BRIDGE CHO PANEL REGRESSION)
if _active_tab == "lisa":
  with tab_lisa:
    from ntl.lisa_ui import render_lisa_tab

    _iso_id = res["iso3"] or slugify(str(res["country_raw"]).split("/")[-1]).upper()
    _st_slug = slugify(res.get("state_raw") or res["state_name"])
    _dt_slug = slugify(res.get("district_raw") or res["district"])
    region_id = f"{_iso_id}_{_st_slug}_{_dt_slug}"

    def _fetch_other_year_ntl(target_year: int) -> pd.DataFrame:
        _wgs_geom = res.get("grid_wgs_geom")
        if _wgs_geom is not None:
            grid_wgs = gpd.GeoDataFrame(
                {"grid_id": grid_utm["grid_id"].to_numpy()}, geometry=_wgs_geom.values, crs=4326,
            )
        else:
            grid_wgs = grid_utm.to_crs(epsg=4326)
        gx0, gy0, gx1, gy1 = grid_wgs.total_bounds
        pad = 0.005
        bbox = (round(gx0 - pad, 5), round(gy0 - pad, 5), round(gx1 + pad, 5), round(gy1 + pad, 5))
        tif_bytes = fetch_ntl_raster(bbox, year_id=int(target_year))
        info = quality_raster_schema(tif_bytes, trusted_producer=True)
        if info["supported"]:
            extracted = zonal_mean_multiband(
                tif_bytes,
                grid_wgs,
                bands=(1, 2, 3, 4, 5, 6),
                names=("ntl_mean",) + QUALITY_BANDS,
                clip_bands=(1,),
            )
            ntl_raw = pd.to_numeric(extracted["ntl_mean"], errors="coerce")
            quality = finalize_quality_frame(extracted[list(QUALITY_BANDS)].copy(), info)
        else:
            ntl_raw = zonal_stat(tif_bytes, grid_wgs, stat="mean", clip_negative=True, fill_missing=None, band=1)
            quality = finalize_quality_frame(pd.DataFrame(np.nan, index=range(len(grid_wgs)), columns=QUALITY_BANDS), info)
        quality["dq_stat_missing"] = ~np.isfinite(ntl_raw)
        quality["ntl_mean"] = ntl_raw.fillna(0.0).clip(lower=0.0).to_numpy(dtype=float)
        return quality

    try:
        render_lisa_tab(
            res=res,
            grid_utm=grid_utm,
            export_df=export_df,
            lang=LANG,
            region_id=region_id,
            region_label=place,
            render_cap=RENDER_CAP,
            basemap="CartoDB dark_matter",
            fetch_year_ntl_fn=lambda y: measured_call(
                res.get("perf_monitor"), "spacetime.fetch_other_year", _fetch_other_year_ntl, y),
            available_years=YEARS,
        )
    except Exception as e:
        st.error(f"Không chạy được mô-đun LISA: {e}")

    render_performance_panel(res.get("perf_monitor"), lang=LANG)
