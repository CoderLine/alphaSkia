import math

import pytest
from alphaskia import (
    AlphaSkiaCanvas,
    AlphaSkiaTextAlign,
    AlphaSkiaTextBaseline,
    AlphaSkiaTextMetrics,
    AlphaSkiaTextStyle,
    AlphaSkiaTypeface,
    limits,
)
from conftest import TEST_DATA

CLEF = "\U0001d11e"


def width(canvas: AlphaSkiaCanvas, text: str, style: AlphaSkiaTextStyle, size: float = 20) -> float:
    with canvas.measure_text(text, style, size) as metrics:
        return metrics.width


def test_measure(canvas: AlphaSkiaCanvas, style: AlphaSkiaTextStyle) -> None:
    assert width(canvas, "", style) == 0
    assert width(canvas, "Hello", style, 40) == pytest.approx(2 * width(canvas, "Hello", style, 20), rel=0.01)

    metrics = canvas.measure_text("Hg", style, 20, AlphaSkiaTextAlign.CENTER, AlphaSkiaTextBaseline.TOP)
    values = {
        name: getattr(metrics, name) for name, member in vars(AlphaSkiaTextMetrics).items() if type(member) is property
    }
    assert len(values) == 12
    assert all(math.isfinite(value) for value in values.values())
    assert metrics.actual_bounding_box_left == pytest.approx(metrics.width / 2, abs=2)
    assert metrics.actual_bounding_box_descent > metrics.actual_bounding_box_ascent


def test_characters_outside_of_the_basic_plane(canvas: AlphaSkiaCanvas, style: AlphaSkiaTextStyle) -> None:
    clef = width(canvas, CLEF, style)
    assert clef > 0
    assert width(canvas, "\ud834\udd1e", style) == clef
    assert width(canvas, f"a{CLEF}\U0001f3b8b", style) == pytest.approx(
        sum(width(canvas, part, style) for part in ("a", CLEF, "\U0001f3b8", "b")), abs=0.1
    )


def test_unusual_characters(canvas: AlphaSkiaCanvas, style: AlphaSkiaTextStyle) -> None:
    assert width(canvas, "a\ud834", style) > width(canvas, "a", style)
    assert width(canvas, "a\0b", style) > width(canvas, "a", style)


def test_text_is_drawn(canvas: AlphaSkiaCanvas, style: AlphaSkiaTextStyle) -> None:
    canvas.begin_render(50, 50)
    canvas.fill_text(CLEF, style, 20, 10, 30)
    assert any(canvas.end_render().read_pixels())


def test_rejected_text(canvas: AlphaSkiaCanvas, style: AlphaSkiaTextStyle) -> None:
    for size in (math.nan, math.inf, limits.max_font_size + 1):
        with pytest.raises(ValueError):
            canvas.measure_text("a", style, size)


def test_text_style() -> None:
    style = AlphaSkiaTextStyle(["Noto Sans", "Nötö 🎸"], 700, True)
    assert style.font_families == ("Noto Sans", "Nötö 🎸")
    assert style.weight == 700
    assert style.is_italic

    with pytest.raises(ValueError):
        AlphaSkiaTextStyle(["Noto Sans"] * 256)
    with pytest.raises(ValueError):
        AlphaSkiaTextStyle(["Noto\0Sans"])
    with pytest.raises(ValueError):
        AlphaSkiaTextStyle(["Noto Sans"], 70000)
    with pytest.raises(TypeError):
        AlphaSkiaTextStyle("Noto Sans")


@pytest.mark.parametrize("convert", [bytes, bytearray, memoryview])
def test_register_font(convert: type) -> None:
    data = (TEST_DATA / "font" / "noto-serif" / "NotoSerif-BoldItalic.otf").read_bytes()
    with AlphaSkiaTypeface.register(convert(data)) as typeface:
        assert typeface.family_name == "Noto Serif"
        assert typeface.weight == 700
        assert typeface.is_bold
        assert typeface.is_italic

    with AlphaSkiaTypeface.create("Noto Serif", 700, True) as typeface:
        assert typeface.family_name == "Noto Serif"
        assert typeface.is_italic


def test_register_invalid_font() -> None:
    for data in (b"", b"no font"):
        with pytest.raises(ValueError):
            AlphaSkiaTypeface.register(data)
    with pytest.raises(TypeError):
        AlphaSkiaTypeface.register(5)
