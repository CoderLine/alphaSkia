import ctypes
from collections.abc import Sequence
from enum import IntEnum

from ._native import AlphaSkiaNative, check_range, encode_family_name, native, take_string


class AlphaSkiaTextAlign(IntEnum):
    """How text is aligned horizontally at its position."""

    LEFT = 0
    CENTER = 1
    RIGHT = 2


class AlphaSkiaTextBaseline(IntEnum):
    """How text is aligned vertically at its position."""

    ALPHABETIC = 0
    TOP = 1
    MIDDLE = 2
    BOTTOM = 3


class AlphaSkiaTextStyle(AlphaSkiaNative):
    """The fonts to draw and measure text with.

    A style is made for reuse with different sizes, colors and alignments.
    """

    _free = native.alphaskia_text_style_free

    def __init__(self, font_families: Sequence[str], weight: int = 400, is_italic: bool = False) -> None:
        """
        :param font_families: Up to 255 family names. Each character uses the first font which contains it.
        :param weight: The font weight, a multiple of 100. Other values result in 400.
        :param is_italic: Whether to use the italic fonts.
        """
        if isinstance(font_families, str):
            raise TypeError("font_families must be a sequence of names, not a single string")
        names = [encode_family_name(name) for name in font_families]
        self._handle = native.alphaskia_text_style_new(
            check_range("number of font families", len(names), 255),
            (ctypes.c_char_p * len(names))(*names),
            check_range("weight", weight, 0xFFFF),
            bool(is_italic),
        )

    @property
    def font_families(self) -> tuple[str, ...]:
        """The names of the font families."""
        count = native.alphaskia_text_style_get_family_name_count(self._checked_handle)
        return tuple(
            take_string(native.alphaskia_text_style_get_family_name(self._checked_handle, i)) for i in range(count)
        )

    @property
    def weight(self) -> int:
        """The font weight."""
        return native.alphaskia_text_style_get_weight(self._checked_handle)

    @property
    def is_italic(self) -> bool:
        """Whether the italic fonts are used."""
        return bool(native.alphaskia_text_style_is_italic(self._checked_handle))


class AlphaSkiaTextMetrics(AlphaSkiaNative):
    """The dimensions of a text in pixels, created by :meth:`AlphaSkiaCanvas.measure_text`.

    The values are those of ``TextMetrics`` in the HTML canvas. Vertical distances start at the line given by the
    baseline, horizontal ones at the position given by the alignment.
    """

    _free = native.alphaskia_text_metrics_free

    @property
    def width(self) -> float:
        """The advance width of the text."""
        return native.alphaskia_text_metrics_get_width(self._checked_handle)

    @property
    def actual_bounding_box_left(self) -> float:
        """The distance to the left side of the drawn text, positive to the left."""
        return native.alphaskia_text_metrics_get_actual_bounding_box_left(self._checked_handle)

    @property
    def actual_bounding_box_right(self) -> float:
        """The distance to the right side of the drawn text."""
        return native.alphaskia_text_metrics_get_actual_bounding_box_right(self._checked_handle)

    @property
    def font_bounding_box_ascent(self) -> float:
        """The distance to the highest top of all used fonts."""
        return native.alphaskia_text_metrics_get_font_bounding_box_ascent(self._checked_handle)

    @property
    def font_bounding_box_descent(self) -> float:
        """The distance to the lowest bottom of all used fonts."""
        return native.alphaskia_text_metrics_get_font_bounding_box_descent(self._checked_handle)

    @property
    def actual_bounding_box_ascent(self) -> float:
        """The distance to the top of the drawn text."""
        return native.alphaskia_text_metrics_get_actual_bounding_box_ascent(self._checked_handle)

    @property
    def actual_bounding_box_descent(self) -> float:
        """The distance to the bottom of the drawn text."""
        return native.alphaskia_text_metrics_get_actual_bounding_box_descent(self._checked_handle)

    @property
    def em_height_ascent(self) -> float:
        """The distance to the top of the em square."""
        return native.alphaskia_text_metrics_get_em_height_ascent(self._checked_handle)

    @property
    def em_height_descent(self) -> float:
        """The distance to the bottom of the em square."""
        return native.alphaskia_text_metrics_get_em_height_descent(self._checked_handle)

    @property
    def hanging_baseline(self) -> float:
        """The distance to the hanging baseline."""
        return native.alphaskia_text_metrics_get_hanging_baseline(self._checked_handle)

    @property
    def alphabetic_baseline(self) -> float:
        """The distance to the alphabetic baseline."""
        return native.alphaskia_text_metrics_get_alphabetic_baseline(self._checked_handle)

    @property
    def ideographic_baseline(self) -> float:
        """The distance to the ideographic baseline."""
        return native.alphaskia_text_metrics_get_ideographic_baseline(self._checked_handle)
