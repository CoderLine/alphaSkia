import copy
import ctypes
import gc
import pickle
import re
import sys
import sysconfig
import threading
from collections.abc import Callable, Iterator
from pathlib import Path

import pytest
from alphaskia import AlphaSkiaCanvas, AlphaSkiaImage, AlphaSkiaTextStyle, AlphaSkiaTypeface
from alphaskia._native import _SIGNATURES, native
from conftest import TEST_DATA

CANVAS = AlphaSkiaCanvas()
STYLE = AlphaSkiaTextStyle(["Noto Sans"])
FACTORIES: dict[str, Callable] = {
    "canvas": AlphaSkiaCanvas,
    "image": lambda: AlphaSkiaImage.from_pixels(1, 1, bytes(4)),
    "style": lambda: AlphaSkiaTextStyle(["Noto Sans"]),
    "typeface": lambda: AlphaSkiaTypeface.create("Noto Sans"),
    "metrics": lambda: AlphaSkiaCanvas().measure_text("a", AlphaSkiaTextStyle(["Noto Sans"]), 12),
}


@pytest.fixture(params=FACTORIES.values(), ids=FACTORIES.keys())
def create(request: pytest.FixtureRequest) -> Callable:
    return request.param


def test_every_native_function_is_declared() -> None:
    header = (Path(__file__).parents[2] / "wrapper" / "include" / "alphaskia.h").read_text(encoding="utf-8")
    pointers = {ctypes.c_void_p, ctypes.c_char_p, ctypes.POINTER(ctypes.c_char_p)}
    handles = re.findall(r"typedef AS_API void \*(\w+);", header)
    enums = re.findall(r"\} (\w+);", header)

    def native_type(declaration: str) -> object:
        declaration = declaration.strip()
        if "*" in declaration or declaration in handles:
            return "pointer"
        if declaration == "void":
            return None
        return getattr(ctypes, "c_int" if declaration in enums else f"c_{declaration.removesuffix('_t')}")

    expected = {}
    for result, name, parameters in re.findall(r"AS_API ([^;()]+?)(alphaskia_\w+)\((.*)\);", header):
        types = [re.sub(r"\w+$", "", parameter) for parameter in parameters.split(",") if parameter]
        expected[name] = tuple(native_type(declaration) for declaration in (result, *types))

    assert len(expected) == 70
    assert expected == {
        name: tuple("pointer" if declared in pointers else declared for declared in types)
        for name, types in _SIGNATURES.items()
    }


def test_native_objects_are_freed_exactly_once(create: Callable, monkeypatch: pytest.MonkeyPatch) -> None:
    freed: list[int] = []
    free = type(create())._free
    monkeypatch.setattr(type(create()), "_free", lambda _, handle: (freed.append(handle), free(handle)))
    gc.collect()
    freed.clear()

    with create() as instance:
        handle = instance._handle
        instance.close()
    instance.close()
    del instance
    assert freed == [handle]

    instance = create()
    handle = instance._handle
    del instance
    gc.collect()
    assert freed[1:] == [handle]


def test_closed_objects_raise(create: Callable) -> None:
    instance = create()
    instance.close()
    members = [name for name, member in vars(type(instance)).items() if isinstance(member, property)]
    assert members
    for name in members:
        with pytest.raises(ValueError, match="is closed"):
            getattr(instance, name)
    with pytest.raises(ValueError, match="is closed"):
        with instance:
            pass


def test_closed_arguments_raise(canvas: AlphaSkiaCanvas, style: AlphaSkiaTextStyle) -> None:
    canvas.begin_render(10, 10)
    image = AlphaSkiaImage.from_pixels(1, 1, bytes(4))
    image.close()
    style.close()
    with pytest.raises(ValueError, match="AlphaSkiaImage is closed"):
        canvas.draw_image(image, 0, 0, 1, 1)
    with pytest.raises(ValueError, match="AlphaSkiaTextStyle is closed"):
        canvas.fill_text("a", style, 12, 0, 0)
    with pytest.raises(ValueError, match="AlphaSkiaTextStyle is closed"):
        canvas.measure_text("a", style, 12)
    canvas.close()
    for draw in (canvas.fill, canvas.begin_path, canvas.end_render, canvas.end_rotate):
        with pytest.raises(ValueError, match="AlphaSkiaCanvas is closed"):
            draw()


