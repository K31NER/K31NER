"""Render the Vice City stat cards (arcade + contributions) from data.json.
Usage: python cards.py <out_dir>. Titles are pre-outlined paths, so no font is needed."""
import json, html, datetime as dt, sys, os
D=json.load(open(os.path.join(os.path.dirname(__file__),'data.json')))
MONO="'Fira Code',Consolas,'Courier New',monospace"; SANS="'Segoe UI',-apple-system,Helvetica,Arial,sans-serif"
PINK,ORANGE,VIOLET,BLUE='#ff5fa2','#ffb35c','#9b5de5','#5b6cf0'
GRAD=f'<linearGradient id="sun" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="{BLUE}"/><stop offset=".35" stop-color="{VIOLET}"/><stop offset=".65" stop-color="{PINK}"/><stop offset="1" stop-color="{ORANGE}"/></linearGradient>'
TILE='<linearGradient id="tile" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#22103a"/><stop offset="1" stop-color="#160a26"/></linearGradient>'
E=html.escape
ANIM='<style>.fl{transform-box:fill-box;transform-origin:50% 100%;animation:fk 1.4s ease-in-out infinite alternate}@keyframes fk{to{transform:scale(1.06,.94) skewX(-3deg)}}.f{opacity:0;animation:in .5s ease forwards}@keyframes in{to{opacity:1}}.bar{transform-box:fill-box;transform:scaleX(0);animation:gr 1.2s ease forwards}@keyframes gr{to{transform:scaleX(1)}}</style>'
def fmt(n): return f'{n:,}'.replace(',','.')
FL='''<linearGradient id="fl" x1="0" y1="1" x2="0" y2="0"><stop offset="0" stop-color="#ff5fa2"/><stop offset=".55" stop-color="#ffb35c"/><stop offset="1" stop-color="#ffe29a"/></linearGradient>'''
def svg(w,h,body): return f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}"><defs>{GRAD}{TILE}{FL}</defs>{ANIM}{body}</svg>'

def stats_row():
    items=[('CONTRIBUTIONS',D['total_last_year'],'last 12 months'),('COMMITS',D['commits_year'],'this year'),('PULL REQUESTS',D['prs'],'all time'),
           ('ISSUES',D['issues'],'all time'),('REPOS',D['repos'],'owned'),('STARS',D['stars'],'earned')]
    W,TW,GX=846,133,9.6; b=''
    for i,(lab,v,sub) in enumerate(items):
        x=i*(TW+GX)
        b+=f'''<g class="f" style="animation-delay:{i*.12:.2f}s" transform="translate({x:.1f},0)"><rect width="{TW}" height="96" rx="8" fill="url(#tile)" stroke="#3b2360"/>
<text x="{TW/2}" y="46" text-anchor="middle" font-family="{SANS}" font-size="30" font-weight="800" fill="url(#sun)">{fmt(v)}</text>
<text x="{TW/2}" y="68" text-anchor="middle" font-family="{MONO}" font-size="11" font-weight="700" fill="{PINK}">{lab}</text>
<text x="{TW/2}" y="84" text-anchor="middle" font-family="{SANS}" font-size="10.5" fill="#a58bd0">{sub}</text></g>'''
    return svg(W,96,b)

