# HEX4D415A Motion Math

Dependency-free numeric primitives extracted from the HEX4D415A local editorial motion workflow. Provides easing, time progress, fixed-frame perspective projection, cubic Bezier interpolation and basic caption line wrapping. No rendering, GPU access, SVG/HTML generation, model weights or external calls.

## Usage (Python 3.12+)

Clone this repository or download the release source. From its directory:

```python
from motion_math import ease, progress, project, bezier, caption_lines

print(ease(0.5, "cinematic"))
print(progress(1, 0, 2))
print(project(800, 960, 500))
print(bezier([(0,0), (0,100), (100,100), (100,0)], 0.5))
print(caption_lines("A simple caption", 12, 2))
```

Run tests: `python -m unittest -v`.

## Scope and limitations

Projection uses the original 1080 x 1920 frame center (540, 960); it is not a full 3D camera. Numeric inputs must be finite and in [-1e12, 1e12]. Easing is clamped to [0,1]. Caption wrapping counts Python code points, not glyph widths; it does not perform RTL shaping, typography, timing, accessibility validation or final-frame QA. Output text is not sanitized for markup. The API does not render or encode videos.

## License

Apache-2.0. See LICENSE and NOTICE. No brand endorsement rights.

## Commercial roadmap

Local AI Media Engine: planned USD 249 per workstation, perpetual license for a specified major version. The full commercial engine is not released or available for purchase. This module is free.
## 0.2.0-beta.1: sample_keyframes interpolates scalar values between strictly increasing time anchors, with bounded numeric validation and endpoint clamping. No renderer or audio timing inference.
