import math, subprocess, sys, os
import render as R

W, H, FPS = 1080, 1920, 30
BEAT = 3.5
TOTAL = BEAT * 4

OUT = R.OUT
SKIN = '#C98456'; SKIN_SH = '#A8643A'
R.SKIN = SKIN; R.SKIN_SH = SKIN_SH
RED, RED_SH, RED_IN = R.RED, R.RED_SH, R.RED_IN
TEE, TEE_SH = '#9FA0A6', '#85868C'
HAIR = '#211915'; HAIR_HI = '#4d3d33'
FRAME = '#6b4a35'

def clamp(x, a=0.0, b=1.0): return max(a, min(b, x))
def smooth(x): x = clamp(x); return x * x * (3 - 2 * x)
def ease_io(x): x = clamp(x); return 0.5 - 0.5 * math.cos(math.pi * x)
def ease_out_back(x, s=1.25):
    x = clamp(x) - 1
    return 1 + (s + 1) * x ** 3 + s * x ** 2
def lerp(a, b, t): return a + (b - a) * t
def lp(p, q, t): return (lerp(p[0], q[0], t), lerp(p[1], q[1], t))

# ---------- arm timelines (global time) ----------
REST_L = ((104, 690), (100, 870))
REST_R = ((496, 690), (500, 870))
POSE = {
    'wave':  ((40, 548), (52, 392)),
    'point': ((34, 540), (-4, 396)),
    'cup':   ((520, 650), (404, 590)),
    'thumb': ((560, 560), (540, 410)),
}
# (pose, rise_start, rise_end, fall_start, fall_end)
LEFT = [('wave', 0.10, 0.80, 3.05, 3.55), ('point', 3.60, 4.30, 6.55, 7.05)]
RIGHT = [('cup', 7.05, 7.80, 10.05, 10.55), ('thumb', 10.60, 11.35, 99, 99)]

def arm_state(t, tl):
    """returns (weight, pose) ; weight 0 = rest, 1 = posed"""
    for pose, a, b, c, d in tl:
        if a <= t < d:
            if t < b:
                return ease_out_back((t - a) / (b - a)), pose
            if t < c:
                return 1.0, pose
            return 1 - ease_io((t - c) / (d - c)), pose
    return 0.0, None

def weight_of(t, name):
    for tl in (LEFT, RIGHT):
        w, p = arm_state(t, tl)
        if p == name:
            return clamp(w, 0, 1.15)
    return 0.0

def sip_w(t):
    """cup-to-mouth weight during the coffee scene (always keep a sip moment)"""
    return ease_io((t - 8.15) / 0.5) * (1 - ease_io((t - 9.45) / 0.5))

# ---------- face helpers ----------
def blink_amount(t):
    v = 0.0
    for c in [1.6, 4.9, 6.2, 9.0 + 99, 12.9]:
        d = abs(t - c)
        if d < 0.09:
            v = max(v, math.cos(d / 0.09 * math.pi / 2))
    return v

def talk_amount(t):
    bt = t % BEAT
    if t >= 7.0 and t < 10.5:
        return 0.0
    env = smooth((bt - 0.15) / 0.15) * (1 - smooth((bt - 1.35) / 0.25))
    raw = 0.5 + 0.28 * math.sin(t * 17.0) + 0.22 * math.sin(t * 29.0 + 1.3)
    return clamp(raw) * env

def eye(cx, cy, open_, happy, gx, gy, idn):
    s = ''
    if open_ < 0.12:
        # closed: happy arc (u) blended with relaxed lid
        k = 10 * happy - 6 * (1 - happy)
        return f'<path d="M{cx-15} {cy+2} Q{cx} {cy+2-k-6} {cx+15} {cy+2}" stroke="{OUT}" stroke-width="5.5" fill="none" stroke-linecap="round"/>'
    ry = 15 * open_
    s += f'<clipPath id="{idn}"><ellipse cx="{cx}" cy="{cy}" rx="15" ry="{ry:.2f}"/></clipPath>'
    s += f'<ellipse cx="{cx}" cy="{cy}" rx="15" ry="{ry:.2f}" fill="#fff"/>'
    s += (f'<g clip-path="url(#{idn})"><circle cx="{cx+gx:.1f}" cy="{cy+gy:.1f}" r="10.5" fill="#4a2c1b"/>'
          f'<circle cx="{cx+gx:.1f}" cy="{cy+gy:.1f}" r="5.5" fill="{OUT}"/>'
          f'<circle cx="{cx+gx+3.5:.1f}" cy="{cy+gy-4:.1f}" r="3" fill="#fff"/></g>')
    s += f'<path d="M{cx-17} {cy-ry*0.55:.1f} Q{cx} {cy-ry*1.35:.1f} {cx+17} {cy-ry*0.55:.1f}" stroke="{OUT}" stroke-width="5" fill="none" stroke-linecap="round"/>'
    return s