def d(s): return dt.date.fromisoformat(s).strftime('%b %d, %Y') if s else '—'
def streak_langs(hide=('HTML','CSS','Jupyter Notebook')):
    W,H=846,210
    # streak panel
    cs=D['current_streak']; ls=D['longest_streak']
    s=f'''<rect width="410" height="{H}" rx="10" fill="url(#tile)" stroke="#3b2360"/>
<text x="20" y="32" font-family="{MONO}" font-size="14" font-weight="700" fill="{PINK}">streak/</text>
<g class="f"><g transform="translate(150,58)"><path class="fl" d="M18 52C6 52 0 43 0 34 0 22 9 16 10 4 18 10 22 18 21 26 25 22 27 18 27 14 33 20 36 28 36 34 36 44 29 52 18 52Z" fill="url(#fl)"/><path class="fl" style="animation-delay:.3s" d="M18 52C12 52 9 47 9 42 9 36 14 33 15 26 19 30 22 35 22 39 24 37 25 35 25 33 28 36 28 40 28 43 28 48 24 52 18 52Z" fill="#fff3c4" opacity=".85"/></g><text x="222" y="104" text-anchor="start" font-family="{SANS}" font-size="58" font-weight="800" fill="url(#sun)">{cs}</text>
<text x="205" y="128" text-anchor="middle" font-family="{MONO}" font-size="12" font-weight="700" fill="#fff">CURRENT STREAK · DAYS</text>
<text x="205" y="146" text-anchor="middle" font-family="{SANS}" font-size="11" fill="#a58bd0">since {d(D['current_start'])}</text></g>
<line x1="20" y1="162" x2="390" y2="162" stroke="#3b2360"/>
<text x="110" y="186" text-anchor="middle" font-family="{SANS}" font-size="20" font-weight="800" fill="{ORANGE}">{ls}</text>
<text x="110" y="201" text-anchor="middle" font-family="{MONO}" font-size="10" fill="#bfa9e0">LONGEST STREAK</text>
<text x="300" y="186" text-anchor="middle" font-family="{SANS}" font-size="20" font-weight="800" fill="{ORANGE}">{fmt(D['total_all'])}</text>
<text x="300" y="201" text-anchor="middle" font-family="{MONO}" font-size="10" fill="#bfa9e0">CONTRIBUTIONS SINCE {D['since']}</text>'''
    langs=[l for l in D['languages'] if l[0] not in hide][:6]; tot=sum(l[1] for l in langs)
    g=f'<g transform="translate(436,0)"><rect width="410" height="{H}" rx="10" fill="url(#tile)" stroke="#3b2360"/><text x="20" y="32" font-family="{MONO}" font-size="14" font-weight="700" fill="{PINK}">top-languages/</text>'
    for i,(n,sz,c) in enumerate(langs):
        y=58+i*25; p=sz/tot
        g+=f'''<circle cx="26" cy="{y-4}" r="5" fill="{c or '#888'}"/><text x="38" y="{y}" font-family="{SANS}" font-size="12.5" font-weight="600" fill="#fff">{E(n)}</text>
<rect x="160" y="{y-10}" width="190" height="9" rx="4.5" fill="#2a1040"/><rect class="bar" style="animation-delay:{.2+i*.12:.2f}s" x="160" y="{y-10}" width="{max(190*p/ (langs[0][1]/tot),4):.1f}" height="9" rx="4.5" fill="url(#sun)"/>
<text x="392" y="{y}" text-anchor="end" font-family="{MONO}" font-size="11" fill="{ORANGE}">{p*100:.1f}%</text>'''
    g+='</g>'
    return svg(W,H,s+g)

