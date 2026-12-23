/**
 * Desktop home (768px and up): cycles the hero through every legend's painted loop, plays
 * silent loops on hover in the film reel, and moves the timeline focus with the pointer or
 * keyboard. The server-rendered page already shows the first legend, so without this script
 * everything still reads and links. Nothing moves with reduced motion or data saving.
 */
import { animate } from 'motion';

type Item = {
  n: number;
  slug: string;
  name: string;
  year: number;
  event: string;
  era: string;
  tagline: string;
  film: string;
  href: string;
  poster9: string;
  loop?: { webm: string; mp4: string; poster: string; alt: string };
};
type NetInfo = { saveData?: boolean };

const root = document.querySelector<HTMLElement>('[data-dhome]');
const desktop = window.matchMedia('(min-width: 768px)');
const saveData = Boolean((navigator as Navigator & { connection?: NetInfo }).connection?.saveData);
const calm = saveData || window.matchMedia('(prefers-reduced-motion: reduce)').matches;
const CYCLE = 7000;

const visible = () => !!root && root.offsetParent !== null;

function setSources(video: HTMLVideoElement, loop?: Item['loop']) {
  video.pause();
  video.replaceChildren();
  if (!loop) return;
  video.poster = loop.poster;
  for (const [src, type] of [
    [loop.webm, 'video/webm'],
    [loop.mp4, 'video/mp4'],
  ] as const) {
    const s = document.createElement('source');
    s.src = src;
    s.type = type;
    video.append(s);
  }
  video.load();
  if (!calm && visible()) void video.play().catch(() => {});
}

