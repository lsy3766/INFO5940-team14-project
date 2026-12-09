"""Presentation-only assets, styles and safe card markup; no business state."""
from html import escape
import streamlit as st

def photo(recipe,small=False,hero=False):
    from pathlib import Path
    from urllib.parse import quote
    recipe_id=str(recipe['id'])
    asset=Path(__file__).resolve().parents[1]/'assets'/'food'/'recipes'/(recipe_id+'.png')
    classes='photo-small' if small else 'photo-hero' if hero else ''
    title=escape(recipe['title'],quote=True)
    if asset.is_file():
        url='http://127.0.0.1:8000/assets/food/recipes/'+quote(recipe_id,safe='')+'.png'
        st.html(f'<div class="food-photo recipe-photo {classes}" role="img" aria-label="Generated illustration of {title}"><img src="{url}" alt="Generated illustration of {title}" loading="lazy"><span class="image-note">AI illustration</span></div>')
    else:
        st.html(f'<div class="food-photo {classes}" role="img" aria-label="No illustration available for {title}"><span class="image-note">No image yet</span></div>')

def apply_style():
    st.html('<style>'+'''
:root{--ink:#233e2d;--muted:#52614e;--green:#315c45;--paper:#fbfaf7;--line:#e7e7df}
.stApp{background:var(--paper)}
header[data-testid="stHeader"]{background:transparent;height:0;pointer-events:none}
[data-testid="stToolbar"],[data-testid="stSidebarCollapseButton"],[data-testid="stSidebarCollapsedControl"]{display:none!important}
[data-testid="stMain"]{margin-left:82px!important;width:calc(100% - 82px)!important;min-width:0!important}
[data-testid="stSidebar"]{position:fixed!important;left:0;top:0;bottom:0;z-index:100;width:82px!important;min-width:82px!important;max-width:82px!important;transform:none!important;background:#f2f3ed;border-right:1px solid #e3e6db}
[data-testid="stSidebarContent"]{padding:0!important;overflow-x:hidden}
[data-testid="stSidebarUserContent"]{padding:20px 12px!important}
[data-testid="stSidebar"] [data-testid="stVerticalBlock"]{gap:12px}
[data-testid="stSidebar"] button{width:56px!important;height:54px!important;min-height:54px;border-radius:16px!important;transition:background .18s ease,transform .18s ease,box-shadow .18s ease;border:0!important;justify-content:center;padding:10px!important;color:#52614e}
[data-testid="stSidebar"] button p{font-size:0!important;width:0!important;margin:0!important}
[data-testid="stSidebar"] button [data-testid="stIconMaterial"]{font-size:24px!important}
[data-testid="stSidebar"] button:hover{background:#e1e8d8!important;transform:translateX(2px);color:#2f593f!important}
[data-testid="stSidebar"] button:active{transform:scale(.94)}
[data-testid="stSidebar"] button:focus-visible{outline:2px solid #65835f!important;outline-offset:3px}
[data-testid="stSidebar"] button[kind="primary"]{background:#d8e5cc!important;color:#264c33!important;box-shadow:0 3px 8px #283e1e0a;transform:translateX(1px)}

.rail-divider{height:1px;background:#dce2d3;margin:22px 4px}
.stMainBlockContainer,.block-container{max-width:none!important;padding:34px clamp(24px,4vw,68px) 72px!important}
h1,h2,h3{color:var(--ink);letter-spacing:-.04em!important}h1{font-size:clamp(32px,3.1vw,46px)!important;font-weight:650!important;line-height:1.1!important}h2{font-size:27px!important}h3{font-size:20px!important}
p{color:#3f503d} [data-testid="stMain"] [data-testid="stCaptionContainer"] p,[data-testid="stDialog"] [data-testid="stCaptionContainer"] p{font-size:15px!important;line-height:1.55!important;color:#52614e!important} [data-testid="stWidgetLabel"] p{font-size:15px!important;color:#3f503d!important}button{border-radius:11px!important;transition:background .15s,transform .15s!important}button:hover{transform:translateY(-1px)}
[data-testid="stMain"] button[kind="primary"] p,[data-testid="stDialog"] button[kind="primary"] p{color:#fff!important}
[data-testid="stPopoverBody"] button[kind="primary"]{background:#315c45!important;border-color:#315c45!important;color:#fff!important;font-weight:600}
[data-testid="stPopoverBody"] button[kind="primary"] p,[data-testid="stPopoverBody"] button[kind="primary"] span{color:#fff!important}
[data-testid="stPopoverBody"] button[kind="primary"]:hover:not(:disabled){background:#264a37!important;border-color:#264a37!important}
[data-testid="stPopoverBody"] button[kind="primary"]:active:not(:disabled){background:#1f3d2d!important}
[data-testid="stPopoverBody"] button[kind="primary"]:focus-visible{outline:3px solid #9ab38a!important;outline-offset:3px}
[data-testid="stPopoverBody"] button[kind="primary"]:disabled{background:#dce4d7!important;border-color:#dce4d7!important;opacity:1!important}
[data-testid="stPopoverBody"] button[kind="primary"]:disabled p,[data-testid="stPopoverBody"] button[kind="primary"]:disabled span{color:#52614e!important}

[data-testid="stTextInput"] input{border-radius:12px!important}
.eyebrow{font-size:15px;letter-spacing:.16em;color:#52614e;font-weight:700;text-transform:uppercase;margin-bottom:10px}
.food-description{font-size:15px;color:#52614e;white-space:nowrap;overflow:hidden;text-overflow:ellipsis;margin:6px 0 10px}
.hero-sub{font-size:15px;max-width:650px;line-height:1.7;color:#52614e;margin:12px 0 24px}
.brand-word{font-size:15px;letter-spacing:.08em;font-weight:700;color:#315c45;margin-bottom:30px}
.section-line{display:flex;justify-content:space-between;align-items:center;margin:20px 0 12px}
.section-line h2{margin:0;font-weight:650;font-size:25px}.section-line span{font-size:14px;color:#52614e}
.food-photo{aspect-ratio:1.55;position:relative;overflow:hidden;border-radius:16px;background:#ece9de}
.recipe-photo img{width:100%;height:100%;position:absolute;inset:0;object-fit:cover;transition:transform .35s ease}.recipe-photo:hover img{transform:scale(1.035)}
.photo-hero{aspect-ratio:2.6}.photo-small{aspect-ratio:1.7;border-radius:10px}.image-note{position:absolute;bottom:8px;right:9px;font-size:14px;color:#fff;background:#233e2de6;border-radius:6px;padding:2px 6px;letter-spacing:.04em}
.card-title{font-size:20px;font-weight:650;line-height:1.25;color:#263e2c;margin:14px 0 8px;min-height:50px;max-height:50px;overflow:hidden;display:-webkit-box;-webkit-line-clamp:2;-webkit-box-orient:vertical;letter-spacing:-.025em}
.card-meta{display:flex;gap:7px;align-items:center;color:#52614e;font-size:14px;margin-bottom:14px}.tag{background:#eef1e7;color:#52614e;border-radius:6px;padding:3px 8px;font-size:14px}
[class*="st-key-recipe-card-"]{background:white;border:1px solid #e7e9e1!important;border-radius:20px!important;padding:13px!important;box-shadow:0 4px 18px #283e1e03;transition:box-shadow .2s,transform .2s}
[class*="st-key-recipe-card-"]:hover{box-shadow:0 10px 26px #283e1e0c;transform:translateY(-2px)}
[class*="st-key-recipe-card-"] [data-testid="stVerticalBlock"]{gap:5px}
[class*="st-key-recipe-card-"] button{font-size:14px!important;min-height:36px!important}
.day-heading{font-size:15px;text-transform:uppercase;letter-spacing:.1em;color:#52614e;margin-bottom:3px}.day-date{font-size:24px;font-weight:650;color:#2f4a36;margin-bottom:18px}.meal-label{font-size:14px;letter-spacing:.11em;text-transform:uppercase;color:#52614e;margin:13px 0 9px}.empty-meal{border:1px dashed #d6ddcd;border-radius:12px;padding:18px 8px;text-align:center;color:#52614e;font-size:14px;margin-bottom:8px}.plan-dish-title{font-size:15px;line-height:1.3;font-weight:600;color:#354f39;margin:8px 0 4px}.quiet-note{color:#52614e;font-size:15px}.saved-pill{background:#e8f0df;color:#52614e;padding:5px 10px;border-radius:20px;font-size:15px}
[data-testid="stMetric"]{background:white;border:1px solid #e6e9df;border-radius:14px;padding:16px}
[data-testid="stDialog"] [role="dialog"]{border-radius:22px!important}
[class*="st-key-bento-"]{border-radius:22px!important;padding:18px!important;background:white;border:1px solid #e5e8df!important}
.st-key-bento-week{background:#e5edda!important}.st-key-bento-pantry{background:#f1ede3!important}
.bento-label{font-size:14px;letter-spacing:.12em;text-transform:uppercase;color:#52614e;margin-bottom:9px}.bento-title{font-size:25px;color:#2d4c35;font-weight:650;line-height:1.15;letter-spacing:-.035em;margin:6px 0 10px}.bento-copy{font-size:14px;color:#52614e;line-height:1.6;margin-bottom:12px}
[data-testid="stToast"]{background:#171b18!important;border:0!important;border-radius:14px!important;box-shadow:0 8px 28px #0002!important;color:white!important;padding:14px 18px!important}
[data-testid="stToast"] p,[data-testid="stToast"] span,[data-testid="stToast"] [data-testid="stMarkdownContainer"]{color:white!important}
.skeleton-grid{display:grid;grid-template-columns:repeat(5,1fr);gap:14px;margin:22px 0;min-height:300px}.skeleton-card{border:1px solid #e8e8e0;border-radius:19px;background:white;padding:16px}.skeleton-line,.skeleton-image{position:relative;overflow:hidden;background:#eceee6;border-radius:8px;height:12px;margin-bottom:13px}.skeleton-image{height:92px;border-radius:12px}.skeleton-line.short{width:58%}.skeleton-line:after,.skeleton-image:after{content:"";position:absolute;inset:0;transform:translateX(-100%);background:linear-gradient(90deg,transparent,#ffffffb3,transparent);animation:shimmer 1.4s ease-in-out infinite}.skeleton-label{color:#52614e;font-size:14px;margin:10px 0}.sr-only{position:absolute;width:1px;height:1px;overflow:hidden;clip:rect(0,0,0,0)}
@keyframes shimmer{100%{transform:translateX(100%)}}
@media(max-width:800px){[data-testid="stMain"]{margin-left:66px!important;width:calc(100% - 66px)!important}[data-testid="stSidebar"]{width:66px!important;min-width:66px!important;max-width:66px!important}[data-testid="stSidebarUserContent"]{padding:14px 6px!important}[data-testid="stSidebar"] button{width:50px!important}.stMainBlockContainer,.block-container{padding:24px 16px!important}h1{font-size:32px!important}}
@media(prefers-reduced-motion:reduce){*{transition:none!important;animation:none!important}}
</style>''')


def skeleton_html(label='Putting your plan together…',columns=5):
    card='<div class="skeleton-card"><div class="skeleton-line short"></div><div class="skeleton-image"></div><div class="skeleton-line"></div><div class="skeleton-line short"></div><div class="skeleton-image"></div><div class="skeleton-line"></div></div>'
    return '<div role="status" aria-live="polite"><div class="skeleton-label">'+escape(label)+'</div><div class="skeleton-grid" style="grid-template-columns:repeat('+str(columns)+',1fr)">'+card*columns+'</div></div>'
