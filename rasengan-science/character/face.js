// Expressions for the head from head.js. Every expression is a small push on the same vertices, so the face, lids, lashes and brows move together.
import * as THREE from 'three'; import { U, P, EYE, LID, warp, unwarp, lidUp, lidLow, seam, headGeo, lashes, brows, onFace, grid } from './head.js';
const { abs, exp, max, min, pow, sqrt } = Math, cl = (x, a = 0, b = 1) => min(b, max(a, x)), sm = (a, b, x) => { x = cl((x - a) / (b - a)); return x * x * (3 - 2 * x); }, G = (d, s) => exp(-d * d / (2 * s * s));
export const AU = ['shut', 'blink', 'wide', 'squint', 'angry', 'raise', 'smile', 'smirk', 'teeth', 'jaw', 'sad', 'pout', 'oh'];
const HOLE = 1.15, LX = 29;                                    // the mouth opening in the skin picture: half height and half width
const inEye = (ax) => sm(LID.a - 3.5, LID.a + 2.5, ax) * sm(LID.b + 4.5, LID.b - 1.5, ax);
function push(k, x, y) { const ax = abs(x), s = x < 0 ? -1 : 1, cx = cl(ax, LID.a, LID.b), u = lidUp(cx), l = lidLow(cx), e = inEye(ax), f = cl((y - u) / max(1, l - u));
  // how much a point follows the upper / lower lid
  const up = e * (y < u ? sm(13, 3, u - y) : 1 - f), lo = e * (y > l ? sm(12, 2, y - l) : f), q = seam(x), m = pow(cl(1 - pow(ax / LX, 2)), 0.55), side = sm(-HOLE, HOLE, y - q) * 2 - 1, upLip = side < 0 ? sm(17, 1, q - y) : 1, loLip = side > 0 ? sm(24, 3, y - q) : 1, a = side < 0 ? -side : 0, b = side > 0 ? side : 0;
  switch (k) {
    case 'shut': return [0, m * (HOLE - 0.12) * (a * sm(9, 1, q - y) - b * sm(9, 1, y - q))];
    case 'blink': return [0, (up * 0.90 - lo * 0.10) * (l - u)];
    case 'wide': return [0, -1.9 * e * (y < u ? sm(17, 5, u - y) : 1 - f) + 0.9 * lo];
    case 'squint': return [0, 3.2 * up * (1.15 - 0.3 * (ax - 20) / 37) - 4.0 * lo];
    case 'angry': { const w = sm(26, 5, abs(y - 396)) * sm(68, 52, ax), n = sm(46, 10, ax); return [-s * 2.6 * w * n * sm(2, 12, ax), w * (8.2 * n - 3.4 * (1 - n)) + up * 1.8 * n]; }
    case 'raise': return [0, -6.4 * sm(24, 5, abs(y - 394)) * sm(70, 50, ax)];
    case 'smile': { const c = G(ax - 30, 9) * G(y - 471, 9), ch = G(ax - 40, 14) * G(y - 447, 11); return [s * 4.6 * c, -5.2 * c - 2.2 * ch - 1.6 * lo + m * (1.2 * a - 0.6 * b * loLip) * upLip]; }
    case 'smirk': { const c = G(x - 30, 10) * G(y - 471, 9), ch = G(x - 41, 14) * G(y - 447, 11), h = x > 0 ? 1 : 0; return [4.2 * c, -5.4 * c - 2.2 * ch - 1.8 * lo * h - m * sm(-6, 20, x) * 0.5 * a * upLip]; }
    case 'teeth': { const c = G(ax - 30, 8) * G(y - 471, 8); return [s * 4.2 * c, m * (-5.2 * a * upLip + 4.6 * b * loLip) + 1.2 * c - 1.2 * lo]; }
    case 'jaw': { const chin = sm(-3, 6, y - q) * sm(66, 40, ax), c = G(ax - 29, 7) * G(y - 472, 7); return [-s * 2.6 * c, m * (-1.6 * a * upLip) + (side > 0 ? 13.5 * max(b * m * loLip, 0.86 * chin * sm(0, 14, y - q) + b * m * (1 - sm(0, 14, y - q))) : 0) + 4 * c]; }
    case 'sad': { const w = sm(26, 5, abs(y - 394)) * sm(68, 52, ax), n = sm(44, 14, ax), c = G(ax - 28, 10) * G(y - 472, 9); return [-s * 1.6 * c, w * (-6.0 * n + 2.6 * (1 - n)) + up * (-1.2 * n + 2.4 * (1 - n)) + 6.8 * c - m * 1.4 * (b * loLip + a * upLip * 0.8)]; }
    case 'pout': { const c = G(ax - 27, 11) * G(y - 473, 9); return [-s * 8.0 * c, 4.4 * c - m * 0.9 * b * loLip]; }
    case 'oh': { const c = sm(3, 26, ax) * sm(56, 30, ax) * sm(24, 4, abs(y - q)); return [-s * 11.5 * c, 5.0 * c - m * 0.5 * a * upLip]; } } return [0, 0]; }
