import math, subprocess, sys, os

W, H, FPS = 1080, 1920, 30
BEAT = 3.5

OUT = '#1b1410'
SKIN = '#E8955A'; SKIN_SH = '#C9733B'
RED = '#C8202A'; RED_SH = '#981722'; RED_IN = '#6E0F17'
TEE = '#A9AAAF'; TEE_SH = '#8C8D93'
GLASS = '#7A4A26'
BG = '#EFE9DF'; PAPER = '#FBF8F2'; MUTED = '#8A8178'

def clamp(x, a=0.0, b=1.0): return max(a, min(b, x))
def ease_out_cubic(x): x = clamp(x); return 1 - (1 - x) ** 3
def ease_out_back(x, s=1.9):
    x = clamp(x); x -= 1
    return 1 + (s + 1) * x ** 3 + s * x ** 2
def lerp(a, b, t): return a + (b - a) * t
def lp(p, q, t): return (lerp(p[0], q[0], t), lerp(p[1], q[1], t))

# ---------------- hands (local: wrist at 0,0, fingers toward -y) ----------------
def outlined(shapes, fill, w=12):
    """shapes = list of svg element strings without fill/stroke; draws a unified outline."""
    back = ''.join(s.replace('/>', f' fill="{OUT}" stroke="{OUT}" stroke-width="{w}" stroke-linejoin="round"/>') for s in shapes)
    front = ''.join(s.replace('/>', f' fill="{fill}"/>') for s in shapes)
    return back + front

def hand_open():
    sh = []
    for x, h in [(-30, 44), (-13, 54), (4, 52), (21, 42)]:
        sh.append(f'<rect x="{x}" y="{-62-h+14}" width="16" height="{h}" rx="8"/>')
    sh.append('<rect x="-34" y="-66" width="68" height="70" rx="26"/>')
    sh.append('<rect x="-9" y="-44" width="19" height="46" rx="9.5" transform="translate(-34,-14) rotate(-52)"/>')
    s = outlined(sh, SKIN)
    s += f'<path d="M-14 -60 L-14 -48 M3 -62 L3 -50 M19 -60 L19 -50" stroke="{OUT}" stroke-width="4" stroke-linecap="round"/>'
    return s

def hand_point():
    sh = ['<rect x="-31" y="-118" width="19" height="66" rx="9.5"/>',
          '<rect x="-34" y="-62" width="66" height="62" rx="22"/>']
    s = outlined(sh, SKIN)
    s += f'<path d="M-10 -56 L-10 -40 M8 -56 L8 -40 M-30 -30 Q-12 -22 6 -32" stroke="{OUT}" stroke-width="4" fill="none" stroke-linecap="round"/>'
    return s

def hand_thumb():
    sh = ['<rect x="-36" y="-112" width="24" height="62" rx="12"/>',
          '<rect x="-36" y="-64" width="70" height="60" rx="20"/>']
    s = outlined(sh, SKIN)
    s += f'<path d="M8 -50 L32 -50 M8 -35 L32 -35 M8 -20 L30 -20" stroke="{OUT}" stroke-width="4" stroke-linecap="round"/>'
    return s

def cup(steam_t):
    s = ''
    # steam
    for i, dx in enumerate([-22, 2, 26]):
        ph = (steam_t * 0.9 + i * 0.33) % 1.0
        y0 = -100 - ph * 70
        op = math.sin(ph * math.pi) * 0.9
        s += (f'<path d="M{dx} {y0+40} q-14 -12 0 -24 q14 -12 0 -24" stroke="{OUT}" stroke-width="5" '
              f'fill="none" stroke-linecap="round" opacity="{op:.2f}"/>')
    body = ['<path d="M-58 -88 L58 -88 L48 2 Q46 14 34 14 L-34 14 Q-46 14 -48 2 Z"/>',
            '<path d="M52 -66 q40 -4 38 26 q-2 28 -42 26" stroke-width="16"/>']
    s += f'<path d="M52 -66 q40 -4 38 26 q-2 28 -42 26" stroke="{OUT}" stroke-width="26" fill="none" stroke-linecap="round"/>'
    s += f'<path d="M52 -66 q40 -4 38 26 q-2 28 -42 26" stroke="{PAPER}" stroke-width="12" fill="none" stroke-linecap="round"/>'
    s += f'<path d="M-58 -88 L58 -88 L48 2 Q46 14 34 14 L-34 14 Q-46 14 -48 2 Z" fill="{PAPER}" stroke="{OUT}" stroke-width="6" stroke-linejoin="round"/>'
    s += f'<path d="M-55 -58 L55 -58 L52 -30 L-52 -30 Z" fill="{RED}"/>'
    s += f'<text x="0" y="-36" font-family="Archivo Black" font-size="19" fill="{PAPER}" text-anchor="middle">UY</text>'
    s += f'<ellipse cx="0" cy="-88" rx="58" ry="10" fill="#5B3420" stroke="{OUT}" stroke-width="5"/>'
    return s

