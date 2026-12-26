# Computer vision lab audit plan, December 2026

Audited at `614b7ee` on `main` (2026-12-16). **Approved so far: this plan on its own branch. Nothing else.** PRs, merges and installs need Joshua's yes.

Two small, tidy projects with nothing to delete. The hand-gesture test passes. The image-suite tests weren't run, because OpenCV wasn't installed.

| # | Item | Win | Risk | Status |
|---|---|---|---|---|
| 1 | One test per hand pose | A failure names the pose | Low | Not started |
| 2 | Steadier thumb detection | Fewer flickering counts in a demo | Low | Not started |
| 3 | Light CI | Catches breaks in about a minute, estimate | Low | Not started |

## 1. One test per pose

Split the loop in `hand-gestures/test_finger_count.py` with `pytest.mark.parametrize`, over pose, rotation and mirror. Keep every case it covers now.

## 2. Steadier thumb

The thumb check in `finger_count.py` only looks at a sign, so it flips when the thumb lies along the index finger.

1. Add failing tests first: a thumb just either side of the line, at several rotations, mirrored too.
2. Require a margin, scaled to palm width, before the thumb counts as out.
3. If it still flickers on camera, hold the last answer for a few frames in `hand_tracker.py`. Keep `finger_count.py` free of memory between frames, so it stays easy to test.

**Validate:** all old poses still pass, then a one-minute webcam check with the thumb near the index finger, counting flips before and after.

## 3. Light CI

One job that installs `pytest`, `numpy` and `opencv-python-headless`, and runs both test files. First confirm that `cv_suite.py` needs nothing from the contrib package and that its tests open no window. MediaPipe isn't needed. Pin actions by SHA and use a read-only token.

**Rollback for all three:** revert. Keep each project's own licence and requirements file.

## Handoff log

- 2026-12-26: Audited, plan written, nothing changed. Next: item 1, then run the image-suite tests on Joshua's PC.
