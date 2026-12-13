"""Visual theme and reusable Streamlit components."""
from __future__ import annotations

import base64
import html as _html
import math
from pathlib import Path
import re

import streamlit as st

SODIUM = "#F2A93B"
LED = "#9FD8FF"
NIGHT = "#0A1024"

_FONTS = """
<style>
@import url('https://fonts.googleapis.com/css2?family=Newsreader:ital,opsz,wght@0,6..72,400..600;1,6..72,400..500&family=Instrument+Sans:wght@400;500;600;700&family=JetBrains+Mono:wght@400;500&display=swap');
</style>
"""

_THEME_CSS = """
<style>
:root{
  --ntl-sodium:#F2A93B;
  --ntl-led:#9FD8FF;
  --ntl-night:#0A1024;
  --ntl-line:rgba(130,142,185,.30);
  --ntl-soft:rgba(130,142,185,.07);
  --ntl-display:"Bricolage Grotesque","Instrument Sans",system-ui,sans-serif;
  --ntl-mono:"Instrument Sans",system-ui,-apple-system,"Segoe UI",sans-serif;   /* nhãn nhỏ: cùng họ chữ nội dung, viết hoa + giãn chữ */
  --ntl-rule:rgba(142,153,184,.28);
  --ntl-body:"Instrument Sans",system-ui,-apple-system,"Segoe UI",sans-serif;
  --ntl-r-panel:6px;
  --ntl-r-ctl:4px;
}
html,body,.stApp,[data-testid="stAppViewContainer"],[data-testid="stSidebar"],
button,input,textarea,select{font-family:var(--ntl-body)}
.stApp h1,.stApp h2,.stApp h3,.stApp h4{font-family:var(--ntl-display);letter-spacing:-.015em}
html{scroll-behavior:smooth}
.block-container{padding-top:1.4rem;padding-bottom:3.5rem;max-width:1480px}
header[data-testid="stHeader"]{background:transparent}
hr{border:0!important;border-top:1px solid var(--ntl-line)!important;background:none!important;height:0!important}

/* ================= HERO ================= */
.ntl-hero{position:relative;overflow:hidden;min-height:176px;display:flex;align-items:center;container-type:inline-size;
  background:var(--ntl-night);border:1px solid #1E2A55;border-radius:20px;color:#EEF2FB}
.ntl-field{position:absolute;top:0;right:0;bottom:0;width:min(52%,640px);padding:16px 18px;display:grid;
  grid-template-columns:repeat(26,1fr);align-content:center;gap:5px;pointer-events:none;
  -webkit-mask-image:linear-gradient(90deg,transparent 0,#000 62%);mask-image:linear-gradient(90deg,transparent 0,#000 62%)}
.ntl-field i{display:block;aspect-ratio:1/1;border-radius:3px;background:#8E99B8;opacity:0;animation:ntlLit .5s cubic-bezier(.2,.7,.2,1) var(--d) forwards}
.ntl-field i.s{background:var(--ntl-sodium)}
.ntl-field i.g{box-shadow:0 0 9px rgba(242,169,59,.55)}
.ntl-field i.l{background:var(--ntl-led);box-shadow:0 0 14px rgba(159,216,255,.75)}
@keyframes ntlLit{from{opacity:0;transform:scale(.6)}to{opacity:var(--o);transform:none}}

.ntl-field i.t{animation:ntlLit .5s cubic-bezier(.2,.7,.2,1) var(--d) forwards,
  ntlTwinkle var(--t) ease-in-out calc(var(--d) + .4s + var(--p)) infinite}
@keyframes ntlTwinkle{0%,100%{opacity:var(--o)}48%{opacity:calc(var(--o) * .20)}}
.ntl-field i.r{animation:ntlLit .5s cubic-bezier(.2,.7,.2,1) var(--d) forwards,
  ntlRipple 4.8s ease-out calc(var(--d) + .6s + var(--r)) infinite}
@keyframes ntlRipple{0%,38%,100%{opacity:var(--o);transform:none}14%{opacity:1;transform:scale(1.08)}}

html.ntl-offscreen .ntl-field i.t,html.ntl-offscreen .ntl-field i.r{animation-play-state:paused}
html.ntl-calm .ntl-field i.t,html.ntl-calm .ntl-field i.r{animation:ntlLit .5s cubic-bezier(.2,.7,.2,1) var(--d) forwards}
.ntl-hero-body{position:relative;z-index:1;padding:30px 34px;max-width:60%}
.ntl-title{font-family:var(--ntl-display);font-size:1.95rem;font-weight:700;line-height:1.1;letter-spacing:-.025em;color:#F3F6FD}
.ntl-sub{margin-top:8px;color:#A5B1D1;font-size:1.02rem;max-width:40ch;line-height:1.45}
.ntl-facts{display:flex;flex-wrap:wrap;margin:20px 0 0;padding:0}
.ntl-facts div{padding:0 15px;border-left:1px solid #2A376A}
.ntl-facts div:first-child{padding-left:0;border-left:0}
.ntl-facts dt{font-size:.74rem;color:#7F8BB0;margin:0 0 2px}
.ntl-facts dd{font-size:.88rem;font-weight:600;margin:0;color:#DDE4F6}


.ntl-empty{display:grid;grid-template-columns:minmax(0,5fr) minmax(0,6fr);gap:40px;margin:22px 0 8px;align-items:start}
.ntl-empty-h{font-family:var(--ntl-display);font-size:1.7rem;font-weight:700;line-height:1.15;letter-spacing:-.02em}
.ntl-empty-p{margin-top:10px;opacity:.72;line-height:1.55;max-width:44ch}
.ntl-steps{list-style:none;margin:0;padding:0;position:relative}
.ntl-steps:before{content:"";position:absolute;left:15px;top:18px;bottom:18px;width:1px;background:var(--ntl-line)}
.ntl-steps li{position:relative;display:flex;gap:16px;padding:10px 0}
.ntl-steps .n{flex:none;width:31px;height:31px;border-radius:50%;display:grid;place-items:center;font-weight:700;font-size:.85rem;
  background:var(--stApp-bg,transparent);border:1px solid var(--ntl-line);position:relative;z-index:1;backdrop-filter:blur(2px)}
.ntl-steps li:first-child .n{background:var(--ntl-sodium);border-color:var(--ntl-sodium);color:#1A1206}
.ntl-steps b{display:block;font-size:1rem}
.ntl-steps span{display:block;font-size:.9rem;opacity:.7;line-height:1.45;margin-top:1px}


.ntl-plate{display:flex;flex-wrap:wrap;align-items:flex-end;justify-content:space-between;gap:14px 28px;margin:2px 0 14px}
.ntl-where .up{font-size:.88rem;opacity:.65;margin-bottom:2px}
.ntl-where .name{font-family:var(--ntl-display);font-size:1.9rem;font-weight:700;line-height:1.08;letter-spacing:-.025em}
.ntl-where .name:before{content:"";display:inline-block;width:.42em;height:.42em;margin-right:.42em;border-radius:2px;
  background:var(--ntl-sodium);box-shadow:0 0 12px rgba(242,169,59,.6);vertical-align:.12em}
.ntl-meta{display:flex;flex-wrap:wrap;margin:0;padding:0}
.ntl-meta div{padding:0 16px;border-left:1px solid var(--ntl-line)}
.ntl-meta div:first-child{padding-left:0;border-left:0}
.ntl-meta dt{font-size:.74rem;opacity:.6;margin:0}
.ntl-meta dd{font-size:.95rem;font-weight:600;margin:0}

.ntl-sec{margin:22px 0 6px;font-family:var(--ntl-display);font-size:1.15rem;font-weight:700}


div[data-testid="stHorizontalBlock"]:has(div[data-testid="stMetric"]){gap:0!important;
  border-top:1px solid var(--ntl-line);border-bottom:1px solid var(--ntl-line)}
div[data-testid="stHorizontalBlock"]:has(div[data-testid="stMetric"])>div{padding:12px 12px}
div[data-testid="stHorizontalBlock"]:has(div[data-testid="stMetric"])>div:first-child{padding-left:2px}
div[data-testid="stHorizontalBlock"]:has(div[data-testid="stMetric"])>div:not(:first-child){border-left:1px solid var(--ntl-line)}
div[data-testid="stMetric"]{background:none!important;border:0!important;padding:0!important;border-radius:0}
div[data-testid="stMetricValue"]{font-family:var(--ntl-display);font-weight:600;font-size:clamp(1.25rem,1.5vw,1.75rem);letter-spacing:-.02em;
  line-height:1.15;font-variant-numeric:tabular-nums}
div[data-testid="stMetricValue"]>div,div[data-testid="stMetricLabel"] p,div[data-testid="stMetricLabel"]>div{
  white-space:normal!important;overflow:visible!important;text-overflow:clip!important}
div[data-testid="stMetricLabel"] p{font-size:.84rem;opacity:.68;text-transform:none;letter-spacing:0;line-height:1.25}

/* ================= TAB ================= */
div[data-baseweb="tab-list"]{gap:30px;border-bottom:1px solid var(--ntl-line)}
button[data-baseweb="tab"]{background:none!important;padding:12px 2px;font-family:var(--ntl-display);font-size:1.02rem;font-weight:600;
  opacity:.6;border-radius:0;transition:opacity .15s ease}
button[data-baseweb="tab"]:hover,button[data-baseweb="tab"][aria-selected="true"]{opacity:1}
div[data-baseweb="tab-highlight"]{background:var(--ntl-sodium)!important;height:3px!important;border-radius:3px 3px 0 0}
div[data-baseweb="tab-border"]{background:transparent!important}
div[data-baseweb="tab-panel"]{animation:ntlTab .2s ease both;padding-top:1rem}
@keyframes ntlTab{from{opacity:0}to{opacity:1}}

/* ================= SIDEBAR ================= */
[data-testid="stSidebar"]{border-right:1px solid var(--ntl-line)}
[data-testid="stSidebar"] h2{font-size:1.02rem;font-weight:700;display:flex;align-items:center;gap:10px;margin:.2rem 0 .6rem;
  text-transform:none;letter-spacing:-.01em}
[data-testid="stSidebar"] h2:before{content:"";flex:none;width:9px;height:9px;border-radius:2px;background:var(--ntl-sodium)}
[data-testid="stSidebar"] hr{margin:1.1rem 0}
.ntl-brand{display:flex;align-items:center;gap:12px;margin:2px 0 14px}
.ntl-mark{flex:none;width:34px;height:34px;display:grid;grid-template-columns:repeat(3,1fr);gap:3px;padding:5px;
  background:var(--ntl-night);border-radius:9px}
.ntl-mark i{border-radius:1.5px;background:#4A5784;opacity:.5}
.ntl-mark i.s{background:var(--ntl-sodium);opacity:1}
.ntl-mark i.l{background:var(--ntl-led);opacity:1}
.ntl-brand b{display:block;font-family:var(--ntl-display);font-size:1.02rem;line-height:1.1;letter-spacing:-.01em}
.ntl-brand span{font-size:.78rem;opacity:.62}


button[data-testid^="stBaseButton"],div[data-testid="stDownloadButton"] button,div[data-testid="stFormSubmitButton"] button{
  border-radius:var(--ntl-r-ctl);font-weight:600;transition:border-color .15s ease,background .15s ease,transform .1s ease}
button[data-testid="stBaseButton-secondary"]:hover:not(:disabled){border-color:var(--ntl-sodium)!important;color:inherit}
button[data-testid="stBaseButton-primary"],button[kind="primary"],button[kind="primaryFormSubmit"]{
  background:var(--ntl-sodium)!important;border:1px solid var(--ntl-sodium)!important;color:#1A1206!important;
  min-height:2.9rem;font-weight:700;font-size:1rem;letter-spacing:-.005em}
button[data-testid="stBaseButton-primary"] p,button[kind="primary"] p{color:#1A1206!important;font-weight:700}
button[data-testid="stBaseButton-primary"]:hover:not(:disabled),button[kind="primary"]:hover:not(:disabled){
  background:#FFBE5C!important;border-color:#FFBE5C!important;box-shadow:0 0 0 4px rgba(242,169,59,.25)}
button[data-testid="stBaseButton-primary"]:active:not(:disabled){transform:scale(.985)}
button[data-testid="stBaseButton-primary"]:disabled,button[kind="primary"]:disabled{opacity:.4}
button:focus-visible,[role="tab"]:focus-visible{outline:2px solid var(--ntl-led)!important;outline-offset:2px}


div[data-baseweb="select"]>div,div[data-baseweb="input"]>div,div[data-baseweb="base-input"]{border-radius:var(--ntl-r-ctl)!important;
  border-color:var(--ntl-line)!important;transition:border-color .15s ease}
div[data-baseweb="select"]:hover>div,div[data-baseweb="input"]:hover>div{border-color:rgba(242,169,59,.7)!important}
div[data-baseweb="select"]:focus-within>div,div[data-baseweb="input"]:focus-within>div{border-color:var(--ntl-sodium)!important}
[data-testid="stSliderThumbValue"]{font-weight:700;font-variant-numeric:tabular-nums}
label[data-testid="stWidgetLabel"] p{font-size:.88rem;font-weight:500}


div[data-testid="stVerticalBlockBorderWrapper"]:has(> div > div[data-testid="stVerticalBlock"] .ntl-plate){
  border:0!important;padding:0!important;background:none!important}
div[data-testid="stExpander"]{border:0!important;border-bottom:1px solid var(--ntl-line)!important;border-radius:0!important;background:none!important}
div[data-testid="stExpander"] details{border:0!important;border-radius:0!important;background:none!important}
div[data-testid="stExpander"] summary{font-weight:600;padding-left:0;padding-right:0}
div[data-testid="stDataFrame"]{border-radius:10px;overflow:hidden;border:1px solid var(--ntl-line)}
div[data-testid="stAlert"],div[data-testid="stAlertContainer"]{border-radius:10px}
div[data-testid="stStatus"],div[data-testid="stStatusWidget"]{border-radius:14px;border:1px solid var(--ntl-line)!important;background:none!important}
div[data-testid="stToast"]{border-radius:12px;border:1px solid rgba(242,169,59,.55)}
iframe{border-radius:var(--ntl-r-panel)}
iframe[title="streamlit_folium.st_folium"]{box-shadow:0 0 0 1px var(--ntl-line)}
[data-testid="stCaptionContainer"]{opacity:.72}


::-webkit-scrollbar{width:10px;height:10px}
::-webkit-scrollbar-thumb{background:rgba(130,142,185,.4);border-radius:8px}
::-webkit-scrollbar-thumb:hover{background:rgba(242,169,59,.7)}
.ntl-top{position:fixed;right:22px;bottom:22px;width:42px;height:42px;border-radius:10px;border:1px solid #2A376A;
  background:var(--ntl-night);color:var(--ntl-sodium);font-size:1.1rem;cursor:pointer;z-index:999998;display:grid;place-items:center;
  opacity:0;transform:translateY(10px);pointer-events:none;transition:opacity .18s ease,transform .18s ease}
.ntl-top.show{opacity:1;transform:none;pointer-events:auto}
div[data-testid="stElementContainer"]:has(iframe[height="0"]),div.element-container:has(iframe[height="0"]){display:none}

/* ================= RESPONSIVE ================= */
@media (max-width:900px){
  .ntl-hero-body{max-width:100%;padding:24px 22px}
  .ntl-field{display: none !important;}
  .ntl-title{font-size:1.6rem}
  .ntl-facts{display:grid;grid-template-columns:1fr 1fr;gap:12px 16px}
  .ntl-facts div,.ntl-facts div:first-child{padding:0;border-left:0}
  .ntl-empty{grid-template-columns:1fr;gap:18px}
}
@media (max-width:640px){
  .block-container{padding-left:.9rem;padding-right:.9rem}
  div[data-testid="stHorizontalBlock"]:has(div[data-testid="stMetric"])>div:not(:first-child){border-left:0;border-top:1px solid var(--ntl-line)}
  .ntl-where .name{font-size:1.5rem}
  div[data-testid="stMetricValue"]{font-size:1.6rem}
  div[data-baseweb="tab-list"]{gap:18px}
}
@container (max-width:760px){
  .ntl-field{width:100%;opacity:.24;-webkit-mask-image:none;mask-image:none}
  .ntl-field i.t,.ntl-field i.r{animation:ntlLit .5s cubic-bezier(.2,.7,.2,1) var(--d) forwards}
  .ntl-hero-body{max-width:100%;padding:24px 24px}
  .ntl-title{font-size:1.6rem}
  .ntl-facts{display:grid;grid-template-columns:1fr 1fr;gap:12px 16px}
  .ntl-facts div,.ntl-facts div:first-child{padding:0;border-left:0}
}
@media (prefers-reduced-motion:reduce){
  .ntl-field i,.ntl-field i.t,.ntl-field i.r{animation:none;opacity:var(--o)}
  div[data-baseweb="tab-panel"]{animation:none}
  *{transition:none!important}
}
</style>
"""

