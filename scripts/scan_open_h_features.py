#!/usr/bin/env python3
"""List force, tracker, joint-effort and failure folders of the public Open-H-Embodiment release.

Usage:
    python3 scripts/scan_open_h_features.py [revision]

Reads the feature names of every meta/info.json of the Hugging Face dataset
nvidia/PhysicalAI-Robotics-Open-H-Embodiment at the given revision (default
e29dda7) and reports the folders whose feature keys or state names contain
(a) a force-torque or wrench channel, (b) a tracker-measured pose, (c) joint
effort, and the folders whose path names a failure or a recovery. Hours are
frames / fps / 3600. This is the basis of Supplementary Table 3, note a.
Standard library only; uses the tree walk of sum_open_h_metadata.py.
"""
import json
import os
import re
import sys
import urllib.parse

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import sum_open_h_metadata as S  # noqa: E402

PATTERNS = {
    "force-torque or wrench": r"force|torque|wrench",
    "tracker-measured pose": r"ndi|tracker|polaris|aurora|mocap",
    "joint effort": r"effort",
}
# instrument names such as "Bipolar Forceps" are not force channels
EXCLUDE = r"forceps"


def flat(names):
    if names is None:
        return []
    if isinstance(names, dict):
        return [x for v in names.values() for x in flat(v)]
    if isinstance(names, list):
        return [x for v in names for x in flat(v)]
    return [str(names)]


def main():
    rev = sys.argv[1] if len(sys.argv) > 1 else "e29dda7"
    folders = {}
    for path in S.walk(rev):
        raw = S.get(S.RAW.format(repo=S.REPO, rev=rev, path=urllib.parse.quote(path)))
        info = json.loads(raw)
        frames, fps = info.get("total_frames"), info.get("fps")
        hours = frames / fps / 3600 if frames and fps else 0.0
        folders[path.replace("/meta/info.json", "")] = (hours, info.get("features", {}))
    print(f"{len(folders)} folders with meta/info.json at revision {rev}")
    for label, pattern in PATTERNS.items():
        hits = []
        for folder, (hours, feats) in sorted(folders.items()):
            found = []
            for key, feat in feats.items():
                for text in [key] + flat(feat.get("names")):
                    if re.search(pattern, text, re.I) and not re.search(EXCLUDE, text, re.I):
                        found.append(text if text == key else f"{key}::{text}")
            if found:
                hits.append((folder, hours, found))
        total = sum(h for _, h, _ in hits)
        print(f"\n{label}: {len(hits)} folders, {total:.1f} h")
        for folder, hours, found in hits:
            print(f"  {folder} ({hours:.2f} h): {', '.join(found[:4])}{' ...' if len(found) > 4 else ''}")
    named = [(f, h) for f, (h, _) in sorted(folders.items()) if re.search(r"fail|recover", f, re.I)]
    print(f"\nfolders named as failure or recovery: {len(named)}, {sum(h for _, h in named):.2f} h")
    for folder, hours in named:
        print(f"  {folder} ({hours:.2f} h)")


if __name__ == "__main__":
    main()