if (root) {
  const items = JSON.parse(root.dataset.items ?? '[]') as Item[];
  const $ = <T extends Element = HTMLElement>(sel: string) => root.querySelector<T>(sel);
  const bg = $<HTMLVideoElement>('[data-dh-bg]');
  const card = $<HTMLVideoElement>('[data-dh-card-video]');
  const dots = [...root.querySelectorAll<HTMLButtonElement>('[data-dh-dot]')];
  let index = 0;
  let timer = 0;

  const wordsHtml = (name: string) =>
    name
      .split(' ')
      .map((w, i) => `<span class="dh-word" style="animation-delay:${i * 0.12}s">${w}</span>`)
      .join(' ');

  const restartAnimations = () => {
    for (const el of root.querySelectorAll<HTMLElement>('.dh-copy .dh-in, .dh-copy .dh-word')) {
      el.style.animation = 'none';
      void el.offsetWidth;
      el.style.animation = '';
    }
  };

  const show = (i: number) => {
    index = (i + items.length) % items.length;
    const it = items[index]!;
    const prev = items[(index - 1 + items.length) % items.length]!;
    const next = items[(index + 1) % items.length]!;
    const text = (sel: string, value: string) => {
      const el = $(sel);
      if (el) el.textContent = value;
    };
    text('[data-dh-era]', `${it.era} · ${it.event}`);
    const name = $('[data-dh-name]');
    if (name) name.innerHTML = wordsHtml(it.name.replace(/[<>&]/g, ''));
    text('[data-dh-tagline]', it.tagline);
    text('[data-dh-film]', it.film);
    text('[data-dh-n]', String(it.n));
    text('[data-dh-card-name]', it.name);
    $<HTMLAnchorElement>('[data-dh-watch]')!.href = `${it.href}#film-top`;
    $<HTMLAnchorElement>('[data-dh-dive]')!.href = it.href;
    $<HTMLAnchorElement>('[data-dh-card]')!.href = it.href;
    $<HTMLImageElement>('[data-dh-prev]')!.src = prev.poster9;
    $<HTMLImageElement>('[data-dh-next]')!.src = next.poster9;
    if (bg) setSources(bg, it.loop);
    if (card) setSources(card, it.loop);
    dots.forEach((d, n) => d.setAttribute('aria-pressed', String(n === index)));
    restartAnimations();
    if (!calm) {
      const stack = $('.dh-card');
      if (stack)
        animate(
          stack,
          { opacity: [0.4, 1], scale: [0.96, 1] },
          { duration: 0.6, ease: [0.2, 0.7, 0.2, 1] },
        );
    }
  };

  const schedule = () => {
    window.clearTimeout(timer);
    if (calm || document.hidden || !visible()) return;
    timer = window.setTimeout(() => {
      show(index + 1);
      schedule();
    }, CYCLE);
  };

  // Hero: dots let anyone pick a legend; the cycle pauses while the pointer or focus is inside.
  const dotsBox = $('[data-dh-dots]');
  if (dotsBox) dotsBox.hidden = false;
  root.style.setProperty('--dh-cycle', `${CYCLE}ms`);
  dots.forEach((d) =>
    d.addEventListener('click', () => {
      show(Number(d.dataset.dhDot));
      schedule();
    }),
  );
  const hero = $('.dh-hero');
  hero?.addEventListener('pointerenter', () => window.clearTimeout(timer));
  hero?.addEventListener('pointerleave', schedule);
  hero?.addEventListener('focusin', () => window.clearTimeout(timer));
  document.addEventListener('visibilitychange', schedule);

  const startHero = () => {
    if (!visible()) {
      bg?.pause();
      card?.pause();
      window.clearTimeout(timer);
      return;
    }
    if (!calm) {
      void bg?.play().catch(() => {});
      void card?.play().catch(() => {});
    }
    schedule();
  };
  startHero();
  desktop.addEventListener('change', startHero);
  new MutationObserver(startHero).observe(document.documentElement, {
    attributes: true,
    attributeFilter: ['class'],
  });

  // Reel: arrows scroll it; silent loops play on hover or keyboard focus.
  const reel = $('[data-dh-reel]');
  const arrows = $('[data-dh-arrows]');
  if (reel && arrows) {
    arrows.hidden = false;
    for (const b of arrows.querySelectorAll<HTMLButtonElement>('[data-dh-arrow]')) {
      b.addEventListener('click', () =>
        reel.scrollBy({
          left: Number(b.dataset.dhArrow) * reel.clientWidth * 0.8,
          behavior: calm ? 'auto' : 'smooth',
        }),
      );
    }
  }
  if (!calm) {
    for (const a of root.querySelectorAll<HTMLAnchorElement>('[data-dh-reel-card]')) {
      const it = items[Number(a.dataset.dhReelCard)];
      if (!it?.loop) continue;
      let video: HTMLVideoElement | undefined;
      const start = () => {
        if (!video) {
          video = document.createElement('video');
          video.muted = true;
          video.loop = true;
          video.playsInline = true;
          video.setAttribute('aria-hidden', 'true');
          video.poster = it.poster9;
          setSources(video, it.loop);
          a.querySelector('img')?.after(video);
        }
        video.style.opacity = '1';
        void video.play().catch(() => {});
      };
      const stop = () => {
        if (!video) return;
        video.pause();
        video.style.opacity = '0';
      };
      a.addEventListener('pointerenter', start);
      a.addEventListener('pointerleave', stop);
      a.addEventListener('focus', start);
      a.addEventListener('blur', stop);
    }
  }

  // Timeline: pointer or focus on a marker moves the focus card and the gold line.
  const markers = [...root.querySelectorAll<HTMLElement>('[data-dh-marker]')];
  const focus = (i: number) => {
    const it = items[i]!;
    const left = markers[i]!.style.left;
    markers.forEach((m, n) => m.classList.toggle('is-on', n === i));
    const fill = $('[data-dh-tl-fill]');
    if (fill) fill.style.width = left;
    const float = $('[data-dh-float]');
    if (float) float.style.left = left;
    $<HTMLImageElement>('[data-dh-float-img]')!.src = it.poster9;
    $('[data-dh-tl-name]')!.textContent = it.name;
    $('[data-dh-tl-event]')!.textContent = `${it.year} · ${it.event}`;
    $('[data-dh-tl-tagline]')!.textContent = it.tagline;
  };
  markers.forEach((m, i) => {
    m.addEventListener('pointerenter', () => focus(i));
    m.addEventListener('click', () => {
      if (m.dataset.href) location.href = m.dataset.href;
    });
  });

  // Facts card: count up once when it comes into view.
  if (!calm) {
    const counts = [...root.querySelectorAll<HTMLElement>('[data-dh-count]')];
    const io = new IntersectionObserver(
      (entries) => {
        for (const e of entries) {
          if (!e.isIntersecting) continue;
          io.unobserve(e.target);
          const el = e.target as HTMLElement;
          const to = Number(el.dataset.dhCount);
          if (!Number.isFinite(to)) continue;
          animate(0, to, {
            duration: 1.4,
            ease: [0.2, 0.7, 0.2, 1],
            onUpdate: (v) => (el.textContent = String(Math.round(v))),
          });
        }
      },
      { threshold: 0.6 },
    );
    counts.forEach((c) => io.observe(c));
  }
}