_UX_CSS = """
<style>
:root{--ntl-glass:rgba(17,25,54,.88)}
@media (prefers-color-scheme: light){:root{--ntl-glass:rgba(255,255,255,.9)}}

/* ===== Sidebar ===== */
[data-testid="stSidebar"] div[data-testid="stElementContainer"]:has(.ntl-brand),
[data-testid="stSidebar"] div.element-container:has(.ntl-brand){order:-2}
[data-testid="stSidebar"] div[data-testid="stElementContainer"]:has(button[data-testid="stBaseButton-primary"]){
  position:sticky;bottom:0;z-index:6;margin-top:.4rem;padding:14px 0 10px;
  background:linear-gradient(to top,var(--ntl-glass) 78%,transparent);
  -webkit-backdrop-filter:blur(10px);backdrop-filter:blur(10px)}


[data-testid="stRadio"] [role="radiogroup"]{gap:6px;flex-wrap:wrap}
[data-testid="stSidebar"] [data-testid="stRadio"] [role="radiogroup"]{flex-direction:row}
[data-testid="stRadio"] label[data-baseweb="radio"]{margin:0;padding:5px 13px;border:1px solid var(--ntl-line);
  border-radius:999px;cursor:pointer;transition:border-color .15s ease,background .15s ease}
[data-testid="stRadio"] label[data-baseweb="radio"]>div:first-of-type{display:none}
[data-testid="stRadio"] label[data-baseweb="radio"]:hover{border-color:rgba(242,169,59,.65)}
[data-testid="stRadio"] label[data-baseweb="radio"]:has(input:checked){border-color:var(--ntl-sodium);background:rgba(242,169,59,.15)}
[data-testid="stRadio"] label[data-baseweb="radio"]:has(input:checked) p{font-weight:700}
[data-testid="stRadio"] label[data-baseweb="radio"]:has(input:focus-visible){outline:2px solid var(--ntl-led);outline-offset:2px}


div[data-baseweb="tab-list"]{position:sticky;top:3.4rem;z-index:20;background:var(--ntl-glass);
  -webkit-backdrop-filter:blur(10px);backdrop-filter:blur(10px)}


[data-testid="stMain"] h3{font-size:1.28rem;font-weight:700;display:flex;align-items:center;gap:10px;margin-top:1.2rem}
[data-testid="stMain"] h3:before{content:"";flex:none;width:9px;height:9px;border-radius:2px;background:var(--ntl-sodium)}


.ntl-redfix [data-testid="stSlider"],.ntl-redfix [data-testid="stCheckbox"],.ntl-redfix [data-testid="stToggle"]{filter:hue-rotate(38deg)}
</style>
"""


