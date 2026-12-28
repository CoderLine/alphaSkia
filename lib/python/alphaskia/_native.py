"""Loads the native alphaSkia library and declares its C API (wrapper/include/alphaskia.h)."""

import ctypes
import operator
import sys
from ctypes import c_char_p, c_float, c_int, c_int32, c_uint8, c_uint16, c_uint32, c_uint64, c_void_p
from pathlib import Path
from typing import Any, ClassVar, Self

INT32_MAX = 2**31 - 1

_LIBRARY_NAMES = {"win32": "libalphaskia.dll", "darwin": "libalphaskia.dylib"}

# name: (result type, *argument types)
_SIGNATURES: dict[str, tuple[Any, ...]] = {
    "alphaskia_get_limit": (c_uint64, c_int),
    "alphaskia_set_limit": (None, c_int, c_uint64),
    "alphaskia_get_color_type": (c_int32,),
    "alphaskia_switch_to_freetype_fonts": (None,),
    "alphaskia_switch_to_operating_system_fonts": (None,),
    "alphaskia_purge_font_caches": (None,),
    "alphaskia_data_new_copy": (c_void_p, c_char_p, c_uint64),
    "alphaskia_data_get_data": (c_void_p, c_void_p),
    "alphaskia_data_get_length": (c_uint64, c_void_p),
    "alphaskia_data_free": (None, c_void_p),
    "alphaskia_string_get_utf8": (c_void_p, c_void_p),
    "alphaskia_string_get_length": (c_uint64, c_void_p),
    "alphaskia_string_free": (None, c_void_p),
    "alphaskia_typeface_register": (c_void_p, c_void_p),
    "alphaskia_typeface_free": (None, c_void_p),
    "alphaskia_typeface_make_from_name": (c_void_p, c_char_p, c_uint16, c_uint8),
    "alphaskia_typeface_get_family_name": (c_void_p, c_void_p),
    "alphaskia_typeface_get_weight": (c_uint16, c_void_p),
    "alphaskia_typeface_is_italic": (c_uint8, c_void_p),
    "alphaskia_text_style_new": (c_void_p, c_uint8, ctypes.POINTER(c_char_p), c_uint16, c_uint8),
    "alphaskia_text_style_get_family_name_count": (c_uint8, c_void_p),
    "alphaskia_text_style_get_family_name": (c_void_p, c_void_p, c_uint8),
    "alphaskia_text_style_get_weight": (c_uint16, c_void_p),
    "alphaskia_text_style_is_italic": (c_uint8, c_void_p),
    "alphaskia_text_style_free": (None, c_void_p),
    "alphaskia_image_get_width": (c_int32, c_void_p),
    "alphaskia_image_get_height": (c_int32, c_void_p),
    "alphaskia_image_read_pixels": (c_uint8, c_void_p, c_void_p, c_uint64, c_uint64),
    "alphaskia_image_encode_png": (c_void_p, c_void_p),
    "alphaskia_image_decode": (c_void_p, c_char_p, c_uint64),
    "alphaskia_image_from_pixels": (c_void_p, c_int32, c_int32, c_char_p, c_uint64),
    "alphaskia_image_free": (None, c_void_p),
    "alphaskia_text_metrics_get_width": (c_float, c_void_p),
    "alphaskia_text_metrics_get_actual_bounding_box_left": (c_float, c_void_p),
    "alphaskia_text_metrics_get_actual_bounding_box_right": (c_float, c_void_p),
    "alphaskia_text_metrics_get_font_bounding_box_ascent": (c_float, c_void_p),
    "alphaskia_text_metrics_get_font_bounding_box_descent": (c_float, c_void_p),
    "alphaskia_text_metrics_get_actual_bounding_box_ascent": (c_float, c_void_p),
    "alphaskia_text_metrics_get_actual_bounding_box_descent": (c_float, c_void_p),
    "alphaskia_text_metrics_get_em_height_ascent": (c_float, c_void_p),
    "alphaskia_text_metrics_get_em_height_descent": (c_float, c_void_p),
    "alphaskia_text_metrics_get_hanging_baseline": (c_float, c_void_p),
    "alphaskia_text_metrics_get_alphabetic_baseline": (c_float, c_void_p),
    "alphaskia_text_metrics_get_ideographic_baseline": (c_float, c_void_p),
    "alphaskia_text_metrics_free": (None, c_void_p),
    "alphaskia_canvas_new": (c_void_p,),
    "alphaskia_canvas_free": (None, c_void_p),
    "alphaskia_canvas_set_color": (None, c_void_p, c_uint32),
    "alphaskia_canvas_get_color": (c_uint32, c_void_p),
    "alphaskia_canvas_set_line_width": (None, c_void_p, c_float),
    "alphaskia_canvas_get_line_width": (c_float, c_void_p),
    "alphaskia_canvas_begin_render": (c_uint8, c_void_p, c_int32, c_int32, c_float),
    "alphaskia_canvas_end_render": (c_void_p, c_void_p),
    "alphaskia_canvas_fill_rect": (None, c_void_p, *[c_float] * 4),
    "alphaskia_canvas_stroke_rect": (None, c_void_p, *[c_float] * 4),
    "alphaskia_canvas_begin_path": (None, c_void_p),
    "alphaskia_canvas_close_path": (None, c_void_p),
    "alphaskia_canvas_move_to": (None, c_void_p, *[c_float] * 2),
    "alphaskia_canvas_line_to": (None, c_void_p, *[c_float] * 2),
    "alphaskia_canvas_quadratic_curve_to": (None, c_void_p, *[c_float] * 4),
    "alphaskia_canvas_bezier_curve_to": (None, c_void_p, *[c_float] * 6),
    "alphaskia_canvas_fill_circle": (None, c_void_p, *[c_float] * 3),
    "alphaskia_canvas_stroke_circle": (None, c_void_p, *[c_float] * 3),
    "alphaskia_canvas_fill": (None, c_void_p),
    "alphaskia_canvas_stroke": (None, c_void_p),
    "alphaskia_canvas_draw_image": (None, c_void_p, c_void_p, *[c_float] * 4),
    # c_char_p instead of c_wchar_p: the text is UTF-16 everywhere, wchar_t is not.
    "alphaskia_canvas_fill_text": (None, c_void_p, c_char_p, c_int, c_void_p, *[c_float] * 3, c_int, c_int),
    "alphaskia_canvas_measure_text": (c_void_p, c_void_p, c_char_p, c_int, c_void_p, c_float, c_int, c_int),
    "alphaskia_canvas_begin_rotate": (None, c_void_p, *[c_float] * 3),
    "alphaskia_canvas_end_rotate": (None, c_void_p),
}


