"""Check both GitHub hero sizes against the portfolio's SVG source."""
from pathlib import Path
from xml.etree import ElementTree as ET
import base64
import re

ROOT = Path(__file__).resolve().parents[2]
SOURCE = ROOT / "tools/portfolio/mobius-reference.svg"


def geometry(root):
    definitions = {item.get("id"): item for item in root.iter() if item.get("id")}
    faces = []
    for face in root.iter():
        if face.get("data-material-face"):
            clip = definitions[face.get("clip-path")[5:-1]]
            faces.append((face.get("data-material-face"), clip[0].get("d"),
                          face[0].get("transform"), face[0][0].get("href")))
    tracks = [(axis.get("data-axis-layer"), sorted(entry.items()))
              for axis in root.iter() if axis.get("data-axis-layer")
              for entry in axis.iter() if entry.tag.endswith("}animate")]
    return faces, tracks, definitions["mb-smooth-outline"][0].get("href")


def main():
    reference = geometry(ET.parse(SOURCE).getroot())
    assert len(reference[0]) == 720 and reference[1]
    for language in ("ko", "en", "ja", "zh", "fr", "es"):
        readme = ROOT / ("README.md" if language == "ko" else f"README.{language}.md")
        for size in ("hero", "hero-mobile"):
            path = Path(f"assets/portfolio/{language}/{size}.svg")
            assert f"{path}?v=5" in readme.read_text()
            markup = (ROOT / path).read_text()
            root = ET.fromstring(markup)
            assert geometry(root) == reference, path
            assert "feDisplacementMap" not in markup and "foreignObject" not in markup
            assert 'translateX(1200px)' in markup and 'belt-advance 5.6s linear infinite' in markup
            assert 'prefers-reduced-motion:reduce' in markup
            assert len(root.findall(".//*[@class='belt-flow']")) == 720
            for texture in ("surface", "edge"):
                strip = root.find(f".//*[@id='mb-{texture}-material']")
                assert (strip.get("x"), strip.get("width"), strip.get("height")) == ("-1200","2400","120")
                raw = base64.b64decode(strip.get("href").split(",")[1])
                assert raw == (ROOT / f"tools/profile/belt/{texture}.png").read_bytes()
            ids = [el.get("id") for el in root.iter() if el.get("id")]
            assert len(set(ids)) == len(ids)
            refs = set(re.findall(r'url\(#([^)]+)\)', markup))
            refs.update(el.get("href")[1:] for el in root.iter() if el.get("href","").startswith("#"))
            assert refs.issubset(set(ids))
    print("PASS: 12 hero images match all 720 projected faces, material layers, masks and axis tracks.")


if __name__ == "__main__":
    main()
