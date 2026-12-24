import sys; import os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from brand import symbol, logo
APPS=[("garten","Garten","#2E8B57"),("medikamente","Medikamente","#D97724"),("ferien","Ferien","#00809D"),("streaming-ch","Streaming","#D62839"),("neu-im-stream","Neu im Stream","#9B3FD1"),("tv-replay","TV-Replay","#3F5BD9")]
def mix(h,o,t):
    a=[int(h[i:i+2],16) for i in (1,3,5)]; b=[int(o[i:i+2],16) for i in (1,3,5)]
    return "#"+"".join(f"{round(x+(y-x)*t):02X}" for x,y in zip(a,b))
def sparkle(cx,cy,R):
    k=lambda x,y:f"{cx+x*R:.1f},{cy+y*R:.1f}"
    return f"M{k(0,-1)} C{k(.12,-.32)} {k(.32,-.12)} {k(1,0)} C{k(.32,.12)} {k(.12,.32)} {k(0,1)} C{k(-.12,.32)} {k(-.32,.12)} {k(-1,0)} C{k(-.32,-.12)} {k(-.12,-.32)} {k(0,-1)}Z"
def glyph(app, fg, uid):
    """returns (defs, body) – white glyph with cutouts via mask"""
    m=f"m{uid}"
    if app=="garten":
        shape='<path d="M512 196 C604 318 712 436 712 572 A200 200 0 0 1 312 572 C312 436 420 318 512 196Z"/>'
        cut='<path d="M512 706 V560" stroke="#000" stroke-width="30" stroke-linecap="round" fill="none"/><path d="M512 600 C512 520 566 474 646 474 C646 554 594 600 512 600Z" fill="#000"/><path d="M512 632 C512 576 470 548 410 548 C410 604 450 632 512 632Z" fill="#000"/>'
    elif app=="medikamente":
        shape='<g transform="rotate(-45 512 512) translate(512 512) scale(1.12) translate(-512 -512)"><path d="M262 512 a124 124 0 0 1 124 -124 H512 V636 H386 A124 124 0 0 1 262 512Z"/><path d="M512 388 H638 a124 124 0 0 1 0 248 H512Z" opacity=".62"/></g>'
        cut='<g transform="rotate(-45 512 512) translate(512 512) scale(1.12) translate(-512 -512)"><rect x="500" y="370" width="24" height="284" fill="#000"/><path d="M340 470 a70 70 0 0 1 60 -40" stroke="#000" stroke-opacity=".0" fill="none"/></g>'
        shape=shape  # opacity on half handled outside mask
    elif app=="ferien":
        shape='<path d="M322 566 A190 190 0 0 1 702 566 Z"/><path d="M262 650 q62 -44 125 0 t125 0 t125 0 t125 0" fill="none" stroke-width="42" stroke-linecap="round" stroke-linejoin="round"/><path d="M342 742 q42 -30 85 0 t85 0 t85 0 t85 0" fill="none" stroke-width="42" stroke-linecap="round" stroke-linejoin="round" opacity=".62"/><g stroke-width="38" stroke-linecap="round"><path d="M512 250 V300"/><path d="M332 324 L362 360"/><path d="M692 324 L662 360"/></g>'
        cut=''
    elif app=="streaming-ch":
        shape='<path d="M392 300 Q392 246 440 274 L770 470 Q812 495 770 520 L440 716 Q392 744 392 690Z" stroke-width="36" stroke-linejoin="round"/>'
        cut='<path d="M574 490 h-44 v-44 h-44 v44 h-44 v44 h44 v44 h44 v-44 h44z" fill="#000" transform="translate(-14 0)"/>'
    elif app=="neu-im-stream":
        shape=f'<path d="{sparkle(472,560,236)}"/><path d="{sparkle(708,322,96)}" opacity=".7"/>'
        cut=''
    elif app=="tv-replay":
        shape='<rect x="246" y="300" width="532" height="390" rx="78"/><rect x="420" y="726" width="184" height="40" rx="20"/>'
        cut='<path d="M436.6 442.2 A92 92 0 1 1 436.6 547.8" stroke="#000" stroke-width="36" fill="none" stroke-linecap="round"/><path d="M408.0 483.2 L405.2 410.4 L477.3 460.9Z" fill="#000" stroke="#000" stroke-width="10" stroke-linejoin="round"/>'
    defs=f'<mask id="{m}" maskUnits="userSpaceOnUse" x="0" y="0" width="1024" height="1024"><rect width="1024" height="1024" fill="#fff"/>{cut}</mask>'
    body=f'<g mask="url(#{m})" fill="{fg}" stroke="{fg}" stroke-width="0">{shape}</g>'
    if app=="ferien": body=f'<g mask="url(#{m})" fill="{fg}" stroke="{fg}">{shape}</g>'
    if app in ("streaming-ch",): body=f'<g transform="translate(16 0)"><g mask="url(#{m})" fill="{fg}" stroke="{fg}">{shape}</g></g>'
    return defs, body