# ---------------- arm ----------------
def arm(S, E, Wr, hand=None, watch=False, show_hand=True):
    ux, uy = E[0]-S[0], E[1]-S[1]; L = math.hypot(ux, uy) or 1; ux, uy = ux/L, uy/L
    nx, ny = -uy, ux
    E2 = (E[0]+ux*28, E[1]+uy*28)
    s = ''
    # forearm
    s += f'<path d="M{E[0]:.1f} {E[1]:.1f} L{Wr[0]:.1f} {Wr[1]:.1f}" stroke="{OUT}" stroke-width="62" stroke-linecap="round"/>'
    s += f'<path d="M{E[0]:.1f} {E[1]:.1f} L{Wr[0]:.1f} {Wr[1]:.1f}" stroke="{SKIN}" stroke-width="50" stroke-linecap="round"/>'
    fx, fy = Wr[0]-E[0], Wr[1]-E[1]; fl = math.hypot(fx, fy) or 1
    ang = math.degrees(math.atan2(fy, fx)) + 90
    if watch:
        p = (Wr[0]-fx/fl*34, Wr[1]-fy/fl*34)
        s += (f'<g transform="translate({p[0]:.1f},{p[1]:.1f}) rotate({ang:.1f})">'
              f'<rect x="-32" y="-12" width="64" height="24" rx="8" fill="{OUT}"/>'
              f'<rect x="-17" y="-16" width="34" height="32" rx="9" fill="#2b2b30" stroke="{OUT}" stroke-width="5"/>'
              f'<rect x="-10" y="-9" width="11" height="6" rx="3" fill="#5c6270"/></g>')
    # sleeve (wide, elbow length)
    pts = [(S[0]+nx*58, S[1]+ny*58), (E2[0]+nx*80, E2[1]+ny*80), (E2[0]-nx*80, E2[1]-ny*80), (S[0]-nx*58, S[1]-ny*58)]
    d = 'M' + ' L'.join(f'{x:.1f} {y:.1f}' for x, y in pts) + ' Z'
    s += f'<path d="{d}" fill="{RED}" stroke="{OUT}" stroke-width="6" stroke-linejoin="round"/>'
    # sleeve opening + fold
    o1 = (E2[0]+nx*74, E2[1]+ny*74); o2 = (E2[0]-nx*74, E2[1]-ny*74)
    s += f'<path d="M{o1[0]:.1f} {o1[1]:.1f} L{o2[0]:.1f} {o2[1]:.1f}" stroke="{RED_IN}" stroke-width="12" stroke-linecap="round"/>'
    m1 = (S[0]+nx*10+ux*30, S[1]+ny*10+uy*30); m2 = (E2[0]+nx*30-ux*30, E2[1]+ny*30-uy*30)
    s += f'<path d="M{m1[0]:.1f} {m1[1]:.1f} L{m2[0]:.1f} {m2[1]:.1f}" stroke="{RED_SH}" stroke-width="7" stroke-linecap="round"/>'
    if hand and show_hand:
        s += f'<g transform="translate({Wr[0]:.1f},{Wr[1]:.1f}) rotate({ang:.1f})">{hand}</g>'
    return s

