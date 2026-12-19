"""Attach a compact copy of a case's original MP4 for playback in the README."""
import argparse
import fcntl
import hashlib
import json
import re
import subprocess
import tempfile
from pathlib import Path
from urllib.parse import urlencode

from render import MEDIA_MAX_HEIGHT, MEDIA_MAX_WIDTH, ROOT, checked_attachment, checked_url

CATALOGUE = ROOT / "data/cases.json"
REPO = "wzhang35/awesome-insane-prompts"
MIN_PLAYER_HEIGHT = 200  # GitHub's inline player sets this minimum height.
RECEIPT_PROFILE = f"readme-mp4-v1:{MEDIA_MAX_WIDTH}x{MEDIA_MAX_HEIGHT}:{MIN_PLAYER_HEIGHT}"


def video_info(path):
    info = json.loads(subprocess.check_output([
        "ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries",
        "stream=width,height:format=format_name,duration", "-of", "json", str(path),
    ]))
    if not info["streams"] or "mp4" not in info["format"]["format_name"].split(","):
        raise ValueError("expected an MP4 video")
    return info["streams"][0], float(info["format"]["duration"])


def resize_video(source, destination):
    # Fit the image without cropping or stretching. Pad very wide clips so GitHub
    # does not enlarge the entire player to meet its minimum height.
    resize = (
        f"scale=w='min({MEDIA_MAX_WIDTH},iw)':h='min({MEDIA_MAX_HEIGHT},ih)'"
        ":force_original_aspect_ratio=decrease:force_divisible_by=2:reset_sar=1,"
        f"pad=iw:'max(ih,{MIN_PLAYER_HEIGHT})':0:(oh-ih)/2"
    )
    subprocess.run([
        "ffmpeg", "-nostdin", "-v", "error", "-i", str(source),
        "-map", "0:v:0", "-map", "0:a?", "-vf", resize,
        "-c:v", "libx264", "-preset", "fast", "-crf", "20", "-pix_fmt", "yuv420p",
        "-c:a", "copy", "-movflags", "+faststart", str(destination),
    ], check=True)


def upload(case, source):
    scratch = ROOT / "tmp"
    scratch.mkdir(exist_ok=True)
    with tempfile.TemporaryDirectory(dir=scratch) as directory:
        original = Path(directory) / "original.source.mp4"
        video = Path(directory) / (case["id"] + ".mp4")
        subprocess.run(["curl", "-fsSL", "--proto", "=https", "--proto-redir", "=https",
                        "--retry", "2", "--max-time", "300", "-o", str(original), source], check=True)
        _, duration = video_info(original)
        expected = case["result"].get("video_seconds")
        if expected and abs(duration - expected) > 1:
            raise ValueError("video duration differs from the source record")
        resize_video(original, video)
        size, compact_duration = video_info(video)
        if size["width"] > MEDIA_MAX_WIDTH or not MIN_PLAYER_HEIGHT <= size["height"] <= MEDIA_MAX_HEIGHT:
            raise ValueError("compact video does not fit the README player")
        if abs(compact_duration - duration) > 1:
            raise ValueError("compact video duration differs from the original")
        repo_id = subprocess.check_output(["gh", "api", f"repos/{REPO}", "--jq", ".id"], text=True).strip()
        query = urlencode({"repository_id": repo_id, "content_type": "video/mp4", "name": video.name})
        url = subprocess.check_output([
            "gh", "api", "--method", "POST", "-H", "Content-Type: application/octet-stream",
            f"https://uploads.github.com/user-attachments/assets?{query}",
            "--input", str(video), "--jq", ".url",
        ], text=True).strip()
        return checked_attachment(url)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("case_id")
    parser.add_argument("--resize-existing", action="store_true", help="replace an older full-size attachment")
    args = parser.parse_args()
    if not re.fullmatch("[a-z0-9]+(-[a-z0-9]+)*", args.case_id):
        parser.error("invalid case ID")
    state = ROOT / "state/video-attachments"
    state.mkdir(exist_ok=True, parents=True)
    with (state / "upload.lock").open("a") as lock:
        fcntl.flock(lock, fcntl.LOCK_EX)
        before = CATALOGUE.read_text(encoding="utf-8")
        cases = json.loads(before)
        case = next((row for row in cases if row["id"] == args.case_id), None)
        if not case or not case.get("result", {}).get("video"):
            parser.error("choose a case with an original video")
        result = case["result"]
        current = result.get("github_video")
        if current and not args.resize_existing:
            print(checked_attachment(current))
            return
        source = result["video"]
        checked_url(source)
        receipt = state / hashlib.sha256(f"{RECEIPT_PROFILE}\n{source}".encode()).hexdigest()
        if not receipt.exists():
            temporary = receipt.with_suffix(".tmp")
            temporary.write_text(upload(case, source) + "\n", encoding="utf-8")
            temporary.replace(receipt)
        attachment = checked_attachment(receipt.read_text().strip())
        if CATALOGUE.read_text(encoding="utf-8") != before:
            parser.exit(1, "Catalogue changed during upload. Run again to reuse the attachment.\n")
        if attachment == current:
            print(attachment)
            return
        result["github_video"] = attachment
        with tempfile.NamedTemporaryFile(mode="w", dir=CATALOGUE.parent, delete=False, encoding="utf-8") as output:
            output.write(json.dumps(cases, ensure_ascii=False, indent=2) + "\n")
        replacement = Path(output.name)
        replacement.chmod(CATALOGUE.stat().st_mode & 0o777)
        replacement.replace(CATALOGUE)
        print(attachment)


if __name__ == "__main__":
    main()
