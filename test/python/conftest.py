from collections.abc import Iterator
from pathlib import Path

import pytest
from alphaskia import AlphaSkiaCanvas, AlphaSkiaTextStyle, AlphaSkiaTypeface

TEST_DATA = Path(__file__).parents[1] / "test-data"
FONTS = [
    "bravura/Bravura.otf",
    *(f"noto-sans/NotoSans-{style}.otf" for style in ("Regular", "Bold", "Italic", "BoldItalic")),
    *(f"noto-serif/NotoSerif-{style}.otf" for style in ("Regular", "Bold", "Italic", "BoldItalic")),
    "noto-music/NotoMusic-Regular.otf",
    "noto-color-emoji/NotoColorEmoji_WindowsCompatible.ttf",
]


def pytest_addoption(parser: pytest.Parser) -> None:
    parser.addoption("--freetype", action="store_true", help="render text with FreeType instead of the system")


@pytest.fixture(scope="session", autouse=True)
def fonts(pytestconfig: pytest.Config) -> None:
    # fonts are registered per mode, the switch has to come first
    if pytestconfig.getoption("--freetype"):
        AlphaSkiaCanvas.switch_to_freetype_fonts()
    for font in FONTS:
        AlphaSkiaTypeface.register((TEST_DATA / "font" / font).read_bytes()).close()
    # registered fonts must survive a purge
    AlphaSkiaCanvas.purge_font_caches()


@pytest.fixture
def canvas() -> Iterator[AlphaSkiaCanvas]:
    with AlphaSkiaCanvas() as canvas:
        yield canvas


@pytest.fixture
def style() -> Iterator[AlphaSkiaTextStyle]:
    with AlphaSkiaTextStyle(["Noto Sans", "Noto Music", "Noto Color Emoji"]) as style:
        yield style
