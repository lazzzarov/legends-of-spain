/**
 * The phone feed (components/feed/Feed.astro).
 * - Only the screen in view plays; every other film is paused. Films start muted (browsers
 *   block sound until a tap); one tap on Sound or "Watch with sound" turns sound on for the rest.
 * - No autoplay when the visitor asks for reduced motion or data saving: the poster shows
 *   and the film starts only on a tap. Effects are skipped with reduced motion too.
 * - Captions come from each film's WebVTT track and are drawn above the text.
 * - #feed-<slug> opens on that legend; the address follows the screen in view.
 */
import { animate, stagger } from 'motion';

const feed = document.querySelector<HTMLElement>('[data-feed]');
const phone = window.matchMedia('(max-width: 767px)');
const reduced = window.matchMedia('(prefers-reduced-motion: reduce)');
type NetInfo = { saveData?: boolean };
const saveData = Boolean((navigator as Navigator & { connection?: NetInfo }).connection?.saveData);

if (feed) {
  const track = feed.querySelector<HTMLElement>('[data-feed-track]')!;
  const slides = [...feed.querySelectorAll<HTMLElement>('[data-feed-slide]')];
  const count = feed.querySelector<HTMLElement>('[data-feed-count]')!;
  const legends = slides.filter((s) => s.dataset.slug);
  let active = -1;
  let soundOn = false;
  let started = false;
  const autoplay = () => !reduced.matches && !saveData;

  const videoOf = (slide: HTMLElement) => slide.querySelector<HTMLVideoElement>('[data-feed-video]');

  const setSoundButtons = () => {
    for (const b of feed.querySelectorAll<HTMLButtonElement>('[data-feed-sound]')) {
      b.setAttribute('aria-pressed', String(soundOn));
      b.querySelector('[data-feed-sound-label]')!.textContent = soundOn ? 'Sound on' : 'Sound off';
    }
  };

  const play = (video: HTMLVideoElement) => {
    video.muted = !soundOn;
    video.play().catch(() => {
      // Sound without a tap is refused: fall back to a muted start.
      if (!video.muted) {
        soundOn = false;
        setSoundButtons();
        video.muted = true;
        video.play().catch(() => undefined);
      }
    });
  };

  // Enhance each film: our own controls replace the native ones; captions go to our caption line.
  for (const slide of legends) {
    const video = videoOf(slide);
    slide.querySelectorAll<HTMLElement>('[hidden]').forEach((el) => {
      if (!el.matches('dialog')) el.hidden = false;
    });
    if (!video) continue;
    video.controls = false;
    video.muted = true;
    video.loop = false;
    const caption = slide.querySelector<HTMLElement>('[data-feed-caption]')!;
    const textTrack = video.textTracks[0];
    if (textTrack) {
      textTrack.mode = 'hidden';
      textTrack.addEventListener('cuechange', () => {
        const cue = textTrack.activeCues?.[0] as VTTCue | undefined;
        caption.textContent = cue ? cue.text : '';
      });
    }
    // Text steps back two seconds into playback; pausing brings it back.
    let quietTimer: number | undefined;
    video.addEventListener('playing', () => {
      window.clearTimeout(quietTimer);
      quietTimer = window.setTimeout(() => slide.classList.add('is-quiet'), 2000);
    });
    video.addEventListener('pause', () => {
      window.clearTimeout(quietTimer);
      slide.classList.remove('is-quiet');
    });
    const bar = slide.querySelector<HTMLElement>('[data-feed-progress]')!;
    video.addEventListener('timeupdate', () => {
      if (video.duration) bar.style.width = `${(video.currentTime / video.duration) * 100}%`;
    });
    video.addEventListener('ended', () => {
      // At the end, move on to the next legend, as a feed does.
      const next = slides[slides.indexOf(slide) + 1];
      if (next && slides.indexOf(slide) === active) next.scrollIntoView({ behavior: 'smooth' });
    });
    slide.querySelector('[data-feed-tap]')!.addEventListener('click', () => {
      if (video.paused) play(video);
      else video.pause();
    });
    slide.querySelector('[data-feed-watch]')?.addEventListener('click', () => {
      soundOn = true;
      setSoundButtons();
      video.currentTime = 0;
      play(video);
    });
    slide.querySelector('[data-feed-sound]')!.addEventListener('click', () => {
      soundOn = !soundOn;
      setSoundButtons();
      video.muted = !soundOn;
      if (soundOn && video.paused) play(video);
    });
  }

  // The moment sheet: pauses the film while open.
  for (const slide of legends) {
    const sheet = slide.querySelector<HTMLDialogElement>('[data-feed-sheet]')!;
    const video = videoOf(slide);
    let wasPlaying = false;
    slide.querySelector('[data-feed-moment]')!.addEventListener('click', () => {
      wasPlaying = Boolean(video && !video.paused);
      video?.pause();
      sheet.showModal();
    });
    sheet.addEventListener('click', (e) => {
      if (e.target === sheet) sheet.close(); // a tap on the backdrop
    });
    sheet.addEventListener('close', () => {
      if (wasPlaying && video) play(video);
    });
  }

  // Share: the system share sheet, or copy the link.
  for (const button of feed.querySelectorAll<HTMLButtonElement>('[data-feed-share]')) {
    button.addEventListener('click', async () => {
      const url = new URL(button.dataset.url!, location.href).href;
      const label = button.querySelector('[data-feed-share-label]')!;
      try {
        if (navigator.share) await navigator.share({ title: `${button.dataset.title} · Legends of Spain`, url });
        else {
          await navigator.clipboard.writeText(url);
          label.textContent = 'Copied';
          setTimeout(() => (label.textContent = 'Share'), 2000);
        }
      } catch {
        /* the visitor closed the share sheet */
      }
    });
  }

  const reveal = (slide: HTMLElement) => {
    if (reduced.matches) return;
    const words = slide.querySelectorAll('.feed-word');
    const rise = slide.querySelectorAll('[data-feed-rise]');
    animate(words, { opacity: [0, 1], filter: ['blur(10px)', 'blur(0px)'], y: [18, 0] }, {
      duration: 0.7,
      delay: stagger(0.1),
      ease: [0.2, 0.7, 0.2, 1],
    });
    animate(rise, { opacity: [0, 1], y: [14, 0] }, { duration: 0.6, delay: stagger(0.12, { startDelay: 0.35 }) });
  };

  const setActive = (index: number) => {
    if (index === active) return;
    active = index;
    const slide = slides[index]!;
    slides.forEach((s, i) => {
      const v = videoOf(s);
      if (v && i !== index) v.pause();
    });
    const n = legends.indexOf(slide);
    count.textContent = n >= 0 ? `${n + 1} / ${legends.length}` : `${legends.length} / ${legends.length}`;
    if (slide.dataset.slug) history.replaceState(null, '', `#feed-${slide.dataset.slug}`);
    if (index > 0) feed.querySelector('[data-feed-hint]')?.remove();
    reveal(slide);
    const video = videoOf(slide);
    if (video && (autoplay() || started)) play(video);
    // Warm up the next film's first seconds.
    const next = slides[index + 1] && videoOf(slides[index + 1]!);
    if (next && autoplay()) next.preload = 'metadata';
  };

  feed.addEventListener('play', () => (started = true), true);

  const observer = new IntersectionObserver(
    (entries) => {
      for (const e of entries) if (e.isIntersecting) setActive(slides.indexOf(e.target as HTMLElement));
    },
    { root: track, threshold: 0.6 },
  );

  // Keyboard: arrows and Page keys move one legend at a time.
  track.addEventListener('keydown', (e) => {
    const step = { ArrowDown: 1, PageDown: 1, ArrowUp: -1, PageUp: -1 }[e.key];
    if (!step) return;
    e.preventDefault();
    slides[Math.max(0, Math.min(slides.length - 1, Math.max(active, 0) + step))]!.scrollIntoView({
      behavior: reduced.matches ? 'auto' : 'smooth',
    });
  });

  const start = () => {
    if (!phone.matches || document.documentElement.classList.contains('feed-off')) return;
    // The film in view loads before anything else on the page.
    const first = slides.find((s) => s.dataset.slug && s.dataset.slug === location.hash.slice(6)) ?? slides[0]!;
    const firstVideo = videoOf(first);
    if (firstVideo && autoplay()) firstVideo.preload = 'auto';
    const slug = location.hash.startsWith('#feed-') ? location.hash.slice(6) : '';
    const target = slides.find((s) => s.dataset.slug && s.dataset.slug === slug);
    if (target) track.scrollTop = target.offsetTop;
    slides.forEach((s) => observer.observe(s));
    setSoundButtons();
  };
  const stop = () => {
    observer.disconnect();
    slides.forEach((s) => videoOf(s)?.pause());
    active = -1;
  };

  // The sea chart and story mode stay reachable on phones (#story/... or #feed-off).
  // Once the visitor leaves the feed for the book, closing a story keeps them in the book;
  // a #feed-<slug> address brings the feed back.
  const syncMode = () => {
    const hash = location.hash;
    const root = document.documentElement;
    if (hash.startsWith('#story') || hash === '#feed-off') root.classList.add('feed-off');
    else if (hash.startsWith('#feed-')) root.classList.remove('feed-off');
    const off = root.classList.contains('feed-off');
    if (off) stop();
    else start();
  };
  window.addEventListener('hashchange', syncMode);
  phone.addEventListener('change', () => (phone.matches ? syncMode() : stop()));
  syncMode();
}
