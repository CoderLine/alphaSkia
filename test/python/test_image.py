import struct
from collections.abc import Iterator

import pytest
from alphaskia import AlphaSkiaCanvas, AlphaSkiaImage, AlphaSkiaImageFormats, limits

PIXELS = bytes([10, 20, 30, 255] * 6)


@pytest.fixture
def image() -> Iterator[AlphaSkiaImage]:
    with AlphaSkiaImage.from_pixels(3, 2, PIXELS) as image:
        yield image


def test_png(image: AlphaSkiaImage) -> None:
    png = image.to_png()
    assert png.startswith(b"\x89PNG")
    with AlphaSkiaImage.decode(bytearray(png)) as decoded:
        assert (decoded.width, decoded.height) == (3, 2)
        assert decoded.read_pixels() == PIXELS


def test_pixels_are_copied() -> None:
    pixels = bytearray(PIXELS)
    with AlphaSkiaImage.from_pixels(3, 2, pixels) as image:
        pixels[:] = bytes(len(pixels))
        assert image.read_pixels() == PIXELS


def test_read_pixels_into(image: AlphaSkiaImage) -> None:
    target = bytearray(2 * 16)
    image.read_pixels_into(target, 16)
    assert target == (PIXELS[:12] + bytes(4)) * 2

    with pytest.raises(ValueError):
        image.read_pixels_into(bytearray(23))
    with pytest.raises(ValueError):
        image.read_pixels_into(bytearray(100), 11)
    with pytest.raises(TypeError):
        image.read_pixels_into(bytes(24))


def test_rejected_images() -> None:
    for size in ((1000, 1000), (-1, 1), (0, 0), (2**32 + 3, 2)):
        with pytest.raises(ValueError):
            AlphaSkiaImage.from_pixels(*size, PIXELS)
    for data in (b"", b"no image"):
        with pytest.raises(ValueError):
            AlphaSkiaImage.decode(data)


def test_rejected_render_sizes(canvas: AlphaSkiaCanvas) -> None:
    for arguments in ((10, 10, 0), (10, 10, float("nan")), (2**32 + 5, 10), (2**31 - 1, 10)):
        with pytest.raises(ValueError):
            canvas.begin_render(*arguments)
    with pytest.raises(TypeError):
        canvas.begin_render(10.5, 10)
    with pytest.raises(RuntimeError):
        canvas.end_render()


def test_limits(canvas: AlphaSkiaCanvas) -> None:
    assert limits.max_image_dimension == 32767
    assert limits.image_formats == AlphaSkiaImageFormats.PNG
    with pytest.raises(ValueError):
        limits.max_font_size = -1
    with pytest.raises(AttributeError):
        limits.unknown = 1

    limits.max_image_dimension = 100
    try:
        with pytest.raises(ValueError):
            canvas.begin_render(200, 10)
    finally:
        limits.max_image_dimension = 32767

    header = struct.pack("<2sIHHIIiiHHIIiiII", b"BM", 58, 0, 0, 54, 40, 1, 1, 1, 24, 0, 4, 0, 0, 0, 0)
    bmp = header + b"\x01\x02\x03\x00"
    with pytest.raises(ValueError):
        AlphaSkiaImage.decode(bmp)
    limits.image_formats = AlphaSkiaImageFormats.PNG | AlphaSkiaImageFormats.BMP
    try:
        assert AlphaSkiaImage.decode(bmp).width == 1
    finally:
        limits.image_formats = AlphaSkiaImageFormats.PNG
