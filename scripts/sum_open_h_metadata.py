#!/usr/bin/env python3
"""Sum hours and episodes of the public Open-H-Embodiment release from its metadata.

Usage:
    python3 scripts/sum_open_h_metadata.py [revision]

Reads every meta/info.json of the Hugging Face dataset
nvidia/PhysicalAI-Robotics-Open-H-Embodiment at the given revision (default
e29dda7, the revision read for Supplementary Table 3, note a) and reports,
over the folders that state both a frame count and a frame rate, the number
of folders, the total episodes, and the total hours (frames / fps / 3600).
Folders lacking either field are listed. Standard library only.
"""
import json
import sys
import time
import urllib.error
import urllib.parse
import urllib.request

REPO = "nvidia/PhysicalAI-Robotics-Open-H-Embodiment"
API = "https://huggingface.co/api/datasets/{repo}/tree/{rev}/{path}"
RAW = "https://huggingface.co/datasets/{repo}/resolve/{rev}/{path}"


def get(url, tries=8):
    """Fetch a URL, waiting and retrying when the server rate-limits."""
    for attempt in range(tries):
        req = urllib.request.Request(url, headers={"User-Agent": "sum-open-h-metadata"})
        try:
            with urllib.request.urlopen(req, timeout=60) as r:
                return r.read()
        except urllib.error.HTTPError as exc:
            if exc.code != 429 or attempt == tries - 1:
                raise
            time.sleep(int(exc.headers.get("Retry-After", 0) or 0) or 10 * (attempt + 1))


def walk(rev, path="", depth=0):
    """Yield paths of meta/info.json files, descending at most seven levels."""
    url = API.format(repo=REPO, rev=rev, path=urllib.parse.quote(path))
    for item in json.loads(get(url)):
        p = item["path"]
        if item["type"] == "directory":
            if p.endswith("/meta"):
                yield p + "/info.json"
            elif depth < 7 and not p.rsplit("/", 1)[-1] in ("data", "videos"):
                yield from walk(rev, p, depth + 1)


def main():
    rev = sys.argv[1] if len(sys.argv) > 1 else "e29dda7"
    folders = episodes = 0
    hours = 0.0
    missing = []
    for info_path in walk(rev):
        try:
            info = json.loads(get(RAW.format(repo=REPO, rev=rev, path=urllib.parse.quote(info_path))))
        except Exception as exc:  # file listed but not readable
            missing.append(f"{info_path} ({exc})")
            continue
        frames, fps = info.get("total_frames"), info.get("fps")
        if not frames or not fps:
            missing.append(info_path)
            continue
        folders += 1
        episodes += int(info.get("total_episodes", 0))
        hours += frames / fps / 3600
    print(f"revision {rev}: {folders} folders, {episodes} episodes, {hours:.1f} h")
    for m in missing:
        print("without frame count or frame rate:", m)


if __name__ == "__main__":
    main()