_LAYOUT_CSS = """
<style>

[data-testid="stMain"]{
  background:
    radial-gradient(900px 420px at 85% -8%,rgba(159,216,255,.075),transparent 62%),
    radial-gradient(700px 380px at 0% 105%,rgba(242,169,59,.055),transparent 60%),
    radial-gradient(rgba(142,153,184,.13) 1px,transparent 1.3px) 0 0/26px 26px,
    var(--ntl-night,#0A1024)}
@media (min-width:1000px){
  [data-testid="stSidebar"]{border-right:0;background:transparent}
  [data-testid="stSidebar"] [data-testid="stSidebarContent"]{
    margin:12px 0 12px 12px;height:calc(100% - 24px);border-radius:20px;
    background:linear-gradient(180deg,#131C3E 0%,#0F1733 46%,#0D1430 100%);
    border:1px solid #243063;
    box-shadow:0 18px 44px rgba(2,5,18,.55),inset 0 1px 0 rgba(159,216,255,.09)}
  [data-testid="stSidebar"] [data-testid="stSidebarContent"]:before{
    content:"";position:absolute;left:22px;right:22px;top:0;height:2px;border-radius:0 0 3px 3px;
    background:linear-gradient(90deg,transparent,var(--ntl-sodium,#F2A93B),var(--ntl-led,#9FD8FF),transparent);opacity:.8}
}

.ntl-empty{container-type:inline-size;display:block;margin:34px 0 8px;text-align:center}
.ntl-empty-h{font-size:2rem}
.ntl-empty-p{margin:12px auto 0;max-width:56ch;opacity:.75}
.ntl-steps{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:14px;margin-top:30px;text-align:left}
.ntl-steps:before{display:none}
.ntl-steps li{flex-direction:column;gap:12px;padding:18px 18px 20px;border:1px solid var(--ntl-line);border-radius:16px;
  background:linear-gradient(180deg,rgba(26,36,76,.55),rgba(14,21,48,.55));
  opacity:0;animation:ntlRise .5s cubic-bezier(.2,.7,.2,1) forwards;transition:transform .18s ease,border-color .18s ease,box-shadow .18s ease}
.ntl-steps li:nth-child(1){animation-delay:.05s}.ntl-steps li:nth-child(2){animation-delay:.13s}
.ntl-steps li:nth-child(3){animation-delay:.21s}.ntl-steps li:nth-child(4){animation-delay:.29s}
.ntl-steps li:hover{transform:translateY(-3px);border-color:#3B4C8F;box-shadow:0 12px 28px rgba(2,5,18,.45)}
.ntl-steps li:first-child{border-color:rgba(242,169,59,.55)}
@keyframes ntlRise{from{opacity:0;transform:translateY(10px)}to{opacity:1;transform:none}}
@container (max-width:880px){.ntl-steps{grid-template-columns:repeat(2,minmax(0,1fr))}}
@container (max-width:460px){.ntl-steps{grid-template-columns:1fr}.ntl-empty-h{font-size:1.6rem}}
@media (prefers-reduced-motion:reduce){.ntl-steps li{animation:none;opacity:1}}


[data-testid="stSidebar"],[data-testid="stSidebarCollapsedControl"],[data-testid="collapsedControl"],
[data-testid="stSidebarCollapseButton"]{display:none!important}
.block-container{max-width:1320px}

div[data-testid="stHorizontalBlock"]:has(.ntl-brand){align-items:center;margin:0 0 .6rem}
div[data-testid="stHorizontalBlock"]:has(.ntl-brand) .ntl-brand{margin:0}
div[data-testid="stHorizontalBlock"]:has(.ntl-brand)>div[data-testid="stColumn"]:last-child{
  display:flex;flex-direction:column;align-items:flex-end}
div[data-testid="stHorizontalBlock"]:has(.ntl-brand) [data-testid="stRadio"] [role="radiogroup"]{
  flex-wrap:nowrap;gap:0;padding:3px;border:1px solid var(--ntl-line);border-radius:999px;background:rgba(14,21,48,.6)}
div[data-testid="stHorizontalBlock"]:has(.ntl-brand) [data-testid="stRadio"] label[data-baseweb="radio"]{
  border-color:transparent;padding:4px 14px}

div[data-testid="stVerticalBlockBorderWrapper"]:has(.ntl-dl){position:relative;border:1px solid #243063;border-radius:20px;
  background:linear-gradient(180deg,rgba(24,34,72,.82),rgba(13,20,46,.82));padding:.6rem .9rem .5rem;margin:.4rem 0 1.2rem;
  box-shadow:0 18px 44px rgba(2,5,18,.45),inset 0 1px 0 rgba(159,216,255,.09)}
div[data-testid="stVerticalBlockBorderWrapper"]:has(.ntl-dl):before{content:"";position:absolute;left:26px;right:26px;top:0;height:2px;
  border-radius:0 0 3px 3px;background:linear-gradient(90deg,transparent,var(--ntl-sodium,#F2A93B),var(--ntl-led,#9FD8FF),transparent);opacity:.85}
div[data-testid="stVerticalBlockBorderWrapper"]:has(.ntl-dl):after{content:"";position:absolute;inset:10px;pointer-events:none;
  background:linear-gradient(var(--ntl-sodium),var(--ntl-sodium)) left top/18px 1px no-repeat,
    linear-gradient(var(--ntl-sodium),var(--ntl-sodium)) left top/1px 18px no-repeat,
    linear-gradient(var(--ntl-led),var(--ntl-led)) right bottom/18px 1px no-repeat,
    linear-gradient(var(--ntl-led),var(--ntl-led)) right bottom/1px 18px no-repeat;opacity:.5}
.ntl-dl{display:flex;align-items:center;gap:10px;margin:0 0 .5rem;font-family:var(--ntl-display);font-weight:700;font-size:.98rem;letter-spacing:-.01em}
.ntl-dl span{flex:none;display:grid;place-items:center;width:24px;height:24px;border-radius:50%;font-size:.78rem;
  border:1px solid var(--ntl-sodium,#F2A93B);color:var(--ntl-sodium,#F2A93B);background:rgba(242,169,59,.1)}
.ntl-dl:after{content:"";height:1px;flex:1;margin-left:4px;background:linear-gradient(90deg,var(--ntl-line),transparent)}

div[data-testid="stVerticalBlockBorderWrapper"]:has(.ntl-dl) button[data-testid="stBaseButton-primary"]{
  position:relative;overflow:hidden;min-height:3.6rem;font-size:1.05rem;border-radius:14px;
  box-shadow:0 8px 24px rgba(242,169,59,.28)}
div[data-testid="stVerticalBlockBorderWrapper"]:has(.ntl-dl) button[data-testid="stBaseButton-primary"]:after{
  content:"";position:absolute;inset:-40% auto -40% -35%;width:24%;transform:skewX(-18deg);
  background:linear-gradient(90deg,transparent,rgba(255,255,255,.45),transparent);transition:left .45s cubic-bezier(.2,.7,.2,1)}
div[data-testid="stVerticalBlockBorderWrapper"]:has(.ntl-dl) button[data-testid="stBaseButton-primary"]:hover:after{left:115%}

div[data-testid="stStatus"],div[data-testid="stStatusWidget"]{position:relative;overflow:hidden}
div[data-testid="stStatus"]:before,div[data-testid="stStatusWidget"]:before{content:"";position:absolute;top:0;left:-32%;width:32%;height:2px;
  background:linear-gradient(90deg,transparent,var(--ntl-led),transparent);animation:ntlTelemetry 2.4s linear infinite;z-index:2}
@keyframes ntlTelemetry{to{left:100%}}

div[data-testid="stDataFrame"]{box-shadow:0 12px 30px rgba(2,5,18,.25)}
div[data-testid="stDataFrame"]:focus-within{border-color:rgba(159,216,255,.55)}

.block-container{padding-top:4.4rem}
header[data-testid="stHeader"]{pointer-events:none}
header[data-testid="stHeader"] [data-testid="stToolbar"],header[data-testid="stHeader"] [data-testid="stToolbar"] *{pointer-events:auto}

div[data-testid="stElementContainer"]:has(style),div.element-container:has(style){display:none!important}

[data-testid="stRadio"] label[data-baseweb="radio"]>*:not(:last-child){position:absolute;width:1px;height:1px;opacity:0;overflow:hidden;pointer-events:none}
[data-testid="stRadio"] label[data-baseweb="radio"]>*:last-child{display:block!important}

div[data-testid="stHorizontalBlock"]:has(.ntl-brand) [data-testid="stRadio"]{width:100%}
div[data-testid="stHorizontalBlock"]:has(.ntl-brand) [data-testid="stRadio"] [role="radiogroup"]{
  width:100%;max-width:300px;margin-left:auto;flex-wrap:nowrap;gap:0}
div[data-testid="stHorizontalBlock"]:has(.ntl-brand) [data-testid="stRadio"] label[data-baseweb="radio"]{
  flex:1 1 0;justify-content:center;text-align:center;padding:7px 14px;position:relative}
div[data-testid="stHorizontalBlock"]:has(.ntl-brand) [data-testid="stRadio"] label[data-baseweb="radio"] p{white-space:nowrap}

div[data-testid="stVerticalBlockBorderWrapper"]:has(.ntl-dl) [data-testid="stTextInput"] input{padding:.55rem .8rem}
[class*="st-key-srch_hit"]{margin-bottom:-.55rem}
[class*="st-key-srch_hit"] button{justify-content:flex-start;text-align:left;min-height:2.3rem;padding:.3rem .85rem;font-weight:500;
  font-size:.92rem;border:1px solid var(--ntl-line);background:rgba(26,36,76,.5)}
[class*="st-key-srch_hit"] button p{text-align:left;font-weight:500}
[class*="st-key-srch_hit"] button{display:flex;justify-content:flex-start}
[class*="st-key-srch_hit"] button>div,[class*="st-key-srch_hit"] button [data-testid="stMarkdownContainer"]{flex:1;text-align:left;justify-content:flex-start}
[class*="st-key-srch_nav"] button{min-height:2rem;padding:0;font-size:1.2rem;line-height:1}
[class*="st-key-srch_hit"] button:before{content:none}
[class*="st-key-srch_hit"] button:hover:not(:disabled){border-color:var(--ntl-sodium);background:rgba(242,169,59,.12)}
@media (max-width:760px){.block-container{max-width:100%}}
@media (prefers-reduced-motion:reduce){
  div[data-testid="stStatus"]:before,div[data-testid="stStatusWidget"]:before{animation:none;display:none}
  div[data-testid="stVerticalBlockBorderWrapper"]:has(.ntl-dl) button[data-testid="stBaseButton-primary"]:after{display:none}
}
</style>
"""


