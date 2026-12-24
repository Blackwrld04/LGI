import argparse
import hashlib
import io
import json
import pathlib
import statistics

from PIL import Image, ImageCms, __version__ as pillow_version


def median_patch(image, box):
    x0, y0, x1, y1 = box
    pixels = [image.getpixel((x, y)) for y in range(y0, y1) for x in range(x0, x1)]
    return [round(statistics.median(pixel[channel] for pixel in pixels)) for channel in range(3)]


def foreground_box(image, box, threshold=150):
    x0, y0, x1, y1 = box
    points = [(x, y) for y in range(y0, y1) for x in range(x0, x1) if min(image.getpixel((x, y))) > threshold]
    return [min(x for x, y in points), min(y for x, y in points), max(x for x, y in points) + 1, max(y for x, y in points) + 1]


def analyze(directory):
    log = json.loads((directory / "capture-log.json").read_text())
    captures = []
    for entry in log:
        path = directory / entry["image"]
        with Image.open(path) as image:
            icc = image.info.get("icc_profile")
            captures.append({"id": entry["id"], "file": path.name, "format": image.format, "size_pixels": list(image.size), "sha256": hashlib.sha256(path.read_bytes()).hexdigest(), "icc_description": ImageCms.getProfileDescription(ImageCms.ImageCmsProfile(io.BytesIO(icc))).strip() if icc else None, "embedded_dpi": list(image.info.get("dpi", []))})
    boxes = {"content_background": [650, 790, 750, 810], "group_surface": [650, 190, 750, 210], "sidebar_background": [250, 1380, 350, 1420], "unfilled_slider_track": [1190, 721, 1220, 727]}
    colors = []
    for name in ("appearance-dark-clear", "appearance-light-clear"):
        with Image.open(directory / (name + ".jpg")) as image:
            profile = ImageCms.ImageCmsProfile(io.BytesIO(image.info["icc_profile"]))
            srgb = ImageCms.profileToProfile(image, profile, ImageCms.createProfile("sRGB"), outputMode="RGB")
            for role, box in boxes.items():
                colors.append({"capture": name, "role": role, "box_xyxy_pixels": box, "median_encoded_rgb": median_patch(image, box), "median_srgb": median_patch(srgb, box)})
    with Image.open(directory / "calculator-dark-rest.jpg") as image:
        glyphs = [{"capture": "calculator-dark-rest", "label": label, "search_box_xyxy_pixels": box, "threshold_all_rgb_channels_greater_than": 150, "ink_box_xyxy_pixels": foreground_box(image, box)} for label, box in (("key_7", [48, 389, 89, 457]), ("result_0", [390, 178, 444, 245]))]
    geometry = [
        {"capture": "appearance-dark-clear", "element": "sidebar_divider", "bounds_xyxy_pixels": [454, 0, 457, 2112]},
        {"capture": "appearance-dark-clear", "element": "back_forward_capsule", "bounds_xyxy_pixels": [472, 16, 618, 88]},
        {"capture": "appearance-dark-clear", "element": "search_field", "bounds_xyxy_pixels": [20, 122, 436, 178]},
        {"capture": "appearance-dark-clear", "element": "appearance_group", "bounds_xyxy_pixels": [496, 128, 1432, 766]},
        {"capture": "appearance-dark-clear", "element": "material_preview_viewport", "bounds_xyxy_pixels": [876, 322, 1412, 682]},
        {"capture": "appearance-dark-clear", "element": "material_preview_share_more_capsule", "bounds_xyxy_pixels": [892, 338, 1039, 410]},
        {"capture": "appearance-dark-clear", "element": "material_preview_copy_circle", "bounds_xyxy_pixels": [1053, 338, 1127, 410]},
        {"capture": "appearance-dark-clear", "element": "material_preview_search_capsule", "bounds_xyxy_pixels": [1141, 338, 1396, 410]},
        {"capture": "accessibility-transparency-off", "element": "reduce_transparency_switch", "bounds_xyxy_pixels": [1340, 374, 1412, 406]},
        {"capture": "calculator-dark-rest", "element": "first_key_visual_circle", "bounds_xyxy_pixels": [20, 266, 116, 362]},
        {"capture": "calculator-dark-rest", "element": "second_key_visual_circle", "bounds_xyxy_pixels": [128, 266, 224, 362]},
    ]
    for item in geometry:
        x0, y0, x1, y1 = item["bounds_xyxy_pixels"]
        item["size_pixels"] = [x1 - x0, y1 - y0]
        item["method"] = "manual raster boundary estimate"
        item["edge_uncertainty_pixels"] = 2
    return {"schema_version": 1, "instrument": {"name": "Pillow", "version": pillow_version}, "coordinate_system": "decoded image pixels; origin upper left; boxes use exclusive right/bottom", "image_integrity": "original capture bytes retained without resampling, cropping or re-encoding", "limits": ["Embedded 72 DPI is file metadata, not physical display DPI.", "Manual geometry estimates do not establish hit areas or exact layout constants.", "Encoded colors depend on the embedded Display profile; sRGB values are separately color-managed with Pillow ImageCms.", "Captured pointer/halo pixels may belong to capture tooling and are excluded from style conclusions.", "Glyph ink bounds are raster measurements, not font point sizes or font-weight identification.", "Accessibility excerpts may be diffs or unchanged-state responses; scenario context is recorded separately."], "captures": captures, "color_patches": colors, "geometry_estimates": geometry, "glyph_ink_measurements": glyphs}


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("directory", type=pathlib.Path)
    args = parser.parse_args()
    result = analyze(args.directory)
    (args.directory / "measurements.json").write_text(json.dumps(result, indent=2) + "\n")
    print("Measured", len(result["captures"]), "captures")


if __name__ == "__main__":
    main()
