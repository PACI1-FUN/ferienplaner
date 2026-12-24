import math
APPC=["#2E8B57","#D97724","#00809D","#D62839","#9B3FD1","#3F5BD9"]
def symbol(size=48, check="#16181D", bg=None, sw=None):
    r=20; sw=sw or 6.5; c=2*math.pi*r; seg=c/6; gap=3.2
    arcs="".join(f'<circle cx="24" cy="24" r="{r}" fill="none" stroke="{col}" stroke-width="{sw}" stroke-linecap="round" stroke-dasharray="{seg-gap-sw*0.9:.2f} {c:.2f}" stroke-dashoffset="{-(i*seg):.2f}" transform="rotate(-90 24 24)"/>' for i,col in enumerate(APPC))
    b=f'<rect width="48" height="48" rx="13" fill="{bg}"/>' if bg else ""
    return f'<svg width="{size}" height="{size}" viewBox="0 0 48 48">{b}{arcs}<path d="M16 24.5l5.5 5.5L32.5 18.5" fill="none" stroke="{check}" stroke-width="5" stroke-linecap="round" stroke-linejoin="round"/></svg>'
def logo(h=48, color="#16181D", gap=None):
    gap=gap if gap is not None else int(h*.28)
    return f'<span style="display:inline-flex;align-items:center;gap:{gap}px">{symbol(h,color)}<span style="font-family:Fredoka;font-weight:600;font-size:{int(h*0.95)}px;letter-spacing:.01em;color:{color};line-height:1">DAYEZO</span></span>'
def mini(color="var(--text)"):
    return f'<div style="display:flex;align-items:center;gap:7px;margin-bottom:12px">{symbol(22,color,sw=6.5)}<span style="font-family:Fredoka;font-weight:600;font-size:16px;letter-spacing:.04em;color:{color}">DAYEZO</span></div>'
