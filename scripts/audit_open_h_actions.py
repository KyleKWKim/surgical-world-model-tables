#!/usr/bin/env python3
"""Classify the action and state channels of the surgical folders of Open-H-Embodiment.

Usage:
    python3 scripts/audit_open_h_actions.py [revision] [--cache FILE]

Reads the feature names of every meta/info.json under Surgical/ of the Hugging
Face dataset nvidia/PhysicalAI-Robotics-Open-H-Embodiment at the given revision
(default e29dda7) and assigns each folder, from the names alone, to one class of
action channel:

    console input        hand-controller pose with clutch and energy buttons
    set-point (named)    names carry "_sp" or "setpoint"
    relative command     names carry "delta" or a leading "d" before the arm name
    target, type unnamed a Cartesian pose or joint position with nothing in the
                         name that says set-point or measured
    none or label only   no named action, or a clip-level label

and reports whether the folder also holds a robot state (joint or Cartesian, as
reported by the robot) and whether any feature names a tracker-measured pose.
A name says how a contributor labelled a channel; it does not show how the
value was produced. Folders recorded in simulation are listed apart: they are
recognized by the robot type or path, and for one contributor by its dataset
card (SIMULATED_BY_CARD below). Folders recorded with hand-held instruments and
no robot (robot type "manual...") are also listed apart: their action is the
pose of the instrument itself, which the feature names do not mark as tracked
(HAND_HELD_BY_CARD records what the card says). Hours are frames / fps / 3600.
This is the basis of Supplementary Table 3, note a (action channels outside the
single-platform clinical sets). Standard library only.

--cache FILE reads (or, if FILE is absent, writes) the downloaded metadata as
one JSON object, folder -> info.json, so that the table can be rebuilt offline.
"""
import collections
import json
import os
import re
import sys
import urllib.parse

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import sum_open_h_metadata as S  # noqa: E402

# contributor folder -> reason, where simulation is stated only in the dataset card
SIMULATED_BY_CARD = {
    "Surgical/polyu": "card: programmatically generated trajectories in a simulated environment",
}
# contributor folder -> what its card says, for folders without a robot
HAND_HELD_BY_CARD = {
    "Surgical/semaphor": "card: tracked hand-held instruments, suturing on ex vivo tissue; "
                         "poses of two instruments in the camera frame; tracking method not stated",
}
TRACKER = r"ndi|tracker|polaris|aurora|mocap"


def flat(names):
    if names is None:
        return []
    if isinstance(names, dict):
        return [x for v in names.values() for x in flat(v)]
    if isinstance(names, list):
        return [x for v in names for x in flat(v)]
    return [str(names)]


def load(rev, cache):
    if cache and os.path.exists(cache):
        with open(cache) as fh:
            return json.load(fh)
    out = {}
    for path in S.walk(rev):
        raw = S.get(S.RAW.format(repo=S.REPO, rev=rev, path=urllib.parse.quote(path)))
        out[path.replace("/meta/info.json", "")] = json.loads(raw)
    if cache:
        with open(cache, "w") as fh:
            json.dump(out, fh)
    return out


def action_text(feats):
    """Names of every feature whose key starts with 'action'."""
    parts = []
    for key, feat in feats.items():
        if key.startswith("action"):
            parts.append(key)
            parts.extend(flat(feat.get("names")))
    return parts


def classify(feats):
    names = action_text(feats)
    text = " ".join(names)
    if not names:
        return "none or label only"
    if re.search(r"clutchBtn|energyBtn|thumbstick", text):
        return "console input"
    if re.search(r"_sp\b|_sp\.|_sp_|setpoint", text):
        return "set-point (named)"
    if re.search(r"delta|\bd[A-Z]{2,}|\bd_t[xyz]", text):
        return "relative command"
    payload = [n for n in names if n != "action"]
    if not payload or all(re.fullmatch(r"a\d+|action\.label", n) for n in payload):
        return "none or label only"
    return "target, type unnamed"


def has_state(feats):
    return any(k.startswith("observation.state") or k.startswith("observation.cartesian_state")
               or k.startswith("observation.end_effector_state") for k in feats)


def has_tracker(feats):
    for key, feat in feats.items():
        for text in [key] + flat(feat.get("names")):
            if re.search(TRACKER, text, re.I):
                return True
    return False


def simulated(folder, info):
    contributor = "/".join(folder.split("/")[:2])
    robot = str(info.get("robot_type", ""))
    return (contributor in SIMULATED_BY_CARD or "simulat" in robot.lower()
            or "/simulation/" in folder)


def hours(info):
    frames, fps = info.get("total_frames"), info.get("fps")
    return frames / fps / 3600 if frames and fps else 0.0


def main():
    args = sys.argv[1:]
    cache = None
    if "--cache" in args:
        i = args.index("--cache")
        cache = args[i + 1]
        del args[i:i + 2]
    rev = args[0] if args else "e29dda7"
    infos = {f: i for f, i in load(rev, cache).items() if f.startswith("Surgical/")}
    print(f"{len(infos)} folders under Surgical/ at revision {rev}, "
          f"{sum(hours(i) for i in infos.values()):.1f} h")

    rows = collections.defaultdict(lambda: [0, 0.0, 0, 0])   # folders, hours, with state, with tracker
    per_contributor = collections.defaultdict(lambda: [0, 0.0])
    for folder, info in sorted(infos.items()):
        feats = info.get("features", {})
        if simulated(folder, info):
            setting = "simulation"
        elif "manual" in str(info.get("robot_type", "")).lower():
            setting = "hand-held"
        else:
            setting = "physical"
        cls = classify(feats)
        r = rows[(setting, cls)]
        r[0] += 1
        r[1] += hours(info)
        r[2] += has_state(feats)
        r[3] += has_tracker(feats)
        c = per_contributor[("/".join(folder.split("/")[:2]), setting, cls)]
        c[0] += 1
        c[1] += hours(info)

    for setting in ("physical", "hand-held", "simulation"):
        total = sum(v[1] for (s, _), v in rows.items() if s == setting)
        count = sum(v[0] for (s, _), v in rows.items() if s == setting)
        print(f"\n{setting}: {count} folders, {total:.1f} h")
        for (s, cls), (n, h, st, tr) in sorted(rows.items(), key=lambda kv: -kv[1][1]):
            if s == setting:
                print(f"  {cls:22s} {n:3d} folders {h:7.1f} h   robot state in {st}, tracker pose in {tr}")

    print("\nby contributor")
    for (contributor, setting, cls), (n, h) in sorted(per_contributor.items()):
        print(f"  {contributor:28s} {setting:10s} {cls:22s} {n:3d} folders {h:7.1f} h")
    for contributor, reason in SIMULATED_BY_CARD.items():
        print(f"\nsimulation by card: {contributor} ({reason})")
    for contributor, reason in HAND_HELD_BY_CARD.items():
        print(f"hand-held by card: {contributor} ({reason})")


if __name__ == "__main__":
    main()