# ---------------- character ----------------
def character(t, beat_t, gesture, eyes, mouth, brow=0.0):
    s = ''
    # halftone shadow silhouette
    s += ('<g transform="translate(22,10)" opacity="0.5">'
          '<ellipse cx="300" cy="250" rx="130" ry="150" fill="url(#ht)"/>'
          '<path d="M95 470 Q140 420 240 412 L360 412 Q460 420 505 470 L540 760 L60 760 Z" fill="url(#ht)"/></g>')
    # bun + back hair
    for cx, cy, r in [(388, 98, 30), (410, 118, 24), (372, 120, 22), (398, 80, 18)]:
        s += f'<circle cx="{cx}" cy="{cy}" r="{r+5}" fill="{OUT}"/>'
    for cx, cy, r in [(388, 98, 30), (410, 118, 24), (372, 120, 22), (398, 80, 18)]:
        s += f'<circle cx="{cx}" cy="{cy}" r="{r-1}" fill="#2a1f19"/>'
    s += f'<path d="M378 84 q10 8 2 18 M402 104 q8 10 -2 18" stroke="#4a3a31" stroke-width="4" fill="none" stroke-linecap="round"/>'
    # neck
    s += f'<path d="M258 340 L258 440 L342 440 L342 340 Z" fill="{SKIN}" stroke="{OUT}" stroke-width="6"/>'
    s += f'<path d="M261 380 Q300 410 339 380 L339 400 Q300 425 261 400 Z" fill="{SKIN_SH}"/>'
    # tee
    s += f'<path d="M100 475 Q140 428 240 418 L360 418 Q460 428 500 475 L530 780 L70 780 Z" fill="{TEE}" stroke="{OUT}" stroke-width="6" stroke-linejoin="round"/>'
    s += f'<path d="M244 420 Q300 470 356 420" fill="none" stroke="{OUT}" stroke-width="6"/>'
    s += f'<path d="M248 424 Q300 462 352 424" fill="none" stroke="{TEE_SH}" stroke-width="8"/>'
    s += f'<path d="M300 520 Q320 600 300 780" stroke="{TEE_SH}" stroke-width="6" fill="none"/>'
    # haori panels
    s += f'<path d="M96 480 Q130 430 232 418 Q246 520 232 780 L64 780 Z" fill="{RED}" stroke="{OUT}" stroke-width="6" stroke-linejoin="round"/>'
    s += f'<path d="M504 480 Q470 430 368 418 Q354 520 368 780 L536 780 Z" fill="{RED}" stroke="{OUT}" stroke-width="6" stroke-linejoin="round"/>'
    # lapel bands
    s += f'<path d="M232 418 Q246 520 232 780 L196 780 Q212 540 204 428 Z" fill="{RED_SH}" stroke="{OUT}" stroke-width="5" stroke-linejoin="round"/>'
    s += f'<path d="M368 418 Q354 520 368 780 L404 780 Q388 540 396 428 Z" fill="{RED_SH}" stroke="{OUT}" stroke-width="5" stroke-linejoin="round"/>'
    s += f'<path d="M150 560 Q160 650 150 760 M450 560 Q440 650 450 760" stroke="{RED_SH}" stroke-width="6" fill="none" stroke-linecap="round"/>'
    # ears
    for ex, sgn in [(184, -1), (416, 1)]:
        s += f'<ellipse cx="{ex}" cy="268" rx="22" ry="30" fill="{SKIN}" stroke="{OUT}" stroke-width="6"/>'
        s += f'<path d="M{ex+sgn*-2} 256 q{sgn*8} 12 0 24" stroke="{SKIN_SH}" stroke-width="6" fill="none" stroke-linecap="round"/>'
    # head
    head = 'M184 228 C184 140 240 112 300 112 C360 112 416 140 416 228 L412 300 C404 362 352 394 300 394 C248 394 196 362 188 300 Z'
    s += f'<clipPath id="hc"><path d="{head}"/></clipPath>'
    s += f'<path d="{head}" fill="{SKIN}"/>'
    s += f'<g clip-path="url(#hc)"><path d="M380 120 C430 200 420 330 330 400 L440 420 L440 100 Z" fill="{SKIN_SH}"/></g>'
    s += f'<path d="{head}" fill="none" stroke="{OUT}" stroke-width="6"/>'
    # beard (stubble jaw + goatee + mustache)
    s += f'<path d="M190 292 C200 350 244 394 300 398 C356 394 400 350 410 292 L400 296 C390 338 356 372 330 374 L270 374 C244 372 210 338 200 296 Z" fill="{OUT}"/>'
    s += f'<path d="M268 356 Q300 346 332 356 L326 398 Q300 410 274 398 Z" fill="{OUT}"/>'
    # hair cap (slicked back, wavy curly edge)
    hair = 'M178 238 C168 130 236 82 300 82 C370 82 436 118 422 238 C414 196 396 168 366 156 C336 170 276 172 244 156 C214 170 192 198 178 238 Z'
    s += f'<path d="{hair}" fill="{OUT}"/>'
    for cx, cy, r in [(186, 200, 17), (196, 160, 19), (220, 124, 20), (254, 100, 21), (292, 90, 21), (330, 92, 21), (366, 104, 20), (398, 132, 19), (414, 170, 18), (420, 208, 16)]:
        s += f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{OUT}"/>'
    s += (f'<path d="M222 140 q14 -26 44 -30 M286 104 q24 -8 48 4 M352 120 q24 8 36 30 M206 186 q4 -20 18 -32" '
          f'stroke="#4a3a31" stroke-width="5" fill="none" stroke-linecap="round"/>')
    # forehead curls
    for cx, cy in [(272, 168), (300, 174), (326, 166)]:
        s += f'<circle cx="{cx}" cy="{cy}" r="12" fill="{OUT}"/>'
        s += f'<path d="M{cx-4} {cy-2} q6 -5 8 2" stroke="#4a3a31" stroke-width="3.5" fill="none" stroke-linecap="round"/>'
    # brows
    by = 200 - brow * 14
    s += f'<path d="M222 {by+6} Q252 {by-10} 282 {by+2} L280 {by+14} Q252 {by+4} 224 {by+18} Z" fill="{OUT}" stroke="{OUT}" stroke-width="4" stroke-linejoin="round"/>'
    s += f'<path d="M378 {by+6} Q348 {by-10} 318 {by+2} L320 {by+14} Q348 {by+4} 376 {by+18} Z" fill="{OUT}" stroke="{OUT}" stroke-width="4" stroke-linejoin="round"/>'
    # eyes
    def eye(cx, kind):
        cy = 250
        if kind == 'open':
            return (f'<ellipse cx="{cx}" cy="{cy}" rx="11" ry="15" fill="{OUT}"/>'
                    f'<circle cx="{cx+4}" cy="{cy-5}" r="4" fill="#fff"/>')
        if kind == 'happy':
            return f'<path d="M{cx-14} {cy+4} Q{cx} {cy-12} {cx+14} {cy+4}" stroke="{OUT}" stroke-width="6" fill="none" stroke-linecap="round"/>'
        # closed / blink
        return f'<path d="M{cx-14} {cy} Q{cx} {cy+10} {cx+14} {cy}" stroke="{OUT}" stroke-width="6" fill="none" stroke-linecap="round"/>'
    le, re = eyes
    s += eye(256, le) + eye(344, re)
    # glasses
    for cx in (256, 344):
        s += f'<circle cx="{cx}" cy="250" r="38" fill="#ffffff" fill-opacity="0.12" stroke="{OUT}" stroke-width="11"/>'
        s += f'<circle cx="{cx}" cy="250" r="38" fill="none" stroke="{GLASS}" stroke-width="5"/>'
        s += f'<path d="M{cx-22} 234 l10 -10" stroke="#fff" stroke-width="4" stroke-linecap="round" opacity="0.7"/>'
    s += f'<path d="M292 246 Q300 238 308 246" stroke="{OUT}" stroke-width="10" fill="none"/>'
    s += f'<path d="M292 246 Q300 238 308 246" stroke="{GLASS}" stroke-width="4" fill="none"/>'
    s += f'<path d="M218 244 L192 250 M382 244 L408 250" stroke="{OUT}" stroke-width="7" stroke-linecap="round"/>'
    # nose
    s += f'<path d="M296 262 Q288 292 300 298 Q312 300 318 290" stroke="{OUT}" stroke-width="5" fill="none" stroke-linecap="round"/>'
    # cheeks
    s += f'<ellipse cx="228" cy="306" rx="18" ry="9" fill="#E0663C" opacity="0.45"/>'
    s += f'<ellipse cx="372" cy="306" rx="18" ry="9" fill="#E0663C" opacity="0.45"/>'
    # mouth
    if mouth == 'open':
        s += f'<path d="M268 334 Q300 330 332 334 Q328 374 300 376 Q272 374 268 334 Z" fill="#5a1a14" stroke="{OUT}" stroke-width="5" stroke-linejoin="round"/>'
        s += f'<path d="M274 337 Q300 334 326 337 L324 347 Q300 349 276 347 Z" fill="#fff"/>'
        s += f'<ellipse cx="300" cy="366" rx="16" ry="7" fill="#d9574a"/>'
    elif mouth == 'talk':
        s += f'<path d="M276 336 Q300 333 324 336 Q320 356 300 357 Q280 356 276 336 Z" fill="#5a1a14" stroke="{OUT}" stroke-width="5" stroke-linejoin="round"/>'
    elif mouth == 'grin':
        s += f'<path d="M272 336 Q306 358 334 330" stroke="{OUT}" stroke-width="6" fill="none" stroke-linecap="round"/>'
    else:
        s += f'<path d="M274 338 Q300 356 326 338" stroke="{OUT}" stroke-width="6" fill="none" stroke-linecap="round"/>'
    # mustache over mouth
    s += f'<path d="M262 326 Q300 306 338 326 Q320 332 300 326 Q280 332 262 326 Z" fill="{OUT}" stroke="{OUT}" stroke-width="3" stroke-linejoin="round"/>'

    # ---- arms ----
    SL, SR = (128, 500), (472, 500)
    restL_E, restL_W = (104, 690), (100, 860)
    restR_E, restR_W = (496, 690), (500, 860)
    k = ease_out_back(beat_t / 0.42, 1.6)
    if gesture == 'wave':
        E, Wt = (40, 548), (52, 392)
        ang = math.radians(14 * math.sin(2 * math.pi * 2.0 * t))
        dx, dy = Wt[0]-E[0], Wt[1]-E[1]
        Wt = (E[0] + dx*math.cos(ang) - dy*math.sin(ang), E[1] + dx*math.sin(ang) + dy*math.cos(ang))
        Ec, Wc = lp(restL_E, E, k), lp(restL_W, Wt, k)
        s += arm(SR, restR_E, restR_W, None, watch=True, show_hand=False)
        s += arm(SL, Ec, Wc, hand_open())
    elif gesture == 'point':
        E, Wt = (34, 540), (-4, 396)
        j = 6 * max(0, math.sin(2 * math.pi * 1.4 * t))
        fx, fy = Wt[0]-E[0], Wt[1]-E[1]; fl = math.hypot(fx, fy)
        Wt = (Wt[0] + fx/fl*j, Wt[1] + fy/fl*j)
        Ec, Wc = lp(restL_E, E, k), lp(restL_W, Wt, k)
        s += arm(SR, restR_E, restR_W, None, watch=True, show_hand=False)
        s += arm(SL, Ec, Wc, hand_point())
    elif gesture == 'cup':
        E, Wt = (520, 650), (404, 590)
        Ec, Wc = lp(restR_E, E, k), lp(restR_W, Wt, k)
        s += arm(SL, restL_E, restL_W, None, show_hand=False)
        s += arm(SR, Ec, Wc, None, watch=True)
        sip = 4 * math.sin(2 * math.pi * 0.6 * t)
        cx, cy = Wc[0] - 46, Wc[1] - 6 + sip
        s += f'<g transform="translate({cx:.1f},{cy:.1f})">{cup(t)}</g>'
        fing = [f'<ellipse cx="{cx+52:.1f}" cy="{cy-64+i*20:.1f}" rx="17" ry="11"/>' for i in range(3)]
        s += outlined(fing, SKIN, w=10)
    elif gesture == 'thumb':
        E, Wt = (560, 560), (540, 410)
        b = 5 * math.sin(2 * math.pi * 1.8 * t)
        Wt = (Wt[0], Wt[1] + b)
        Ec, Wc = lp(restR_E, E, k), lp(restR_W, Wt, k)
        s += arm(SL, restL_E, restL_W, None, show_hand=False)
        s += arm(SR, Ec, Wc, hand_thumb(), watch=True)
    return s

