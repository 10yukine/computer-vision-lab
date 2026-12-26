"""Synthetic pose tests; no camera, MediaPipe or model required."""

import math
from types import SimpleNamespace

import pytest

from finger_count import count_hand_fingers

SIZE = 640  # square frame so rotating normalised coords is a true rotation

KNUCKLES = {5: (0.40, 0.60), 9: (0.50, 0.58), 13: (0.58, 0.60), 17: (0.65, 0.65)}
TIPS = {8: 5, 12: 9, 16: 13, 20: 17}


def make_hand(open_fingers=(8, 12, 16, 20), thumb_open=True):
    """Upright right-hand-ish pose: wrist at the bottom, fingers pointing up the image."""
    pts = {i: (0.5, 0.9) for i in range(21)}
    pts.update(KNUCKLES)
    for tip, mcp in TIPS.items():
        x, y = KNUCKLES[mcp]
        pts[tip] = (x, y - 0.3) if tip in open_fingers else (x, y + 0.15)
    pts[3] = (0.30, 0.65)
    pts[4] = (0.22, 0.60) if thumb_open else (0.38, 0.68)
    return pts


def transform(pts, degrees=0.0, mirror=False, scale=1.0):
    t = math.radians(degrees)
    out = []
    for i in range(21):
        x, y = (pts[i][0] - 0.5) * scale, (pts[i][1] - 0.5) * scale
        if mirror:
            x = -x
        out.append(SimpleNamespace(x=0.5 + x * math.cos(t) - y * math.sin(t), y=0.5 + x * math.sin(t) + y * math.cos(t)))
    return out


@pytest.mark.parametrize("mirror", [False, True], ids=["normal", "mirrored"])
@pytest.mark.parametrize("degrees", range(0, 360, 30), ids=lambda angle: f"{angle}deg")
@pytest.mark.parametrize(("pose", "expected"), [
    pytest.param(make_hand(), 5, id="open-hand"),
    pytest.param(make_hand(open_fingers=(), thumb_open=False), 0, id="fist"),
    pytest.param(make_hand(open_fingers=(8, 12), thumb_open=False), 2, id="peace"),
    pytest.param(make_hand(open_fingers=(), thumb_open=True), 1, id="thumbs-up"),
])
def test_counts_are_rotation_and_mirror_invariant(pose, expected, degrees, mirror):
    assert count_hand_fingers(transform(pose, degrees, mirror), SIZE, SIZE) == expected


@pytest.mark.parametrize("mirror", [False, True], ids=["normal", "mirrored"])
@pytest.mark.parametrize("degrees", [0, 90, 210], ids=lambda angle: f"{angle}deg")
@pytest.mark.parametrize("scale", [0.5, 1.0], ids=["small-hand", "large-hand"])
@pytest.mark.parametrize(("offset", "expected"), [
    pytest.param(-0.02, 0, id="slightly-in"),
    pytest.param(0.02, 0, id="slightly-out"),
    pytest.param(0.08, 1, id="clearly-out"),
])
def test_thumb_near_index_line(offset, expected, scale, degrees, mirror):
    pose = make_hand(open_fingers=())
    dx = pose[5][0] - pose[17][0]  # across-palm axis: pinky to index knuckle
    dy = pose[5][1] - pose[17][1]
    x, y = pose[3]
    # Thumb points up the hand, then shifts sideways by a fraction of palm width.
    pose[4] = (x - 0.4 * dy + offset * dx, y + 0.4 * dx + offset * dy)
    assert count_hand_fingers(transform(pose, degrees, mirror, scale), SIZE, SIZE) == expected


if __name__ == "__main__":
    raise SystemExit(pytest.main([__file__]))
