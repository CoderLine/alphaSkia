from enum import IntFlag

from ._native import check_range, native


class AlphaSkiaImageFormats(IntFlag):
    """The image formats :meth:`AlphaSkiaImage.decode` can decode."""

    NONE = 0
    PNG = 1
    BMP = 2
    GIF = 4
    ICO = 8
    WBMP = 16


def _limit(index: int, documentation: str) -> property:
    def read(_: "AlphaSkiaLimits") -> int:
        return native.alphaskia_get_limit(index)

    def write(_: "AlphaSkiaLimits", value: int) -> None:
        native.alphaskia_set_limit(index, check_range("limit", value, 2**64 - 1))

    return property(read, write, doc=documentation)


class AlphaSkiaLimits:
    """Process-wide limits protecting against untrusted input forcing large allocations.

    Input exceeding a limit is rejected like invalid input. A numeric limit of 0 disables it. Use the instance
    :data:`alphaskia.limits`.
    """

    __slots__ = ()

    max_image_dimension = _limit(
        0,
        "The largest width or height in pixels of decoded images, images created from pixels and render surfaces "
        "(after the render scale). Default: 32767.",
    )
    max_image_pixels = _limit(
        1,
        "The largest width * height of decoded images, images created from pixels and render surfaces. Default: 2^28.",
    )
    max_font_data_length = _limit(2, "The largest font data in bytes which can be registered. Default: 50 MiB.")
    max_font_size = _limit(3, "The largest font size for drawing and measuring text. Default: 4096.")
    max_text_length = _limit(
        4, "The longest text in UTF-16 code units for drawing and measuring. Default: 0 (unlimited)."
    )

    @property
    def image_formats(self) -> AlphaSkiaImageFormats:
        """The image formats :meth:`AlphaSkiaImage.decode` accepts. Default: PNG."""
        return AlphaSkiaImageFormats(native.alphaskia_get_limit(5))

    @image_formats.setter
    def image_formats(self, value: AlphaSkiaImageFormats) -> None:
        native.alphaskia_set_limit(5, check_range("image_formats", value, 31))


limits = AlphaSkiaLimits()