def _load() -> ctypes.CDLL:
    path = Path(__file__).with_name(_LIBRARY_NAMES.get(sys.platform, "libalphaskia.so"))
    try:
        # PyDLL holds the GIL during the calls: another thread cannot close an object while native code uses it, and a
        # busy thread does not delay the many short calls.
        library = ctypes.PyDLL(str(path))
    except OSError as error:
        hint = " alphaSkia needs glibc 2.38 or newer and fontconfig." if sys.platform == "linux" else ""
        raise ImportError(f"Could not load the native alphaSkia library: {error}.{hint}", path=str(path)) from error

    for name, (result_type, *argument_types) in _SIGNATURES.items():
        function = getattr(library, name)
        function.restype = result_type
        function.argtypes = argument_types
    return library


native = _load()


class AlphaSkiaNative:
    """The base class of all objects owning a native alphaSkia object.

    The native object is released by :meth:`close`, at the end of a ``with`` block, or together with the Python
    object. Using a closed object raises a :class:`ValueError`. Objects are independent of each other: closing one
    never affects the objects created from it. On free-threaded Python, an object must not be used by several threads
    at the same time.
    """

    _free: ClassVar[Any]
    _handle: int | None = None

    @classmethod
    def _wrap(cls, handle: int) -> Self:
        instance = cls.__new__(cls)
        instance._handle = handle
        return instance

    @property
    def _checked_handle(self) -> int:
        handle = self._handle
        if handle is None:
            raise ValueError(f"{type(self).__name__} is closed")
        return handle

    # Another thread can close the object until the native call starts. Methods doing anything between reading the
    # handle and the call use _check_open first and pass _handle: all native functions accept None, a closed object.
    def _check_open(self) -> None:
        if self._handle is None:
            raise ValueError(f"{type(self).__name__} is closed")

    def close(self) -> None:
        """Releases the native object. Closing an object again has no effect."""
        handle, self._handle = self._handle, None
        if handle is not None:
            self._free(handle)

    def __enter__(self) -> Self:
        self._check_open()
        return self

    def __exit__(self, *_: object) -> None:
        self.close()

    def __del__(self) -> None:
        self.close()

    def __reduce_ex__(self, _protocol: Any) -> Any:
        # A copy would own, and release, the same native object.
        raise TypeError(f"{type(self).__name__} cannot be copied or pickled")


def check_range(name: str, value: int, maximum: int, minimum: int = 0) -> int:
    """Ctypes truncates integers silently, values not fitting into the native type are rejected instead."""
    if not minimum <= operator.index(value) <= maximum:
        raise ValueError(f"{name} must be between {minimum} and {maximum}, got {value}")
    return value


def to_bytes(data: bytes | bytearray | memoryview) -> bytes:
    return data if isinstance(data, bytes) else bytes(memoryview(data))


def encode_family_name(name: str) -> bytes:
    if "\0" in name:
        raise ValueError("Font family names must not contain null characters")
    return name.encode("utf-8")


def take_string(handle: int) -> str:
    """Reads and releases an ``alphaskia_string_t``."""
    try:
        length = native.alphaskia_string_get_length(handle)
        return ctypes.string_at(native.alphaskia_string_get_utf8(handle), length).decode("utf-8", "replace")
    finally:
        native.alphaskia_string_free(handle)


def take_data(handle: int) -> bytes:
    """Reads and releases an ``alphaskia_data_t``."""
    try:
        length = native.alphaskia_data_get_length(handle)
        return ctypes.string_at(native.alphaskia_data_get_data(handle), length)
    finally:
        native.alphaskia_data_free(handle)
