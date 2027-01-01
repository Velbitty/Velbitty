# Interactive portfolio and GitHub profile

The self-contained website is served at `https://yeony.app/portfolio/`.
The root `index.html`, domain, and existing PWA implementation remain unchanged.
This is the public GitHub copy of the approved photographic motion edition.

From this directory, run `node build.mjs && node check.mjs`, then copy
`dist/index.html` to `../../portfolio/index.html`. No package installation or
external runtime dependency is needed. The output contains the CSS, JavaScript,
six languages, two photographs, and the exact 720-face Möbius model.

From the repository root, run `python3 tools/profile/portfolio.py` to regenerate
the six READMEs and the SVGs in `assets/portfolio/`. After the language selector,
each profile shows Liberal Suite, its two launch links, and the `/use/` sampler.
Creative Suite and its six launch links and `/play/` sampler follow.

The Liberal Suite artwork uses the original `assets/mytyl.webp` and the
`yacktail/pro-icon.svg` and `pansamurai/pro-icon.svg` files from Liberal-Suite.
The copies are in `tools/profile/suite-assets/` as `mytyl.webp`, `yacktail.svg`,
and `pansamurai.svg`. Keep both Pro marks visible. The full `use/desk.webp`
photograph is stored as `tools/portfolio/assets/use-profile.webp`.
The sampler headlines use a few additional Noto Sans CJK Bold outlines in
`tools/profile/use-glyphs.json` under the license in `tools/profile/FONT-LICENSES-CJK.txt`.
Run the profile build after changing those originals or the localized copy.

Creative Suite tiles alternate between the Pro and Reference artwork.
Reduced motion shows the completed drawings and the Pro icons.

The **Sync yeony.app profile artwork** workflow checks for changes every five
minutes and also supports manual runs. `python3 tools/profile/sync_suite.py`
uses the latest successful Creative-Suite Pages revision for the entire set.
It reads the header image and icon filenames from the deployed index, validates
all 13 originals, rebuilds the eight SVGs and updates their content-based version
strings in the six READMEs. An unchanged set produces no commit. If a download
or validation fails, the published profile stays intact. For a local check, run
`python3 tools/profile/sync_suite.py --from-dir /path/to/Creative-Suite`.

The existing `python3 tools/profile/build.py` command also selects this edition;
`--legacy` reproduces the previous profile. Locale principles remain in
`tools/profile/locales/`, while short copy, photos and interactive source are here.

GitHub sanitizes page JavaScript and inline styling in Markdown. The profile
therefore uses declarative SVG/CSS previews. Each project image opens the matching
interactive card, with the selected locale and an anchor. Source repository links
remain in the expandable project table. MacGuard is categorized as security.
The 20 original principles reuse the two-column and mobile cards in
`assets/aurora/` with two expandable explanations in each language.

SVG images are self-contained: embedded JPEG photo derivatives, outlined glyphs
from the existing licensed subsets, and system font fallbacks for newly used
characters. Font notices stay in `tools/profile/FONT-LICENSES*.txt`. Photos are
conceptual examples, not real application processing results. Image provenance
is documented in `assets/README.md`. The original WebP photos remain embedded
at full quality in the interactive HTML.

The GitHub hero uses the same 720 projected faces as the interactive
portfolio. Each original clip, affine matrix and depth layer comes directly
from `mobius-reference.svg`. Two 1200 × 120 material tiles are repeated once
and translated along the local X axis in a 5.6 s loop. The axis markers use
the original 9 s SVG tracks and depth changes. The lighting matrix and opacity
are applied once during baking. Reduced motion shows the resting state.
The live portfolio retains its own 120 Hz logical timeline and drag controls.

After changing a motif or the source model, run
`python3 tools/profile/bake_belt.py` (NumPy, Pillow and FFmpeg with librsvg).
The regular build uses the checked-in strips and lighting. Run
`python3 tools/profile/portfolio.py` followed by `python3 tools/profile/check_belt.py`
from the repository root to rebuild and verify both layouts in all six languages.

Profile image captions describe opening the live demonstration, rather than
implying that a README image is a working slider. The live page retains the
2px/3px/2px vertical comparison controls, four alternating chevrons offset 7px,
keyboard controls, card press/release/off effects, no audio autoplay, motion
pause, and reduced-motion handling.

The developer statement and post-development test results live in `editorial-copy.json`. Results are keyed by project ID. Keep each figure with its sample, unit and comparison conditions when translating.
