import sys
from collections.abc import Iterator
from pathlib import Path

import alphatab_render_calls
import pytest
from alphaskia import AlphaSkiaCanvas, AlphaSkiaImage
from conftest import TEST_DATA
from pixel_match import match

OUTPUT = Path(__file__).parents[1] / "test-outputs" / "python"
SYSTEM = {"win32": "win", "darwin": "macos"}.get(sys.platform, "linux")


@pytest.fixture(params=[SYSTEM, "freetype"])
def reference(request: pytest.FixtureRequest) -> Iterator[str]:
    if request.param == "freetype":
        AlphaSkiaCanvas.switch_to_freetype_fonts()
    yield request.param
    AlphaSkiaCanvas.switch_to_operating_system_fonts()


def test_music_sheet(reference: str) -> None:
    with AlphaSkiaCanvas() as full_canvas, AlphaSkiaCanvas() as part_canvas:
        full_canvas.begin_render(alphatab_render_calls.total_width, alphatab_render_calls.total_height)
        for draw, bounds in alphatab_render_calls.parts:
            with draw(part_canvas) as part:
                full_canvas.draw_image(part, *bounds)
        actual = full_canvas.end_render()

    OUTPUT.mkdir(parents=True, exist_ok=True)
    (OUTPUT / f"{reference}.png").write_bytes(actual.to_png())

    expected = AlphaSkiaImage.decode((TEST_DATA / "reference" / f"{reference}.png").read_bytes())
    assert (actual.width, actual.height) == (expected.width, expected.height)

    difference, diff_pixels = match(actual.read_pixels(), expected.read_pixels(), actual.width, actual.height)
    if difference >= 1:
        diff_image = AlphaSkiaImage.from_pixels(actual.width, actual.height, diff_pixels)
        (OUTPUT / f"{reference}.diff.png").write_bytes(diff_image.to_png())
    assert difference < 1


def test_drawing_continues_after_end_render(canvas: AlphaSkiaCanvas) -> None:
    canvas.fill_rect(0, 0, 10, 10)
    canvas.begin_path()
    for x, y in ((0, 0), (5, 0), (5, 5), (0, 5)):
        canvas.line_to(x, y)

    canvas.begin_render(10, 10)
    empty = canvas.end_render().read_pixels()
    assert not any(empty)

    canvas.fill()
    with_path = canvas.end_render().read_pixels()
    assert any(with_path)

    canvas.fill_rect(5, 5, 5, 5)
    assert canvas.end_render().read_pixels() not in (empty, with_path)


def test_color_range(canvas: AlphaSkiaCanvas) -> None:
    canvas.color = 0xFFFFFFFF
    for color in (-1, 2**32, 2**40 + 5):
        with pytest.raises(ValueError):
            canvas.color = color
    assert canvas.color == 0xFFFFFFFF


def test_shapes(canvas: AlphaSkiaCanvas) -> None:
    def pixel(image: AlphaSkiaImage, x: int, y: int) -> bytes:
        start = (y * image.width + x) * 4
        return image.read_pixels()[start : start + 4]

    red = AlphaSkiaCanvas.rgba_to_color(255, 0, 0)
    canvas.color = red
    canvas.line_width = 4
    assert canvas.color == red == 0xFFFF0000
    assert canvas.line_width == 4

    canvas.begin_render(100, 100, 2)
    canvas.fill_rect(0, 0, 10, 10)
    canvas.stroke_rect(20, 20, 20, 20)
    canvas.fill_circle(70, 20, 10)
    canvas.stroke_circle(70, 60, 10)
    canvas.begin_path()
    canvas.move_to(10, 60)
    canvas.line_to(30, 60)
    canvas.quadratic_curve_to(40, 70, 30, 80)
    canvas.bezier_curve_to(25, 90, 15, 90, 10, 80)
    canvas.close_path()
    canvas.fill()
    canvas.begin_rotate(90, 90, 45)
    canvas.fill_rect(-2, -2, 4, 4)
    canvas.end_rotate()

    with canvas.end_render() as image:
        assert (image.width, image.height) == (200, 200)
        color = pixel(image, 10, 10)
        assert color == (b"\xff\0\0\xff" if AlphaSkiaCanvas.color_type().name == "RGBA888" else b"\0\0\xff\xff")
        for x, y in [(40, 60), (140, 40), (120, 120), (40, 140), (180, 180)]:
            assert pixel(image, x, y) == color, (x, y)
        for x, y in [(30, 30), (60, 60), (140, 120), (199, 0)]:
            assert pixel(image, x, y) == b"\0\0\0\0", (x, y)
