"""
Based on https://github.com/mapbox/pixelmatch
ISC License
Copyright (c) 2019, Mapbox

Permission to use, copy, modify, and/or distribute this software for any purpose
with or without fee is hereby granted, provided that the above copyright notice
and this permission notice appear in all copies.

THE SOFTWARE IS PROVIDED "AS IS" AND THE AUTHOR DISCLAIMS ALL WARRANTIES WITH
REGARD TO THIS SOFTWARE INCLUDING ALL IMPLIED WARRANTIES OF MERCHANTABILITY AND
FITNESS. IN NO EVENT SHALL THE AUTHOR BE LIABLE FOR ANY SPECIAL, DIRECT,
INDIRECT, OR CONSEQUENTIAL DAMAGES OR ANY DAMAGES WHATSOEVER RESULTING FROM LOSS
OF USE, DATA OR PROFITS, WHETHER IN AN ACTION OF CONTRACT, NEGLIGENCE OR OTHER
TORTIOUS ACTION, ARISING OUT OF OR IN CONNECTION WITH THE USE OR PERFORMANCE OF
THIS SOFTWARE.
"""

from collections.abc import Iterator

THRESHOLD = 0.3


def _color_delta(img1: bytes, img2: bytes, k: int, m: int, y_only: bool = False) -> float:
    pixel1, pixel2 = img1[k : k + 4], img2[m : m + 4]
    if pixel1 == pixel2:
        return 0

    # blend semi-transparent colors with white
    r1, g1, b1 = (255 + (c - 255) * pixel1[3] / 255 for c in pixel1[:3])
    r2, g2, b2 = (255 + (c - 255) * pixel2[3] / 255 for c in pixel2[:3])
    r, g, b = r1 - r2, g1 - g2, b1 - b2

    y = r * 0.29889531 + g * 0.58662247 + b * 0.11448223
    if y_only:
        return y
    i = r * 0.59597799 - g * 0.2741761 - b * 0.32180189
    q = r * 0.21147017 - g * 0.52261711 + b * 0.31114694
    return 0.5053 * y * y + 0.299 * i * i + 0.1957 * q * q


def _neighbours(x1: int, y1: int, width: int, height: int) -> Iterator[tuple[int, int]]:
    for x in range(max(x1 - 1, 0), min(x1 + 1, width - 1) + 1):
        for y in range(max(y1 - 1, 0), min(y1 + 1, height - 1) + 1):
            if x != x1 or y != y1:
                yield x, y


def _is_border(x: int, y: int, width: int, height: int) -> bool:
    return x in (0, width - 1) or y in (0, height - 1)


def _has_many_siblings(img: bytes, x1: int, y1: int, width: int, height: int) -> bool:
    """Checks if a pixel has 3+ adjacent pixels of the same color."""
    pos = (y1 * width + x1) * 4
    equal = sum(
        img[pos : pos + 4] == img[(y * width + x) * 4 : (y * width + x) * 4 + 4]
        for x, y in _neighbours(x1, y1, width, height)
    )
    return equal + _is_border(x1, y1, width, height) > 2


def _antialiased(img: bytes, x1: int, y1: int, width: int, height: int, img2: bytes) -> bool:
    """Checks if a pixel is likely a part of anti-aliasing.

    Based on "Anti-aliased Pixel and Intensity Slope Detector" paper by V. Vysniauskas, 2009
    """
    pos = (y1 * width + x1) * 4
    deltas = [
        (_color_delta(img, img, pos, (y * width + x) * 4, True), (x, y)) for x, y in _neighbours(x1, y1, width, height)
    ]
    if sum(delta == 0 for delta, _ in deltas) + _is_border(x1, y1, width, height) > 2:
        return False

    darkest, darkest_position = min(deltas, key=lambda d: d[0])
    brightest, brightest_position = max(deltas, key=lambda d: d[0])
    if darkest >= 0 or brightest <= 0:
        return False

    return any(
        all(_has_many_siblings(i, *position, width, height) for i in (img, img2))
        for position in (darkest_position, brightest_position)
    )


def match(img1: bytes, img2: bytes, width: int, height: int) -> tuple[float, bytes]:
    """Returns the difference in percent of the visible pixels, and an image with the different pixels in red."""
    assert len(img1) == len(img2) == width * height * 4
    diff = bytearray(len(img1))
    different = 0
    visible = 0
    # 35215 is the maximum possible value for the YIQ difference metric
    max_delta = 35215 * THRESHOLD * THRESHOLD
    pixels1, pixels2 = memoryview(img1).cast("I"), memoryview(img2).cast("I")
    for index, (pixel1, pixel2) in enumerate(zip(pixels1, pixels2)):
        visible += img1[index * 4 + 3] != 0
        if pixel1 == pixel2 or _color_delta(img1, img2, index * 4, index * 4) <= max_delta:
            continue
        y, x = divmod(index, width)
        if not (_antialiased(img1, x, y, width, height, img2) or _antialiased(img2, x, y, width, height, img1)):
            diff[index * 4 : index * 4 + 4] = b"\xff\x00\x00\xff"
            different += 1
    return different / visible * 100, bytes(diff)
