import ctypes
from typing import Self

from ._native import INT32_MAX, AlphaSkiaNative, check_range, native, take_data, to_bytes


class AlphaSkiaImage(AlphaSkiaNative):
    """An image, created by :meth:`AlphaSkiaCanvas.end_render`, :meth:`decode` or :meth:`from_pixels`."""

    _free = native.alphaskia_image_free

    @property
    def width(self) -> int:
        """The width of the image in pixels."""
        return native.alphaskia_image_get_width(self._checked_handle)

    @property
    def height(self) -> int:
        """The height of the image in pixels."""
        return native.alphaskia_image_get_height(self._checked_handle)

    def read_pixels(self) -> bytes:
        """Returns the pixels, 4 bytes each in the order of :meth:`AlphaSkiaCanvas.color_type`.

        The colors are premultiplied with the alpha channel. The rows follow each other without padding.
        """
        pixels = bytearray(self.width * self.height * 4)
        self.read_pixels_into(pixels)
        return bytes(pixels)

    def read_pixels_into(self, target: bytearray | memoryview, row_bytes: int | None = None) -> None:
        """Writes the pixels into an existing buffer, for example the memory of an image of another library.

        :param target: A writable buffer with at least ``row_bytes * height`` bytes.
        :param row_bytes: The number of bytes from one row to the next, by default ``width * 4``.
        :raises ValueError: The buffer or ``row_bytes`` is too small.
        """
        length = memoryview(target).nbytes
        row_bytes = self.width * 4 if row_bytes is None else check_range("row_bytes", row_bytes, INT32_MAX)
        buffer = (ctypes.c_uint8 * length).from_buffer(target)
        if not native.alphaskia_image_read_pixels(self._checked_handle, buffer, row_bytes, length):
            raise ValueError(f"Cannot read {self.width}x{self.height} pixels into {length} bytes, {row_bytes} per row")

    def to_png(self) -> bytes:
        """Encodes the image as PNG."""
        data = native.alphaskia_image_encode_png(self._checked_handle)
        if data is None:
            raise RuntimeError("Could not encode the image as PNG")
        return take_data(data)

    @classmethod
    def decode(cls, data: bytes | bytearray | memoryview) -> Self:
        """Decodes an image file. Only PNG is accepted unless :attr:`AlphaSkiaLimits.image_formats` allows more.

        :raises ValueError: The data is no image in an accepted format, or the image exceeds the limits.
        """
        data = to_bytes(data)
        image = native.alphaskia_image_decode(data, len(data))
        if image is None:
            raise ValueError("The data is no supported image or exceeds the limits")
        return cls._wrap(image)

    @classmethod
    def from_pixels(cls, width: int, height: int, pixels: bytes | bytearray | memoryview) -> Self:
        """Creates an image from pixels in the format of :meth:`read_pixels`.

        :raises ValueError: There are less than ``width * height * 4`` bytes, or the size is not positive or exceeds
            the limits.
        """
        check_range("width", width, INT32_MAX, 1)
        check_range("height", height, INT32_MAX, 1)
        pixels = to_bytes(pixels)
        image = native.alphaskia_image_from_pixels(width, height, pixels, len(pixels))
        if image is None:
            raise ValueError(f"Cannot create an image of {width}x{height} pixels from {len(pixels)} bytes")
        return cls._wrap(image)
