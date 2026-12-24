# Flat illustrations, 358x150 viewBox
def garden(dark=False):
    sky1,sky2 = ("#1F3B33","#172A25") if dark else ("#E4F4FB","#F4FAF5")
    return f'''<svg viewBox="0 0 358 150" width="100%" height="100%" preserveAspectRatio="xMidYMax slice">
<defs><linearGradient id="gs{"d" if dark else "l"}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{sky1}"/><stop offset="1" stop-color="{sky2}"/></linearGradient></defs>
<rect width="358" height="150" fill="url(#gs{"d" if dark else "l"})"/>
<circle cx="300" cy="38" r="22" fill="#FFD66B"/><circle cx="300" cy="38" r="32" fill="#FFD66B" opacity=".25"/>
<path d="M0 112 C60 86 120 96 180 108 S300 92 358 100 V150 H0Z" fill="#A9DDB9"/>
<path d="M0 128 C80 108 150 118 220 126 S320 116 358 122 V150 H0Z" fill="#6CC28B"/>
<rect x="58" y="72" width="6" height="40" rx="3" fill="#8B6A4E"/><circle cx="61" cy="62" r="22" fill="#3FA56A"/><circle cx="48" cy="72" r="14" fill="#4DB277"/><circle cx="74" cy="70" r="15" fill="#2E9A5E"/>
<circle cx="52" cy="60" r="3" fill="#FF8A7A"/><circle cx="70" cy="56" r="3" fill="#FF8A7A"/><circle cx="64" cy="76" r="3" fill="#FF8A7A"/>
<rect x="196" y="98" width="4" height="22" rx="2" fill="#5F6B73"/><rect x="190" y="94" width="16" height="6" rx="3" fill="#5F6B73"/>
<g fill="#5BB8E0">{''.join(f'<path transform="translate({x} {y}) scale(.9)" d="M0 -6 C3 -2 5 1 5 3 a5 5 0 0 1 -10 0 c0 -2 2 -5 5 -9z"/>' for x,y in [(160,70),(176,58),(198,52),(220,58),(236,70),(168,86),(228,86),(186,72),(210,70)])}</g>
<path d="M150 96 Q198 20 246 96" fill="none" stroke="#5BB8E0" stroke-width="2" stroke-dasharray="2 6" stroke-linecap="round"/>
{''.join(f'<g transform="translate({x} {y})"><rect x="-1" y="0" width="2" height="16" fill="#3FA56A"/><circle r="5" fill="{c}"/><circle r="2" fill="#FFD66B"/></g>' for x,y,c in [(280,112,"#FF8FB1"),(298,118,"#B79CFF"),(316,110,"#FF8A7A"),(334,116,"#FFB86B")])}
</svg>'''
def meds(dark=False):
    bg1,bg2 = ("#3A2A1E","#2A211B") if dark else ("#FFF1E4","#FFF8F1")
    return f'''<svg viewBox="0 0 358 150" width="100%" height="100%" preserveAspectRatio="xMidYMax slice">
<defs><linearGradient id="mg{"d" if dark else "l"}" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="{bg1}"/><stop offset="1" stop-color="{bg2}"/></linearGradient></defs>
<rect width="358" height="150" fill="url(#mg{"d" if dark else "l"})"/>
<circle cx="40" cy="30" r="40" fill="#FFD9B8" opacity=".6"/><circle cx="330" cy="130" r="50" fill="#FFE3C9" opacity=".7"/>
<rect x="112" y="24" width="150" height="116" rx="14" fill="#FFFFFF" stroke="#F1C9A5" stroke-width="3"/>
<rect x="112" y="78" width="150" height="4" fill="#F1C9A5"/>
<rect x="126" y="46" width="22" height="30" rx="6" fill="#FFB27A"/><rect x="129" y="40" width="16" height="8" rx="2" fill="#E8955A"/>
<rect x="156" y="52" width="30" height="24" rx="5" fill="#9FD8C1"/><rect x="161" y="58" width="20" height="5" rx="2.5" fill="#fff"/>
<rect x="194" y="38" width="14" height="38" rx="5" fill="#B9C9FF"/><rect x="196" y="33" width="10" height="7" rx="2" fill="#8EA6F2"/>
<rect x="216" y="56" width="32" height="20" rx="10" fill="#FF9BB3"/><rect x="232" y="56" width="16" height="20" rx="0" fill="#FFC3D1"/><rect x="216" y="56" width="32" height="20" rx="10" fill="none" stroke="#FF9BB3" stroke-width="0"/>
<rect x="128" y="100" width="40" height="30" rx="6" fill="#FFD66B"/><path d="M142 108v14M135 115h14" stroke="#fff" stroke-width="4" stroke-linecap="round"/>
<g transform="translate(184 104) rotate(-20)"><rect width="50" height="16" rx="8" fill="#F7C9A8"/><rect x="18" width="14" height="16" fill="#EFB58C"/><circle cx="22" cy="6" r="1.2" fill="#fff"/><circle cx="28" cy="10" r="1.2" fill="#fff"/></g>
<g transform="translate(296 40)"><rect x="-12" y="30" width="24" height="22" rx="5" fill="#E8955A"/><path d="M0 30 C-16 18 -14 2 0 -4 C14 2 16 18 0 30z" fill="#6CC28B"/><path d="M0 30 V4" stroke="#3FA56A" stroke-width="2"/></g>
<g fill="#FFC14D"><path transform="translate(70 100)" d="M0 -8 L2 -2 8 0 2 2 0 8 -2 2 -8 0 -2 -2z"/><path transform="translate(86 74) scale(.6)" d="M0 -8 L2 -2 8 0 2 2 0 8 -2 2 -8 0 -2 -2z"/><path transform="translate(280 106) scale(.7)" d="M0 -8 L2 -2 8 0 2 2 0 8 -2 2 -8 0 -2 -2z"/></g>
</svg>'''
def travel(dark=False):
    s1,s2 = ("#18394A","#1F2F3A") if dark else ("#DDF3F8","#FFF4E3")
    return f'''<svg viewBox="0 0 358 150" width="100%" height="100%" preserveAspectRatio="xMidYMax slice">
<defs><linearGradient id="tg{"d" if dark else "l"}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{s1}"/><stop offset="1" stop-color="{s2}"/></linearGradient></defs>
<rect width="358" height="150" fill="url(#tg{"d" if dark else "l"})"/>
<circle cx="268" cy="70" r="26" fill="#FFC85C"/><circle cx="268" cy="70" r="38" fill="#FFC85C" opacity=".22"/>
<path d="M0 104 C50 80 90 84 140 96 S240 78 358 92 V150 H0Z" fill="#F3D9A4"/>
<path d="M0 118 C70 100 140 108 200 116 S300 104 358 110 V150 H0Z" fill="#E8C27E"/>
<rect x="0" y="128" width="358" height="22" fill="#7CCBDB"/><path d="M0 132 q10 -4 20 0 t20 0 t20 0 t20 0 t20 0 t20 0 t20 0 t20 0 t20 0 t20 0 t20 0 t20 0 t20 0 t20 0 t20 0 t20 0 t20 0 t20 0" fill="none" stroke="#fff" stroke-width="2" opacity=".7"/>
{''.join(f'<g transform="translate({x} {y})"><rect x="-1.5" y="0" width="3" height="10" fill="#7A5C3E"/><path d="M0 -{h} C6 -{h*0.6} 6 -4 0 2 C-6 -4 -6 -{h*0.6} 0 -{h}z" fill="#2F7D55"/></g>' for x,y,h in [(52,96,38),(66,100,30),(150,100,34),(164,102,26)])}
<rect x="96" y="80" width="30" height="22" fill="#FFF4E8"/><path d="M92 82 L111 68 130 82z" fill="#E07A5F"/><rect x="106" y="90" width="8" height="12" fill="#C98E6B"/>
<path d="M30 40 C110 10 180 20 230 44" fill="none" stroke="#00809D" stroke-width="2" stroke-dasharray="3 7" stroke-linecap="round" opacity=".55"/>
<g transform="translate(232 44) rotate(20)"><path d="M-14 0 L14 0 M0 0 L-6 -10 M0 0 L-6 10 M-12 0 L-16 -5 M-12 0 L-16 5" stroke="#4A5A66" stroke-width="3.5" stroke-linecap="round"/></g>
<g transform="translate(320 122)"><path d="M0 0 L0 -26 L16 -4z" fill="#fff"/><path d="M-12 2 H18 L12 8 H-6z" fill="#E07A5F"/></g>
</svg>'''
def confetti(n=40, w=358, h=200, seed=3):
    import random; r=random.Random(seed); cols=["#FFD66B","#FF8FB1","#6CC28B","#5BB8E0","#B79CFF","#FF8A7A"]
    out=[]
    for i in range(n):
        x,y=r.uniform(0,w),r.uniform(0,h); c=r.choice(cols); a=r.uniform(0,180)
        out.append(f'<rect x="{x:.0f}" y="{y:.0f}" width="{r.choice([6,8,10])}" height="{r.choice([3,4])}" rx="1.5" fill="{c}" transform="rotate({a:.0f} {x:.0f} {y:.0f})"/>' if i%3 else f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{r.choice([2.5,3.5])}" fill="{c}"/>')
    return f'<svg viewBox="0 0 {w} {h}" width="100%" height="100%" style="position:absolute;inset:0">{"".join(out)}</svg>'