# ---------------- collage per beat ----------------
def txt(x, y, s, size, fam='DM Sans', fill=OUT, weight='500', style='normal', anchor='start', extra=''):
    return (f'<text x="{x}" y="{y}" font-family="{fam}" font-size="{size}" font-weight="{weight}" '
            f'font-style="{style}" fill="{fill}" text-anchor="{anchor}" {extra}>{s}</text>')

def pop(bt, start, dur=0.45):
    return ease_out_back((bt - start) / dur, 1.7)

def collage(idx, bt, t):
    s = ''
    if idx == 0:
        k = pop(bt, 0.25)
        rot = t * 18
        s += f'<g transform="translate(540,760) scale({k:.3f})">'
        s += '<circle cx="18" cy="14" r="250" fill="url(#ht)" opacity="0.5"/>'
        s += f'<circle cx="0" cy="0" r="210" fill="none" stroke="{OUT}" stroke-width="96"/>'
        s += f'<circle cx="0" cy="0" r="210" fill="none" stroke="{RED}" stroke-width="84"/>'
        s += f'<circle cx="0" cy="0" r="166" fill="{PAPER}" stroke="{OUT}" stroke-width="6"/>'
        s += f'<g transform="rotate({rot:.1f})"><circle cx="0" cy="0" r="210" fill="none" stroke="{PAPER}" stroke-width="5" stroke-dasharray="14 22"/></g>'
        s += txt(0, -4, 'NGOPI', 70, 'Archivo Black', OUT, anchor='middle')
        s += txt(0, 76, 'DULU', 70, 'Archivo Black', RED, anchor='middle')
        s += '</g>'
    elif idx == 1:
        k = pop(bt, 0.15)
        s += f'<g transform="translate(540,780) rotate(-3) scale({k:.3f})">'
        s += '<rect x="-292" y="-282" width="600" height="560" rx="10" fill="url(#ht)" opacity="0.5"/>'
        s += f'<rect x="-310" y="-300" width="600" height="560" rx="10" fill="{PAPER}" stroke="{OUT}" stroke-width="6"/>'
        s += f'<circle cx="-10" cy="-268" r="14" fill="{BG}" stroke="{OUT}" stroke-width="5"/>'
        s += txt(-270, -196, 'MENU', 42, 'Archivo Black', RED)
        s += txt(-136, -196, '· UNCLE YONS', 42, 'Archivo Black', OUT)
        s += f'<path d="M-270 -160 L250 -160" stroke="{OUT}" stroke-width="4"/>'
        s += txt(-270, -128, 'NO.  ITEM', 24, 'Anonymous Pro', MUTED, weight='700')
        items = ['KOPI SUSU AREN', 'ES KOPI PANDAN', 'AMERICANO', 'MANUAL BREW V60']
        for i, it in enumerate(items):
            a = ease_out_cubic((bt - 0.45 - i * 0.22) / 0.3)
            y = -80 + i * 82
            s += f'<g opacity="{a:.2f}" transform="translate({(1-a)*-30:.1f},0)">'
            s += f'<rect x="-272" y="{y-4}" width="64" height="56" rx="6" fill="none" stroke="{OUT}" stroke-width="4"/>'
            s += txt(-240, y+36, f'0{i+1}', 30, 'Anonymous Pro', OUT, weight='700', anchor='middle')
            s += txt(-186, y+38, it, 40, 'Archivo Black', OUT)
            s += f'<path d="M-272 {y+64} L250 {y+64}" stroke="{OUT}" stroke-width="2" stroke-dasharray="6 8" opacity="0.5"/>'
            s += '</g>'
        # hand drawn highlight on item 1
        d = ease_out_cubic((bt - 1.7) / 0.5)
        if d > 0:
            L = 1500
            s += (f'<ellipse cx="-20" cy="-58" rx="268" ry="50" fill="none" stroke="{RED}" stroke-width="8" '
                  f'stroke-dasharray="{L}" stroke-dashoffset="{L*(1-d):.0f}" transform="rotate(-2)"/>')
            s += f'<g opacity="{ease_out_cubic((bt-2.0)/0.3):.2f}" transform="translate(170,-112) rotate(-8)">'
            s += txt(0, 0, 'best seller!', 38, 'Crimson Text', RED, weight='600', style='italic')
            s += '</g>'
        s += '</g>'
    elif idx == 2:
        k = pop(bt, 0.15)
        s += f'<g transform="translate(540,760) rotate(4) scale({k:.3f})">'
        s += '<circle cx="20" cy="16" r="270" fill="url(#ht)" opacity="0.45"/>'
        s += f'<circle cx="0" cy="0" r="270" fill="{PAPER}" stroke="{OUT}" stroke-width="6"/>'
        # Uncle Yons iced cup under the dripper; coffee layer grows on top of the milk
        lvl = 104
        ch = 8 + 46 * clamp((bt - 0.5) / 2.6)
        s += f'<g transform="translate(0,262) scale(1.2)">{branded_cup(coffee_h=ch, lid=False, sw=4, t=t)}</g>'
        # V60 dripper (red ceramic)
        s += f'<path d="M-170 -170 L170 -170 L40 40 L-40 40 Z" fill="{RED}" stroke="{OUT}" stroke-width="6" stroke-linejoin="round"/>'
        s += f'<path d="M-200 -176 L200 -176 L200 -150 L-200 -150 Z" fill="{RED}" stroke="{OUT}" stroke-width="6" stroke-linejoin="round"/>'
        s += f'<path d="M-60 40 L60 40 L70 70 L-70 70 Z" fill="{RED_SH}" stroke="{OUT}" stroke-width="6" stroke-linejoin="round"/>'
        s += f'<path d="M-110 -140 Q-40 -40 -24 30 M-40 -140 Q0 -50 0 30 M40 -140 Q30 -50 24 30 M110 -140 Q40 -40 24 30" stroke="{RED_SH}" stroke-width="7" fill="none" stroke-linecap="round"/>'
        s += f'<path d="M-150 -150 Q-100 -120 -60 -90" stroke="#fff" stroke-width="8" fill="none" stroke-linecap="round" opacity="0.5"/>'
        # drops
        for i in range(3):
            ph = ((bt * 1.4) + i / 3) % 1.0
            y = 80 + ph * (lvl - 80)
            if bt > 0.4:
                s += f'<path d="M0 {y-14:.1f} q10 14 0 22 q-10 -8 0 -22 Z" fill="#6B3A1F" stroke="{OUT}" stroke-width="3"/>'
        # tag
        s += f'<g transform="translate(150,-230) rotate(10)">'
        s += f'<rect x="-150" y="-38" width="300" height="70" rx="35" fill="{OUT}"/>'
        s += txt(0, 12, 'V60 · MANUAL', 30, 'Archivo Black', PAPER, anchor='middle')
        s += '</g></g>'
    elif idx == 3:
        k = pop(bt, 0.15)
        s += f'<g transform="translate(540,700) rotate(-4) scale({k:.3f})">'
        # burst
        for i in range(12):
            a = math.radians(i * 30 + 8)
            r1, r2 = 360, 360 + 40 * ease_out_cubic((bt - 0.3) / 0.4)
            s += (f'<path d="M{math.cos(a)*r1*0.95:.1f} {math.sin(a)*r1*0.45:.1f} L{math.cos(a)*r2*0.95:.1f} {math.sin(a)*r2*0.45:.1f}" '
                  f'stroke="{RED}" stroke-width="10" stroke-linecap="round"/>')
        s += '<rect x="-292" y="-74" width="600" height="160" rx="80" fill="url(#ht)" opacity="0.5"/>'
        s += f'<rect x="-310" y="-90" width="600" height="160" rx="80" fill="{RED}" stroke="{OUT}" stroke-width="7"/>'
        s += txt(-10, 30, '@uncleyons', 86, 'Archivo Black', PAPER, anchor='middle')
        s += '</g>'
        a = ease_out_back((bt - 0.7) / 0.4, 1.6)
        s += f'<g transform="translate(560,930) rotate(5) scale({a:.3f})">'
        s += f'<rect x="-250" y="-46" width="500" height="84" rx="6" fill="{PAPER}" stroke="{OUT}" stroke-width="5" stroke-dasharray="16 10"/>'
        s += txt(0, 10, 'SAMPAI KETEMU DI BAR', 34, 'Anonymous Pro', OUT, weight='700', anchor='middle')
        s += '</g>'
    return s

