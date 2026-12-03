"""Make a three-second README preview from a case's original video."""
import argparse
import json
import math
import subprocess
import tempfile
from pathlib import Path

from render import ROOT, checked_url, video_preview_path


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("case_id")
    parser.add_argument("start", type=float, help="start of the demonstration in seconds")
    parser.add_argument("--source-file", type=Path, help="use a local copy of the original video")
    args = parser.parse_args()
    cases = json.loads((ROOT / "data/cases.json").read_text(encoding="utf-8"))
    case = next((c for c in cases if c["id"] == args.case_id), None)
    if not case or not case.get("result", {}).get("video"):
        parser.error("choose a case with an original video")
    if not math.isfinite(args.start) or args.start < 0:
        parser.error("start must be a nonnegative number of seconds")

    scratch = ROOT / "tmp"
    scratch.mkdir(exist_ok=True)
    destination = ROOT / video_preview_path(case["id"])
    destination.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(dir=scratch) as directory:
        work = Path(directory)
        source = args.source_file
        if source is None:
            url = case["result"]["video"]
            checked_url(url)
            source = work / "source"
            subprocess.run(["curl", "-fsSL", "--proto", "=https", "--proto-redir", "=https",
                            "--max-time", "120", "-o", str(source), url], check=True)
        subprocess.run([
            "ffmpeg", "-nostdin", "-loglevel", "error", "-protocol_whitelist", "file",
            "-ss", str(args.start), "-i", str(source.resolve()), "-t", "3", "-an",
            "-vf", "fps=10,scale=448:288:force_original_aspect_ratio=decrease:force_divisible_by=2",
            str(work / "%03d.png"),
        ], check=True)
        frames = sorted(work.glob("*.png"))
        if len(frames) < 2:
            parser.error("choose a start time with at least two frames left in the video")
        preview = work / "clip.webp"
        subprocess.run(["img2webp", "-loop", "0", "-lossy", "-q", "65",
                        "-d", "100", *(str(frame) for frame in frames), "-o", str(preview)], check=True)
        with preview.open("rb") as file:
            if b"ANIM" not in file.read(64):
                parser.error("no motion in this excerpt; choose another start time")
        preview.replace(destination)
    print(destination.relative_to(ROOT))


if __name__ == "__main__":
    main()
