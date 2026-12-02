#!/usr/bin/env python3
"""Lumera carousel generator: content.json -> 6-slide 1080x1350 HTML carousel.
Usage: python3 generate_carousel.py content.json out.html
Strings may contain inline HTML such as <br> and <b>."""
import json, sys

G, K, I = "#DAA761", "#141414", "#F5F1E8"   # gold, black, ivory (brand guide)

def ic(p, size=64, color=K, sw=1.8):
    return (f'<svg width="{size}" height="{size}" viewBox="0 0 24 24" fill="none" stroke="{color}" '
            f'stroke-width="{sw}" stroke-linecap="round" stroke-linejoin="round">{p}</svg>')

ICONS = {
 "tag": '<path d="M3 12V4h8l10 10-8 8L3 12z"/><circle cx="7.5" cy="8.5" r="1.5"/>',
 "target": '<circle cx="12" cy="12" r="9"/><circle cx="12" cy="12" r="5"/><circle cx="12" cy="12" r="1.5"/>',
 "pin": '<path d="M12 22s7-6.5 7-12a7 7 0 10-14 0c0 5.5 7 12 7 12z"/><circle cx="12" cy="10" r="2.5"/>',
 "megaphone": '<path d="M3 10v4h4l8 5V5L7 10H3z"/><path d="M18 8c1.5 1.5 1.5 6.5 0 8"/>',
 "eye": '<path d="M2 12s4-7 10-7 10 7 10 7-4 7-10 7S2 12 2 12z"/><circle cx="12" cy="12" r="3"/>',
 "repeat": '<path d="M17 2l4 4-4 4M3 11V9a3 3 0 013-3h15M7 22l-4-4 4-4M21 13v2a3 3 0 01-3 3H3"/>',
 "heart": '<path d="M12 21s-8-5-8-11a4.5 4.5 0 018-2.5A4.5 4.5 0 0120 10c0 6-8 11-8 11z"/>',
 "bookmark": '<path d="M6 3h12v18l-6-4-6 4V3z"/>',
 "chat": '<path d="M4 5h16v11H9l-5 4V5z"/>',
}

BILLBOARD = f'''<svg width="820" height="560" viewBox="0 0 820 560" fill="none">
<defs><radialGradient id="glow" cx="50%" cy="40%" r="60%"><stop offset="0" stop-color="{G}" stop-opacity=".45"/><stop offset="1" stop-color="{G}" stop-opacity="0"/></radialGradient>
<linearGradient id="scr" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#2a2a2a"/><stop offset="1" stop-color="#0d0d0d"/></linearGradient></defs>
<ellipse cx="410" cy="230" rx="400" ry="260" fill="url(#glow)"/>
<rect x="150" y="250" width="22" height="260" fill="#3a3a3a"/><rect x="648" y="250" width="22" height="260" fill="#3a3a3a"/>
<rect x="60" y="40" width="700" height="300" rx="18" fill="#1c1c1c" stroke="{G}" stroke-width="6"/>
<rect x="84" y="62" width="652" height="256" rx="8" fill="url(#scr)"/>
<rect x="130" y="110" width="330" height="26" rx="13" fill="{I}"/>
<rect x="130" y="156" width="250" height="26" rx="13" fill="{I}" opacity=".7"/>
<rect x="130" y="222" width="150" height="48" rx="24" fill="{G}"/>
<circle cx="585" cy="190" r="78" fill="{G}"/><circle cx="585" cy="190" r="52" fill="#141414"/><circle cx="585" cy="190" r="24" fill="{G}"/>
<path d="M0 520h820" stroke="#333" stroke-width="3"/>
<g fill="#222"><rect x="10" y="440" width="70" height="80"/><rect x="95" y="410" width="55" height="110"/><rect x="690" y="430" width="60" height="90"/><rect x="760" y="400" width="50" height="120"/></g>
</svg>'''

