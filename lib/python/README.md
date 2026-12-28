# alphaSkia

Draw shapes, text and images from Python and save them as PNG. alphaSkia is a small binding for the
[Skia](https://skia.org/) graphics library with an API similar to the canvas of web browsers. It was made for
[alphaTab](https://github.com/CoderLine/alphaTab), which renders music notation and guitar tablature with it, and it is
also available for [.NET, Java and Node.js](https://github.com/CoderLine/alphaSkia).

**This is an early pre-release.** Names and behaviour can still change.

```
pip install --pre alphaskia
```

## Example

```python
from pathlib import Path

from alphaskia import AlphaSkiaCanvas, AlphaSkiaTextAlign, AlphaSkiaTextStyle

with AlphaSkiaCanvas() as canvas, AlphaSkiaTextStyle(["Noto Sans", "Arial"], weight=700) as style:
    canvas.begin_render(320, 120)

    canvas.color = AlphaSkiaCanvas.rgba_to_color(66, 135, 245)
    canvas.fill_rect(0, 0, 320, 120)

    canvas.color = AlphaSkiaCanvas.rgba_to_color(255, 255, 255)
    canvas.fill_text("Hello 🎸", style, 32, 160, 60, AlphaSkiaTextAlign.CENTER)

    with canvas.measure_text("Hello 🎸", style, 32) as metrics:
        canvas.fill_rect(160 - metrics.width / 2, 72, metrics.width, 3)

    with canvas.end_render() as image:
        Path("hello.png").write_bytes(image.to_png())
```

- **Own fonts:** `AlphaSkiaTypeface.register(Path("MyFont.otf").read_bytes())` makes the font available by its family
  name in every text style.
- **Same text on every system:** call `AlphaSkiaCanvas.switch_to_freetype_fonts()` once at the start, and then
  register the fonts you use.
- **Images:** `AlphaSkiaImage.decode(data)` reads a PNG and `canvas.draw_image(...)` draws it. `read_pixels()` returns
  the raw pixels for other libraries.
- **Releasing memory:** all objects hold native memory. A `with` block or `close()` releases it at once, otherwise it is
  released together with the Python object.

## System requirements

Python 3.11 or newer. There are no Python dependencies.

| System | Architectures | Needs |
|---|---|---|
| Windows | x64, x86, ARM64 | |
| macOS | Apple silicon, Intel | macOS 11 |
| Linux | x64, x86, ARM64, ARMv7 | glibc 2.38 and fontconfig (`libfontconfig.so.1`) |

glibc 2.38 means for example Ubuntu 24.04, Debian 13 or Fedora 39. On older systems, and on Alpine Linux, pip finds no
matching version. Desktop systems have fontconfig already; in a container install `libfontconfig1` (Debian, Ubuntu) or
`fontconfig` (Fedora).

## License

alphaSkia is licensed under the BSD 3-Clause License. The wheels contain Skia and further libraries, whose licenses are
in `THIRD-PARTY-NOTICES.txt`. Portions of this software are copyright © 2026 The FreeType Project
(https://freetype.org). All rights reserved.
