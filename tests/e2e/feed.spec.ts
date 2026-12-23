import AxeBuilder from '@axe-core/playwright';
import { existsSync, readdirSync } from 'node:fs';
import { join } from 'node:path';
import { expect, test } from '@playwright/test';
import { loadLegend } from './content';

// The phone home: one self-hosted vertical film per screen, in timeline order.
const legends = readdirSync(join(import.meta.dirname, '../../src/content/legends'))
  .filter((f) => f.endsWith('.yaml'))
  .map((f) => ({ slug: f.replace(/\.yaml$/, ''), data: loadLegend(f.replace(/\.yaml$/, '')) }))
  .sort(
    (a, b) =>
      a.data.keyEvent!.year - b.data.keyEvent!.year ||
      a.data.dates.born.year - b.data.dates.born.year,
  );
const first = legends[0]!;
const second = legends[1]!;

test.describe('phone feed', () => {
  test.skip(({ isMobile }) => !isMobile, 'The feed is the home page on phones only.');

  test('opens on the first legend, films labelled and nothing downloaded up front', async ({
    page,
  }) => {
    await page.emulateMedia({ reducedMotion: 'reduce' });
    await page.goto('./');
    const feed = page.locator('[data-feed]');
    await expect(feed).toBeVisible();
    await expect(page.locator('[data-story-stage]')).toBeHidden();
    const slides = feed.locator('[data-feed-slide][data-slug]:not([data-slug=""])');
    await expect(slides).toHaveCount(legends.length);
    expect(
      await slides.evaluateAll((els) => els.map((el) => (el as HTMLElement).dataset.slug)),
    ).toEqual(legends.map((l) => l.slug));
    await expect(slides.first()).toContainText(first.data.name.display);
    await expect(slides.first()).toContainText('AI-generated historical dramatization');
    await expect(page.locator('[data-feed-count]')).toHaveText(`1 / ${legends.length}`);
    // Reduced motion: no autoplay, and every film waits for a tap before loading.
    const videos = feed.locator('video');
    expect(await videos.evaluateAll((vs) => vs.every((v) => (v as HTMLVideoElement).paused))).toBe(
      true,
    );
    expect(await videos.evaluateAll((vs) => vs.map((v) => v.getAttribute('preload')))).toContain(
      'none',
    );
  });

  test('every film it points to exists, with its poster', async ({ page }) => {
    await page.goto('./');
    const sources = await page
      .locator('[data-feed] video')
      .evaluateAll((vs) => vs.map((v) => [v.getAttribute('src'), v.getAttribute('poster')]));
    expect(sources.length).toBe(legends.length);
    for (const [src, poster] of sources) {
      for (const path of [src!, poster!]) {
        const file = join(
          import.meta.dirname,
          '../../public',
          path.replace('/legends-of-spain/', ''),
        );
        expect(existsSync(file), path).toBe(true);
      }
    }
  });

  test('swiping on moves to the next legend and the address follows', async ({ page }) => {
    await page.emulateMedia({ reducedMotion: 'reduce' });
    await page.goto('./');
    const track = page.locator('[data-feed-track]');
    await track.focus();
    await page.keyboard.press('ArrowDown');
    await expect(page.locator('[data-feed-count]')).toHaveText(`2 / ${legends.length}`);
    await expect(page).toHaveURL(new RegExp(`#feed-${second.slug}$`));
  });

  test('a #feed-<slug> link opens on that legend', async ({ page }) => {
    await page.emulateMedia({ reducedMotion: 'reduce' });
    await page.goto(`./#feed-${second.slug}`);
    await expect(page.locator('[data-feed-count]')).toHaveText(`2 / ${legends.length}`);
  });

  test('the moment sheet shows the hook and links to the full story', async ({ page }) => {
    await page.emulateMedia({ reducedMotion: 'reduce' });
    await page.goto('./');
    const slide = page.locator(`#feed-${first.slug}`);
    await slide.getByRole('button', { name: 'Moment' }).click();
    const sheet = slide.getByRole('dialog');
    await expect(sheet).toBeVisible();
    await expect(sheet).toContainText(first.data.hook);
    await sheet.getByRole('button', { name: 'Close' }).click();
    await expect(sheet).toBeHidden();
    await slide.getByRole('link', { name: 'Dive in' }).click();
    await expect(page).toHaveURL(new RegExp(`/legends/${first.slug}/$`));
  });

  test('the book stays one tap away and stays open after a story', async ({ page }) => {
    await page.goto('./#feed-off');
    await expect(page.locator('[data-feed]')).toBeHidden();
    await expect(page.locator('[data-story-stage]')).toBeVisible();
  });

  test('without JavaScript, the films have their own controls and Dive in still works', async ({
    browser,
  }) => {
    const context = await browser.newContext({
      javaScriptEnabled: false,
      viewport: { width: 390, height: 844 },
      isMobile: true,
    });
    const page = await context.newPage();
    await page.goto('http://localhost:4400/legends-of-spain/');
    const slide = page.locator(`#feed-${first.slug}`);
    await expect(slide.locator('video')).toHaveAttribute('controls', '');
    await slide.getByRole('link', { name: 'Dive in' }).click();
    await expect(page).toHaveURL(new RegExp(`/legends/${first.slug}/$`));
    await context.close();
  });

  test('has no detectable accessibility violations', async ({ page }) => {
    await page.emulateMedia({ reducedMotion: 'reduce' });
    await page.goto('./');
    const results = await new AxeBuilder({ page }).include('[data-feed]').analyze();
    expect(results.violations).toEqual([]);
  });
});

test.describe('legend page order', () => {
  test('film first, then key facts, then the story', async ({ page }) => {
    await page.goto(`legends/juan-sebastian-elcano/`);
    const order = await page.evaluate(() =>
      ['video', 'facts', 'story-title'].map((id) => {
        const el = document.getElementById(id)!;
        return el.getBoundingClientRect().top + scrollY;
      }),
    );
    expect(order[0]).toBeLessThan(order[1]!);
    expect(order[1]).toBeLessThan(order[2]!);
  });

  test('the vertical film from this site leads the page on every screen', async ({
    page,
    isMobile,
  }) => {
    await page.goto(`legends/juan-sebastian-elcano/`);
    const vertical = page.locator('#film-top [data-vertical-film]');
    await expect(vertical).toBeVisible();
    await expect(vertical).toHaveAttribute('aria-label', /AI-generated/);
    // One film per page: the widescreen YouTube player stays a link, not a second player.
    await expect(page.locator('[data-video-embed]')).toBeHidden();
    if (!isMobile) {
      // Desktop: a play button starts it with sound and captions.
      const play = page.getByRole('button', { name: /Play the film/ });
      await expect(play).toBeVisible();
      await play.click();
      await expect(play).toBeHidden();
      await expect(vertical).toHaveAttribute('controls', '');
    }
  });
});
