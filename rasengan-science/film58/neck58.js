// Neck and collar of the T-shirt, in the bind pose (metres). The old shirt was closed with a flat lid at the neckline and stood 1.5 to 2.5 cm away from the neck,
// so the neck looked planted in the cloth. Here the lid goes, the collar is drawn in until it lies on the skin, and the neck widens softly into the shoulders below it.
import * as THREE from 'three';
const { hypot, atan2, abs, min, max, PI } = Math, sm = (a, b, x) => { x = min(1, max(0, (x - a) / (b - a))); return x * x * (3 - 2 * x); }, CZ = -.006, D = 180 / PI;
// angle from the front (0) to the back (180): height of the neckline, old radius of the collar, radius of the neck there
const T = [[0, 1.4081, .0630, .0492], [30, 1.4081, .0708, .0525], [60, 1.4168, .0811, .0580], [90, 1.4294, .0817, .0571], [120, 1.4411, .0626, .0495], [150, 1.4471, .0500, .0427], [180, 1.4489, .0483, .0406]];
const tab = (a, c) => { a = min(179.99, abs(a)); const i = Math.floor(a / 30), u = (a - i * 30) / 30, P = (j) => T[j < 0 ? -j : j > 6 ? 12 - j : j][c], p = P(i - 1), q = P(i), r = P(i + 1), s = P(i + 2); return q + .5 * u * (r - p + u * (2 * p - 5 * q + 4 * r - s + u * (3 * (q - r) + s - p))); };
const LIP = .0042, SKIN = .0022, neckLine = (z) => 1.4295 - .36 * z;
export function collar(name, B, Bn, index) { const n = B.length / 3, lid = new Uint8Array(n), old = B.slice();
  for (let i = 0; i < n; i++) { const x = B[i * 3], y = B[i * 3 + 1], z = B[i * 3 + 2] - CZ, r = hypot(x, z), a = atan2(x, z) * D, yc = tab(a, 1), rc = tab(a, 2), rn = tab(a, 3) + SKIN, lift = .45 * (rc - rn - LIP);
    if (name === 'Neck') { let q = r + SKIN * sm(1.475, yc + lift, y); const under = sm(yc + lift + .0005, yc + lift - .007, y); q += (min(q, rn - .0075) - q) * under; const k = q / r; B[i * 3] = x * k; B[i * 3 + 2] = z * k + CZ; continue; }
    if (name === 'Shirt' && abs(y - neckLine(B[i * 3 + 2])) < .0017 && r < rc - .0022) lid[i] = 1;
    const d = hypot(r - rc, y - yc), w = 1 - sm(0, .060, d); if (w > 0 && y > 1.33) { const k = (r - (rc - rn - LIP) * w) / r; B[i * 3] = x * k; B[i * 3 + 2] = z * k + CZ; B[i * 3 + 1] = y + lift * w; } }
  const id = []; for (let q = 0; q < index.array.length; q += 3) { const t = [index.array[q], index.array[q + 1], index.array[q + 2]]; if (!(lid[t[0]] && lid[t[1]] && lid[t[2]])) id.push(...t);      // the triangles at the edge stay, or the shirt has holes under the ring
  }
  // new directions for the moved part, turned the way the old ones looked
  const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.BufferAttribute(B, 3)); g.setIndex(id); g.computeVertexNormals(); const N = g.attributes.normal.array; for (let i = 0; i < n; i++) { const m = hypot(B[i * 3] - old[i * 3], B[i * 3 + 1] - old[i * 3 + 1], B[i * 3 + 2] - old[i * 3 + 2]); if (m < 2e-4) continue; const w = min(1, m / .002), s = N[i * 3] * Bn[i * 3] + N[i * 3 + 1] * Bn[i * 3 + 1] + N[i * 3 + 2] * Bn[i * 3 + 2] < 0 ? -1 : 1; for (let c = 0; c < 3; c++) Bn[i * 3 + c] += (s * N[i * 3 + c] - Bn[i * 3 + c]) * w; }
  return new THREE.BufferAttribute(new Uint32Array(id), 1); }
