from typing import Self

from ._native import AlphaSkiaNative, check_range, encode_family_name, native, take_string, to_bytes


class AlphaSkiaTypeface(AlphaSkiaNative):
    """A font face, created by :meth:`register` or :meth:`create`."""

    _free = native.alphaskia_typeface_free

    @property
    def family_name(self) -> str:
        """The name of the font family."""
        return take_string(native.alphaskia_typeface_get_family_name(self._checked_handle))

    @property
    def weight(self) -> int:
        """The weight of the font, for example 400 for normal and 700 for bold."""
        return native.alphaskia_typeface_get_weight(self._checked_handle)

    @property
    def is_bold(self) -> bool:
        """Whether the weight is 600 (semi-bold) or above."""
        return self.weight >= 600

    @property
    def is_italic(self) -> bool:
        """Whether the font is italic."""
        return bool(native.alphaskia_typeface_is_italic(self._checked_handle))

    @classmethod
    def register(cls, data: bytes | bytearray | memoryview) -> Self:
        """Registers a font, for example the content of a TTF or OTF file.

        Its family name can then be used in every :class:`AlphaSkiaTextStyle`. The font stays registered until the
        process ends, also when the returned object is closed.

        :raises ValueError: The data is no supported font or exceeds the limits.
        """
        data = to_bytes(data)
        native_data = native.alphaskia_data_new_copy(data, len(data))
        try:
            typeface = native.alphaskia_typeface_register(native_data)
        finally:
            native.alphaskia_data_free(native_data)
        if typeface is None:
            raise ValueError("The data is no supported font or exceeds the limits")
        return cls._wrap(typeface)

    @classmethod
    def create(cls, name: str, weight: int = 400, is_italic: bool = False) -> Self:
        """Finds a font by its family name, first among the registered and then among the installed fonts.

        An unknown name results in the default font of the operating system.

        :raises ValueError: There is no font at all.
        """
        typeface = native.alphaskia_typeface_make_from_name(
            encode_family_name(name), check_range("weight", weight, 0xFFFF), bool(is_italic)
        )
        if typeface is None:
            raise ValueError(f"No font found for {name!r}")
        return cls._wrap(typeface)