BEATS = [
    dict(l1='Halo, aku', l2='Uncle Yons.', gesture='wave', label='01 — kenalan'),
    dict(l1='Ini menu', l2='andalan kami.', gesture='point', label='02 — menu'),
    dict(l1='Diseduh', l2='pelan-pelan.', gesture='cup', label='03 — seduh'),
    dict(l1='Mampir', l2='yuk!', gesture='thumb', label='04 — mampir'),
]

def frame(idx, bt):
    t = idx * BEAT + bt
    b = BEATS[idx]
    s = (f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">'
         f'<defs><pattern id="ht" width="13" height="13" patternUnits="userSpaceOnUse">'
         f'<circle cx="6.5" cy="6.5" r="2.7" fill="{OUT}"/></pattern></defs>'
         f'<rect width="{W}" height="{H}" fill="{BG}"/>')
    # top labels
    s += txt(70, 110, f'// {b["label"]}', 28, 'Anonymous Pro', MUTED, weight='700')
    s += txt(1010, 110, f'0{idx+1}/04', 28, 'Anonymous Pro', RED, weight='700', anchor='end')
    # progress
    prog = (t / (BEAT * 4))
    s += f'<rect x="70" y="132" width="940" height="4" fill="{OUT}" opacity="0.12"/>'
    s += f'<rect x="70" y="132" width="{940*prog:.1f}" height="4" fill="{RED}"/>'
    # headline
    a1 = ease_out_cubic(bt / 0.35); a2 = ease_out_cubic((bt - 0.3) / 0.4)
    s += f'<g opacity="{a1:.2f}" transform="translate(0,{(1-a1)*24:.1f})">' + txt(70, 300, b['l1'], 96, 'DM Sans', OUT, weight='500') + '</g>'
    s += f'<g opacity="{a2:.2f}" transform="translate(0,{(1-a2)*24:.1f})">' + txt(66, 420, b['l2'], 124, 'Crimson Text', RED, weight='600', style='italic') + '</g>'
    # collage
    s += collage(idx, bt, t)
    # character expression
    g = b['gesture']
    blink = (t % 2.9) > 2.76
    talking = 0.1 < bt < 1.3 and g != 'cup'
    if g == 'wave':
        eyes = ('open', 'open'); mouth = 'open'; brow = 1.0
    elif g == 'point':
        eyes = ('open', 'open'); mouth = 'smile'; brow = 0.6
    elif g == 'cup':
        eyes = ('closed', 'closed'); mouth = 'smile'; brow = -0.2
    else:
        eyes = ('open', 'happy') if bt > 0.3 else ('open', 'open'); mouth = 'grin'; brow = 0.7
    if talking:
        mouth = 'talk' if int(bt / 0.13) % 2 == 0 else ('open' if g == 'wave' else 'smile')
    if blink and g != 'cup':
        eyes = ('closed', eyes[1] if eyes[1] == 'happy' else 'closed')
    sc = 1.15
    bob = 6 * math.sin(2 * math.pi * t / 1.7)
    squash = 1 + 0.03 * (1 - ease_out_cubic(bt / 0.25))
    tx = W - 600 * sc - 10
    ty = H - 760 * sc + 30 + bob
    s += (f'<g transform="translate({tx:.1f},{ty:.1f}) scale({sc*squash:.4f},{sc/squash:.4f})">'
          + character(t, bt, g, eyes, mouth, brow) + '</g>')
    s += '</svg>'
    return s