# "Night chart sheet": the app is laid out like a survey sheet -- graticule paper, hairline rules,
# serif titles, monospace instrument readouts, square pixels. Override layer, injected last.
_SHEET_CSS = """
<style>
/* ----- giấy: lưới kinh vĩ rất mờ thay cho chấm ----- */
[data-testid="stMain"]{background:
  linear-gradient(rgba(142,153,184,.05) 1px,transparent 1px) 0 0/96px 96px,
  linear-gradient(90deg,rgba(142,153,184,.05) 1px,transparent 1px) 0 0/96px 96px,
  radial-gradient(900px 420px at 88% -10%,rgba(159,216,255,.045),transparent 62%),
  var(--ntl-night,#0A1024)}
.stApp h1,.stApp h2,.stApp h3,.stApp h4{font-weight:700;letter-spacing:-.015em}

/* ----- banner = khung tờ bản đồ: viền kép + thước chia độ ----- */
.ntl-hero{border-radius:6px;border-color:#26335F;background:#080D1F}
.ntl-hero:before{content:"";position:absolute;inset:7px;border:1px solid rgba(142,153,184,.17);border-radius:2px;pointer-events:none;z-index:2}
.ntl-hero:after{content:"";position:absolute;left:7px;right:7px;bottom:7px;height:6px;pointer-events:none;z-index:2;opacity:.65;
  background:repeating-linear-gradient(90deg,rgba(142,153,184,.55) 0 1px,transparent 1px 12px)}
.ntl-hero-body{padding:32px 36px 38px}
.ntl-facts{row-gap:14px}
.ntl-title{font-weight:700;font-size:2rem;line-height:1.1;letter-spacing:-.025em}
.ntl-sub{color:#9AA6C6}
.ntl-facts dt,.ntl-meta dt{font-family:var(--ntl-mono);font-size:.68rem;font-weight:600;letter-spacing:.08em;text-transform:uppercase;color:#7F8BB0;opacity:1}
.ntl-facts dd{font-size:.88rem;font-weight:600}

/* ----- thanh trên cùng + chuyển ngôn ngữ ----- */
.ntl-mark{border-radius:4px}
.ntl-mark i{border-radius:1px}
.ntl-brand b{font-family:var(--ntl-display);font-size:1.06rem;font-weight:700}
.ntl-brand span{font-family:var(--ntl-mono);font-size:.64rem;letter-spacing:.08em;text-transform:uppercase;opacity:.6}
[data-testid="stRadio"] label[data-baseweb="radio"]{border-radius:4px}
div[data-testid="stHorizontalBlock"]:has(.ntl-brand) [data-testid="stRadio"] [role="radiogroup"]{border-radius:6px}

/* ----- bảng điều khiển = phiếu nhập liệu ----- */
div[data-testid="stVerticalBlockBorderWrapper"]:has(.ntl-dl){border-radius:6px;border-color:#26335F;background:rgba(12,19,44,.72);
  box-shadow:none;padding:.9rem 1.1rem .6rem}
div[data-testid="stVerticalBlockBorderWrapper"]:has(.ntl-dl):before{left:18px;right:auto;width:58px;height:3px;border-radius:0;
  background:var(--ntl-sodium,#F2A93B);opacity:1}
.ntl-dl{font-family:var(--ntl-display);font-size:1.05rem;font-weight:700;gap:10px;letter-spacing:-.01em}
.ntl-dl span{width:auto;height:auto;padding:2px 6px;border-radius:2px;font-family:var(--ntl-mono);font-size:.7rem;font-weight:500;
  letter-spacing:.06em;border:1px solid rgba(242,169,59,.55);background:none;color:var(--ntl-sodium,#F2A93B)}
div[data-testid="stVerticalBlockBorderWrapper"]:has(.ntl-dl) button[data-testid="stBaseButton-primary"]{
  min-height:3.4rem;border-radius:4px;box-shadow:none;font-size:1.02rem;letter-spacing:.01em}
button[data-testid="stBaseButton-primary"]:hover:not(:disabled){box-shadow:none;outline:2px solid rgba(242,169,59,.5);outline-offset:2px}
[class*="st-key-srch_hit"] button{border-radius:4px}
[class*="st-key-srch_hit"] button:before{content:"▸";color:var(--ntl-sodium,#F2A93B);font-family:var(--ntl-mono)}

/* ----- trạng thái chờ = quy trình thao tác (không thẻ, không vòng tròn) ----- */
.ntl-empty{text-align:left;margin:44px 0 8px}
.ntl-empty-h{font-size:2.2rem;font-weight:700;line-height:1.08;letter-spacing:-.025em}
.ntl-empty-p{margin:12px 0 0;max-width:64ch;text-align:left;opacity:.72}
.ntl-steps{gap:0 28px;margin-top:30px}
.ntl-steps li{padding:16px 0 6px;border:0;border-top:1px solid var(--ntl-rule);border-radius:0;background:none;
  transition:border-color .18s ease}
.ntl-steps li:first-child{border-top:2px solid var(--ntl-sodium)}
.ntl-steps li:hover{transform:none;box-shadow:none;border-top-color:var(--ntl-sodium)}
.ntl-steps .n{display:block;place-items:unset;text-align:left;width:auto;height:auto;border:0;border-radius:0;background:none!important;backdrop-filter:none;
  font-family:var(--ntl-mono);font-size:.78rem;font-weight:500;letter-spacing:.08em;color:#7F8BB0}
.ntl-steps li:first-child .n{color:var(--ntl-sodium)}
.ntl-steps b{font-family:var(--ntl-display);font-size:1.12rem;font-weight:700}
.ntl-steps span{font-size:.9rem}

/* ----- tiêu đề kết quả = bảng ghi địa điểm ----- */
.ntl-plate{align-items:stretch;flex-wrap:wrap;gap:16px 34px;margin:0 0 18px;padding:2px 0 0}
.ntl-where{flex:1 1 280px;align-self:center}
.ntl-where .up{font-family:var(--ntl-mono);font-size:.7rem;letter-spacing:.09em;text-transform:uppercase;opacity:.62;margin-bottom:6px}
.ntl-where .name{font-size:2.4rem;font-weight:700;line-height:1.04;letter-spacing:-.025em}
.ntl-where .name:before{display:none}
.ntl-where .co{margin-top:10px;font-family:var(--ntl-mono);font-size:.78rem;letter-spacing:.04em;color:var(--ntl-sodium)}
.ntl-meta{align-self:center}
.ntl-sig{flex:0 0 auto;align-self:center;display:grid;grid-template-columns:repeat(var(--c),6px);grid-auto-rows:6px;
  justify-content:center;align-content:center;gap:2px;width:clamp(150px,20vw,250px);min-height:86px;padding:8px;
  border:1px solid var(--ntl-rule);border-radius:2px;background:#080D1F}
.ntl-sig i{display:block;width:6px;height:6px;opacity:0;animation:ntlSig .45s cubic-bezier(.2,.7,.2,1) var(--d,0s) forwards}
.ntl-sig i.e{background:none;animation:none;opacity:1}
@keyframes ntlSig{from{opacity:0;transform:scale(.4)}to{opacity:1;transform:none}}
@media (prefers-reduced-motion:reduce){.ntl-sig i{animation:none;opacity:1}}
@media (max-width:640px){.ntl-sig{width:100%;max-width:260px}}

/* ----- số đo = đồng hồ đọc số ----- */
div[data-testid="stMetricLabel"] p{font-family:var(--ntl-mono);font-size:.68rem;letter-spacing:.07em;text-transform:uppercase;opacity:.66;white-space:normal;overflow:visible;text-overflow:clip;line-height:1.25}
div[data-testid="stMetricValue"]{font-family:var(--ntl-display);font-weight:600;font-variant-numeric:tabular-nums}

/* ----- tab sections: number headings only after the dynamic DOM is stable ----- */
[data-testid="stMain"] h3{font-size:1.4rem;font-weight:700;gap:12px}
[data-testid="stMain"] h3:before{content:"";width:14px;height:1px;border-radius:0;background:var(--ntl-sodium)}
[data-testid="stMain"] h3[data-ntl-index]:before{content:attr(data-ntl-index);width:auto;height:auto;padding:2px 6px;border-radius:2px;
  border:1px solid rgba(242,169,59,.5);background:none;font-family:var(--ntl-mono);font-size:.7rem;font-weight:500;
  letter-spacing:.06em;color:var(--ntl-sodium)}

/* ----- bo góc vuông hơn ở mọi nơi còn lại ----- */
div[data-testid="stDataFrame"],div[data-testid="stAlert"],div[data-testid="stAlertContainer"],
div[data-testid="stStatus"],div[data-testid="stStatusWidget"],div[data-testid="stToast"],.ntl-top{border-radius:4px}
iframe{border-radius:var(--ntl-r-panel)}
</style>
"""


_FX_JS = r"""
<script>
(function () {
  var P = window.parent, D;
  try { D = P.document; } catch (e) { return; }
  if (P.__ntlFx3) { return; }
  P.__ntlFx3 = true;
  var reduce = P.matchMedia && P.matchMedia('(prefers-reduced-motion: reduce)').matches;


  var root = D.documentElement;
  var nav = P.navigator || {};
  var weak = reduce || (nav.connection && nav.connection.saveData);
  root.classList.toggle('ntl-calm', !!weak);

  setInterval(function () {
    var h = D.querySelector('.ntl-hero');
    var out = D.hidden || !h || h.getBoundingClientRect().bottom < 0;
    root.classList.toggle('ntl-offscreen', !!out);
  }, 800);


  function textNode(el) {
    var w = D.createTreeWalker(el, NodeFilter.SHOW_TEXT, null), n;
    while ((n = w.nextNode())) { if (/\d/.test(n.nodeValue)) { return n; } }
    return null;
  }
  function animate(el) {
    if (el.__ntlBusy) { return; }
    var tn = textNode(el);
    if (!tn) { return; }
    var full = tn.nodeValue;
    if (el.__ntlLast === full) { return; }
    el.__ntlLast = full;
    var m = full.match(/^([^\d\-+]*)([\-+]?[\d,]*\.?\d+)(.*)$/);
    if (!m || reduce) { return; }
    var raw = m[2], target = parseFloat(raw.replace(/,/g, ''));
    if (!isFinite(target) || target === 0) { return; }
    var dec = raw.indexOf('.') >= 0 ? raw.split('.')[1].length : 0;
    var commas = raw.indexOf(',') >= 0;
    function fmt(v) {
      var s = v.toFixed(dec);
      if (commas) { var a = s.split('.'); a[0] = a[0].replace(/\B(?=(\d{3})+(?!\d))/g, ','); s = a.join('.'); }
      return m[1] + s + m[3];
    }
    var t0 = null, dur = 600, last = null;
    el.__ntlBusy = true;
    function step(ts) {
      if (t0 === null) { t0 = ts; }
      var t = Math.min(1, (ts - t0) / dur), e = 1 - Math.pow(1 - t, 3);
      if (tn.nodeValue !== full && tn.nodeValue !== last) { el.__ntlBusy = false; return; }
      last = t < 1 ? fmt(target * e) : full;
      tn.nodeValue = last;
      if (t < 1) { P.requestAnimationFrame(step); } else { el.__ntlBusy = false; }
    }
    P.requestAnimationFrame(step);
  }
  var pending = false;
  function checkPrimary() {
    var th = D.querySelector('[data-testid="stSlider"] [role="slider"]');
    if (!th) { return; }
    var m = P.getComputedStyle(th).backgroundColor.match(/\d+/g);
    if (!m) { return; }
    D.documentElement.classList.toggle('ntl-redfix', +m[0] > 200 && +m[1] < 130 && +m[2] < 130);
  }
  function scan() {
    pending = false;
    D.querySelectorAll('[data-testid="stMetricValue"]').forEach(animate);
    D.querySelectorAll('[data-baseweb="tab-panel"]').forEach(function (panel) {
      panel.querySelectorAll('h3').forEach(function (heading, index) {
        heading.setAttribute('data-ntl-index', String(index + 1).padStart(2, '0'));
      });
    });
    checkPrimary();
  }
  new P.MutationObserver(function () {
    if (!pending) { pending = true; P.requestAnimationFrame(scan); }
  }).observe(D.body, {childList: true, subtree: true});
  scan();


  var top = D.createElement('button'); top.className = 'ntl-top'; top.type = 'button';
  top.setAttribute('aria-label', 'Back to top'); top.textContent = '↑';
  D.body.appendChild(top);
  var tries = 0;
  function bind() {
    var sc = D.querySelector('[data-testid="stMain"]') || D.querySelector('section.main');
    if (!sc) { if (tries++ < 20) { setTimeout(bind, 400); } return; }
    function upd() { top.classList.toggle('show', sc.scrollTop > 500); }
    sc.addEventListener('scroll', upd, {passive: true});
    top.addEventListener('click', function () { sc.scrollTo({top: 0, behavior: reduce ? 'auto' : 'smooth'}); });
    upd();
  }
  bind();
})();
</script>
"""


