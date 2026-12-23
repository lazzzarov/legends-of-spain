// Writes the favicon and app icons from the compass mark in src/lib/logo.ts.
// Run: node scripts/make-icons.mjs
import { readFile, writeFile } from 'node:fs/promises';
import { fileURLToPath } from 'node:url';
import sharp from 'sharp';

const src = await readFile(new URL('../src/lib/logo.ts', import.meta.url), 'utf8');
const paths = src.match(/COMPASS_PATHS = `([\s\S]*?)`;/)[1];
const pub = (f) => fileURLToPath(new URL(`../public/${f}`, import.meta.url));
const svg = (size, pad = 0, bg = '') => {
  const s = 64 + pad * 2;
  const back = bg ? `<rect x="${-pad}" y="${-pad}" width="${s}" height="${s}" fill="${bg}"/>` : '';
  return Buffer.from(
    `<svg xmlns="http://www.w3.org/2000/svg" viewBox="${-pad} ${-pad} ${s} ${s}" width="${size}" height="${size}">${back}${paths}</svg>`,
  );
};

await writeFile(
  pub('favicon.svg'),
  `<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64">\n${paths}\n</svg>\n`,
);
await sharp(svg(32)).png().toFile(pub('favicon-32.png'));
// Home-screen icons: a full-bleed black square, so phones can round the corners themselves.
for (const [file, size] of [
  ['apple-touch-icon.png', 180],
  ['icon-192.png', 192],
  ['icon-512.png', 512],
])
  await sharp(svg(size, 8, '#0b0a08'))
    .png()
    .toFile(pub(file));
console.log('icons written');