def crowd_svg():
    cells = ""
    for r in range(4):
        for c in range(5):
            if (c, r) == (2, 1):
                continue
            x, y = 40 + c*140, 30 + r*110
            cells += (f'<rect x="{x}" y="{y}" width="120" height="90" rx="12" fill="#e6dfce"/>'
                      f'<rect x="{x+16}" y="{y+18}" width="60" height="10" rx="5" fill="#c9c1ac"/>'
                      f'<rect x="{x+16}" y="{y+40}" width="88" height="10" rx="5" fill="#c9c1ac"/>'
                      f'<circle cx="{x+98}" cy="{y+66}" r="9" fill="#c9c1ac"/>')
    hx, hy = 40 + 2*140 - 18, 30 + 110 - 14
    cells += (f'<rect x="{hx}" y="{hy}" width="156" height="118" rx="16" fill="{G}" stroke="{K}" stroke-width="4"/>'
              f'<rect x="{hx+22}" y="{hy+24}" width="80" height="12" rx="6" fill="{K}"/>'
              f'<rect x="{hx+22}" y="{hy+52}" width="112" height="12" rx="6" fill="{K}" opacity=".7"/>'
              f'<circle cx="{hx+122}" cy="{hy+90}" r="12" fill="{K}"/>')
    return f'<svg width="860" height="460" viewBox="0 0 760 460" fill="none">{cells}</svg>'

CHAT = f'''<svg width="760" height="380" viewBox="0 0 760 380" fill="none">
<rect x="40" y="20" width="420" height="120" rx="40" fill="{I}"/><rect x="80" y="55" width="260" height="14" rx="7" fill="{K}"/><rect x="80" y="85" width="180" height="14" rx="7" fill="{K}" opacity=".5"/>
<rect x="300" y="170" width="420" height="120" rx="40" fill="{G}"/><rect x="340" y="205" width="260" height="14" rx="7" fill="{K}"/><rect x="340" y="235" width="140" height="14" rx="7" fill="{K}" opacity=".6"/>
<rect x="40" y="320" width="300" height="56" rx="28" fill="#2a2a2a"/><circle cx="90" cy="348" r="8" fill="{G}"/><circle cx="125" cy="348" r="8" fill="{G}" opacity=".6"/><circle cx="160" cy="348" r="8" fill="{G}" opacity=".3"/>
</svg>'''

THEME = {1: "dark", 2: "light", 3: "light", 4: "dark", 5: "gold", 6: "dark"}

def slide(n, inner, handle):
    dots = "".join(f'<span class="{"on" if i == n else ""}"></span>' for i in range(1, 7))
    act = " active" if n == 1 else ""
    return (f'<div class="slide {THEME[n]}{act}" id="s{n}">\n'
            f'<div class="logo-slot"><!-- مساحة الشعار الرسمي: أضفه لاحقاً --></div>\n'
            f'<div class="content">{inner}</div>\n'
            f'<div class="foot"><div class="progress">{dots}</div><div class="handle">{handle}</div></div>\n</div>\n')

def cards(items):
    out = ""
    for i, it in enumerate(items):
        out += (f'<div class="card"><div class="cnum">0{i+1}</div><div class="cic">{ic(ICONS[it["icon"]],56)}</div>'
                f'<div class="ctx"><div class="ct">{it["title"]}</div><div class="cd">{it["desc"]}</div></div></div>')
    return f'<div class="cards">{out}</div>'

def timeline(items):
    out = ""
    for it in items:
        out += (f'<div class="tl"><div class="tlic">{ic(ICONS[it["icon"]],52)}</div>'
                f'<div class="tltx"><div class="tlw">{it["when"]}</div><div class="tlt">{it["text"]}</div></div></div>')
    return f'<div class="tlist"><div class="tline"></div>{out}</div>'