_OBSERVATORY_CSS = """
<style>
/* ===== "See the World at Night" — Orbital Observatory Theme ===== */
:root{
  --ntl-sodium:#F2B450;
  --ntl-led:#A7DBFF;
  --ntl-night:#05070B;
  --ntl-surface:#0A0D14;
  --ntl-elevated:#111622;
  --ntl-ink:#EDEAE2;
  --ntl-ink-soft:#98A2B3;
  --ntl-ink-dim:#626C7E;
  --ntl-line:rgba(235,238,245,.085);
  --ntl-rule:rgba(235,238,245,.13);
  --ntl-glass:rgba(5,7,11,.88);
  --ntl-serif:"Newsreader",Georgia,"Palatino Linotype",serif;
  --ntl-display:"Instrument Sans",system-ui,-apple-system,sans-serif;
  --ntl-mono:"JetBrains Mono",ui-monospace,SFMono-Regular,Menlo,Consolas,monospace;
  --ntl-body:"Instrument Sans",system-ui,-apple-system,"Segoe UI",sans-serif;
  --ntl-r-panel:6px;
  --ntl-r-ctl:4px;
}

/* Clean deep-night canvas — satellite background shines through transparent main */
[data-testid="stAppViewContainer"]{
  background-color:var(--ntl-night)!important;
  color:var(--ntl-ink);
}
[data-testid="stMain"]{
  background:transparent!important;
  color:var(--ntl-ink);
}
.stApp{color:var(--ntl-ink);background:transparent!important}

/* Hero: exact "See the world at night." translucent glass + atmospheric horizon + square sodium pixels */
.ntl-hero{
  position:relative;overflow:hidden;min-height:224px;
  border-radius:6px;border:1px solid rgba(235,238,245,.14);
  background:
    radial-gradient(85% 115% at 78% 55%,rgba(242,180,80,.085) 0%,transparent 58%),
    radial-gradient(65% 75% at 22% 0%,rgba(92,142,206,.12) 0%,transparent 65%),
    rgba(6,9,16,.66)!important;
  backdrop-filter:blur(8px);-webkit-backdrop-filter:blur(8px);
  color:var(--ntl-ink);
}
.ntl-hero:before,.ntl-hero:after{display:none!important}
.ntl-horizon{
  position:absolute;left:-10%;right:-10%;top:-186px;height:220px;border-radius:50%;
  border-bottom:1px solid rgba(167,219,255,.24);
  box-shadow:0 8px 34px rgba(102,159,224,.14);pointer-events:none;z-index:1;
}
.ntl-hero-rule{
  position:absolute;left:0;right:0;bottom:0;height:1px;pointer-events:none;z-index:2;
  background:linear-gradient(90deg,transparent 0%,rgba(167,219,255,.24) 26%,rgba(242,180,80,.72) 74%,rgba(250,229,184,.92) 100%);
}
.ntl-field{
  left:0!important;right:0!important;width:100%!important;
  grid-template-columns:repeat(44,1fr)!important;gap:3px!important;
  padding:36px 24px 20px!important;
  -webkit-mask-image:linear-gradient(90deg,transparent 0%,transparent 38%,rgba(0,0,0,.08) 47%,rgba(0,0,0,.46) 59%,rgba(0,0,0,.88) 72%,#000 84%);
  mask-image:linear-gradient(90deg,transparent 0%,transparent 38%,rgba(0,0,0,.08) 47%,rgba(0,0,0,.46) 59%,rgba(0,0,0,.88) 72%,#000 84%);
}
/* Fresh NTL radiance ramp + creamy white core with crisp thin cyan rim (borderless) */
.ntl-field i{box-sizing:border-box;border-radius:1.5px!important;background:#5C2E0B}
.ntl-field i.e{background:transparent!important;opacity:0!important;animation:none!important;box-shadow:none!important}
.ntl-field i.d1{background:#66310C}
.ntl-field i.d2{background:#AD5614}
.ntl-field i.a{background:#E28A22}
.ntl-field i.s{background:#F6BC45;box-shadow:0 0 5px rgba(246,188,69,.28)}
.ntl-field i.g{background:#FFE070;box-shadow:0 0 9px rgba(255,224,112,.55)}
.ntl-field i.pk{background:#FFF9E4;box-shadow:0 0 0 1px rgba(56,232,255,.92),0 0 10px rgba(56,232,255,.35),0 0 14px rgba(255,249,228,.65)}
.ntl-hero-body{padding:34px 40px 32px;max-width:780px;width:100%}
.ntl-kicker{
  font-family:var(--ntl-mono);font-size:.7rem;font-weight:500;letter-spacing:.14em;
  text-transform:uppercase;color:var(--ntl-sodium);margin-bottom:10px;
}
.ntl-title{
  font-family:var(--ntl-serif)!important;font-size:2.35rem!important;font-weight:400!important;
  line-height:1.08!important;letter-spacing:-.02em!important;color:var(--ntl-ink)!important;
}
.ntl-title em{color:var(--ntl-sodium);font-style:italic;font-weight:400}
.ntl-sub{color:#B4BDCB!important;font-size:.94rem;max-width:68ch!important;line-height:1.55;margin-top:12px}
.ntl-facts{position:relative;display:flex;flex-wrap:nowrap;white-space:nowrap;margin-top:22px;padding-top:14px;border-top:0}
.ntl-facts:before{
  content:"";position:absolute;left:0;right:0;top:0;height:1px;
  background:linear-gradient(90deg,rgba(235,238,245,.15) 0%,rgba(235,238,245,.08) 74%,transparent 100%);
}
.ntl-facts div{padding:0 16px;border-left-color:rgba(235,238,245,.1)}
.ntl-facts div:first-child{padding-left:0}
.ntl-facts dt,.ntl-meta dt{color:#7C8698!important;font-family:var(--ntl-mono);font-size:.65rem;letter-spacing:.09em}
.ntl-facts dd,.ntl-meta dd{color:var(--ntl-ink)!important;font-family:var(--ntl-mono);font-size:.82rem;font-weight:500}
@media (max-width:900px){
  .ntl-facts{flex-wrap:wrap;white-space:normal}
}

/* Top bar & brand */
.ntl-mark{background:rgba(6,9,16,.65);border:1px solid var(--ntl-rule);border-radius:4px;backdrop-filter:blur(10px)}
.ntl-brand b{color:var(--ntl-ink);font-family:var(--ntl-serif);font-weight:500;font-size:1.12rem}
.ntl-brand span{color:var(--ntl-ink-dim);font-family:var(--ntl-mono)}
div[data-testid="stHorizontalBlock"]:has(.ntl-brand) [data-testid="stRadio"] [role="radiogroup"]{
  background:rgba(6,9,16,.56)!important;backdrop-filter:blur(12px);border-color:var(--ntl-rule)!important;border-radius:6px!important;
}

/* Frosted dark-glass backing for bordered cards, forms, active tab panels & Vega-Lite charts (GPU-light, no column borders) */
div[data-testid="stVerticalBlockBorderWrapper"],[data-testid="stForm"]{
  background:rgba(7,10,17,.88)!important;
  border:1px solid rgba(235,238,245,.11)!important;border-radius:6px!important;
}
div[data-testid="stTabPanel"],div[role="tabpanel"],div[data-baseweb="tab-panel"],.st-key-main_tab_panel{
  background:rgba(6,9,15,.90)!important;
  border:1px solid rgba(235,238,245,.11)!important;border-radius:6px!important;
  padding:22px 26px 28px!important;margin-top:8px!important;
}
.st-key-main_tab_panel ul,.st-key-main_tab_panel ol{padding-left:1.35rem!important}
[data-testid="stCheckbox"] label p,[data-testid="stToggle"] label p{
  white-space:normal!important;overflow:visible!important;text-overflow:clip!important;line-height:1.3!important;
}
/* Stateful main tab bar & React Aria / BaseWeb radios (no radio circles, clean editorial underline tabs) */
[data-testid="stRadio"] label[data-testid="stRadioOption"]>div>div:not([data-testid="stMarkdownContainer"]),
[data-testid="stRadio"] label[data-baseweb="radio"]>div:first-of-type{
  display:none!important;width:0!important;height:0!important;margin:0!important;padding:0!important;
}
[data-testid="stRadio"] label[data-testid="stRadioOption"]{
  margin:0;padding:5px 13px;border:1px solid var(--ntl-line);border-radius:4px;cursor:pointer;
  background:rgba(255,255,255,.025);transition:border-color .15s ease,background .15s ease;
}
[data-testid="stRadio"] label[data-testid="stRadioOption"]:hover{border-color:rgba(242,180,80,.62)}
[data-testid="stRadio"] label[data-testid="stRadioOption"][data-selected="true"],
[data-testid="stRadio"] [data-selected="true"]>label[data-testid="stRadioOption"]{
  border-color:var(--ntl-sodium)!important;background:rgba(242,180,80,.14)!important;
}
[data-testid="stRadio"] label[data-testid="stRadioOption"][data-selected="true"] p,
[data-testid="stRadio"] [data-selected="true"]>label[data-testid="stRadioOption"] p{
  color:var(--ntl-ink)!important;font-weight:600!important;
}
div[data-testid="stHorizontalBlock"]:has(.ntl-brand) [data-testid="stRadio"] label[data-testid="stRadioOption"]{
  border-color:transparent;background:transparent;padding:5px 14px;border-radius:4px;
}
div[data-testid="stHorizontalBlock"]:has(.ntl-brand) [data-testid="stRadio"] label[data-testid="stRadioOption"][data-selected="true"],
div[data-testid="stHorizontalBlock"]:has(.ntl-brand) [data-testid="stRadio"] [data-selected="true"]>label[data-testid="stRadioOption"]{
  border-color:rgba(242,180,80,.55)!important;background:rgba(242,180,80,.16)!important;
}
.st-key-main_nav_tabs{
  position:sticky;top:3.3rem;z-index:22;
  background:rgba(5,7,11,.94)!important;
  border-bottom:1px solid var(--ntl-line)!important;border-radius:6px 6px 0 0;padding:2px 14px 0!important;
}
.st-key-main_nav_tabs [data-testid="stRadio"] [role="radiogroup"]{gap:26px!important;flex-wrap:wrap!important}
.st-key-main_nav_tabs [data-testid="stRadio"] label[data-testid="stRadioOption"],
.st-key-main_nav_tabs [data-testid="stRadio"] label[data-baseweb="radio"]{
  border:0!important;border-bottom:2px solid transparent!important;border-radius:0!important;
  background:transparent!important;padding:10px 2px!important;color:var(--ntl-ink-soft)!important;
  cursor:pointer!important;
}
.st-key-main_nav_tabs [data-testid="stRadio"] label[data-testid="stRadioOption"]:hover,
.st-key-main_nav_tabs [data-testid="stRadio"] label[data-baseweb="radio"]:hover{color:var(--ntl-ink)!important}
.st-key-main_nav_tabs [data-testid="stRadio"] label[data-testid="stRadioOption"][data-selected="true"],
.st-key-main_nav_tabs [data-testid="stRadio"] [data-selected="true"]>label[data-testid="stRadioOption"],
.st-key-main_nav_tabs [data-testid="stRadio"] label[data-baseweb="radio"]:has(input:checked){
  border-bottom-color:var(--ntl-sodium)!important;background:transparent!important;color:var(--ntl-ink)!important;
}
.st-key-main_nav_tabs [data-testid="stRadio"] label[data-testid="stRadioOption"][data-selected="true"] p,
.st-key-main_nav_tabs [data-testid="stRadio"] [data-selected="true"]>label[data-testid="stRadioOption"] p,
.st-key-main_nav_tabs [data-testid="stRadio"] label[data-baseweb="radio"]:has(input:checked) p{
  color:var(--ntl-ink)!important;font-weight:600!important;
}
/* Harmonized observatory alerts — single clean dark panel with 3px left accent (no double-nested box) */
[data-testid="stAlert"]{
  background:transparent!important;border:0!important;padding:0!important;box-shadow:none!important;
}
[data-testid="stAlertContainer"]{
  background:rgba(11,15,24,.88)!important;
  border:1px solid rgba(235,238,245,.10)!important;
  border-left:3px solid rgba(167,219,255,.55)!important;
  border-radius:5px!important;
  color:#D6DCE6!important;
}
[data-testid="stAlertContainer"]>div,[data-testid="stAlert"] div[role="alert"]{
  background:transparent!important;border:0!important;box-shadow:none!important;
}
[data-testid="stAlert"] p,[data-testid="stAlert"] li,[data-testid="stAlert"] span,
[data-testid="stAlertContainer"] p,[data-testid="stAlertContainer"] li{
  color:#D6DCE6!important;
}
[data-testid="stAlert"] strong,[data-testid="stAlertContainer"] strong{
  color:#F2ECE1!important;font-weight:600!important;
}
[data-testid="stAlertContainer"]:has([data-testid="stAlertContentWarning"]){
  border-left-color:var(--ntl-sodium)!important;
  background:rgba(20,16,10,.88)!important;
}
[data-testid="stAlertContainer"]:has([data-testid="stAlertContentError"]){
  border-left-color:#E86F6F!important;
  background:rgba(22,10,12,.90)!important;
}
[data-testid="stAlertContainer"]:has([data-testid="stAlertContentSuccess"]){
  border-left-color:#52C992!important;
  background:rgba(10,20,16,.88)!important;
}
[data-testid="stVegaLiteChart"]{
  background:#070A10!important;border:1px solid rgba(235,238,245,.10)!important;
  border-radius:6px!important;padding:6px 8px 4px!important;overflow:hidden;
}

/* Control deck: Translucent Glass Spotlight Command Bar */
div[data-testid="stVerticalBlockBorderWrapper"]:has(.ntl-cmd),
div[data-testid="stVerticalBlock"]:has(> div [class*="ntl-cmd"]){
  background:rgba(7,10,17,.74)!important;backdrop-filter:blur(8px);-webkit-backdrop-filter:blur(8px);
  border:1px solid rgba(235,238,245,.12)!important;
  border-radius:6px!important;box-shadow:none!important;padding:1rem 1.25rem .85rem!important;
  margin:.5rem 0 1.2rem!important;position:relative;
}
div[data-testid="stVerticalBlockBorderWrapper"]:has(.ntl-cmd):before{
  content:"";position:absolute;left:0;right:0;top:0;height:1px;
  background:linear-gradient(90deg,transparent,rgba(167,219,255,.28),rgba(242,180,80,.78),transparent);
}
.ntl-cmd-meta{
  display:flex;flex-wrap:wrap;align-items:center;justify-content:space-between;gap:8px 16px;
  margin-bottom:.65rem;font-family:var(--ntl-mono);font-size:.69rem;letter-spacing:.08em;
  text-transform:uppercase;color:#8C96A8;
}
.ntl-cmd-path{color:#C4CCD8;text-transform:none;letter-spacing:.01em;font-size:.78rem}
.ntl-cmd-path b{color:var(--ntl-sodium);font-weight:500}

/* Purge default Streamlit purple-blue input/select/expander backgrounds -> clean translucent glass */
[data-testid="stTextInput"] div[data-baseweb="input"],
[data-testid="stTextInput"] div[data-baseweb="base-input"],
[data-testid="stSelectbox"] div[data-baseweb="select"]>div,
div[data-baseweb="input"],div[data-baseweb="base-input"],div[data-baseweb="select"]>div{
  background:rgba(255,255,255,.045)!important;border:1px solid rgba(235,238,245,.13)!important;
  border-radius:4px!important;color:var(--ntl-ink)!important;box-shadow:none!important;
}
div[data-baseweb="input"]:hover,div[data-baseweb="base-input"]:hover,div[data-baseweb="select"]>div:hover{
  background:rgba(255,255,255,.065)!important;border-color:rgba(242,180,80,.48)!important;
}
div[data-baseweb="input"] input,div[data-baseweb="base-input"] input{
  background:transparent!important;color:var(--ntl-ink)!important;
}
div[data-baseweb="input"] input::placeholder{color:#8C96A8!important;opacity:1!important}
div[data-baseweb="select"] span,div[data-baseweb="select"] div{color:var(--ntl-ink)!important}
div[data-baseweb="popover"]>div,ul[data-baseweb="menu"]{
  background:rgba(8,11,18,.94)!important;backdrop-filter:blur(14px);border:1px solid var(--ntl-rule)!important;
}
div[data-testid="stExpander"],div[data-testid="stExpander"] details,div[data-testid="stExpander"] summary{
  background:transparent!important;border-color:rgba(235,238,245,.1)!important;color:#A6B0C0!important;
}
div[data-testid="stExpander"] summary:hover{color:var(--ntl-ink)!important}
div[data-testid="stVerticalBlockBorderWrapper"]:has(.ntl-cmd) button[data-testid="stBaseButton-primary"]{
  background:var(--ntl-sodium)!important;border:1px solid var(--ntl-sodium)!important;color:#05070B!important;
  border-radius:4px!important;box-shadow:none!important;font-weight:600!important;min-height:2.65rem!important;
  white-space:nowrap!important;
}
button[data-testid="stBaseButton-primary"] p,button[kind="primary"] p,
div[data-testid="stFormSubmitButton"] button,div[data-testid="stFormSubmitButton"] button p,
button[kind="primaryFormSubmit"],button[kind="primaryFormSubmit"] p{
  color:#05070B!important;font-weight:600!important;white-space:nowrap!important;
}
button[data-testid="stBaseButton-secondary"]{
  background:rgba(255,255,255,.045)!important;border:1px solid rgba(235,238,245,.13)!important;color:var(--ntl-ink)!important;
}
button[data-testid="stBaseButton-secondary"]:hover:not(:disabled){
  border-color:var(--ntl-sodium)!important;background:rgba(242,180,80,.10)!important;
}
[class*="st-key-srch_hit"] button{background:rgba(12,16,24,.72)!important;border-color:var(--ntl-line)!important}
[class*="st-key-srch_hit"] button:hover:not(:disabled){border-color:var(--ntl-sodium)!important;background:rgba(242,180,80,.12)!important}

/* Open breathing space + single translucent 01-04 workflow strip */
.ntl-flow-strip{
  display:flex;flex-wrap:wrap;align-items:center;justify-content:space-between;gap:10px 24px;
  margin-top:clamp(76px,15vh,180px);padding:12px 18px;border-radius:6px;
  background:rgba(5,8,14,.46);backdrop-filter:blur(12px);-webkit-backdrop-filter:blur(12px);
  border:1px solid rgba(235,238,245,.09);font-family:var(--ntl-mono);font-size:.74rem;color:#9AA5B8;
}
.ntl-flow-strip b{color:var(--ntl-sodium);font-weight:500;margin-right:6px}

/* Editorial Figure Plates (Map headers) */
.ntl-fig-plate{
  display:flex;flex-wrap:wrap;align-items:baseline;justify-content:space-between;gap:6px 18px;
  margin:6px 0 10px;padding-bottom:8px;border-bottom:1px solid var(--ntl-line);
}
.ntl-fig-tag{font-family:var(--ntl-mono);font-size:.68rem;letter-spacing:.12em;text-transform:uppercase;color:var(--ntl-sodium);margin-right:10px}
.ntl-fig-title{font-family:var(--ntl-serif);font-size:1.28rem;font-weight:500;color:var(--ntl-ink)}
.ntl-fig-meta{font-family:var(--ntl-mono);font-size:.72rem;color:var(--ntl-ink-dim)}

/* Field Notes (Monograph Reading Guide — clean editorial chapter header, no orphan box) */
.ntl-monograph{
  background:transparent;border:0;border-bottom:1px solid var(--ntl-line);border-radius:0;
  padding:2px 0 14px;margin-bottom:18px;max-width:74ch;
}
.ntl-mono-num{font-family:var(--ntl-serif);font-style:italic;font-size:2rem;color:var(--ntl-sodium);line-height:1;margin-bottom:6px}
.ntl-mono-h{font-family:var(--ntl-serif);font-size:1.45rem;font-weight:500;color:var(--ntl-ink);margin-bottom:4px;line-height:1.25}
.ntl-monograph-body p,.ntl-monograph-body li{max-width:66ch;line-height:1.75;color:#D4D8E0;font-size:.94rem}

/* KPI ledger: clean dark-glass strip with hairline dividers, editorial accent on key metrics */
div[data-testid="stHorizontalBlock"]:has(div[data-testid="stMetric"]){
  background:rgba(6,9,15,.78)!important;
  border-top:1px solid var(--ntl-line)!important;border-bottom:1px solid var(--ntl-line)!important;
  border-radius:4px;padding:0 12px;
}
div[data-testid="stHorizontalBlock"]:has(div[data-testid="stMetric"])>div:not(:first-child){
  border-left:1px solid var(--ntl-line)!important;
}
div[data-testid="stHorizontalBlock"]:has(div[data-testid="stMetric"])>div:nth-child(2) [data-testid="stMetricValue"],
div[data-testid="stHorizontalBlock"]:has(div[data-testid="stMetric"])>div:nth-child(4) [data-testid="stMetricValue"]{
  color:var(--ntl-sodium)!important;
}
div[data-testid="stMetricLabel"] p{
  color:var(--ntl-ink-dim)!important;opacity:1!important;font-family:var(--ntl-mono)!important;
  font-size:.68rem!important;letter-spacing:.08em!important;
  white-space:normal!important;overflow:visible!important;text-overflow:clip!important;
}
div[data-testid="stMetricValue"]{
  font-family:var(--ntl-mono)!important;font-weight:500!important;color:var(--ntl-ink)!important;
  font-size:clamp(1.15rem,1.45vw,1.55rem)!important;font-variant-numeric:tabular-nums!important;
}

/* Tabs, headers, expanders, Reading Guide (React Aria + BaseWeb) */
div[role="tablist"],div[data-baseweb="tab-list"]{
  background:rgba(5,7,11,.92)!important;
  border-bottom:1px solid var(--ntl-line)!important;border-radius:6px 6px 0 0;padding:0 12px;
}
[data-testid="stTab"],button[role="tab"],button[data-baseweb="tab"]{
  color:var(--ntl-ink-soft)!important;opacity:1!important;font-family:var(--ntl-display)!important;font-weight:500!important;
}
[data-testid="stTab"]:hover,[data-testid="stTab"][aria-selected="true"],
button[role="tab"]:hover,button[role="tab"][aria-selected="true"],
button[data-baseweb="tab"]:hover,button[data-baseweb="tab"][aria-selected="true"]{color:var(--ntl-ink)!important}
div[data-baseweb="tab-highlight"]{background:var(--ntl-sodium)!important;height:2px!important}
[data-testid="stMain"] h2,[data-testid="stMain"] h3{font-family:var(--ntl-serif)!important;font-weight:500!important;color:var(--ntl-ink)}
[data-testid="stMain"] h3[data-ntl-index]:before{
  border-color:rgba(242,180,80,.45)!important;color:var(--ntl-sodium)!important;font-family:var(--ntl-mono)!important;
}
div[data-testid="stExpander"]{border-bottom:1px solid var(--ntl-line)!important}
div[data-testid="stExpander"] [data-testid="stMarkdownContainer"] p,
div[data-testid="stExpander"] [data-testid="stMarkdownContainer"] li{
  max-width:none;line-height:1.65;color:var(--ntl-ink-soft);
}
div[data-testid="stDataFrame"]{background:var(--ntl-surface)!important;border:1px solid var(--ntl-line)!important;box-shadow:none!important}
iframe[title="streamlit_folium.st_folium"]{
  border-radius:6px!important;box-shadow:0 0 0 1px var(--ntl-rule)!important;
}
.ntl-top{background:var(--ntl-surface)!important;border-color:var(--ntl-rule)!important;color:var(--ntl-sodium)!important}
</style>
"""


