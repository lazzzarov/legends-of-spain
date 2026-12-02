"""Put a finished film on the site: video details, captions, poster and story-mode loops.

    python production/tools/site.py <slug>

Reads production/<slug>/film/film.json and film/out/ (after `film.py build` and `film.py loops`)
and rewrites the legend file's `video` block, its `storyLoops` and the `video-poster` media entry.
The film itself stays hidden (`status: in-production`) until it is on YouTube.
"""
import json
import re
import subprocess
import sys
import textwrap
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
TOOLS = "Higgsfield (Nano Banana, Kling 3.0, Seedance 2.5, Seed Audio, ElevenLabs Music)"


def folded(key, text, indent):
    pad = " " * indent
    body = textwrap.wrap(text, width=100 - indent - 2, break_long_words=False, break_on_hyphens=False)
    return [f"{pad}{key}: >-"] + [f"{pad}  {line}" for line in body]


def article(n):
    """'An' before numbers read with a vowel sound (8, 11, 18, 80–89), otherwise 'A'."""
    return "An" if n in (8, 11, 18) or 80 <= n <= 89 else "A"


def quote(text):
    return "'" + text.replace("'", "''") + "'"


def replace_block(lines, key, new):
    """Replace the top-level `key:` block (up to the next top-level key) or insert `new` before `before`."""
    start = next((i for i, l in enumerate(lines) if l.startswith(f"{key}:")), None)
    if start is None:
        return None
    end = start + 1
    while end < len(lines) and (lines[end].startswith(" ") or lines[end] == ""):
        end += 1
    while end > start + 1 and lines[end - 1] == "":
        end -= 1
    return lines[:start] + new + lines[end:]


def main(slug):
    film_dir = ROOT / "production" / slug / "film"
    cfg = json.loads((film_dir / "film.json").read_text(encoding="utf-8"))
    master = film_dir / "out" / f"{slug}-film-16x9.mp4"
    secs = round(float(subprocess.run(
        ["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(master)],
        check=True, capture_output=True, text=True).stdout))
    transcript = (film_dir / "out" / "transcript.txt").read_text(encoding="utf-8").strip()
    for need in [ROOT / "public" / "media" / slug / "video.en.vtt",
                 ROOT / "src" / "assets" / "legends" / slug / "video-poster.jpg"]:
        if not need.exists():
            raise SystemExit(f"missing {need}: run film.py loops first")
    loops = cfg.get("loops", [])
    for loop in loops:
        if not loop.get("alt"):
            raise SystemExit(f"loop {loop['chapter']} has no alt text in film.json")
        for ext in ("webm", "mp4", "jpg"):
            if not (ROOT / "public" / "media" / slug / f"loop-{loop['chapter']}.{ext}").exists():
                raise SystemExit(f"missing loop file loop-{loop['chapter']}.{ext}")

    path = ROOT / "src" / "content" / "legends" / f"{slug}.yaml"
    lines = path.read_text(encoding="utf-8").split("\n")

    video = [
        "video:",
        f"  # Made with the shared pipeline (production/{slug}/film/). Published once the editor uploads",
        "  # it to YouTube and the 11-character id goes in `src` with `provider: youtube`.",
        "  status: in-production",
        *folded("description", f"{article(secs)} {secs}-second AI-generated historical dramatization, “{cfg['title']}”, narrated from the sourced chapter.", 2),
        "  poster: video-poster",
        f"  captions: media/{slug}/video.en.vtt",
        *folded("transcript", transcript, 2),
        f"  durationSec: {secs}",
        "  aiGenerated: true",
        f"  tool: {TOOLS}",
    ]
    story = ["storyLoops:"]
    for loop in loops:
        story += [f"  - chapter: {loop['chapter']}", f"    file: media/{slug}/loop-{loop['chapter']}",
                  *folded("alt", loop["alt"], 4)]

    out = replace_block(lines, "video", video + ([""] + story if loops else []))
    if out is None:
        raise SystemExit("no video block found")
    lines = out
    if loops:
        # Drop a second storyLoops block if one was there before.
        idx = [i for i, l in enumerate(lines) if l.startswith("storyLoops:")]
        if len(idx) > 1:
            lines = replace_block(lines[: idx[1]] + ["__drop__:"] + lines[idx[1] + 1:], "__drop__", [])

    if not any(re.match(r"\s+- id: video-poster$", l) for l in lines):
        m = next(i for i, l in enumerate(lines) if l == "media:")
        entry = [
            "  - id: video-poster",
            "    file: video-poster.jpg",
            f"    alt: {quote('Painted frame from the AI-generated film ' + cfg['title'])}",
            "    kind: ai-generated",
            f"    title: {quote(cfg['title'] + ' (film and story-mode loops)')}",
            f"    creator: {quote('Legends of Spain, made with ' + TOOLS)}",
            "    date: '2026'",
            "    license: AI-generated; CC BY-SA 4.0 where rights exist",
            "    attribution: Legends of Spain. AI-generated historical dramatization, not a likeness.",
            *folded("notes", f"Generated from the approved script (production/{slug}/video-script.md) with the shared pipeline; every still checked for anachronisms before animation. Log: production/{slug}/film/README.md.", 4),
        ]
        lines = lines[: m + 1] + entry + lines[m + 1:]

    path.write_text("\n".join(lines), encoding="utf-8", newline="\n")
    print(f"{slug}: video {secs}s, {len(loops)} loops")


if __name__ == "__main__":
    if len(sys.argv) != 2:
        print(__doc__)
        sys.exit(2)
    main(sys.argv[1])
