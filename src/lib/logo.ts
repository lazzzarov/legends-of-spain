/**
 * The Legends of Spain mark: a gold compass rose on black, for exploration and voyages.
 * One source for the favicon, the header, the share images and the app icons
 * (scripts/make-icons.mjs writes the PNGs from it).
 */
export const COMPASS_PATHS = `<circle cx="32" cy="32" r="30" fill="#0b0a08"/>
<circle cx="32" cy="32" r="27" fill="none" stroke="#e9c46a" stroke-width="2"/>
<polygon points="32,18 35,29 46,32 35,35 32,46 29,35 18,32 29,29" fill="#b8954a" transform="rotate(45 32 32)"/>
<polygon points="32,7 37,27 57,32 37,37 32,57 27,37 7,32 27,27" fill="#e9c46a"/>
<polygon points="32,7 37,27 32,32 27,27" fill="#f6dc96"/>
<circle cx="32" cy="32" r="3.5" fill="#6e1f2a"/>`;

export const compassSvg = (size = 64): string =>
  `<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64" width="${size}" height="${size}">${COMPASS_PATHS}</svg>`;
