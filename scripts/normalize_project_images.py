#!/usr/bin/env python3
"""Resize project WebP images to 640px wide without changing their aspect ratio."""

from pathlib import Path

from PIL import Image, ImageOps

IMAGE_ROOT = Path("assets/images")
TARGET_WIDTH = 640
WEBP_QUALITY = 82


def normalize_image(path: Path) -> bool:
    with Image.open(path) as original:
        original = ImageOps.exif_transpose(original)
        width, height = original.size

        if width >= TARGET_WIDTH:
            return False

        target_height = max(1, round(height * TARGET_WIDTH / width))
        resized = original.resize(
            (TARGET_WIDTH, target_height),
            resample=Image.Resampling.LANCZOS,
        )

        # WebP supports RGB and RGBA. Keep transparency where present.
        if resized.mode not in ("RGB", "RGBA"):
            resized = resized.convert(
                "RGBA" if "A" in resized.getbands() else "RGB"
            )

        save_options = {
            "format": "WEBP",
            "quality": WEBP_QUALITY,
            "method": 6,
        }
        icc_profile = original.info.get("icc_profile")
        if icc_profile:
            save_options["icc_profile"] = icc_profile

        resized.save(path, **save_options)
        print(
            f"{path}: {width}x{height} -> "
            f"{TARGET_WIDTH}x{target_height}"
        )
        return True


def main() -> None:
    if not IMAGE_ROOT.exists():
        raise SystemExit(f"Image directory not found: {IMAGE_ROOT}")

    changed = 0
    for image_path in sorted(IMAGE_ROOT.rglob("*.webp")):
        if normalize_image(image_path):
            changed += 1

    print(f"Normalized {changed} WebP image(s).")


if __name__ == "__main__":
    main()