def heatmap():
    W=846; cal=D['calendar']; mx=max(max(w) for w in cal) or 1
    levels=['#1d0d33','#4a2a7a','#9b5de5','#ff5fa2','#ffb35c']
    def lv(n):
        if n==0: return 0
        r=n/mx; return 1 if r<.15 else 2 if r<.35 else 3 if r<.65 else 4
    cell,gap=12,3.2; ox=(W-len(cal)*(cell+gap))/2+16; b=''
    first=dt.date.fromisoformat(D['cal_first']); lastm=None
    for wi,w in enumerate(cal):
        x=ox+wi*(cell+gap)
        day=first+dt.timedelta(weeks=wi)
        if day.month!=lastm and day.day<=7:
            b+=f'<text x="{x:.1f}" y="40" font-family="{MONO}" font-size="10" fill="#a58bd0">{day.strftime("%b")}</text>'; lastm=day.month
        for di,n in enumerate(w):
            b+=f'<rect x="{x:.1f}" y="{48+di*(cell+gap):.1f}" width="{cell}" height="{cell}" rx="2.5" fill="{levels[lv(n)]}"><title>{n}</title></rect>'
    for di,lab in ((1,'Mon'),(3,'Wed'),(5,'Fri')):
        b+=f'<text x="{ox-8:.1f}" y="{48+di*(cell+gap)+10:.1f}" text-anchor="end" font-family="{MONO}" font-size="9.5" fill="#a58bd0">{lab}</text>'
    legend=''.join(f'<rect x="{W-128+i*16}" y="166" width="12" height="12" rx="2.5" fill="{c}"/>' for i,c in enumerate(levels))
    head=f'''<text x="0" y="18" font-family="{MONO}" font-size="14" font-weight="700" fill="{PINK}">contributions/</text>
<text x="{W}" y="18" text-anchor="end" font-family="{MONO}" font-size="12" fill="{ORANGE}">{fmt(D['total_last_year'])} in the last year</text>
<rect x="0" y="25" width="{W}" height="3" rx="1.5" fill="url(#sun)" opacity=".8"/>'''
    foot=f'<text x="{W-136}" y="176" text-anchor="end" font-family="{MONO}" font-size="10" fill="#a58bd0">less</text>{legend}<text x="{W}" y="176" text-anchor="end" font-family="{MONO}" font-size="10" fill="#a58bd0">more</text>'
    foot+=f'<text x="0" y="176" font-family="{MONO}" font-size="10" fill="#6e5a8f">updated {D["generated"][:10]}</text>'
    return svg(W,182,head+b+foot)

FF=""
langs=[l for l in D['languages'] if l[0] not in ('HTML','CSS','Jupyter Notebook','Slint','Dockerfile','PowerShell','Shell','Makefile','Batchfile')][:5]; tot=sum(l[1] for l in langs)
FLAME=lambda x,y,s=1:f'<g transform="translate({x:.1f},{y}) scale({s})"><path class="fl" d="M18 52C6 52 0 43 0 34 0 22 9 16 10 4 18 10 22 18 21 26 25 22 27 18 27 14 33 20 36 28 36 34 36 44 29 52 18 52Z" fill="url(#fl)"/><path d="M18 52C12 52 9 47 9 42 9 36 14 33 15 26 19 30 22 35 22 39 24 37 25 35 25 33 28 36 28 40 28 43 28 48 24 52 18 52Z" fill="#fff3c4" opacity=".85"/></g>'
# ---------- 3: arcade high scores ----------
# Language logos (Simple Icons, CC0). Languages without a logo get a tile with their initial.
ICONS=json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'lang_icons.json'),encoding='utf-8'))
def lang_icon(name,color,x,y,s=16):
    i=ICONS.get(name)
    if i:
        parts=i.get('paths') or [[i['path'],i['color']]]   # multi-colour logos use "paths"
        shapes=''.join(f'<path d="{d}" fill="{f}"/>' for d,f in parts)
        if name=='Go': x,y,s=x-1,y-1,s+3   # wide, short logo: enlarge it to match the others
        return f'<svg x="{x}" y="{y}" width="{s}" height="{s}" viewBox="0 0 24 24">{shapes}</svg>'
    return (f'<rect x="{x}" y="{y}" width="{s}" height="{s}" rx="4" fill="{color or VIOLET}"/>'
            f'<text x="{x+s/2}" y="{y+s*.74:.1f}" text-anchor="middle" font-family="{SANS}" font-size="12" font-weight="800" fill="#fff">{E(name[0].upper())}</text>')