def mouth(open_, smile):
    cy = 338
    wdt = 26 + 4 * smile
    up = 6 + 10 * smile
    if open_ < 0.06:
        return f'<path d="M{300-wdt} {cy-2} Q300 {cy+up:.1f} {300+wdt} {cy-2}" stroke="{OUT}" stroke-width="5.5" fill="none" stroke-linecap="round"/>'
    h = 6 + 30 * open_
    d = f'M{300-wdt} {cy-2} Q300 {cy+up*0.3:.1f} {300+wdt} {cy-2} Q{300+wdt*0.7:.1f} {cy+h:.1f} 300 {cy+h:.1f} Q{300-wdt*0.7:.1f} {cy+h:.1f} {300-wdt} {cy-2} Z'
    s = f'<clipPath id="mc"><path d="{d}"/></clipPath>'
    s += f'<path d="{d}" fill="#5a1a14"/>'
    s += f'<g clip-path="url(#mc)"><rect x="{300-wdt}" y="{cy-6}" width="{2*wdt}" height="{6+7*open_:.1f}" fill="#fff"/>'
    s += f'<ellipse cx="300" cy="{cy+h:.1f}" rx="{wdt*0.6:.1f}" ry="{6+6*open_:.1f}" fill="#d3594b"/></g>'
    s += f'<path d="{d}" fill="none" stroke="{OUT}" stroke-width="5" stroke-linejoin="round"/>'
    return s

