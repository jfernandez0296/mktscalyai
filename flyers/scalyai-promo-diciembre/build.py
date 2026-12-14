# Flyer "Promo de diciembre" de Scaly AI: feed 1080×1350 (4:5) e historia 1080×1920 (9:16).
# Uso: python3 build.py && node render.js   → flyer-4x5.png, flyer-9x16.png
import os, re, random
HERE = os.path.dirname(os.path.abspath(__file__))
IMG = os.path.join(HERE, "..", "..", "videos", "scalyai-crm", "assets", "img")
NAVY, TEAL, CYAN, CREAM, WHITE = "#041B3D", "#007B83", "#47D4D4", "#F0F1E8", "#FFFFFF"

# ── Oferta (editar aquí) ─────────────────────────────────────────────
OFF = '<span class="n">10</span><span class="w">negocios</span>'
OFF_TXT = "elegidos para su<br>piloto de 2 semanas"
BONUS = "+ diagnóstico <b>gratis</b> de tus procesos"
LIMIT = "Solo hasta el 31 de diciembre"
CTA = "Reserva tu cupo por WhatsApp"
MICRO = "Postula antes de cerrar el año · scalyai.dev"

def icon(name, size, color=TEAL, sw=2):
    src = open(os.path.join(IMG, f"icon-{name}.svg")).read()
    inner = src[src.index(">", src.index("<svg")) + 1: src.rindex("</svg>")]
    return f'<svg width="{size}" height="{size}" viewBox="0 0 24 24" fill="none" stroke="{color}" stroke-width="{sw}" stroke-linecap="round" stroke-linejoin="round">{inner}</svg>'
def wa(size, color=WHITE):
    d = re.search(r'<path d="([^"]+)"', open(os.path.join(IMG, "logo-whatsapp.svg")).read()).group(1)
    return f'<svg width="{size}" height="{size}" viewBox="0 0 24 24"><path d="{d}" fill="{color}"/></svg>'
def bars(u):
    return (f'<svg width="{60 * u / 64:.0f}" height="{56 * u / 64:.0f}" viewBox="0 0 60 56">'
            + "".join(f'<rect x="{x}" y="{y}" width="{w}" height="14" rx="7" fill="{c}"/>' for x, y, w, c in [(16, 0, 44, CYAN), (0, 21, 60, TEAL), (0, 42, 44, CREAM)]) + "</svg>")

def gift(s, k):
    # Caja de regalo con el degradado de marca y lazo crema.
    return f'''<svg width="{s}" height="{s}" viewBox="0 0 200 200">
<defs><linearGradient id="gb{k}" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#0D2F5C"/><stop offset="1" stop-color="{CYAN}"/></linearGradient>
<linearGradient id="gl{k}" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#123b6e"/><stop offset="1" stop-color="#5fe0e0"/></linearGradient></defs>
<rect x="28" y="86" width="144" height="104" rx="14" fill="url(#gb{k})"/>
<rect x="16" y="62" width="168" height="38" rx="12" fill="url(#gl{k})"/>
<rect x="90" y="62" width="20" height="128" fill="{CREAM}"/>
<path d="M100 62 C80 30 46 30 50 50 C53 64 84 64 100 62Z" fill="none" stroke="{CREAM}" stroke-width="12" stroke-linejoin="round"/>
<path d="M100 62 C120 30 154 30 150 50 C147 64 116 64 100 62Z" fill="none" stroke="{CREAM}" stroke-width="12" stroke-linejoin="round"/>
<circle cx="100" cy="62" r="11" fill="{CREAM}"/></svg>'''

def sparkle(x, y, s, o, c=CYAN):
    return f'<svg class="abs" style="left:{x - s/2:.0f}px;top:{y - s/2:.0f}px;opacity:{o}" width="{s}" height="{s}" viewBox="0 0 24 24"><path d="M12 0 C13 8 16 11 24 12 C16 13 13 16 12 24 C11 16 8 13 0 12 C8 11 11 8 12 0Z" fill="{c}"/></svg>'

def snow(h, seed):
    r = random.Random(seed)
    return "".join(f'<i class="sn" style="left:{r.randint(0, 1080)}px;top:{r.randint(0, h)}px;width:{d}px;height:{d}px;opacity:{r.uniform(.12, .4):.2f}"></i>'
                   for d in (r.choice([4, 5, 6, 8]) for _ in range(70)))

def flyer(fid, h):
    tall = h > 1500
    y = (lambda a, b: b if tall else a)  # posición feed / historia
    chips = "".join(f'<span class="chip">{icon(i, 30, CYAN, 2.2)}{t}</span>' for i, t in
                    [("bot", "Chatbots con IA"), ("zap", "Automatizaciones"), ("database", "CRM y ERP a medida")])
    return f'''<section class="fl" id="{fid}" style="height:{h}px">
<div class="grid"></div><div class="glow g1"></div><div class="glow g2" style="top:{h - 700}px"></div>{snow(h, fid)}
{sparkle(905, y(400, 560), 58, .9)}{sparkle(990, y(250, 380), 30, .6, CREAM)}{sparkle(640, y(190, 330), 24, .5)}{sparkle(120, y(1190, 1720), 34, .45)}
<div class="abs" style="left:800px;top:{y(150, 300)}px;transform:rotate(8deg)">{gift(220, fid)}</div>
<header><div class="logo">{bars(44)}<span>Scaly <em>AI</em></span></div><span class="pill">Promo de diciembre</span></header>
<div class="blk" style="top:{y(230, 420)}px"><div class="eyebrow">{icon("calendar-check", 28, CYAN, 2.4)}{LIMIT}</div>
<h1><span>Cierra el año</span><span>con tu negocio</span><span><em>automatizado</em></span></h1></div>
<div class="offer" style="top:{y(690, 1000)}px"><div class="off">{OFF}</div>
<div class="otx"><b>{OFF_TXT}</b><p>{BONUS}</p></div></div>
<div class="chips" style="top:{y(990, 1370)}px">{chips}</div>
<div class="cta" style="top:{y(1100, 1530)}px"><div class="btn">{wa(46)}{CTA}</div><div class="micro">{MICRO}</div></div>
</section>'''

FONTS = "".join(f'@font-face {{ font-family:"Manrope"; font-weight:{w}; src:url("../../brand/scalyai/fonts/Manrope-{w}-latin.woff2") format("woff2"); }}\n' for w in (300, 400, 500, 700, 800))
html = f'''<!doctype html><html lang="es"><head><meta charset="utf-8"><title>Promo diciembre</title>
<link rel="stylesheet" href="../../brand/scalyai/tokens.css"><style>{FONTS}{open(os.path.join(HERE, "style.css")).read()}</style></head>
<body>{flyer("feed", 1350)}{flyer("story", 1920)}</body></html>'''
open(os.path.join(HERE, "flyer.html"), "w").write(html)
print("ok")