const eyeZ = (x, y) => { const q = EYE.R * EYE.R - pow(abs(x) - EYE.x, 2) - pow(y - EYE.y, 2); return q > 0 ? EYE.z + sqrt(q) : -1e3; };
const deep = { angry: (x, y) => -1.3 * G(abs(x) - 8, 4.5) * G(y - 397, 8) + 0.9 * G(x, 6) * G(y - 396, 8), smile: (x, y) => 3.0 * G(abs(x) - 42, 12) * G(y - 446, 9) - 1.8 * G(abs(x) - 35, 3.5) * G(y - 466, 9), smirk: (x, y) => 3.2 * G(x - 42, 12) * G(y - 446, 9) - 2.0 * G(x - 36, 3.5) * G(y - 466, 9), teeth: (x, y) => 1.6 * G(abs(x) - 40, 12) * G(y - 448, 9) - 1.8 * G(abs(x) - 34, 3.5) * G(y - 462, 10), jaw: (x, y) => -5.5 * sm(476, 512, y) * sm(70, 30, abs(x)) };
function deltas(geo, lift = 0) { const p = geo.attributes.position, n = p.count, out = {}; for (const k of AU) { const d = out[k] = new Float32Array(n * 3); for (let i = 0; i < n; i++) { const x = p.getX(i) / U, y = unwarp(414 - (p.getY(i) - 1.582) / U), z = (p.getZ(i) + 0.012) / U; if (z < 40 || y < 365) continue; const [dx, dy] = push(k, x, y); if (!dx && !dy && !deep[k]) continue; let dz = (deep[k]?.(x, y) || 0) * sm(40, 70, z);
        if (abs(dy) > 0.01 && (k === 'blink' || k === 'squint' || k === 'wide' || k === 'sad')) { const a = eyeZ(x, y), b = eyeZ(x, y + dy); if (b > 0) dz += a > 0 ? b - a : max(0, b + 1.6 - z); if (k === 'blink') dz += 1.1 * min(1, abs(dy) / 5) + lift; }
        d[i * 3] = dx * U; d[i * 3 + 1] = -dy * U; d[i * 3 + 2] = dz * U; } } return out; }
export const moves = () => ({ Head: deltas(headGeo()), Lashes: deltas(lashes(), 0.4), Brows: deltas(brows()) });
// inside of the mouth: dark hollow, tongue, two rows of teeth. They only show when the lips part
export function mouth() { const at = (x, y, o) => onFace(x, y, o), strip = (f, nu = 40, nv = 10) => grid(nu, nv, f, false, true); const jaw = (g) => { const d = new Float32Array(g.attributes.position.count * 3); for (let i = 1; i < d.length; i += 3) d[i] = -12.6 * U; for (let i = 2; i < d.length; i += 3) d[i] = -1.5 * U; return d; };
  const tooth = (y0, y1, wx, o) => strip((u, v) => { const x = (u * 2 - 1) * wx, y = seam(x) * 0.6 + 475 * 0.4 + y0 + (y1 - y0) * v, c = abs((x / 5.4 + 50.5) % 1 - 0.5) * 2; return at(x, y, o - 0.9 * pow(c, 5) - 0.010 * x * x + 0.8 * Math.sin(v * 3.14)); }, 110, 8);
  const hole = strip((u, v) => { const x = (u * 2 - 1) * 29, y = 462 + 33 * v; return at(x, y, -7.5 - 0.004 * x * x); }), tongue = strip((u, v) => { const x = (u * 2 - 1) * 15, y = 481 + 14 * v; return at(x, y, -5.6 + 2.2 * (1 - pow(u * 2 - 1, 2))); });
  return [['MouthDark', hole, null], ['Tongue', tongue, jaw(tongue)], ['TeethUp', tooth(-6, 2.6, 26, -4.4), null], ['TeethLow', tooth(3.0, 8, 23, -5.4), (() => { const g = tooth(3.0, 8, 23, -5.4); return jaw(g); })()]]; }
// cut the mouth opening into the skin picture (same picture coordinates as facePic)
export function cutMouth(img) { const c = document.createElement('canvas'), W = c.width = img.width, H = c.height = img.height, k = W / 200, g = c.getContext('2d'); g.drawImage(img, 0, 0); g.globalCompositeOperation = 'destination-out'; g.beginPath(); for (let i = 0; i <= 60; i++) { const x = (-LX + 2 * LX * i / 60) * 0.94, h = HOLE * 0.96 * pow(cl(1 - pow(x / LX, 2)), 0.55); g.lineTo((x + 100) * k, (seam(x) - h - 262) * k); } for (let i = 60; i >= 0; i--) { const x = (-LX + 2 * LX * i / 60) * 0.94, h = HOLE * 0.96 * pow(cl(1 - pow(x / LX, 2)), 0.55); g.lineTo((x + 100) * k, (seam(x) + h - 262) * k); } g.fill(); return c; }
// the eight faces of Yoni's sheet (lx, ly = where the pupils look, yaw = turn of the head)
export const EXPR = { neutral: { smile: .12 }, happy: { smile: .85, jaw: .62, raise: .35, squint: .12 }, sad: { sad: 1, squint: .15 }, angry: { angry: 1, teeth: .9, squint: .8 }, surprised: { wide: 1, raise: .9, jaw: .62, oh: .9 },
  confused: { angry: .5, pout: .9, sad: .25, lx: .11, ly: .03, squint: .1 }, smug: { smirk: 1, blink: .30, squint: .35, raise: .25, lx: .05, yaw: -.35 }, exhausted: { sad: .55, blink: .52, jaw: .42, oh: .5, yaw: -.35, ly: -.03 } };
