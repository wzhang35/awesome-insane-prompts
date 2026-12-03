"""Attach a case's original MP4 to GitHub for inline playback in the README."""
import argparse
import fcntl
import hashlib
import json
import re
import subprocess
import tempfile
from pathlib import Path
from urllib.parse import urlencode

from render import ROOT, checked_attachment, checked_url

CATALOGUE = ROOT / "data/cases.json"
REPO = "wzhang35/awesome-insane-prompts"


def upload(case, source):
    scratch = ROOT / "tmp"
    scratch.mkdir(exist_ok=True)
    with tempfile.TemporaryDirectory(dir=scratch) as directory:
        video = Path(directory) / (case["id"] + ".mp4")
        subprocess.run(["curl", "-fsSL", "--proto", "=https", "--proto-redir", "=https",
                        "--max-time", "300", "-o", str(video), source], check=True)
        info = json.loads(subprocess.check_output([
            "ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries",
            "stream=codec_name:format=format_name,duration", "-of", "json", str(video),
        ]))
        if not info["streams"] or "mp4" not in info["format"]["format_name"].split(","):
            raise ValueError("the source did not return an MP4 video")
        expected = case["result"].get("video_seconds")
        if expected and abs(float(info["format"]["duration"]) - expected) > 1:
            raise ValueError("video duration differs from the source record")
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
        if result.get("github_video"):
            print(checked_attachment(result["github_video"]))
            return
        source = result["video"]
        link = checked_url(source)
        receipt = state / hashlib.sha256(source.encode()).hexdigest()
        if link.hostname == "github.com" and link.path.startswith("/user-attachments/assets/"):
            result["github_video"] = checked_attachment(source)
        else:
            if not receipt.exists():
                receipt.write_text(upload(case, source) + "\n", encoding="utf-8")
            result["github_video"] = checked_attachment(receipt.read_text().strip())
        if CATALOGUE.read_text(encoding="utf-8") != before:
            parser.exit(1, "Catalogue changed during upload. Run again to reuse the attachment.\n")
        with tempfile.NamedTemporaryFile(mode="w", dir=CATALOGUE.parent, delete=False, encoding="utf-8") as output:
            output.write(json.dumps(cases, ensure_ascii=False, indent=2) + "\n")
        replacement = Path(output.name)
        replacement.chmod(CATALOGUE.stat().st_mode & 0o777)
        replacement.replace(CATALOGUE)
        print(result["github_video"])


if __name__ == "__main__":
    main()