CSS = f'''*{{margin:0;padding:0;box-sizing:border-box;}}
body{{background:#0b0b0b;font-family:'IBM Plex Sans Arabic',Tahoma,Arial,sans-serif;display:flex;flex-direction:column;align-items:center;justify-content:center;min-height:100vh;gap:24px;padding:24px 0;}}
.slide{{width:1080px;height:1350px;display:none;flex-direction:column;overflow:hidden;}}
.slide.active{{display:flex;}}
.slide.light{{background:{I};color:{K};}}
.slide.dark{{background:{K};color:{I};}}
.slide.gold{{background:{G};color:{K};}}
.logo-slot{{height:115px;margin-top:70px;flex-shrink:0;}}
.content{{flex:1;display:flex;flex-direction:column;align-items:center;justify-content:center;padding:20px 90px;text-align:center;}}
.kicker{{font-size:34px;color:{G};margin-top:20px;margin-bottom:30px;font-weight:500;}}
h1{{font-size:92px;font-weight:500;line-height:1.35;}}
h2{{font-size:80px;font-weight:500;line-height:1.35;margin-bottom:30px;}}
.t3{{margin-bottom:56px;}}
.hl{{background:{G};color:{K};padding:0 18px;border-radius:6px;}}
.sub{{font-size:40px;line-height:1.7;opacity:.85;margin-top:24px;}}
.sub b{{font-weight:700;opacity:1;}}
.cards{{width:100%;display:flex;flex-direction:column;gap:26px;}}
.card{{background:#fff;border-radius:28px;display:flex;align-items:center;gap:28px;padding:26px 34px;box-shadow:0 10px 30px rgba(20,20,20,.08);border-right:12px solid {G};}}
.cnum{{font-family:'IBM Plex Sans',sans-serif;font-size:44px;font-weight:700;color:{G};width:70px;direction:ltr;}}
.cic{{width:96px;height:96px;border-radius:50%;background:{G};display:flex;align-items:center;justify-content:center;flex-shrink:0;}}
.ctx{{text-align:right;flex:1;}}
.ct{{font-size:42px;font-weight:700;line-height:1.3;}}
.cd{{font-size:29px;opacity:.65;margin-top:6px;}}
.tlist{{position:relative;width:100%;display:flex;flex-direction:column;gap:34px;}}
.tline{{position:absolute;right:52px;top:40px;bottom:40px;width:4px;background:{G};opacity:.5;}}
.tl{{display:flex;align-items:center;gap:34px;position:relative;}}
.tlic{{width:104px;height:104px;border-radius:50%;background:{G};display:flex;align-items:center;justify-content:center;flex-shrink:0;border:8px solid {K};}}
.tltx{{text-align:right;background:#1f1f1f;border-radius:24px;padding:22px 32px;flex:1;}}
.tlw{{font-size:30px;color:{G};font-weight:700;}}
.tlt{{font-size:40px;font-weight:500;margin-top:4px;line-height:1.4;}}
.bigic{{width:330px;height:330px;border-radius:50%;background:{I};display:flex;align-items:center;justify-content:center;margin-bottom:40px;}}
.dk{{color:{K};}} .lt{{color:{I};}}
.tag{{margin-top:50px;font-size:36px;border-top:3px solid currentColor;padding-top:26px;font-weight:500;}}
.foot{{padding:0 90px 64px;display:flex;align-items:center;justify-content:space-between;}}
.progress{{display:flex;gap:10px;}}
.progress span{{width:44px;height:8px;border-radius:4px;background:currentColor;opacity:.2;}}
.progress span.on{{background:{G};opacity:1;}}
.gold .progress span.on{{background:{K};}}
.handle{{font-size:28px;opacity:.65;direction:ltr;font-family:'IBM Plex Sans',sans-serif;}}
.nav{{display:flex;gap:20px;align-items:center;flex-wrap:wrap;justify-content:center;}}
.nav-btn{{background:#333;border:none;color:#fff;font-size:32px;width:72px;height:72px;border-radius:50%;cursor:pointer;}}
.nav-info{{color:#888;font-size:24px;}}
.dl-btn{{background:{G};border:none;border-radius:20px;padding:16px 40px;color:{K};font-size:24px;font-weight:700;cursor:pointer;}}
.dl-all-btn{{background:#1a1a1a;border:2px solid {G};border-radius:20px;padding:16px 40px;color:#fff;font-size:24px;font-weight:700;cursor:pointer;}}'''

