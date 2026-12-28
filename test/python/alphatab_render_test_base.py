from functools import cache
from types import SimpleNamespace

from alphaskia import AlphaSkiaTextAlign, AlphaSkiaTextBaseline, AlphaSkiaTextStyle


@cache
def _get_text_style(font_families: tuple[str, ...], weight: int, is_italic: bool) -> AlphaSkiaTextStyle:
    return AlphaSkiaTextStyle(font_families, weight, is_italic)


test_base = SimpleNamespace(
    render_scale=1,
    music_text_style=AlphaSkiaTextStyle(["Bravura"]),
    music_font_size=34,
    text_align=AlphaSkiaTextAlign.LEFT,
    text_baseline=AlphaSkiaTextBaseline.TOP,
    text_style=None,
    font_size=12,
    get_text_style=lambda families, weight, is_italic: _get_text_style(tuple(families), weight, is_italic),
)