def render_scene(idx, outdir):
    n = int(round(BEAT * FPS))
    tmp = os.path.join(outdir, f'scene{idx}.tmp.mp4'); final = os.path.join(outdir, f'scene{idx}.mp4')
    ff = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'image2pipe', '-framerate', str(FPS), '-c:v', 'png', '-i', '-',
                           '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '18', '-pix_fmt', 'yuv420p', '-r', str(FPS), tmp],
                          stdin=subprocess.PIPE)
    for f in range(n):
        svg = frame(idx, f / FPS)
        png = subprocess.run(['rsvg-convert', '-f', 'png'], input=svg.encode(), capture_output=True, check=True).stdout
        ff.stdin.write(png)
    ff.stdin.close()
    if ff.wait() == 0:
        os.replace(tmp, final)

if __name__ == '__main__':
    mode = sys.argv[1]
    if mode == 'still':
        idx, bt, path = int(sys.argv[2]), float(sys.argv[3]), sys.argv[4]
        open(path + '.svg', 'w').write(frame(idx, bt))
        subprocess.run(['rsvg-convert', '-o', path, path + '.svg'], check=True)
    else:
        render_scene(int(sys.argv[2]), sys.argv[3])

# ---------------- Uncle Yons branded iced cup (from user's reference) ----------------
GREEN = '#1E5A33'; MILK = '#F7F4EE'; COFFEE = '#5B3320'; COFFEE_L = '#8A5A3C'