JS = '''let c=1,tot=6;
function go(d){document.getElementById('s'+c).classList.remove('active');c=Math.max(1,Math.min(tot,c+d));document.getElementById('s'+c).classList.add('active');document.getElementById('info').textContent=c+' / '+tot;}
function dlCurrent(){var el=document.getElementById('s'+c);htmlToImage.toPng(el,{width:1080,height:1350,pixelRatio:1}).then(function(url){var a=document.createElement('a');a.download='slide_'+c+'.png';a.href=url;a.click();});}
async function dlAll(){var orig=c;for(var i=1;i<=tot;i++){var el=document.getElementById('s'+i);el.style.display='flex';await new Promise(r=>setTimeout(r,300));var url=await htmlToImage.toPng(el,{width:1080,height:1350,pixelRatio:1});if(i!==orig)el.style.display='none';var a=document.createElement('a');a.download='slide_'+i+'.png';a.href=url;a.click();await new Promise(r=>setTimeout(r,500));}document.getElementById('s'+orig).style.display='flex';document.getElementById('info').textContent=orig+' / '+tot;}'''

def build(d):
    h = d.get("handle", "@lumera.advertising")
    cv, pb, st, tm, cta, en = d["cover"], d["problem"], d["steps"], d["timeline"], d["cta"], d["engage"]
    s = [
     slide(1, f'{BILLBOARD}<div class="kicker">{cv["kicker"]}</div><h1>{cv["title_line1"]}<br>{cv["title_line2_before"]} <span class="hl">{cv["highlight"]}</span></h1><div class="sub">{cv["sub"]}</div>', h),
     slide(2, f'<h2>{pb["title"]}</h2>{crowd_svg()}<div class="sub">{pb["sub"]}</div>', h),
     slide(3, f'<h2 class="t3">{st["title"]}</h2>{cards(st["items"])}', h),
     slide(4, f'<h2 class="t3 lt">{tm["title"]}</h2>{timeline(tm["items"])}', h),
     slide(5, f'<div class="bigic">{ic(ICONS["bookmark"],230,K,1.4)}</div><h2 class="dk">{cta["title"]}</h2><div class="sub dk">{cta["sub"]}</div><div class="tag dk">{cta["tagline"]}</div>', h),
     slide(6, f'{CHAT}<h2 class="lt">{en["title"]}</h2><div class="sub lt">{en["sub"]}</div><div class="tag lt" dir="ltr">{en["tagline"]}</div>', h),
    ]
    return f'''<!DOCTYPE html>
<html lang="ar" dir="rtl">
<head>
<meta charset="UTF-8">
<script src="https://cdnjs.cloudflare.com/ajax/libs/html-to-image/1.11.11/html-to-image.min.js"></script>
<link href="https://fonts.googleapis.com/css2?family=IBM+Plex+Sans+Arabic:wght@300;400;500;700&family=IBM+Plex+Sans:wght@400;500;700&display=swap" rel="stylesheet">
<style>
{CSS}
</style>
</head>
<body>
{"".join(s)}<div class="nav">
<button class="nav-btn" onclick="go(-1)">‹</button>
<span class="nav-info" id="info">1 / 6</span>
<button class="nav-btn" onclick="go(1)">›</button>
<button class="dl-btn" onclick="dlCurrent()">📥 حمّل الشريحة PNG</button>
<button class="dl-all-btn" onclick="dlAll()">⬇️ حمّل الكل</button>
</div>
<script>
{JS}
</script>
</body>
</html>'''

if __name__ == "__main__":
    if len(sys.argv) != 3:
        sys.exit("usage: generate_carousel.py content.json out.html")
    data = json.load(open(sys.argv[1], encoding="utf-8"))
    open(sys.argv[2], "w", encoding="utf-8").write(build(data))
    print("wrote", sys.argv[2])