_BG_CSS_CACHE: str | None = None


def _night_bg_css() -> str:
    global _BG_CSS_CACHE
    if _BG_CSS_CACHE is not None:
        return _BG_CSS_CACHE
    bg_path = Path(__file__).resolve().parents[1] / "assets" / "night_satellite_bg.jpg"
    if not bg_path.is_file():
        _BG_CSS_CACHE = ""
        return ""
    b64 = base64.b64encode(bg_path.read_bytes()).decode("ascii")
    _BG_CSS_CACHE = (
        "<style>"
        '[data-testid="stAppViewContainer"]{position:relative;isolation:isolate;}'
        '[data-testid="stAppViewContainer"]::before{'
        'content:"";position:fixed;inset:0;z-index:-1;pointer-events:none;'
        f'background-image:linear-gradient(180deg,rgba(4,6,12,.58) 0%,rgba(4,6,11,.44) 48%,rgba(3,5,10,.64) 100%),'
        f'url("data:image/jpeg;base64,{b64}");'
        "background-size:cover;background-position:center center;background-repeat:no-repeat;"
        "transform:translateZ(0);will-change:transform;}"
        "</style>"
    )
    return _BG_CSS_CACHE


def inject_theme() -> None:
    st.markdown(_FONTS, unsafe_allow_html=True)
    st.markdown(_THEME_CSS, unsafe_allow_html=True)
    st.markdown(_UX_CSS, unsafe_allow_html=True)
    st.markdown(_LAYOUT_CSS, unsafe_allow_html=True)
    st.markdown(_SHEET_CSS, unsafe_allow_html=True)
    st.markdown(_OBSERVATORY_CSS, unsafe_allow_html=True)
    bg_css = _night_bg_css()
    if bg_css:
        st.markdown(bg_css, unsafe_allow_html=True)