def branded_cup(coffee_h=40, lid=True, sw=6, t=0.0):
    """Clear U-shaped plastic cup, origin = bottom centre, height 150. Milk below, coffee layer on top."""
    body = 'M-62 -150 L62 -150 L57 -46 Q53 0 0 0 Q-53 0 -57 -46 Z'
    s = f'<clipPath id="bcup"><path d="{body}"/></clipPath>'
    s += f'<path d="{body}" fill="{MILK}"/>'
    s += '<g clip-path="url(#bcup)">'
    top = -150
    y = top + coffee_h
    w1 = 6 * math.sin(t * 2.0); w2 = 6 * math.cos(t * 1.7)
    s += (f'<path d="M-70 {top-4} L70 {top-4} L70 {y+6+w2:.1f} Q40 {y-4:.1f} 22 {y+10+w1:.1f} Q0 {y+20:.1f} -20 {y+6+w2:.1f} '
          f'Q-44 {y-6:.1f} -70 {y+8:.1f} Z" fill="{COFFEE}"/>')
    # marbled milk/coffee swirl
    s += (f'<path d="M-62 {y+10:.1f} Q-40 {y+26+w1:.1f} -18 {y+14:.1f} Q4 {y+30+w2:.1f} 26 {y+16:.1f} Q46 {y+28:.1f} 62 {y+12:.1f}" '
          f'stroke="{COFFEE_L}" stroke-width="{sw*1.6:.1f}" fill="none" opacity="0.55" stroke-linecap="round"/>')
    for x0, h in [(-38, 26), (-8, 34), (24, 22), (44, 30)]:
        s += f'<path d="M{x0} {y+4:.1f} q4 {h*0.5:.1f} 0 {h}" stroke="{COFFEE_L}" stroke-width="{sw*0.9:.1f}" fill="none" opacity="0.5" stroke-linecap="round"/>'
    # ice cubes in the coffee layer
    for x0, a in [(-34, -12), (6, 10), (34, -6)]:
        s += f'<rect x="{x0-13}" y="{top+6}" width="26" height="22" rx="6" transform="rotate({a} {x0} {top+17})" fill="#ffffff" fill-opacity="0.22" stroke="#ffffff" stroke-opacity="0.6" stroke-width="{sw*0.5:.1f}"/>'
    s += '</g>'
    # logo (green): U icon with lid + straw, wordmark, tagline
    s += f'<g transform="translate(-10,-62) scale(0.66)">'
    s += f'<path d="M-62 -24 L-62 4 Q-62 22 -46 22 Q-30 22 -30 4 L-30 -24" stroke="{GREEN}" stroke-width="10" fill="none"/>'
    s += f'<rect x="-68" y="-34" width="44" height="9" rx="3" fill="{GREEN}"/>'
    s += f'<path d="M-46 -34 L-42 -46" stroke="{GREEN}" stroke-width="5" stroke-linecap="round"/>'
    s += f'<text x="-20" y="10" font-family="Archivo Black" font-size="17" fill="{GREEN}">NCLE YONS</text>'
    s += f'<text x="0" y="24" font-family="DM Sans" font-size="9" fill="{OUT}">Essence of nuance</text>'
    s += '</g>'
    # gloss
    s += f'<path d="M-46 -138 L-44 -60" stroke="#ffffff" stroke-width="{sw*1.3:.1f}" stroke-linecap="round" opacity="0.55"/>'
    s += f'<path d="{body}" fill="none" stroke="{OUT}" stroke-width="{sw}" stroke-linejoin="round"/>'
    if lid:
        s += f'<path d="M-50 -156 Q0 -178 50 -156" fill="#ffffff" fill-opacity="0.35" stroke="{OUT}" stroke-width="{sw*0.8:.1f}" stroke-linejoin="round"/>'
        s += f'<ellipse cx="0" cy="-152" rx="72" ry="10" fill="#ffffff" fill-opacity="0.45" stroke="{OUT}" stroke-width="{sw}"/>'
        s += f'<ellipse cx="0" cy="-168" rx="9" ry="3.5" fill="{OUT}" opacity="0.6"/>'
    else:
        s += f'<ellipse cx="0" cy="-150" rx="62" ry="8" fill="{COFFEE}" stroke="{OUT}" stroke-width="{sw}"/>'
    return s