# ---------- character ----------
def character(t):
    wv, wp, wc, wt = (weight_of(t, n) for n in ('wave', 'point', 'cup', 'thumb'))
    # expression parameters (continuous)
    smile = clamp(0.55 + 0.45 * wv + 0.25 * wp + 0.3 * wc + 0.5 * wt)
    brow = 0.15 + 0.9 * wv + 0.5 * wp - 0.25 * wc + 0.55 * wt
    talk = talk_amount(t)
    mopen = clamp(talk * (0.55 + 0.45 * wv))
    if wv > 0.5 and talk < 0.05:
        mopen = 0.35 * smooth((wv - 0.5) * 2)
    bl = blink_amount(t)
    ahh = smooth((t - 9.75) / 0.2) * (1 - smooth((t - 10.25) / 0.2))
    mopen = max(mopen, 0.55 * ahh)
    cupclose = smooth((t - 8.0) / 0.3) * (1 - smooth((t - 9.6) / 0.3))
    wink = smooth((t - 11.45) / 0.14) * (1 - smooth((t - 12.35) / 0.16))
    eyeL = clamp(1 - max(bl, cupclose))
    eyeR = clamp(1 - max(bl, cupclose, wink))
    happyL, happyR = cupclose, max(cupclose, wink)
    gx = -5 * wp + 3 * wt * 0 + 1.5 * math.sin(t * 0.9)
    gy = -4 * wp + 1.0 * math.sin(t * 0.7)
    # head motion
    tilt = 2.2 * math.sin(2 * math.pi * t / 3.3) - 5 * wp + 4 * wv + 5 * wt - 2 * wc
    hy = 3 * math.sin(2 * math.pi * (t - 0.18) / 1.7) - 6 * wc
    ws = sip_w(t)
    tilt += -4 * ws
    hx = -6 * wp + 4 * wt + 6 * ws
    hy += -4 * ws

    s = ''
    # halftone shadow
    s += ('<g transform="translate(22,10)" opacity="0.45">'
          f'<ellipse cx="{300+hx:.1f}" cy="{252+hy:.1f}" rx="130" ry="148" fill="url(#ht)"/>'
          '<path d="M95 470 Q140 420 240 412 L360 412 Q460 420 505 470 L540 790 L60 790 Z" fill="url(#ht)"/></g>')
    # neck
    s += f'<path d="M258 330 L258 440 L342 440 L342 330 Z" fill="{SKIN}" stroke="{OUT}" stroke-width="6"/>'
    s += f'<path d="M261 372 Q300 408 339 372 L339 398 Q300 425 261 398 Z" fill="{SKIN_SH}"/>'
    # tee
    s += f'<path d="M98 478 Q140 428 240 418 L360 418 Q460 428 502 478 L534 800 L66 800 Z" fill="{TEE}" stroke="{OUT}" stroke-width="6" stroke-linejoin="round"/>'
    s += f'<path d="M246 420 Q300 466 354 420" fill="none" stroke="{OUT}" stroke-width="6"/>'
    s += f'<path d="M250 424 Q300 458 350 424" fill="none" stroke="{TEE_SH}" stroke-width="8"/>'
    s += f'<path d="M286 540 Q306 640 292 800" stroke="{TEE_SH}" stroke-width="6" fill="none" stroke-linecap="round"/>'
    # haori panels with same-colour collar band
    s += f'<path d="M94 484 Q128 430 236 416 Q250 560 234 800 L60 800 Z" fill="{RED}" stroke="{OUT}" stroke-width="6" stroke-linejoin="round"/>'
    s += f'<path d="M506 484 Q472 430 364 416 Q350 560 366 800 L540 800 Z" fill="{RED}" stroke="{OUT}" stroke-width="6" stroke-linejoin="round"/>'
    s += f'<path d="M208 426 Q218 560 204 800 M392 426 Q382 560 396 800" stroke="{RED_SH}" stroke-width="6" fill="none" stroke-linecap="round"/>'
    s += f'<path d="M140 580 Q150 680 140 790 M460 580 Q450 680 460 790" stroke="{RED_SH}" stroke-width="5" fill="none" stroke-linecap="round" opacity="0.8"/>'

    # ---- head group ----
    s += f'<g transform="translate({hx:.1f},{hy:.1f}) rotate({tilt:.2f} 300 392)">'
    # bun: half-circle dome, centred on top of the head (behind the hair cap)
    s += f'<path d="M252 114 A48 48 0 0 1 348 114 Z" fill="{HAIR}" stroke="{OUT}" stroke-width="7" stroke-linejoin="round"/>'
    s += f'<path d="M270 96 Q300 72 330 96 M284 80 Q300 70 316 80" stroke="{HAIR_HI}" stroke-width="5" fill="none" stroke-linecap="round"/>'
    # ears
    for ex, sg in [(186, -1), (414, 1)]:
        s += f'<ellipse cx="{ex}" cy="270" rx="21" ry="29" fill="{SKIN}" stroke="{OUT}" stroke-width="6"/>'
        s += f'<path d="M{ex-sg*2} 258 q{sg*8} 12 0 24" stroke="{SKIN_SH}" stroke-width="6" fill="none" stroke-linecap="round"/>'
    head = 'M188 232 C188 142 240 114 300 114 C360 114 412 142 412 232 L410 290 C406 362 356 400 300 400 C244 400 194 362 190 290 Z'
    s += f'<clipPath id="hc"><path d="{head}"/></clipPath>'
    s += f'<path d="{head}" fill="{SKIN}"/>'
    s += f'<g clip-path="url(#hc)">'
    s += f'<path d="M382 130 C430 210 420 340 326 404 L440 420 L440 100 Z" fill="{SKIN_SH}"/>'
    s += f'<path d="M272 380 Q300 372 328 380 Q326 400 300 404 Q274 400 272 380 Z" fill="#2c1e17" opacity="0.55"/>'
    # stubble beard + goatee + moustache (light, like the 3D sheet)
    s += f'<path d="M262 320 Q300 304 338 320 Q300 318 262 320 Z" fill="#2c1e17" opacity="0.75"/>'
    s += '</g>'
    s += f'<path d="{head}" fill="none" stroke="{OUT}" stroke-width="6"/>'
    # hair: sleek, combed back toward the bun
    hair = ('M184 246 C174 150 232 108 300 106 C368 108 426 150 416 246 '
            'C410 208 398 186 380 174 C352 162 326 160 300 162 C274 160 248 162 220 174 C202 186 190 208 184 246 Z')
    s += f'<path d="{hair}" fill="{HAIR}" stroke="{OUT}" stroke-width="7" stroke-linejoin="round"/>'
    s += (f'<path d="M222 168 C236 138 270 120 310 116 M262 162 C280 138 300 126 318 120 M338 162 C334 140 326 128 320 120 '
          f'M380 172 C368 146 346 126 326 118 M200 200 C206 166 236 136 280 122 M402 204 C396 168 370 138 336 122" '
          f'stroke="{HAIR_HI}" stroke-width="4.5" fill="none" stroke-linecap="round"/>')
    # small loose wave at each temple
    s += f'<path d="M196 214 q-10 14 2 26 q10 10 -2 22" stroke="{HAIR}" stroke-width="7" fill="none" stroke-linecap="round"/>'
    s += f'<path d="M404 214 q10 14 -2 26 q-10 10 2 22" stroke="{HAIR}" stroke-width="7" fill="none" stroke-linecap="round"/>'
    # sideburns
    s += f'<path d="M190 214 L204 214 L204 268 L194 272 Z M410 214 L396 214 L396 268 L406 272 Z" fill="{HAIR}" opacity="0.9"/>'
    # brows
    by = 205 - brow * 9
    s += f'<path d="M234 {by+8:.1f} Q258 {by-6:.1f} 284 {by+4:.1f}" stroke="{HAIR}" stroke-width="10" fill="none" stroke-linecap="round"/>'
    s += f'<path d="M366 {by+8:.1f} Q342 {by-6:.1f} 316 {by+4:.1f}" stroke="{HAIR}" stroke-width="10" fill="none" stroke-linecap="round"/>'
    # eyes
    s += eye(262, 254, eyeL, happyL, gx, gy, 'eL') + eye(338, 254, eyeR, happyR, gx, gy, 'eR')
    # glasses (thin, rounded-rect, brown)
    for cx in (262, 338):
        s += f'<rect x="{cx-35}" y="226" width="70" height="56" rx="22" fill="#fff" fill-opacity="0.10" stroke="{OUT}" stroke-width="6"/>'
        s += f'<rect x="{cx-35}" y="226" width="70" height="56" rx="22" fill="none" stroke="{FRAME}" stroke-width="2.5"/>'
        s += f'<path d="M{cx-22} 240 l12 -8" stroke="#fff" stroke-width="3.5" stroke-linecap="round" opacity="0.6"/>'
    s += f'<path d="M297 246 Q300 240 303 246" stroke="{OUT}" stroke-width="7" fill="none"/>'
    s += f'<path d="M227 244 L196 250 M373 244 L404 250" stroke="{OUT}" stroke-width="6" stroke-linecap="round"/>'
    # nose
    s += f'<path d="M298 266 Q292 290 286 298 Q292 308 302 304 Q312 308 316 298" stroke="{OUT}" stroke-width="5" fill="none" stroke-linecap="round" stroke-linejoin="round"/>'
    s += f'<ellipse cx="236" cy="312" rx="17" ry="8" fill="#B2553A" opacity="0.35"/><ellipse cx="364" cy="312" rx="17" ry="8" fill="#B2553A" opacity="0.35"/>'
    s += mouth(mopen, smile)
    s += '</g>'

    # ---- arms ----
    SL, SR = (128, 500), (472, 500)
    wl, pl = arm_state(t, LEFT)
    wr, pr = arm_state(t, RIGHT)
    def target(pose, rest, w):
        if not pose: return rest
        E, Wt = POSE[pose]
        if pose == 'wave':
            amp = 16 * smooth((t - 0.6) / 0.4)
            a = math.radians(amp * math.sin(2 * math.pi * 1.6 * (t - 0.6)))
            dx, dy = Wt[0]-E[0], Wt[1]-E[1]
            Wt = (E[0] + dx*math.cos(a) - dy*math.sin(a), E[1] + dx*math.sin(a) + dy*math.cos(a))
        if pose == 'point':
            j = 7 * (0.5 - 0.5 * math.cos(2 * math.pi * 1.2 * t)) * smooth((t - 4.2) / 0.3)
            fx, fy = Wt[0]-E[0], Wt[1]-E[1]; fl = math.hypot(fx, fy)
            Wt = (Wt[0] + fx/fl*j, Wt[1] + fy/fl*j)
        if pose == 'thumb':
            Wt = (Wt[0], Wt[1] + 6 * math.sin(2 * math.pi * 1.1 * (t - 11.3)) * smooth((t - 11.3) / 0.3))
        if pose == 'cup':
            ws = sip_w(t)
            E = lp(E, (548, 600), ws)
            Wt = lp((Wt[0], Wt[1] + 5 * math.sin(2 * math.pi * 0.55 * t)), (386, 432), ws)
        return lp(rest[0], E, w), lp(rest[1], Wt, w)
    EL, WL = target(pl, REST_L, wl)
    ER, WR = target(pr, REST_R, wr)
    hands = {'wave': R.hand_open, 'point': R.hand_point, 'thumb': R.hand_thumb}
    s += R.arm(SL, EL, WL, hands[pl]() if pl in hands else None, show_hand=bool(pl))
    if pr == 'cup':
        s += R.arm(SR, ER, WR, None, watch=True)
        rot = -26 * sip_w(t)
        s += f'<g transform="translate({WR[0]:.1f},{WR[1]:.1f}) rotate({rot:.1f})">'
        s += f'<g transform="translate(-46,10) scale(0.8)">{R.branded_cup(coffee_h=38, lid=True, sw=7, t=t)}</g>'
        fing = [f'<ellipse cx="-2" cy="{-74+i*20}" rx="17" ry="11"/>' for i in range(3)]
        s += R.outlined(fing, SKIN, w=10) + '</g>'
    else:
        s += R.arm(SR, ER, WR, hands[pr]() if pr in hands else None, watch=True, show_hand=bool(pr))
    return s

