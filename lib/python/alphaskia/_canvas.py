from enum import IntEnum

from ._image import AlphaSkiaImage
from ._native import INT32_MAX, AlphaSkiaNative, check_range, native
from ._text import AlphaSkiaTextAlign, AlphaSkiaTextBaseline, AlphaSkiaTextMetrics, AlphaSkiaTextStyle


class AlphaSkiaColorType(IntEnum):
    """The byte order of the pixels of an image, 8 bits per channel."""

    RGBA888 = 4
    BGRA888 = 6


class AlphaSkiaCanvas(AlphaSkiaNative):
    """A canvas for drawing images, similar to the 2D context of the HTML canvas.

    :meth:`begin_render` starts an image and :meth:`end_render` returns a copy of it. Drawing can continue afterwards,
    and the next :meth:`end_render` returns the changed image. Before the first :meth:`begin_render` nothing is drawn; a
    path can already be built.
    """

    _free = native.alphaskia_canvas_free

    def __init__(self) -> None:
        self._handle = native.alphaskia_canvas_new()

    @staticmethod
    def color_type() -> AlphaSkiaColorType:
        """Returns the byte order of the pixels of all images. It depends on the operating system."""
        return AlphaSkiaColorType(native.alphaskia_get_color_type())

    @staticmethod
    def switch_to_operating_system_fonts() -> None:
        """Renders text the way the operating system does. This is the default."""
        native.alphaskia_switch_to_operating_system_fonts()

    @staticmethod
    def switch_to_freetype_fonts() -> None:
        """Renders text with FreeType, which gives the same result on every operating system.

        Call this before :meth:`AlphaSkiaTypeface.register`: fonts are registered for the current mode only.
        Families which are not registered are looked up among the installed fonts and therefore depend on the system.
        """
        native.alphaskia_switch_to_freetype_fonts()

    @staticmethod
    def purge_font_caches() -> None:
        """Releases the memory of cached fonts and glyphs. They are loaded again when needed."""
        native.alphaskia_purge_font_caches()

    @staticmethod
    def rgba_to_color(r: int, g: int, b: int, a: int = 255) -> int:
        """Encodes color components from 0 to 255 for :attr:`color`."""
        return (a & 0xFF) << 24 | (r & 0xFF) << 16 | (g & 0xFF) << 8 | (b & 0xFF)

    @property
    def color(self) -> int:
        """The color for all drawing, as encoded by :meth:`rgba_to_color`."""
        return native.alphaskia_canvas_get_color(self._checked_handle)

    @color.setter
    def color(self, value: int) -> None:
        check_range("color", value, 0xFFFFFFFF)
        native.alphaskia_canvas_set_color(self._checked_handle, value)

    @property
    def line_width(self) -> float:
        """The width of stroked lines."""
        return native.alphaskia_canvas_get_line_width(self._checked_handle)

    @line_width.setter
    def line_width(self, value: float) -> None:
        native.alphaskia_canvas_set_line_width(self._checked_handle, value)

    def begin_render(self, width: int, height: int, render_scale: float = 1) -> None:
        """Starts a new, transparent image.

        :param width: The width of the image.
        :param height: The height of the image.
        :param render_scale: Enlarges the image while the coordinates stay the same, for example for high DPI screens.
        :raises ValueError: The scale is not positive and finite, or the scaled size exceeds the limits.
        """
        check_range("width", width, INT32_MAX, -INT32_MAX)
        check_range("height", height, INT32_MAX, -INT32_MAX)
        if not native.alphaskia_canvas_begin_render(self._checked_handle, width, height, render_scale):
            raise ValueError(f"Cannot render an image of {width}x{height} pixels at scale {render_scale}")

    def end_render(self) -> AlphaSkiaImage:
        """Returns a copy of the image as drawn so far.

        :raises RuntimeError: There was no successful :meth:`begin_render`.
        """
        image = native.alphaskia_canvas_end_render(self._checked_handle)
        if image is None:
            raise RuntimeError("end_render needs a successful begin_render")
        return AlphaSkiaImage._wrap(image)

    def draw_image(self, image: AlphaSkiaImage, x: float, y: float, w: float, h: float) -> None:
        """Draws an image, scaled to the given size."""
        self._check_open()
        image._check_open()
        native.alphaskia_canvas_draw_image(self._handle, image._handle, x, y, w, h)

    def fill_rect(self, x: float, y: float, width: float, height: float) -> None:
        """Fills a rectangle."""
        native.alphaskia_canvas_fill_rect(self._checked_handle, x, y, width, height)

    def stroke_rect(self, x: float, y: float, width: float, height: float) -> None:
        """Draws the outline of a rectangle."""
        native.alphaskia_canvas_stroke_rect(self._checked_handle, x, y, width, height)

    def begin_path(self) -> None:
        """Starts a new path."""
        native.alphaskia_canvas_begin_path(self._checked_handle)

    def close_path(self) -> None:
        """Connects the end of the path with its start."""
        native.alphaskia_canvas_close_path(self._checked_handle)

    def move_to(self, x: float, y: float) -> None:
        """Continues the path at another position without drawing a line to it."""
        native.alphaskia_canvas_move_to(self._checked_handle, x, y)

    def line_to(self, x: float, y: float) -> None:
        """Adds a line from the current to the given position to the path."""
        native.alphaskia_canvas_line_to(self._checked_handle, x, y)

    def quadratic_curve_to(self, cpx: float, cpy: float, x: float, y: float) -> None:
        """Adds a quadratic curve with one control point to the path."""
        native.alphaskia_canvas_quadratic_curve_to(self._checked_handle, cpx, cpy, x, y)

    def bezier_curve_to(self, cp1x: float, cp1y: float, cp2x: float, cp2y: float, x: float, y: float) -> None:
        """Adds a Bézier curve with two control points to the path."""
        native.alphaskia_canvas_bezier_curve_to(self._checked_handle, cp1x, cp1y, cp2x, cp2y, x, y)

    def fill(self) -> None:
        """Fills the path and starts a new one."""
        native.alphaskia_canvas_fill(self._checked_handle)

    def stroke(self) -> None:
        """Draws the lines of the path and starts a new one."""
        native.alphaskia_canvas_stroke(self._checked_handle)

    def fill_circle(self, x: float, y: float, radius: float) -> None:
        """Fills a circle around the given center."""
        native.alphaskia_canvas_fill_circle(self._checked_handle, x, y, radius)

    def stroke_circle(self, x: float, y: float, radius: float) -> None:
        """Draws the outline of a circle around the given center."""
        native.alphaskia_canvas_stroke_circle(self._checked_handle, x, y, radius)

    def fill_text(
        self,
        text: str,
        text_style: AlphaSkiaTextStyle,
        font_size: float,
        x: float,
        y: float,
        text_align: AlphaSkiaTextAlign = AlphaSkiaTextAlign.LEFT,
        baseline: AlphaSkiaTextBaseline = AlphaSkiaTextBaseline.ALPHABETIC,
    ) -> None:
        """Draws text. Text exceeding the limits is not drawn."""
        self._check_open()
        text_style._check_open()
        utf16 = text.encode("utf-16-le", "surrogatepass")
        length = len(utf16) // 2
        native.alphaskia_canvas_fill_text(
            self._handle, utf16, length, text_style._handle, font_size, x, y, text_align, baseline
        )

    def measure_text(
        self,
        text: str,
        text_style: AlphaSkiaTextStyle,
        font_size: float,
        text_align: AlphaSkiaTextAlign = AlphaSkiaTextAlign.LEFT,
        baseline: AlphaSkiaTextBaseline = AlphaSkiaTextBaseline.ALPHABETIC,
    ) -> AlphaSkiaTextMetrics:
        """Measures text without drawing it. This also works outside of :meth:`begin_render`.

        :raises ValueError: The font size is not finite, or the text or font size exceeds the limits.
        """
        self._check_open()
        text_style._check_open()
        utf16 = text.encode("utf-16-le", "surrogatepass")
        length = len(utf16) // 2
        metrics = native.alphaskia_canvas_measure_text(
            self._handle, utf16, length, text_style._handle, font_size, text_align, baseline
        )
        if metrics is None:
            raise ValueError("Cannot measure the text: the font size is not finite, or a limit is exceeded")
        return AlphaSkiaTextMetrics._wrap(metrics)

    def begin_rotate(self, center_x: float, center_y: float, angle: float) -> None:
        """Rotates everything drawn until :meth:`end_rotate` by an angle in degrees.

        Until then the center is the origin: coordinates are relative to it.
        """
        native.alphaskia_canvas_begin_rotate(self._checked_handle, center_x, center_y, angle)

    def end_rotate(self) -> None:
        """Ends the rotation started by the last :meth:`begin_rotate`."""
        native.alphaskia_canvas_end_rotate(self._checked_handle)
