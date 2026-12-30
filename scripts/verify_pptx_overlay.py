#!/usr/bin/env python3
"""Verify reconstructed review PPTX geometry, speaker notes, and overlay boundaries."""

from __future__ import annotations

import argparse
from pathlib import Path
from pptx import Presentation
from pptx.enum.shapes import MSO_SHAPE_TYPE


def main() -> int:
    parser = argparse.ArgumentParser(description="Audit reconstructed review PPTX.")
    parser.add_argument("pptx_path", type=Path, help="Path to the .pptx file.")
    parser.add_argument("--min-overlay-y-pt", type=float, default=518.0, help="Bottom footer bar allowed start y (pt).")
    parser.add_argument("--top-badge-max-y-pt", type=float, default=45.0, help="Allowed bottom y (pt) for top-right star/badge.")
    args = parser.parse_args()

    prs = Presentation(str(args.pptx_path))
    w_pt = prs.slide_width.pt
    h_pt = prs.slide_height.pt

    speaker_notes = 0
    star_slides = 0
    non_full_bleed = []
    suspicious_overlays = []

    for idx, sl in enumerate(prs.slides, 1):
        if sl.has_notes_slide and sl.notes_slide.notes_text_frame.text.strip():
            speaker_notes += 1

        pics = [sh for sh in sl.shapes if sh.shape_type == MSO_SHAPE_TYPE.PICTURE]
        if pics:
            p0 = pics[0]
            if (
                abs(p0.left.pt) > 1.0
                or abs(p0.top.pt) > 1.0
                or abs(p0.width.pt - w_pt) > 1.5
                or abs(p0.height.pt - h_pt) > 1.5
            ):
                non_full_bleed.append(idx)

        has_star = False
        for sh in sl.shapes:
            if sh.shape_type == MSO_SHAPE_TYPE.AUTO_SHAPE:
                try:
                    if "STAR" in str(sh.auto_shape_type):
                        has_star = True
                        continue
                except ValueError:
                    pass
            if sh.shape_type == MSO_SHAPE_TYPE.PICTURE:
                continue
            top = sh.top.pt
            bottom = sh.top.pt + sh.height.pt
            if bottom > args.top_badge_max_y_pt and top < args.min_overlay_y_pt:
                # Ignore slide 2 (dedicated global exam-rules slide)
                if idx != 2:
                    suspicious_overlays.append((idx, round(top, 1), round(bottom, 1)))
        if has_star:
            star_slides += 1

    print(f"PPTX: {args.pptx_path}")
    print(f"Slides: {len(prs.slides)} | Size: {w_pt:.1f} x {h_pt:.1f} pt")
    print(f"Slides with star badge: {star_slides}")
    print(f"Non-empty speaker notes: {speaker_notes}")
    print(f"Non-full-bleed slides: {len(non_full_bleed)} {non_full_bleed[:10]}")
    print(f"Overlays inside body zone (slide != 2): {len(suspicious_overlays)} {suspicious_overlays[:10]}")

    return 1 if (speaker_notes or non_full_bleed or suspicious_overlays) else 0


if __name__ == "__main__":
    raise SystemExit(main())
