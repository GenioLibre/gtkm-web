"""Genera ilustraciones genéricas (SVG) de productos GTKM en colores de marca.
Uso: python tools/products.py .   -> escribe assets/generic/*.svg
Reemplazar por fotos reales cuando estén listas."""
import pathlib, sys

OUT = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else ".") / "assets" / "generic"
OUT.mkdir(parents=True, exist_ok=True)

B, I, T, R, C = "#641F31", "#F4ECE4", "#C8B6A8", "#D4A5A5", "#252326"
SERIF = "'Cormorant Garamond', Georgia, 'Times New Roman', serif"
SANS = "Montserrat, Arial, sans-serif"


def svg(body, bg=I, w=800, h=800, bg2=None):
    bg2 = bg2 or bg
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}">
<defs>
  <linearGradient id="bg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="{bg}"/><stop offset="1" stop-color="{bg2}"/></linearGradient>
  <filter id="sh" x="-30%" y="-30%" width="160%" height="160%"><feDropShadow dx="0" dy="18" stdDeviation="18" flood-color="{C}" flood-opacity=".18"/></filter>
</defs>
<rect width="{w}" height="{h}" fill="url(#bg)"/>
{body}
</svg>"""


def text(x, y, s, size, color, font=SERIF, weight=500, ls=0, anchor="middle", style="normal"):
    return f'<text x="{x}" y="{y}" font-family="{font}" font-size="{size}" font-weight="{weight}" fill="{color}" letter-spacing="{ls}" text-anchor="{anchor}" font-style="{style}">{s}</text>'


def leaf(x, y, s=1, c=T, rot=0):
    return f'<g transform="translate({x} {y}) rotate({rot}) scale({s})" fill="{c}"><path d="M0 0 C 20 -40 60 -50 90 -40 C 70 -10 40 10 0 0Z"/><path d="M0 0 C -10 -30 10 -70 40 -90 C 45 -55 30 -20 0 0Z" opacity=".7"/></g>'


items = {}

# Libro
items["book"] = svg(f"""
{leaf(150, 650, 1.4, T, -20)}{leaf(640, 180, 1, R, 160)}
<g filter="url(#sh)">
  <rect x="250" y="150" width="320" height="460" rx="6" fill="{B}"/>
  <rect x="250" y="150" width="26" height="460" fill="#4d1725"/>
  <rect x="566" y="158" width="10" height="444" fill="{I}"/>
</g>
{text(423, 300, "GTKM", 64, I, ls=4)}
<line x1="363" y1="330" x2="483" y2="330" stroke="{R}" stroke-width="2"/>
{text(423, 380, "Getting to", 34, I, style="italic")}
{text(423, 420, "Know Me", 34, I, style="italic")}
{text(423, 560, "A GUIDED JOURNEY", 12, R, SANS, 600, 4)}
""", I, bg2="#efe3d8")

# Journal
items["journal"] = svg(f"""
{leaf(600, 640, 1.3, T, -30)}
<g filter="url(#sh)">
  <rect x="230" y="170" width="340" height="460" rx="18" fill="{R}"/>
  <rect x="520" y="170" width="18" height="460" fill="{B}" opacity=".85"/>
</g>
{text(390, 380, "Intention", 50, B, style="italic")}
{text(390, 420, "JOURNAL", 14, B, SANS, 600, 6)}
<circle cx="390" cy="480" r="4" fill="{B}"/>
""", I, bg2="#f0e4dc")

# Planner
items["planner"] = svg(f"""
{leaf(170, 200, 1.1, R, 120)}
<g filter="url(#sh)">
  <rect x="210" y="200" width="380" height="420" rx="10" fill="{T}"/>
  {''.join(f'<circle cx="{x}" cy="200" r="9" fill="{C}" opacity=".7"/>' for x in range(250, 580, 36))}
</g>
{text(400, 380, "90", 120, B, weight=400)}
{text(400, 430, "DAYS OF GROWTH", 14, B, SANS, 600, 5)}
{text(400, 540, "Personal Planner", 26, C, style="italic")}
""", I)

# Vision board
items["vision"] = svg(f"""
<g filter="url(#sh)"><rect x="140" y="170" width="520" height="440" rx="8" fill="#e8dccf"/></g>
<rect x="180" y="210" width="190" height="140" fill="{R}"/>
<rect x="400" y="200" width="220" height="110" fill="{B}"/>
<rect x="390" y="330" width="130" height="160" fill="{T}"/>
<rect x="190" y="380" width="170" height="190" fill="{I}"/>
<rect x="540" y="340" width="90" height="230" fill="{R}" opacity=".7"/>
{text(275, 480, "dream", 34, B, style="italic")}
{text(510, 265, "GROW", 22, I, SANS, 600, 5)}
<rect x="250" y="200" width="50" height="18" fill="{I}" opacity=".7" transform="rotate(-8 275 209)"/>
<rect x="470" y="190" width="50" height="18" fill="{I}" opacity=".7" transform="rotate(6 495 199)"/>
""", I, bg2="#efe3d8")

# Gorra
items["hat"] = svg(f"""
{leaf(160, 640, 1.2, T, -10)}
<g filter="url(#sh)">
  <path d="M220 470 C 220 300 330 230 420 230 C 520 230 600 310 600 470 Z" fill="{B}"/>
  <path d="M200 470 L 640 470 C 700 480 720 520 690 530 C 600 520 350 510 200 505 Z" fill="#4d1725"/>
