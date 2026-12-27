// The plan: the twelve words, in order, and when each one comes in the film. Everything else reads this file.
export const WORDS = [
  ['Procedural noise', 'bola polos jadi pusaran'],
  ['Normal maps', 'batu, kulit, dan kain bertekstur'],
  ['Roughness map', 'batu basah mengilap, kain tidak'],
  ['Ambient occlusion', 'bayangan di sela jari'],
  ['HDRI sky', 'senja datang'],
  ['Soft shadows', 'bayangan bambu jatuh ke tubuh'],
  ['Planar reflection', 'kolam jadi cermin'],
  ['Subsurface scattering', 'cahaya menembus jari'],
  ['Particles', 'chakra tersedot dan dipadatkan'],
  ['Volumetric light', 'cahaya menembus kabut'],
  ['Motion blur', 'putarannya terasa'],
  ['Color grade', 'jadi seperti film'],
];
const q = new URLSearchParams(location.search);
export const FILM = { start: +q.get('start') || 1.6, gap: +q.get('gap') || 2.3, blend: 0.9 };   // first word at start, one word every gap seconds, each blends in over blend seconds
export const END = FILM.start + FILM.gap * 12 + 3;