def icon(app, col, mode="light", rounded=True, uid=""):
    uid=uid or f"{app}{mode}{int(rounded)}"
    r=230 if rounded else 0
    if mode=="light":
        bg=f'<linearGradient id="g{uid}" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="{mix(col,"#FFFFFF",.22)}"/><stop offset=".55" stop-color="{col}"/><stop offset="1" stop-color="{mix(col,"#000000",.14)}"/></linearGradient>'
        fg="#FFFFFF"; sh=mix(col,"#000000",.45); sho=.30
        base=f'<rect width="1024" height="1024" rx="{r}" fill="url(#g{uid})"/>'
    elif mode=="dark":
        bg=f'<linearGradient id="g{uid}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#2A2D31"/><stop offset="1" stop-color="#141517"/></linearGradient>'
        fg=mix(col,"#FFFFFF",.28); sh="#000000"; sho=.45
        base=f'<rect width="1024" height="1024" rx="{r}" fill="url(#g{uid})"/>'
    else:  # tinted
        bg=f'<linearGradient id="g{uid}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#1E1F22"/><stop offset="1" stop-color="#0B0B0C"/></linearGradient>'
        fg="#D9DCE1"; sh="#000"; sho=.4
        base=f'<rect width="1024" height="1024" rx="{r}" fill="url(#g{uid})"/>'
    d,b=glyph(app,f"url(#fg{uid})",uid)
    dep=mix(col,"#000000",.42) if mode=="light" else "#050506"
    d2,b2=glyph(app,dep,uid+"d")
    top="#FFFFFF" if mode=="light" else mix(fg,"#FFFFFF",.25)
    bot=mix(col,"#FFFFFF",.80) if mode=="light" else mix(fg,"#000000",.18)
    if mode=="tinted": top,bot="#F1F3F6","#A9AEB6"
    grad=f'<linearGradient id="fg{uid}" gradientUnits="userSpaceOnUse" x1="0" y1="220" x2="0" y2="800"><stop offset="0" stop-color="{top}"/><stop offset="1" stop-color="{bot}"/></linearGradient>'
    bevel=f'<linearGradient id="bv{uid}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#fff" stop-opacity="{.28 if mode=="light" else .10}"/><stop offset=".22" stop-color="#fff" stop-opacity="0"/><stop offset=".78" stop-color="#000" stop-opacity="0"/><stop offset="1" stop-color="#000" stop-opacity="{.22 if mode=="light" else .35}"/></linearGradient>'
    flt=f'<filter id="s{uid}" x="-30%" y="-30%" width="160%" height="170%"><feDropShadow dx="0" dy="34" stdDeviation="30" flood-color="{sh}" flood-opacity="{sho+.12}"/></filter>'
    edge=f'<rect x="6" y="6" width="1012" height="1012" rx="{max(r-6,0)}" fill="none" stroke="#fff" stroke-opacity="{.22 if mode=="light" else .08}" stroke-width="6"/>' if rounded else ''
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1024 1024" width="100%" height="100%"><defs>{bg}{d}{d2}{grad}{bevel}{flt}</defs>{base}<rect width="1024" height="1024" rx="{r}" fill="url(#bv{uid})"/>{edge}<g filter="url(#s{uid})"><g transform="translate(0 16)">{b2}</g>{b}</g></svg>'