def style_night_chart(chart):
    """Apply the unified 'See the World at Night' observatory style to an Altair chart."""
    return (
        chart.properties(
            background="#070A10",
            padding={"left": 10, "right": 14, "top": 12, "bottom": 10},
        )
        .configure_view(
            fill="#070A10",
            stroke="rgba(235, 238, 245, 0.10)",
            strokeWidth=1,
        )
        .configure_axis(
            grid=True,
            gridColor="rgba(167, 219, 255, 0.13)",
            gridDash=[2, 3],
            domain=True,
            domainColor="rgba(235, 238, 245, 0.16)",
            tickColor="rgba(235, 238, 245, 0.22)",
            labelColor="#9CA7B8",
            titleColor="#D2D9E4",
            labelFont="JetBrains Mono, ui-monospace, Menlo, Consolas, monospace",
            labelFontSize=11,
            titleFont="Instrument Sans, system-ui, sans-serif",
            titleFontSize=12,
            titleFontWeight="normal",
            titlePadding=8,
        )
        .configure_legend(
            labelColor="#A6B0C0",
            titleColor="#D2D9E4",
            labelFont="Instrument Sans, system-ui, sans-serif",
            labelFontSize=11,
            titleFont="Instrument Sans, system-ui, sans-serif",
            titleFontSize=11,
            orient="bottom",
            direction="horizontal",
            columns=4,
            symbolStrokeColor="rgba(235, 238, 245, 0.28)",
            padding=8,
        )
        .configure_title(
            color="#EDEAE2",
            font="Newsreader, Georgia, serif",
            fontSize=14,
            fontWeight="normal",
        )
    )


def enable_fx() -> None:
    """Enable optional JavaScript effects."""
    try:
        import streamlit.components.v1 as components
        components.html(_FX_JS, height=0)
    except Exception:  # noqa: BLE001
        pass


def _esc(x) -> str:
    return _html.escape(str(x))


def _field_html(cols: int = 44, rows: int = 9) -> str:
    """Build a 44x9 square-pixel VIIRS radiance field with pixel-snapped glowing white boundary."""
    cx0, cy0 = cols * 0.77, rows * 0.48
    centers = (
        (cx0, cy0, 1.05, cols * 0.14),
        (cols * 0.62, rows * 0.60, 0.72, cols * 0.12),
        (cols * 0.89, rows * 0.36, 0.56, cols * 0.10),
        (cols * 0.45, rows * 0.50, 0.46, cols * 0.11),
        (cols * 0.25, rows * 0.56, 0.34, cols * 0.10),
    )
    grid_i = [[0.0] * cols for _ in range(rows)]
    lit = [[False] * cols for _ in range(rows)]
    for r in range(rows):
        for c in range(cols):
            val = sum(
                w * max(0.0, 1.0 - math.hypot((c - cx) * 0.90, (r - cy) * 1.48) / rad)
                for cx, cy, w, rad in centers
            )
            grid_i[r][c] = val
            if (r == 0 or r == rows - 1) and val < 0.26:
                lit[r][c] = False
            else:
                lit[r][c] = val >= 0.14

    out = []
    for r in range(rows):
        for c in range(cols):
            if not lit[r][c]:
                out.append('<i class="e"></i>')
                continue
            intensity = grid_i[r][c]
            h1 = abs(math.sin((c + 1) * 12.9898 + (r + 1) * 78.233) * 43758.5453) % 1.0
            h2 = abs(math.sin((c + 3) * 39.3468 + (r + 7) * 11.135) * 24634.6345) % 1.0
            if intensity > 0.86:
                cls, o = "pk", 0.96
            elif intensity > 0.68:
                cls, o = "g", 0.88 + h1 * 0.12
            elif intensity > 0.48:
                cls, o = "s", 0.72 + h1 * 0.22
            elif intensity > 0.32:
                cls, o = "a", 0.56 + h1 * 0.22
            elif intensity > 0.21:
                cls, o = "d2", 0.44 + h1 * 0.20
            else:
                cls, o = "d1", 0.32 + h1 * 0.16
            dist = math.hypot(c - cx0, r - cy0)
            d = dist * 0.025
            if h2 < 0.52:
                cls = (cls + " t").strip()
                tw = f";--t:{1.9 + h1 * 3.2:.2f}s;--p:{h2 * 4.2:.2f}s"
            else:
                cls = (cls + " r").strip()
                tw = f";--r:{dist * 0.14:.2f}s"
            out.append(f'<i class="{cls}" style="--d:{d:.2f}s;--o:{o:.2f}{tw}"></i>')
    return "".join(out)


_FIELD = None


def hero(title: str, subtitle: str, facts=None, chips=None, *, lang: str = "en") -> None:
    """Render the bilingual 'See the world at night.' translucent hero banner."""
    global _FIELD
    if _FIELD is None:
        _FIELD = _field_html()
    items = facts if facts is not None else chips
    fh = ""
    if items:
        fh = '<dl class="ntl-facts">' + "".join(
            f"<div><dt>{_esc(k)}</dt><dd>{_esc(v)}</dd></div>" for k, v in items
        ) + "</dl>"
    if lang == "vi":
        kicker = "QUAN SÁT ÁNH SÁNG BAN ĐÊM TỪ QUỸ ĐẠO"
        headline = "Nhìn thế giới <em>về đêm.</em>"
    else:
        kicker = "ORBITAL NIGHTTIME LIGHTS OBSERVATORY"
        headline = "See the world <em>at night.</em>"
    st.markdown(
        f'<div class="ntl-hero"><div class="ntl-horizon" aria-hidden="true"></div>'
        f'<div class="ntl-field" aria-hidden="true">{_FIELD}</div>'
        f'<div class="ntl-hero-body"><div class="ntl-kicker">{kicker}</div>'
        f'<div class="ntl-title">{headline}</div>'
        f'<div class="ntl-sub">{_esc(subtitle)}</div>{fh}</div>'
        f'<div class="ntl-hero-rule" aria-hidden="true"></div></div>',
        unsafe_allow_html=True,
    )