</g>
<path d="M420 232 L420 470" stroke="#4d1725" stroke-width="3"/>
<circle cx="420" cy="232" r="10" fill="#4d1725"/>
{text(420, 420, "Intention", 40, I, style="italic")}
""", I, bg2="#f0e4dc")

# Tote
items["tote"] = svg(f"""
{leaf(620, 220, 1.1, R, 150)}
<path d="M320 300 C 320 170 480 170 480 300" fill="none" stroke="{T}" stroke-width="16"/>
<g filter="url(#sh)"><path d="M230 290 L570 290 L600 650 L200 650 Z" fill="#fbf8f4"/></g>
{text(400, 450, "GTKM", 64, B, ls=6)}
<line x1="330" y1="480" x2="470" y2="480" stroke="{B}" stroke-width="2"/>
{text(400, 520, "GETTING TO KNOW ME", 13, B, SANS, 600, 4)}
""", T, bg2="#bda898")

# Tarjetas de afirmación
cards = ""
for i, (rot, col, txt) in enumerate([(-14, T, ""), (-5, R, ""), (5, I, "You are<tspan x='400' dy='46'>enough.</tspan>")]):
    cards += f'<g transform="rotate({rot} 400 600)" filter="url(#sh)"><rect x="280" y="190" width="240" height="340" rx="14" fill="{col}"/>'
    if txt:
        cards += f'<rect x="300" y="210" width="200" height="300" rx="8" fill="none" stroke="{B}" stroke-width="1.5"/>' + text(400, 345, txt, 40, B, style="italic")
    cards += "</g>"
items["cards"] = svg(cards, I, bg2="#efe3d8")

# Separadores y stickers
items["bookmarks"] = svg(f"""
{''.join(f'<g filter="url(#sh)" transform="rotate({r} {x+40} 400)"><rect x="{x}" y="180" width="80" height="400" rx="6" fill="{c}"/><circle cx="{x+40}" cy="215" r="9" fill="{I}"/></g>' for x, c, r in [(220, B, -6), (330, R, 2), (440, T, 8)])}
<g filter="url(#sh)"><circle cx="600" cy="560" r="70" fill="{I}"/><circle cx="600" cy="560" r="58" fill="none" stroke="{B}" stroke-width="2"/></g>
{text(600, 570, "grow", 30, B, style="italic")}
<g filter="url(#sh)"><circle cx="190" cy="600" r="50" fill="{R}"/></g>
{text(190, 608, "♡", 34, B)}
""", I)

# Desk reminder
items["desk"] = svg(f"""
<g filter="url(#sh)">
  <path d="M190 560 L310 230 L490 230 L610 560 Z" fill="#e5d6c9"/>
  <path d="M230 560 L330 270 L470 270 L570 560 Z" fill="#fbf8f4"/>
</g>
{text(400, 380, "TODAY I CHOOSE", 14, B, SANS, 600, 4)}
{text(400, 440, "calm", 60, B, style="italic")}
<rect x="120" y="560" width="560" height="14" rx="4" fill="{T}"/>
""", I, bg2="#efe3d8")

# Caja de regalo
items["gift"] = svg(f"""
<g filter="url(#sh)">
  <rect x="230" y="340" width="340" height="270" fill="{B}"/>
  <rect x="210" y="290" width="380" height="70" fill="#4d1725"/>
</g>
<rect x="385" y="290" width="30" height="320" fill="{R}"/>
<path d="M400 290 C 330 210 280 260 330 290 Z M400 290 C 470 210 520 260 470 290 Z" fill="{R}"/>
{text(400, 520, "with care", 30, I, style="italic")}
""", I, bg2="#f0e4dc")

# Our story (bodegón genérico, 4:5)
items["story"] = svg(f"""
<rect x="0" y="640" width="800" height="360" fill="{T}" opacity=".55"/>
<g filter="url(#sh)">
  <rect x="140" y="560" width="300" height="200" rx="6" fill="#fbf8f4" transform="rotate(-6 290 660)"/>
  <path d="M520 520 L640 520 L630 700 C 628 720 532 720 530 700 Z" fill="{I}"/>
</g>
<path d="M640 560 C 690 560 690 640 636 640" fill="none" stroke="{I}" stroke-width="14"/>
<path d="M580 520 C 560 400 600 300 590 180" fill="none" stroke="{B}" stroke-width="4"/>
{leaf(588, 330, 1.1, B, -40)}{leaf(592, 250, .9, R, 200)}{leaf(585, 430, 1, T, -60)}
<circle cx="590" cy="175" r="22" fill="{R}"/>
{text(290, 670, "who am I?", 40, B, style="italic")}
""", "#efe3d8", 800, 1000, I)

# Portadas de libros genéricas (2:3)
for i, (bg, fg, t) in enumerate([(B, I, "Know<tspan x='300' dy='70'>Thyself</tspan>"), (R, B, "Small<tspan x='300' dy='70'>Steps</tspan>"), (T, B, "Quiet<tspan x='300' dy='70'>Mind</tspan>")], 1):
    items[f"cover{i}"] = svg(f"""
<rect x="40" y="40" width="520" height="820" fill="none" stroke="{fg}" stroke-width="2" opacity=".6"/>
{text(300, 380, t, 76, fg, style="italic")}
<line x1="240" y1="560" x2="360" y2="560" stroke="{fg}" stroke-width="2"/>
{text(300, 760, "AUTHOR NAME", 16, fg, SANS, 600, 5)}
""", bg, 600, 900)

for name, s in items.items():
    (OUT / f"{name}.svg").write_text(s, encoding="utf-8")
print("ok", len(items))