def arcade():
    W,H=846,300
    rows=[(D['total_last_year'],'CONTRIBUTIONS'),(D['commits_year'],'COMMITS'),(D['prs'],'PULL REQUESTS'),(D['repos'],'REPOS'),(D['longest_streak'],'BEST STREAK'),(D['issues'],'ISSUES'),(D['stars'],'STARS'),(D['current_streak'],'STREAK NOW')]
    ords=['1ST','2ND','3RD','4TH','5TH','6TH','7TH','8TH']; cols=[ORANGE,PINK,VIOLET,BLUE]
    b=f'<rect width="{W}" height="{H}" rx="10" fill="#0b0614" stroke="url(#sun)" stroke-width="3"/>'
    b+=f'<path d="M147.14 52.0V29.68C147.14 27.52 145.74 26.43 142.98 26.43H136.78V20.04H128.46V52.0H136.78V32.84H138.74C138.78 32.84 138.82 32.87 138.82 32.92V52.0ZM157.5 52.0V26.43H149.17V52.0ZM174.01 59.96C176.78 59.96 178.18 58.92 178.18 56.8V26.43H163.66C160.9 26.43 159.5 27.52 159.5 29.68V48.84C159.5 50.96 160.9 52.0 163.66 52.0H169.85V53.52C169.85 53.56 169.82 53.6 169.78 53.6H159.5V59.96ZM169.85 45.64H167.89C167.85 45.64 167.82 45.6 167.82 45.56V32.92C167.82 32.87 167.85 32.84 167.89 32.84H169.85ZM198.94 52.0V29.68C198.94 27.52 197.54 26.43 194.78 26.43H188.57V20.04H180.26V52.0H188.57V32.84H190.54C190.57 32.84 190.62 32.87 190.62 32.92V52.0ZM224.34 52.0C227.10 52.0 228.5 50.96 228.5 48.84V39.2C228.5 37.08 227.10 36.04 224.34 36.04H218.22C218.18 36.04 218.14 36.0 218.14 35.96V32.92C218.14 32.87 218.18 32.84 218.22 32.84H220.10C220.14 32.84 220.18 32.87 220.18 32.92V34.4H228.5V29.68C228.5 27.52 227.10 26.43 224.34 26.43H213.98C211.22 26.43 209.82 27.52 209.82 29.68V39.2C209.82 41.36 211.22 42.44 213.98 42.44H220.10C220.14 42.44 220.18 42.48 220.18 42.51V45.56C220.18 45.6 220.14 45.64 220.10 45.64H218.22C218.18 45.64 218.14 45.6 218.14 45.56V44.04H209.82V48.84C209.82 50.96 211.22 52.0 213.98 52.0ZM244.94 52.0C247.70 52.0 249.10 50.96 249.10 48.84V39.6H240.78V45.56C240.78 45.6 240.74 45.64 240.70 45.64H238.82C238.78 45.64 238.74 45.6 238.74 45.56V32.92C238.74 32.87 238.78 32.84 238.82 32.84H240.70C240.74 32.84 240.78 32.87 240.78 32.92V37.24H249.10V29.68C249.10 27.52 247.70 26.43 244.94 26.43H234.58C231.82 26.43 230.42 27.52 230.42 29.68V48.84C230.42 50.96 231.82 52.0 234.58 52.0ZM261.38 45.56C261.38 45.6 261.34 45.64 261.3 45.64H259.42C259.38 45.64 259.34 45.6 259.34 45.56V32.92C259.34 32.87 259.38 32.84 259.42 32.84H261.3C261.34 32.84 261.38 32.87 261.38 32.92ZM265.54 52.0C268.3 52.0 269.7 50.96 269.7 48.84V29.68C269.7 27.52 268.3 26.43 265.54 26.43H255.18C252.42 26.43 251.02 27.52 251.02 29.68V48.84C251.02 50.96 252.42 52.0 255.18 52.0ZM290.38 52.0V41.32C290.38 40.08 289.70 39.4 288.3 39.2C289.66 39.04 290.34 38.36 290.34 37.12V29.68C290.34 27.52 288.98 26.43 286.22 26.43H271.70V52.0H280.02V41.76H281.98C282.02 41.76 282.06 41.8 282.06 41.84V52.0ZM282.06 36.6C282.06 36.64 282.02 36.68 281.98 36.68H280.02V32.84H281.98C282.02 32.84 282.06 32.87 282.06 32.92ZM302.7 36.48H300.65V32.92C300.65 32.87 300.7 32.84 300.74 32.84H302.62C302.65 32.84 302.7 32.87 302.7 32.92ZM306.86 52.0C309.62 52.0 311.02 50.96 311.02 48.84V44.04H302.7V45.56C302.7 45.6 302.65 45.64 302.62 45.64H300.74C300.7 45.64 300.65 45.6 300.65 45.56V42.44H311.02V29.68C311.02 27.52 309.62 26.43 306.86 26.43H296.5C293.74 26.43 292.34 27.52 292.34 29.68V48.84C292.34 50.96 293.74 52.0 296.5 52.0ZM327.46 52.0C330.22 52.0 331.62 50.96 331.62 48.84V39.2C331.62 37.08 330.22 36.04 327.46 36.04H321.34C321.3 36.04 321.26 36.0 321.26 35.96V32.92C321.26 32.87 321.3 32.84 321.34 32.84H323.22C323.26 32.84 323.3 32.87 323.3 32.92V34.4H331.62V29.68C331.62 27.52 330.22 26.43 327.46 26.43H317.1C314.34 26.43 312.94 27.52 312.94 29.68V39.2C312.94 41.36 314.34 42.44 317.1 42.44H323.22C323.26 42.44 323.3 42.48 323.3 42.51V45.56C323.3 45.6 323.26 45.64 323.22 45.64H321.34C321.3 45.64 321.26 45.6 321.26 45.56V44.04H312.94V48.84C312.94 50.96 314.34 52.0 317.1 52.0Z" fill="url(#sun)" stroke="#140620" stroke-width="5" paint-order="stroke"/>'
    b+=f'<text x="40" y="80" font-family="{MONO}" font-size="11" fill="#6e5a8f">RANK</text><text x="200" y="80" text-anchor="end" font-family="{MONO}" font-size="11" fill="#6e5a8f">SCORE</text><text x="230" y="80" font-family="{MONO}" font-size="11" fill="#6e5a8f">NAME</text>'
    for i,(v,k) in enumerate(rows):
        y=104+i*23; c=cols[i%4]
        b+=f'<g class="f" style="animation-delay:{i*.1:.1f}s" font-family="{MONO}" font-size="15" font-weight="700" fill="{c}"><text x="40" y="{y}">{ords[i]}</text><text x="200" y="{y}" text-anchor="end">{fmt(v)}</text><text x="230" y="{y}">{k}</text></g>'
        if 'STREAK' in k: b+=FLAME(230+len(k)*9.1+8,y-16,0.33)
    b+=f'<line x1="470" y1="30" x2="470" y2="270" stroke="#3b2360" stroke-dasharray="4 4"/>'
    b+=f'<path d="M585.41 58.76V52.0H590.68C593.12 52.0 594.21 51.11 594.21 49.31V33.02C594.21 31.19 593.02 30.27 590.68 30.27H578.33V58.76ZM587.14 46.52C587.14 46.56 587.10 46.59 587.07 46.59H585.41V35.71H587.07C587.10 35.71 587.14 35.74 587.14 35.78ZM604.72 46.52C604.72 46.56 604.68 46.59 604.65 46.59H603.05C603.02 46.59 602.98 46.56 602.98 46.52V35.78C602.98 35.74 603.02 35.71 603.05 35.71H604.65C604.68 35.71 604.72 35.74 604.72 35.78ZM608.25 52.0C610.60 52.0 611.79 51.11 611.79 49.31V33.02C611.79 31.19 610.60 30.27 608.25 30.27H599.45C597.10 30.27 595.91 31.19 595.91 33.02V49.31C595.91 51.11 597.10 52.0 599.45 52.0ZM637.43 52.0 640.96 30.27H634.13L632.32 42.48L630.59 30.27H623.55L621.78 42.48L619.98 30.27H612.71L616.24 52.0H625.12L626.92 41.12L628.69 52.0ZM650.68 38.80H648.95V35.78C648.95 35.74 648.99 35.71 649.02 35.71H650.62C650.65 35.71 650.68 35.74 650.68 35.78ZM654.22 52.0C656.57 52.0 657.76 51.11 657.76 49.31V45.23H650.68V46.52C650.68 46.56 650.65 46.59 650.62 46.59H649.02C648.99 46.59 648.95 46.56 648.95 46.52V43.87H657.76V33.02C657.76 31.19 656.57 30.27 654.22 30.27H645.42C643.07 30.27 641.88 31.19 641.88 33.02V49.31C641.88 51.11 643.07 52.0 645.42 52.0ZM675.33 52.0V42.92C675.33 41.86 674.76 41.29 673.57 41.12C674.72 40.98 675.30 40.40 675.30 39.35V33.02C675.30 31.19 674.15 30.27 671.80 30.27H659.46V52.0H666.53V43.29H668.19C668.23 43.29 668.26 43.33 668.26 43.36V52.0ZM668.26 38.91C668.26 38.94 668.23 38.97 668.19 38.97H666.53V35.71H668.19C668.23 35.71 668.26 35.74 668.26 35.78ZM685.40 43.87V38.43H676.59V43.87ZM699.00 52.0C701.34 52.0 702.53 51.11 702.53 49.31V30.27H695.46V46.52C695.46 46.56 695.43 46.59 695.39 46.59H693.80C693.76 46.59 693.73 46.56 693.73 46.52V30.27H686.66V49.31C686.66 51.11 687.85 52.0 690.19 52.0ZM711.27 58.76V52.0H716.54C718.99 52.0 720.08 51.11 720.08 49.31V33.02C720.08 31.19 718.89 30.27 716.54 30.27H704.20V58.76ZM713.01 46.52C713.01 46.56 712.97 46.59 712.94 46.59H711.27V35.71H712.94C712.97 35.71 713.01 35.74 713.01 35.78ZM734.12 52.0C736.47 52.0 737.66 51.11 737.66 49.31V41.12C737.66 39.31 736.47 38.43 734.12 38.43H728.92C728.89 38.43 728.85 38.4 728.85 38.36V35.78C728.85 35.74 728.89 35.71 728.92 35.71H730.52C730.55 35.71 730.58 35.74 730.58 35.78V37.04H737.66V33.02C737.66 31.19 736.47 30.27 734.12 30.27H725.31C722.97 30.27 721.78 31.19 721.78 33.02V41.12C721.78 42.95 722.97 43.87 725.31 43.87H730.52C730.55 43.87 730.58 43.90 730.58 43.94V46.52C730.58 46.56 730.55 46.59 730.52 46.59H728.92C728.89 46.59 728.85 46.56 728.85 46.52V45.23H721.78V49.31C721.78 51.11 722.97 52.0 725.31 52.0Z" fill="#fff" stroke="#140620" stroke-width="5" paint-order="stroke"/>'
    for i,(n,sz,c) in enumerate(langs):
        y=88+i*41; blocks=max(1,round(10*sz/langs[0][1]))
        b+=lang_icon(n,c,500,y-13)+f'<text x="524" y="{y}" font-family="{MONO}" font-size="13" font-weight="700" fill="#fff">{E(n.upper())}</text>'
        for j in range(10):
            b+=f'<rect class="f" style="animation-delay:{.3+i*.1+j*.05:.2f}s" x="{500+j*31}" y="{y+8}" width="27" height="10" fill="{cols[i%4] if j<blocks else "#1d0d33"}"/>'
    b+=f'<text class="blink" x="{W/2}" y="288" text-anchor="middle" font-family="{MONO}" font-size="12" fill="{ORANGE}">INSERT COIN TO CONTINUE</text>'
    st='<style>.blink{animation:bk 1.2s steps(1) infinite}@keyframes bk{50%{opacity:0}}</style>'
    return svg(W,H,FF+st+b)


if __name__=='__main__':
    out=sys.argv[1] if len(sys.argv)>1 else '.'
    os.makedirs(out,exist_ok=True)
    for n,f in (('arcade',arcade),):
        open(os.path.join(out,f'{n}.svg'),'w',encoding='utf-8').write(f())
    print('ok')
