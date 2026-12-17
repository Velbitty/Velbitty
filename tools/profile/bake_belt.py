"""Bake the two portfolio material strips and lighting. Requires NumPy, Pillow and FFmpeg with librsvg.

The normal README build uses the checked-in PNGs and the Python standard library.
Run this script again when the source mesh changes. No browser scripting is used.
"""
import base64
import io
import hashlib
import json
import subprocess
import tempfile
from pathlib import Path
from xml.etree import ElementTree as ET

import numpy as np
from PIL import Image

ROOT = Path(__file__).resolve().parents[2]
MODEL = ROOT / "tools/portfolio/mobius-reference.svg"
OUTPUT = Path(__file__).with_name("belt")
SVG = "{http://www.w3.org/2000/svg}"


def source_image(element):
    payload = element.get("href").split(",", 1)[1]
    return Image.open(io.BytesIO(base64.b64decode(payload))).convert("RGBA")


def bake_light(solid, definitions):
    layer = next(e for e in solid if e.get("data-continuous-lighting"))
    image = np.array(source_image(layer), dtype=np.float32)
    matrix_id = layer.get("filter")[5:-1]
    coefficients = np.fromstring(definitions[matrix_id][0].get("values"), sep=" ").reshape(4, 5)
    rgb = image[..., :3] @ coefficients[:3, :3].T + coefficients[:3, 4] * 255
    image[..., :3] = rgb
    image[..., 3] *= float(layer.get("opacity"))
    return Image.fromarray(np.rint(image).clip(0, 255).astype(np.uint8))


def raster_material(markup, bounds, target):
    # Only the optional asset-baking step needs FFmpeg's librsvg decoder.
    x, y, width, height = bounds
    source = (f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" '
              f'viewBox="{x} {y} {width} {height}">{markup}</svg>')
    with tempfile.TemporaryDirectory() as directory:
        svg = Path(directory) / "decoration.svg"
        svg.write_text(source)
        rendered = Path(directory) / "decoration.png"
        subprocess.run(
            ["ffmpeg", "-hide_banner", "-loglevel", "error", "-y", "-i", str(svg),
             "-frames:v", "1", "-threads", "1", "-pix_fmt", "rgba", str(rendered)],
            check=True,
        )
        rendered.replace(target)


def bake_materials(definitions):
    """Rasterize at the same 1200 × 120 resolution as createBeltRenderer.

    Join two tiles before projection to avoid a hairline at the wrap. The
    live page clips the translated strip to [-1200,1200] × [0,120] per face.
    """
    from portfolio import xml
    gradients = "".join(xml(definitions[key]) for key in ("belt-pearl", "belt-edge", "belt-satin"))
    for name in ("surface", "edge"):
        motif = xml(definitions[f"mb-{name}-motif"])
        markup = f"<defs>{gradients}</defs>{motif}"
        with tempfile.TemporaryDirectory() as directory:
            tile = Path(directory) / "tile.png"
            raster_material(markup, (0, 0, 1200, 120), tile)
            with Image.open(tile) as image:
                assert image.size == (1200, 120) and image.getextrema()[3] == (255, 255)
                strip = Image.new("RGB", (2400, 120))
                for x in (0, 1200):
                    strip.paste(image, (x, 0))
                strip.save(OUTPUT / (name + ".png"), optimize=True)


def main():
    model = ET.parse(MODEL).getroot()
    definitions = {e.get("id"): e for e in model.find(SVG + "defs")}
    solid = next(e for e in model.iter() if e.get("class") == "mobius-solid")
    OUTPUT.mkdir(exist_ok=True)
    bake_materials(definitions)
    bake_light(solid, definitions).save(OUTPUT / "lighting.png", optimize=True)
    layout = {
        "model_sha256": hashlib.sha256(MODEL.read_bytes()).hexdigest(),
        "strips": {name: hashlib.sha256((OUTPUT / name).read_bytes()).hexdigest()
                   for name in ("surface.png", "edge.png", "lighting.png")},
    }
    (OUTPUT / "layout.json").write_text(json.dumps(layout, indent=2) + "\n")


if __name__ == "__main__":
    main()