def sidebar_brand(title: str, subtitle: str) -> None:
    mark = "".join(f'<i class="{c}"></i>' for c in ("", "s", "", "s", "l", "s", "", "s", ""))
    st.markdown(
        f'<div class="ntl-brand"><div class="ntl-mark" aria-hidden="true">{mark}</div>'
        f'<div><b>{_esc(title)}</b><span>{_esc(subtitle)}</span></div></div>',
        unsafe_allow_html=True,
    )


def deck_label(n, text: str) -> None:
    """Render a numbered label for a control-panel group."""
    import re
    t = re.sub(r"^\s*\d+\.\s*", "", str(text))
    tag = f"{n:02d}" if isinstance(n, int) else str(n)
    st.markdown(f'<div class="ntl-dl"><span>{_esc(tag)}</span>{_esc(t)}</div>', unsafe_allow_html=True)


def empty_state(title: str, hint: str, steps) -> None:
    lis = "".join(
        f'<li><div class="n">{i:02d}</div><div><b>{_esc(t)}</b><span>{_esc(d)}</span></div></li>'
        for i, (t, d) in enumerate(steps, 1)
    )
    st.markdown(
        f'<div class="ntl-empty"><div><div class="ntl-empty-h">{_esc(title)}</div>'
        f'<div class="ntl-empty-p">{_esc(hint)}</div></div><ol class="ntl-steps">{lis}</ol></div>',
        unsafe_allow_html=True,
    )


def _dms(lat: float, lon: float) -> str:
    """Format a coordinate pair as degrees and minutes, e.g. 47°50′N · 16°32′E."""
    def one(v: float, pos: str, neg: str) -> str:
        t = int(round(abs(v) * 60))
        return f"{t // 60}°{t % 60:02d}′{pos if v >= 0 else neg}"
    return f"{one(lat, 'N', 'S')} · {one(lon, 'E', 'W')}"


# Colour ramp of the light signature: unlit -> dim amber -> sodium -> LED white-blue.
_SIG_RAMP = ((0.0, (27, 35, 72)), (0.45, (150, 104, 30)), (0.78, (242, 169, 59)), (1.0, (159, 216, 255)))


def _sig_color(t: float) -> str:
    for (t0, c0), (t1, c1) in zip(_SIG_RAMP, _SIG_RAMP[1:]):
        if t <= t1:
            k = 0.0 if t1 == t0 else (t - t0) / (t1 - t0)
            return "#%02X%02X%02X" % tuple(int(round(a + (b - a) * k)) for a, b in zip(c0, c1))
    return "#%02X%02X%02X" % _SIG_RAMP[-1][1]


def light_signature(x, y, v, cols: int = 30, max_rows: int = 14) -> str:
    """Pixel portrait of a locality: grid-cell centroids (x, y) with NTL values v, binned to a small
    square-pixel raster. Display only; it never feeds back into any computation."""
    import numpy as np
    x, y, v = (np.asarray(a, dtype=float) for a in (x, y, v))
    ok = np.isfinite(x) & np.isfinite(y) & np.isfinite(v)
    if ok.sum() < 2:
        return ""
    x, y, v = x[ok], y[ok], np.maximum(v[ok], 0.0)
    dx, dy = float(np.ptp(x)), float(np.ptp(y))

    def observed_step(values) -> float:
        unique = np.unique(values)
        gaps = np.diff(unique)
        gaps = gaps[gaps > max(float(np.ptp(unique)) * 1e-9, 1e-9)]
        return float(np.quantile(gaps, 0.25)) if gaps.size else 0.0

    # Never invent a display pixel smaller than the observed centroid spacing.
    # This keeps small regular grids compact instead of scattering a few cells
    # across a mostly empty 30-column preview.
    native_step = max(observed_step(x), observed_step(y))
    step = max(dx / cols, dy / max_rows, native_step, 1e-9)
    ix = np.minimum(((x - x.min()) / step).astype(int), int(dx / step))
    iy = np.minimum(((y.max() - y) / step).astype(int), int(dy / step))      # north at the top
    nc, nr = int(ix.max()) + 1, int(iy.max()) + 1
    tot = np.zeros((nr, nc)); cnt = np.zeros((nr, nc))
    np.add.at(tot, (iy, ix), v); np.add.at(cnt, (iy, ix), 1.0)
    mean = np.divide(tot, cnt, out=np.zeros_like(tot), where=cnt > 0)
    pos = mean[mean > 0]
    hi = float(np.quantile(pos, 0.99)) if pos.size else 0.0
    norm = np.clip(np.log1p(mean) / np.log1p(hi), 0, 1) if hi > 0 else np.zeros_like(mean)
    pk = np.unravel_index(int(np.argmax(norm)), norm.shape)
    out = []
    for r in range(nr):
        for c in range(nc):
            if cnt[r, c] == 0:
                out.append("<i class=\"e\"></i>")
                continue
            d = min(math.hypot(r - pk[0], c - pk[1]) * 0.035, 1.2)
            out.append(f'<i style="--d:{d:.2f}s;background:{_sig_color(float(norm[r, c]))}"></i>')
    return f'<div class="ntl-sig" style="--c:{nc}" aria-hidden="true">{"".join(out)}</div>'


def place_banner(place: str, facts, signature=None, coord=None) -> None:
    """Render a locality path, optional metadata facts, a coordinate readout and a light signature.

    signature: optional (x, y, values) arrays, drawn as a pixel portrait of the locality.
    coord: optional (lat, lon) in degrees.
    """
    parts = [p.strip() for p in str(place).split(" / ") if p.strip()]
    name = parts[-1] if parts else str(place)
    up = " / ".join(parts[:-1])
    meta = ""
    if facts:
        cells = []
        for f in facts:
            if isinstance(f, (tuple, list)) and len(f) == 2:
                cells.append(f"<div><dt>{_esc(f[0])}</dt><dd>{_esc(f[1])}</dd></div>")
            else:
                cells.append(f"<div><dd>{_esc(f)}</dd></div>")
        meta = '<dl class="ntl-meta">' + "".join(cells) + "</dl>"
    up_html = f'<div class="up">{_esc(up)}</div>' if up else ""
    co_html = ""
    if coord is not None:
        try:
            co_html = f'<div class="co">{_esc(_dms(float(coord[0]), float(coord[1])))}</div>'
        except (TypeError, ValueError, IndexError):
            co_html = ""
    sig_html = ""
    if signature is not None:
        try:
            sig_html = light_signature(*signature)
        except Exception:  # noqa: BLE001  (decoration must never break the page)
            sig_html = ""
    st.markdown(
        f'<div class="ntl-plate"><div class="ntl-where">{up_html}<div class="name">{_esc(name)}</div>{co_html}</div>'
        f'{meta}{sig_html}</div>',
        unsafe_allow_html=True,
    )


def section(title: str) -> None:
    st.markdown(f'<div class="ntl-sec">{_esc(title)}</div>', unsafe_allow_html=True)


def figure_plate(tag: str, title: str, meta: str = "") -> None:
    """Render an editorial cartographic plate header above a map or chart."""
    meta_html = f'<span class="ntl-fig-meta">{_esc(meta)}</span>' if meta else ""
    st.markdown(
        f'<div class="ntl-fig-plate">'
        f'<div><span class="ntl-fig-tag">{_esc(tag)}</span>'
        f'<span class="ntl-fig-title">{_esc(title)}</span></div>'
        f'{meta_html}</div>',
        unsafe_allow_html=True,
    )


def _specimen_pixels(pattern: str) -> str:
    """Generate a deterministic 14x5 square-pixel nocturnal radiance miniature."""
    cols, rows = 14, 5
    blobs_map = {
        "polycentric": [(5.0, 2.2, 1.0, 2.2), (10.2, 1.6, 0.72, 1.8), (8.2, 3.6, 0.52, 1.5)],
        "radial": [(6.8, 2.4, 1.15, 2.6), (3.5, 3.2, 0.45, 1.6), (10.5, 2.6, 0.48, 1.6)],
        "coastal": [(3.2, 1.2, 0.85, 1.6), (6.5, 2.1, 1.0, 1.7), (9.8, 3.1, 0.82, 1.6), (12.0, 3.6, 0.55, 1.4)],
    }
    blobs = blobs_map.get(pattern, blobs_map["polycentric"])
    cells = []
    for r in range(rows):
        for c in range(cols):
            v = sum(a * math.exp(-((c - bx) ** 2 + (r - by) ** 2) / (2 * s * s)) for bx, by, a, s in blobs)
            v = min(1.0, max(0.0, v))
            if v > 0.86:
                bg = "#A7DBFF"
            elif v > 0.62:
                bg = "#F2B450"
            elif v > 0.35:
                bg = "#9E6D28"
            elif v > 0.16:
                bg = "#25344E"
            else:
                bg = "#101622"
            cells.append(f'<i style="background:{bg}"></i>')
    return "".join(cells)


def specimen_card(plate_id: str, coord: str, name: str, desc: str, pattern: str = "polycentric") -> None:
    """Render an Observatory Specimen Plate card with a square-pixel radiance miniature."""
    st.markdown(
        f'<div class="ntl-spec-card">'
        f'<div class="ntl-spec-top"><span>{_esc(plate_id)}</span><span>{_esc(coord)}</span></div>'
        f'<div class="ntl-spec-grid" aria-hidden="true">{_specimen_pixels(pattern)}</div>'
        f'<div><div class="ntl-spec-name">{_esc(name)}</div>'
        f'<div class="ntl-spec-desc">{_esc(desc)}</div></div></div>',
        unsafe_allow_html=True,
    )


def compute_bounds_zoom(
    minx: float,
    miny: float,
    maxx: float,
    maxy: float,
    width_px: int = 900,
    height_px: int = 640,
    min_zoom: int = 2,
    max_zoom: int = 15,
) -> int:
    """Compute a Web Mercator integer zoom level that fits ``(minx, miny, maxx, maxy)``."""
    if not all(math.isfinite(float(v)) for v in (minx, miny, maxx, maxy)):
        return 10
    min_lat = max(-85.0, min(85.0, float(miny)))
    max_lat = max(-85.0, min(85.0, float(maxy)))

    def _lat_rad(lat: float) -> float:
        return math.log(math.tan(math.pi / 4.0 + math.radians(lat) / 2.0))

    frac_y = abs(_lat_rad(max_lat) - _lat_rad(min_lat)) / (2.0 * math.pi)
    frac_x = abs(float(maxx) - float(minx)) / 360.0
    if frac_x < 1e-9 and frac_y < 1e-9:
        return 13
    zoom_x = math.log2((width_px * 0.85) / (256.0 * max(frac_x, 1e-9)))
    zoom_y = math.log2((height_px * 0.85) / (256.0 * max(frac_y, 1e-9)))
    return max(int(min_zoom), min(int(max_zoom), int(math.floor(min(zoom_x, zoom_y)))))

