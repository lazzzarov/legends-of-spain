"""Publish uploaded films on the site: set each legend's video to YouTube with its id.

    python production/tools/publish.py <slug> [<slug> ...]

Reads the ids from production/youtube-ids.json and rewrites the `video` block's status,
provider and src. The film then shows on the legend page behind the click-to-load player.
"""
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def publish(slug, video_id):
    if not re.fullmatch(r"[\w-]{11}", video_id):
        raise SystemExit(f"{slug}: '{video_id}' is not an 11-character YouTube id")
    path = ROOT / "src" / "content" / "legends" / f"{slug}.yaml"
    text = path.read_text(encoding="utf-8")
    start = text.index("\nvideo:\n") + 1
    end = re.search(r"\n(?=[a-zA-Z])", text[start + 7:])
    end = start + 7 + end.start() if end else len(text)
    block = text[start:end]
    # Drop the "published once the editor uploads it" comment and any earlier provider/src.
    block = re.sub(r"\n  #[^\n]*", "", block)
    block = re.sub(r"\n  (provider|src):[^\n]*", "", block)
    block = re.sub(r"\n  vertical:\n(    [^\n]*\n?)+", "\n", block).replace("\n\n", "\n")
    block, n = re.subn(r"\n  status: [\w-]+", f"\n  status: published\n  provider: youtube\n  src: {video_id}", block, count=1)
    if n != 1:
        raise SystemExit(f"{slug}: no status line in the video block")
    if (ROOT / "public" / "media" / slug / "film-9x16.mp4").exists():
        block = block.replace(
            f"\n  src: {video_id}",
            f"\n  src: {video_id}\n  vertical:\n    src: media/{slug}/film-9x16.mp4\n    poster: media/{slug}/film-9x16.jpg",
            1)
    path.write_text(text[:start] + block + text[end:], encoding="utf-8", newline="\n")
    print(f"{slug}: published as {video_id}" + (" + vertical" if "vertical:" in block else ""))


if __name__ == "__main__":
    ids = json.loads((ROOT / "production" / "youtube-ids.json").read_text(encoding="utf-8"))
    if len(sys.argv) < 2:
        print(__doc__)
        sys.exit(2)
    for slug in sys.argv[1:]:
        if slug not in ids:
            raise SystemExit(f"{slug}: no YouTube id in production/youtube-ids.json")
        publish(slug, ids[slug])