@pytest.fixture
def close_in_other_thread() -> Iterator[Callable]:
    """Closes the objects given to the returned function at a random moment."""
    target = None
    running = True

    def run() -> None:
        while running:
            if target is not None:
                target.close()

    def set_target(value: object) -> None:
        nonlocal target
        target = value

    interval = sys.getswitchinterval()
    sys.setswitchinterval(1e-6)
    thread = threading.Thread(target=run)
    thread.start()
    yield set_target
    running = False
    thread.join()
    sys.setswitchinterval(interval)


@pytest.mark.skipif(bool(sysconfig.get_config_var("Py_GIL_DISABLED")), reason="not supported by free-threaded Python")
@pytest.mark.parametrize(
    ("factory", "use", "count"),
    [
        ("image", AlphaSkiaImage.to_png, 3000),
        ("image", AlphaSkiaImage.read_pixels, 10000),
        ("image", lambda image: CANVAS.draw_image(image, 0, 0, 1, 1), 10000),
        ("canvas", lambda canvas: canvas.measure_text("a", STYLE, 12), 10000),
        ("canvas", lambda canvas: canvas.fill_text("a", STYLE, 12, 0, 0), 10000),
        ("style", lambda style: CANVAS.measure_text("a", style, 12), 10000),
        ("style", lambda style: style.font_families, 10000),
    ],
)
def test_closing_in_another_thread(close_in_other_thread: Callable, factory: str, use: Callable, count: int) -> None:
    for _ in range(count):
        instance = FACTORIES[factory]()
        close_in_other_thread(instance)
        try:
            use(instance)
        except ValueError:
            pass


def test_copies_are_rejected(create: Callable) -> None:
    instance = create()
    for duplicate in (copy.copy, copy.deepcopy, pickle.dumps):
        with pytest.raises(TypeError):
            duplicate(instance)


def test_failed_constructor() -> None:
    style = AlphaSkiaTextStyle.__new__(AlphaSkiaTextStyle)
    with pytest.raises(ValueError):
        style.weight
    del style


def test_objects_outlive_their_origin() -> None:
    canvas = AlphaSkiaCanvas()
    style = AlphaSkiaTextStyle(["Noto Sans"])
    canvas.begin_render(10, 10)
    canvas.fill_rect(0, 0, 10, 10)
    metrics = canvas.measure_text("a", style, 12)
    image = canvas.end_render()
    pixels = image.read_pixels()

    # further drawing must not change the finished image
    canvas.color = AlphaSkiaCanvas.rgba_to_color(1, 2, 3)
    canvas.fill_rect(0, 0, 10, 10)
    canvas.close()
    style.close()
    assert image.read_pixels() == pixels
    assert metrics.width > 0

    with AlphaSkiaCanvas() as other:
        other.begin_render(10, 10)
        other.draw_image(image, 0, 0, 10, 10)
        image.close()
        assert other.end_render().read_pixels() == pixels


def test_many_objects() -> None:
    font = (TEST_DATA / "font" / "noto-sans" / "NotoSans-Regular.otf").read_bytes()
    style = AlphaSkiaTextStyle(["Noto Sans"])
    for i in range(3000):
        canvas = AlphaSkiaCanvas()
        canvas.begin_render(64, 64)
        canvas.fill_text(f"Text {i}", style, 12, 0, 20)
        metrics = canvas.measure_text(f"Text {i}", style, 12)
        image = canvas.end_render()
        if i % 3 == 0:
            canvas.close()
        if i % 5 == 0:
            image.close()
            metrics.close()
        if i % 300 == 0:
            AlphaSkiaTypeface.register(font)
            AlphaSkiaCanvas.purge_font_caches()
            assert AlphaSkiaImage.decode(AlphaSkiaImage.from_pixels(8, 8, bytes(256)).to_png()).width == 8


def test_null_is_accepted_by_the_native_library() -> None:
    native.alphaskia_canvas_free(None)
    assert native.alphaskia_image_get_width(None) == 0