BEATS = R.BEATS

def frame(t):
    idx = min(3, int(t // BEAT)); bt = t - idx * BEAT
    b = BEATS[idx]
    s = (f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">'
         f'<defs><pattern id="ht" width="13" height="13" patternUnits="userSpaceOnUse">'
         f'<circle cx="6.5" cy="6.5" r="2.7" fill="{OUT}"/></pattern></defs>'
         f'<rect width="{W}" height="{H}" fill="{R.BG}"/>')
    s += R.txt(70, 110, f'// {b["label"]}', 28, 'Anonymous Pro', R.MUTED, weight='700')
    s += R.txt(1010, 110, f'0{idx+1}/04', 28, 'Anonymous Pro', RED, weight='700', anchor='end')
    s += f'<rect x="70" y="132" width="940" height="4" fill="{OUT}" opacity="0.12"/>'
    s += f'<rect x="70" y="132" width="{940*t/TOTAL:.1f}" height="4" fill="{RED}"/>'
    last = idx == 3
    ex = 0.0 if last else smooth((bt - (BEAT - 0.32)) / 0.32)
    a1 = smooth(bt / 0.45) * (1 - ex); a2 = smooth((bt - 0.25) / 0.5) * (1 - ex)
    s += f'<g opacity="{a1:.3f}" transform="translate(0,{(1-smooth(bt/0.45))*28 - ex*24:.1f})">' + R.txt(70, 300, b['l1'], 96, 'DM Sans', OUT) + '</g>'
    s += f'<g opacity="{a2:.3f}" transform="translate(0,{(1-smooth((bt-0.25)/0.5))*28 - ex*24:.1f})">' + R.txt(66, 420, b['l2'], 124, 'Crimson Text', RED, weight='600', style='italic') + '</g>'
    # collage with smooth enter (handled inside) + float + exit
    fl = 6 * math.sin(2 * math.pi * t / 2.6); rot = 1.2 * math.sin(2 * math.pi * t / 3.4)
    sc = 1 - 0.12 * ex
    s += (f'<g opacity="{1-ex:.3f}" transform="translate(540,{740+fl-ex*30:.1f}) rotate({rot:.2f}) scale({sc:.3f}) translate(-540,-740)">'
          + collage(idx, bt, t) + '</g>')
    scl = 1.15
    bob = 5 * math.sin(2 * math.pi * t / 1.7)
    breath = 1 + 0.006 * math.sin(2 * math.pi * t / 1.7)
    tx = W - 600 * scl - 10
    ty = H - 760 * scl + 30 + bob
    s += (f'<g transform="translate({tx:.1f},{ty:.1f}) scale({scl*breath:.4f},{scl/breath:.4f})">' + character(t) + '</g>')
    return s + '</svg>'

def collage(idx, bt, t):
    # soften the enter: replace R's sharp back-ease pop with a gentler one
    old = R.ease_out_back
    R.ease_out_back = lambda x, s=1.7: ease_out_back(x * 0.75, 1.15)
    try:
        return R.collage(idx, bt, t)
    finally:
        R.ease_out_back = old

def render_scene(idx, outdir):
    n = int(round(BEAT * FPS))
    tmp = os.path.join(outdir, f'scene{idx}.tmp.mp4'); final = os.path.join(outdir, f'scene{idx}.mp4')
    ff = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'image2pipe', '-framerate', str(FPS), '-c:v', 'png', '-i', '-',
                           '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '18', '-pix_fmt', 'yuv420p', '-r', str(FPS), tmp],
                          stdin=subprocess.PIPE)
    for f in range(n):
        svg = frame(idx * BEAT + f / FPS)
        png = subprocess.run(['rsvg-convert', '-f', 'png'], input=svg.encode(), capture_output=True, check=True).stdout
        ff.stdin.write(png)
    ff.stdin.close()
    if ff.wait() == 0:
        os.replace(tmp, final)

if __name__ == '__main__':
    if sys.argv[1] == 'still':
        t, path = float(sys.argv[2]), sys.argv[3]
        open(path + '.svg', 'w').write(frame(t))
        subprocess.run(['rsvg-convert', '-o', path, path + '.svg'], check=True)
    else:
        render_scene(int(sys.argv[2]), sys.argv[3])
