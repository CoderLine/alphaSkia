"""The drawing calls of test/node/AlphaTabGeneratedRenderTest.ts as Python code."""

from alphaskia import AlphaSkiaCanvas, AlphaSkiaImage, AlphaSkiaTextAlign, AlphaSkiaTextBaseline

from alphatab_render_test_base import test_base


def draw_music_sheet_part1(canvas: AlphaSkiaCanvas) -> AlphaSkiaImage:
    canvas.begin_render(1300, 124, test_base.render_scale)
    canvas.color = AlphaSkiaCanvas.rgba_to_color(153, 204, 30, 255)
    test_base.text_align = AlphaSkiaTextAlign.CENTER
    test_base.text_style = test_base.get_text_style(["Noto Serif", "Noto Music", "Noto Color Emoji"], 400, False)
    test_base.font_size = 32
    test_base.text_align = AlphaSkiaTextAlign.CENTER
    canvas.fill_text("Title", test_base.text_style, test_base.font_size, 650, 0, test_base.text_align, test_base.text_baseline)
    test_base.text_align = AlphaSkiaTextAlign.CENTER
    test_base.text_baseline = AlphaSkiaTextBaseline.TOP
    test_base.text_style = test_base.get_text_style(["Noto Serif", "Noto Music", "Noto Color Emoji"], 400, False)
    test_base.font_size = 20
    test_base.text_align = AlphaSkiaTextAlign.CENTER
    canvas.fill_text("Subtitle", test_base.text_style, test_base.font_size, 650, 32, test_base.text_align, test_base.text_baseline)
    test_base.text_align = AlphaSkiaTextAlign.CENTER
    test_base.text_baseline = AlphaSkiaTextBaseline.TOP
    test_base.text_style = test_base.get_text_style(["Noto Serif", "Noto Music", "Noto Color Emoji"], 400, False)
    test_base.font_size = 20
    test_base.text_align = AlphaSkiaTextAlign.CENTER
    canvas.fill_text("Artist", test_base.text_style, test_base.font_size, 650, 52, test_base.text_align, test_base.text_baseline)
    test_base.text_align = AlphaSkiaTextAlign.CENTER
    test_base.text_baseline = AlphaSkiaTextBaseline.TOP
    test_base.text_style = test_base.get_text_style(["Noto Serif", "Noto Music", "Noto Color Emoji"], 400, False)
    test_base.font_size = 20
    test_base.text_align = AlphaSkiaTextAlign.CENTER
    canvas.fill_text("Album", test_base.text_style, test_base.font_size, 650, 72, test_base.text_align, test_base.text_baseline)
    test_base.text_align = AlphaSkiaTextAlign.CENTER
    test_base.text_baseline = AlphaSkiaTextBaseline.TOP
    test_base.text_style = test_base.get_text_style(["Noto Serif", "Noto Music", "Noto Color Emoji"], 400, False)
    test_base.font_size = 15
    test_base.text_align = AlphaSkiaTextAlign.LEFT
    canvas.fill_text("Words by Words", test_base.text_style, test_base.font_size, 35, 92, test_base.text_align, test_base.text_baseline)
    test_base.text_align = AlphaSkiaTextAlign.CENTER
    test_base.text_baseline = AlphaSkiaTextBaseline.TOP
    test_base.text_style = test_base.get_text_style(["Noto Serif", "Noto Music", "Noto Color Emoji"], 400, False)
    test_base.font_size = 15
    test_base.text_align = AlphaSkiaTextAlign.RIGHT
    canvas.fill_text("Music by Music", test_base.text_style, test_base.font_size, 1265, 92, test_base.text_align, test_base.text_baseline)
    test_base.text_align = AlphaSkiaTextAlign.CENTER
    test_base.text_baseline = AlphaSkiaTextBaseline.TOP
    return canvas.end_render()


def draw_music_sheet_part2(canvas: AlphaSkiaCanvas) -> AlphaSkiaImage:
    canvas.begin_render(1300, 12, test_base.render_scale)
    test_base.text_align = AlphaSkiaTextAlign.CENTER
    test_base.text_baseline = AlphaSkiaTextBaseline.MIDDLE
    test_base.text_style = test_base.get_text_style(["Noto Serif", "Noto Music", "Noto Color Emoji"], 400, True)
    test_base.font_size = 12
    test_base.text_align = AlphaSkiaTextAlign.LEFT
    canvas.fill_text("Guitar Standard Tuning", test_base.text_style, test_base.font_size, 35, 4.5659942626953125, test_base.text_align, test_base.text_baseline)
    test_base.text_align = AlphaSkiaTextAlign.CENTER
    test_base.text_baseline = AlphaSkiaTextBaseline.MIDDLE
    return canvas.end_render()


def draw_music_sheet_part3(canvas: AlphaSkiaCanvas) -> AlphaSkiaImage:
    canvas.begin_render(1300, 285, test_base.render_scale)
    canvas.color = AlphaSkiaCanvas.rgba_to_color(0, 0, 0, 255)
    test_base.text_align = AlphaSkiaTextAlign.LEFT
    test_base.text_style = test_base.get_text_style(["Noto Serif", "Noto Music", "Noto Color Emoji"], 700, False)
    test_base.font_size = 14
    test_base.text_baseline = AlphaSkiaTextBaseline.TOP
    canvas.fill_text("\ue1d5", test_base.music_text_style, test_base.music_font_size * 0.5, 117.79200744628906, 25, AlphaSkiaTextAlign.CENTER, AlphaSkiaTextBaseline.ALPHABETIC)
    canvas.fill_text("= 120", test_base.text_style, test_base.font_size, 125.79200744628906, 12, test_base.text_align, test_base.text_baseline)
    test_base.text_style = test_base.get_text_style(["Noto Serif", "Noto Music", "Noto Color Emoji"], 400, True)
    test_base.font_size = 12
    test_base.text_align = AlphaSkiaTextAlign.LEFT
    canvas.fill_text("Fallback Font (\ud834\udd1e \ud834\udd5f \ud83c\udfb8 \ud83e\udd18\ud83c\udffb)", test_base.text_style, test_base.font_size, 885.7920074462891, 30, test_base.text_align, test_base.text_baseline)
    test_base.text_align = AlphaSkiaTextAlign.LEFT
    test_base.text_baseline = AlphaSkiaTextBaseline.TOP
    canvas.fill_text("\ueaa4", test_base.music_text_style, test_base.music_font_size * 1.2, 722.7920074462891, 53.5199951171875, AlphaSkiaTextAlign.LEFT, AlphaSkiaTextBaseline.ALPHABETIC)
    canvas.fill_text("\ueaa4", test_base.music_text_style, test_base.music_font_size * 1.2, 733.592007446289, 53.5199951171875, AlphaSkiaTextAlign.LEFT, AlphaSkiaTextBaseline.ALPHABETIC)
    canvas.fill_text("\ueaa4", test_base.music_text_style, test_base.music_font_size * 1.2, 744.3920074462891, 53.5199951171875, AlphaSkiaTextAlign.LEFT, AlphaSkiaTextBaseline.ALPHABETIC)
    canvas.fill_text("\ueaa4", test_base.music_text_style, test_base.music_font_size * 1.2, 755.192007446289, 53.5199951171875, AlphaSkiaTextAlign.LEFT, AlphaSkiaTextBaseline.ALPHABETIC)
    canvas.fill_text("\ueaa4", test_base.music_text_style, test_base.music_font_size * 1.2, 765.9920074462891, 53.5199951171875, AlphaSkiaTextAlign.LEFT, AlphaSkiaTextBaseline.ALPHABETIC)
    canvas.fill_text("\ueaa4", test_base.music_text_style, test_base.music_font_size * 1.2, 776.7920074462891, 53.5199951171875, AlphaSkiaTextAlign.LEFT, AlphaSkiaTextBaseline.ALPHABETIC)
    canvas.fill_text("\ueaa4", test_base.music_text_style, test_base.music_font_size * 1.2, 787.592007446289, 53.5199951171875, AlphaSkiaTextAlign.LEFT, AlphaSkiaTextBaseline.ALPHABETIC)
    canvas.fill_text("\ueaa4", test_base.music_text_style, test_base.music_font_size * 1.2, 798.3920074462891, 53.5199951171875, AlphaSkiaTextAlign.LEFT, AlphaSkiaTextBaseline.ALPHABETIC)
    canvas.fill_text("\ueaa4", test_base.music_text_style, test_base.music_font_size * 1.2, 809.192007446289, 53.5199951171875, AlphaSkiaTextAlign.LEFT, AlphaSkiaTextBaseline.ALPHABETIC)
    canvas.fill_text("\ueaa4", test_base.music_text_style, test_base.music_font_size * 1.2, 819.9920074462891, 53.5199951171875, AlphaSkiaTextAlign.LEFT, AlphaSkiaTextBaseline.ALPHABETIC)
    canvas.color = AlphaSkiaCanvas.rgba_to_color(165, 165, 165, 255)
    canvas.fill_rect(48, 87, 259, 1.04)
    canvas.fill_rect(48, 96, 259, 1.04)
    canvas.fill_rect(48, 105, 259, 1.04)
    canvas.fill_rect(48, 114, 259, 1.04)
    canvas.fill_rect(48, 123, 259, 1.04)
    canvas.color = AlphaSkiaCanvas.rgba_to_color(0, 0, 0, 255)
    canvas.color = AlphaSkiaCanvas.rgba_to_color(153, 51, 204, 100)
    canvas.fill_rect(48, 87.9199951171875, 1, 36.000000000000014)
    canvas.color = AlphaSkiaCanvas.rgba_to_color(0, 0, 0, 255)
    canvas.fill_text("\ue050", test_base.music_text_style, test_base.music_font_size * 1, 55, 115.43999511718751, AlphaSkiaTextAlign.LEFT, AlphaSkiaTextBaseline.ALPHABETIC)
    canvas.fill_text("\ue084", test_base.music_text_style, test_base.music_font_size * 1, 88, 96.91999511718751, AlphaSkiaTextAlign.LEFT, AlphaSkiaTextBaseline.ALPHABETIC)
    canvas.fill_text("\ue084", test_base.music_text_style, test_base.music_font_size * 1, 88, 114.91999511718751, AlphaSkiaTextAlign.LEFT, AlphaSkiaTextBaseline.ALPHABETIC)
    canvas.color = AlphaSkiaCanvas.rgba_to_color(200, 0, 0, 255)
    test_base.text_baseline = AlphaSkiaTextBaseline.TOP
    test_base.text_style = test_base.get_text_style(["Noto Sans", "Noto Music", "Noto Color Emoji"], 400, False)
    test_base.font_size = 11
    canvas.fill_text("1", test_base.text_style, test_base.font_size, 102, 76.5699951171875, test_base.text_align, test_base.text_baseline)
    test_base.text_baseline = AlphaSkiaTextBaseline.TOP
    canvas.color = AlphaSkiaCanvas.rgba_to_color(0, 0, 0, 255)
    canvas.color = AlphaSkiaCanvas.rgba_to_color(165, 165, 165, 255)
    canvas.color = AlphaSkiaCanvas.rgba_to_color(0, 0, 0, 255)
    canvas.fill_text("\ue0a4", test_base.music_text_style, test_base.music_font_size * 1, 113.29200744628906, 105.91999511718751, AlphaSkiaTextAlign.LEFT, AlphaSkiaTextBaseline.ALPHABETIC)
    canvas.fill_text("\ue272", test_base.music_text_style, test_base.music_font_size * 0.75, 134.16515249341666, 105.91999511718751, AlphaSkiaTextAlign.LEFT, AlphaSkiaTextBaseline.ALPHABETIC)
    canvas.color = AlphaSkiaCanvas.rgba_to_color(165, 165, 165, 255)
    canvas.color = AlphaSkiaCanvas.rgba_to_color(0, 0, 0, 255)
    canvas.fill_text("\ue0a4", test_base.music_text_style, test_base.music_font_size * 0.75, 142.16515249341666, 106.91999511718751, AlphaSkiaTextAlign.LEFT, AlphaSkiaTextBaseline.ALPHABETIC)
    canvas.begin_path()
    canvas.move_to(117.79200744628906, 101.91999511718751)
    canvas.line_to(132.06224568469634, 91.42713139901187)
    canvas.line_to(145.54015249341666, 102.91999511718751)
    canvas.stroke()
    canvas.color = AlphaSkiaCanvas.rgba_to_color(165, 165, 165, 255)
    canvas.color = AlphaSkiaCanvas.rgba_to_color(0, 0, 0, 255)
    canvas.fill_text("\ue0a4", test_base.music_text_style, test_base.music_font_size * 1, 153.54015249341666, 105.91999511718751, AlphaSkiaTextAlign.LEFT, AlphaSkiaTextBaseline.ALPHABETIC)
    canvas.color = AlphaSkiaCanvas.rgba_to_color(165, 165, 165, 255)
    canvas.color = AlphaSkiaCanvas.rgba_to_color(0, 0, 0, 255)
    canvas.fill_text("\ue0a4", test_base.music_text_style, test_base.music_font_size * 0.75, 182.41329754054425, 102.41999511718751, AlphaSkiaTextAlign.LEFT, AlphaSkiaTextBaseline.ALPHABETIC)
    canvas.begin_path()
    canvas.move_to(158.04015249341666, 101.91999511718751)
    canvas.line_to(170.53765225640643, 89.25646922337823)
    canvas.line_to(185.78829754054425, 98.41999511718751)
    canvas.stroke()
    canvas.color = AlphaSkiaCanvas.rgba_to_color(165, 165, 165, 255)
    canvas.color = AlphaSkiaCanvas.rgba_to_color(0, 0, 0, 255)
    canvas.fill_text("\ue0a4", test_base.music_text_style, test_base.music_font_size * 1, 193.78829754054425, 105.91999511718751, AlphaSkiaTextAlign.LEFT, AlphaSkiaTextBaseline.ALPHABETIC)
    canvas.fill_text("\ue262", test_base.music_text_style, test_base.music_font_size * 0.75, 214.66144258767181, 101.41999511718751, AlphaSkiaTextAlign.LEFT, AlphaSkiaTextBaseline.ALPHABETIC)
    canvas.color = AlphaSkiaCanvas.rgba_to_color(165, 165, 165, 255)
    canvas.color = AlphaSkiaCanvas.rgba_to_color(0, 0, 0, 255)
    canvas.fill_text("\ue0a4", test_base.music_text_style, test_base.music_font_size * 0.75, 222.66144258767181, 102.41999511718751, AlphaSkiaTextAlign.LEFT, AlphaSkiaTextBaseline.ALPHABETIC)
    canvas.begin_path()
    canvas.move_to(198.28829754054425, 101.91999511718751)
    canvas.line_to(210.785797303534, 89.25646922337823)
    canvas.line_to(226.03644258767181, 98.41999511718751)
    canvas.stroke()
    canvas.color = AlphaSkiaCanvas.rgba_to_color(165, 165, 165, 255)
    canvas.color = AlphaSkiaCanvas.rgba_to_color(0, 0, 0, 255)
    canvas.fill_text("\ue0a4", test_base.music_text_style, test_base.music_font_size * 1, 234.03644258767181, 105.91999511718751, AlphaSkiaTextAlign.LEFT, AlphaSkiaTextBaseline.ALPHABETIC)
    canvas.color = AlphaSkiaCanvas.rgba_to_color(165, 165, 165, 255)
    canvas.color = AlphaSkiaCanvas.rgba_to_color(0, 0, 0, 255)
    canvas.fill_text("\ue0a4", test_base.music_text_style, test_base.music_font_size * 0.75, 256.3932212938359, 97.91999511718751, AlphaSkiaTextAlign.LEFT, AlphaSkiaTextBaseline.ALPHABETIC)
    canvas.begin_path()
    canvas.move_to(238.53644258767181, 109.91999511718751)
    canvas.line_to(253.8393894465572, 114.87145189181567)
    canvas.line_to(259.7682212938359, 99.91999511718751)
    canvas.stroke()
    canvas.color = AlphaSkiaCanvas.rgba_to_color(165, 165, 165, 255)
    canvas.color = AlphaSkiaCanvas.rgba_to_color(0, 0, 0, 255)
    canvas.fill_text("\ue0a4", test_base.music_text_style, test_base.music_font_size * 1, 267.7682212938359, 105.91999511718751, AlphaSkiaTextAlign.LEFT, AlphaSkiaTextBaseline.ALPHABETIC)
    canvas.fill_text("\ue262", test_base.music_text_style, test_base.music_font_size * 0.75, 286.625, 96.91999511718751, AlphaSkiaTextAlign.LEFT, AlphaSkiaTextBaseline.ALPHABETIC)
    canvas.color = AlphaSkiaCanvas.rgba_to_color(165, 165, 165, 255)
    canvas.color = AlphaSkiaCanvas.rgba_to_color(0, 0, 0, 255)
    canvas.fill_text("\ue0a4", test_base.music_text_style, test_base.music_font_size * 0.75, 294.625, 97.91999511718751, AlphaSkiaTextAlign.LEFT, AlphaSkiaTextBaseline.ALPHABETIC)
    canvas.begin_path()
    canvas.move_to(272.2682212938359, 109.91999511718751)
    canvas.line_to(289.1186648773111, 115.17296188710615)
    canvas.line_to(298, 99.91999511718751)
    canvas.stroke()
    canvas.color = AlphaSkiaCanvas.rgba_to_color(153, 51, 204, 100)
    canvas.fill_rect(306, 87.9199951171875, 1, 36.000000000000014)
    canvas.color = AlphaSkiaCanvas.rgba_to_color(0, 0, 0, 255)
    canvas.line_width = 0.96
    canvas.begin_path()
    canvas.move_to(113.29200744628906, 105.91999511718751)
    canvas.line_to(113.29200744628906, 132.9199951171875)
    canvas.stroke()
    canvas.line_width = 1
    canvas.line_width = 0.96
    canvas.begin_path()
    canvas.move_to(153.54015249341666, 105.91999511718751)
    canvas.line_to(153.54015249341666, 132.9199951171875)
    canvas.stroke()
    canvas.line_width = 1
    canvas.line_width = 0.96
    canvas.begin_path()
    canvas.move_to(193.78829754054425, 105.91999511718751)
    canvas.line_to(193.78829754054425, 132.9199951171875)
    canvas.stroke()
    canvas.line_width = 1
    canvas.line_width = 0.96
    canvas.begin_path()
    canvas.move_to(243.03644258767181, 105.91999511718751)
    canvas.line_to(243.03644258767181, 78.91999511718751)
    canvas.stroke()
    canvas.line_width = 1
    canvas.begin_path()
    canvas.move_to(243.03644258767181, 78.91999511718751)
    canvas.line_to(276.7682212938359, 78.91999511718751)
    canvas.line_to(276.7682212938359, 82.91999511718751)
    canvas.line_to(243.03644258767181, 82.91999511718751)
    canvas.close_path()
    canvas.fill()
    canvas.line_width = 0.96
    canvas.begin_path()
    canvas.move_to(276.7682212938359, 105.91999511718751)
    canvas.line_to(276.7682212938359, 78.91999511718751)
    canvas.stroke()
    canvas.line_width = 1
    canvas.color = AlphaSkiaCanvas.rgba_to_color(0, 0, 0, 100)
    canvas.color = AlphaSkiaCanvas.rgba_to_color(165, 165, 165, 255)
    canvas.fill_rect(307, 87, 126, 1.04)
    canvas.fill_rect(307, 96, 126, 1.04)
    canvas.fill_rect(307, 105, 126, 1.04)
    canvas.fill_rect(307, 114, 126, 1.04)
    canvas.fill_rect(307, 123, 126, 1.04)
    canvas.color = AlphaSkiaCanvas.rgba_to_color(0, 0, 0, 100)
    canvas.color = AlphaSkiaCanvas.rgba_to_color(0, 0, 0, 255)
    canvas.color = AlphaSkiaCanvas.rgba_to_color(0, 0, 0, 100)
    canvas.color = AlphaSkiaCanvas.rgba_to_color(0, 0, 0, 255)
    canvas.color = AlphaSkiaCanvas.rgba_to_color(153, 51, 204, 100)
    canvas.color = AlphaSkiaCanvas.rgba_to_color(0, 0, 0, 255)
    canvas.color = AlphaSkiaCanvas.rgba_to_color(200, 0, 0, 255)
    test_base.text_baseline = AlphaSkiaTextBaseline.TOP
    test_base.text_style = test_base.get_text_style(["Noto Sans", "Noto Music", "Noto Color Emoji"], 400, False)
    test_base.font_size = 11
    canvas.fill_text("2", test_base.text_style, test_base.font_size, 307, 76.5699951171875, test_base.text_align, test_base.text_baseline)
    test_base.text_baseline = AlphaSkiaTextBaseline.TOP
    canvas.color = AlphaSkiaCanvas.rgba_to_color(0, 0, 0, 255)
    canvas.color = AlphaSkiaCanvas.rgba_to_color(165, 165, 165, 255)
    canvas.color = AlphaSkiaCanvas.rgba_to_color(0, 0, 0, 255)
    canvas.fill_text("\ue0a4", test_base.music_text_style, test_base.music_font_size * 1, 318.29200744628906, 96.91999511718751, AlphaSkiaTextAlign.LEFT, AlphaSkiaTextBaseline.ALPHABETIC)
    canvas.color = AlphaSkiaCanvas.rgba_to_color(165, 165, 165, 255)
    canvas.color = AlphaSkiaCanvas.rgba_to_color(0, 0, 0, 255)
    canvas.fill_text("\ue0a4", test_base.music_text_style, test_base.music_font_size * 1, 339.6478115199233, 96.91999511718751, AlphaSkiaTextAlign.LEFT, AlphaSkiaTextBaseline.ALPHABETIC)
    canvas.color = AlphaSkiaCanvas.rgba_to_color(165, 165, 165, 255)
    canvas.color = AlphaSkiaCanvas.rgba_to_color(0, 0, 0, 255)
    canvas.fill_text("\ue0a4", test_base.music_text_style, test_base.music_font_size * 1, 361.00361559355764, 119.41999511718751, AlphaSkiaTextAlign.LEFT, AlphaSkiaTextBaseline.ALPHABETIC)
    canvas.color = AlphaSkiaCanvas.rgba_to_color(165, 165, 165, 255)
    canvas.color = AlphaSkiaCanvas.rgba_to_color(0, 0, 0, 255)
    canvas.fill_text("\ue0a3", test_base.music_text_style, test_base.music_font_size * 1, 388.3056137319853, 114.91999511718751, AlphaSkiaTextAlign.LEFT, AlphaSkiaTextBaseline.ALPHABETIC)
    canvas.color = AlphaSkiaCanvas.rgba_to_color(153, 51, 204, 100)
    canvas.fill_rect(432, 87.9199951171875, 1, 36.000000000000014)
    canvas.color = AlphaSkiaCanvas.rgba_to_color(0, 0, 0, 255)
    canvas.line_width = 0.96
    canvas.begin_path()
    canvas.move_to(327.29200744628906, 96.91999511718751)
    canvas.line_to(327.29200744628906, 69.91999511718751)
    canvas.stroke()
    canvas.line_width = 1
    canvas.begin_path()
    canvas.move_to(327.29200744628906, 69.91999511718751)
    canvas.line_to(348.6478115199233, 74.91999511718751)
    canvas.line_to(348.6478115199233, 78.91999511718751)
    canvas.line_to(327.29200744628906, 73.91999511718751)
    canvas.close_path()
    canvas.fill()
    canvas.begin_path()
    canvas.move_to(327.29200744628906, 75.91999511718751)
    canvas.line_to(348.6478115199233, 80.91999511718751)
    canvas.line_to(348.6478115199233, 84.91999511718751)
    canvas.line_to(327.29200744628906, 79.91999511718751)
    canvas.close_path()
    canvas.fill()
    canvas.line_width = 0.96
    canvas.begin_path()
    canvas.move_to(348.6478115199233, 96.91999511718751)
    canvas.line_to(348.6478115199233, 74.91999511718751)
    canvas.stroke()
    canvas.line_width = 1
    canvas.begin_path()
    canvas.move_to(348.6478115199233, 74.91999511718751)
    canvas.line_to(370.00361559355764, 79.91999511718751)
    canvas.line_to(370.00361559355764, 83.91999511718751)
    canvas.line_to(348.6478115199233, 78.91999511718751)
    canvas.close_path()
    canvas.fill()
    canvas.line_width = 0.96
    canvas.begin_path()
    canvas.move_to(370.00361559355764, 119.41999511718751)
    canvas.line_to(370.00361559355764, 79.91999511718751)
    canvas.stroke()
    canvas.line_width = 1
    canvas.line_width = 0.96
    canvas.begin_path()
    canvas.move_to(397.3056137319853, 87.91999511718751)
    canvas.line_to(397.3056137319853, 114.91999511718751)
    canvas.stroke()
    canvas.line_width = 1
    canvas.color = AlphaSkiaCanvas.rgba_to_color(0, 0, 0, 100)
    canvas.color = AlphaSkiaCanvas.rgba_to_color(0, 0, 0, 255)
    test_base.text_align = AlphaSkiaTextAlign.CENTER
    test_base.text_baseline = AlphaSkiaTextBaseline.MIDDLE
    test_base.text_style = test_base.get_text_style(["Noto Serif", "Noto Music", "Noto Color Emoji"], 400, True)
    test_base.font_size = 12
    canvas.begin_path()
    canvas.move_to(327.29200744628906, 59)
    canvas.line_to(327.29200744628906, 54)
    canvas.line_to(355.9448143122817, 62)
    canvas.stroke()
    canvas.begin_path()
    canvas.move_to(368.65280686599266, 65)
    canvas.line_to(397.3056137319853, 72)
    canvas.line_to(397.3056137319853, 77)
    canvas.stroke()
    canvas.fill_text("3", test_base.text_style, test_base.font_size, 362.2988105891372, 63.91999511718751, test_base.text_align, test_base.text_baseline)
    test_base.text_align = AlphaSkiaTextAlign.LEFT
    test_base.text_baseline = AlphaSkiaTextBaseline.TOP
    canvas.color = AlphaSkiaCanvas.rgba_to_color(165, 165, 165, 255)
    canvas.fill_rect(433, 87, 192, 1.04)
    canvas.fill_rect(433, 96, 192, 1.04)
    canvas.fill_rect(433, 105, 192, 1.04)
    canvas.fill_rect(433, 114, 192, 1.04)
    canvas.fill_rect(433, 123, 192, 1.04)
    canvas.color = AlphaSkiaCanvas.rgba_to_color(0, 0, 0, 255)
    canvas.color = AlphaSkiaCanvas.rgba_to_color(153, 51, 204, 100)
    canvas.color = AlphaSkiaCanvas.rgba_to_color(0, 0, 0, 255)
    canvas.color = AlphaSkiaCanvas.rgba_to_color(200, 0, 0, 255)
    test_base.text_baseline = AlphaSkiaTextBaseline.TOP
    test_base.text_style = test_base.get_text_style(["Noto Sans", "Noto Music", "Noto Color Emoji"], 400, False)
    test_base.font_size = 11
    canvas.fill_text("3", test_base.text_style, test_base.font_size, 433, 76.5699951171875, test_base.text_align, test_base.text_baseline)
    test_base.text_baseline = AlphaSkiaTextBaseline.TOP
    canvas.color = AlphaSkiaCanvas.rgba_to_color(0, 0, 0, 255)
    canvas.color = AlphaSkiaCanvas.rgba_to_color(165, 165, 165, 255)
    canvas.color = AlphaSkiaCanvas.rgba_to_color(0, 0, 0, 255)
    canvas.fill_text("\ue0a4", test_base.music_text_style, test_base.music_font_size * 1, 457.510009765625, 114.91999511718751, AlphaSkiaTextAlign.LEFT, AlphaSkiaTextBaseline.ALPHABETIC)
    canvas.fill_text("\ue0a4", test_base.music_text_style, test_base.music_font_size * 1, 457.510009765625, 101.41999511718751, AlphaSkiaTextAlign.LEFT, AlphaSkiaTextBaseline.ALPHABETIC)
    canvas.fill_text("\ue0a4", test_base.music_text_style, test_base.music_font_size * 1, 457.510009765625, 92.4199951171875, AlphaSkiaTextAlign.LEFT, AlphaSkiaTextBaseline.ALPHABETIC)
    canvas.begin_rotate(489.00750732421875, 129.9199951171875, -90)
    canvas.fill_text("\ueaa4", test_base.music_text_style, test_base.music_font_size * 1.2, 0, 10.799999999999999, AlphaSkiaTextAlign.LEFT, AlphaSkiaTextBaseline.ALPHABETIC)
    canvas.fill_text("\ueaa4", test_base.music_text_style, test_base.music_font_size * 1.2, 10.799999999999999, 10.799999999999999, AlphaSkiaTextAlign.LEFT, AlphaSkiaTextBaseline.ALPHABETIC)
    canvas.fill_text("\ueaa4", test_base.music_text_style, test_base.music_font_size * 1.2, 21.599999999999998, 10.799999999999999, AlphaSkiaTextAlign.LEFT, AlphaSkiaTextBaseline.ALPHABETIC)
    canvas.fill_text("\ueaa4", test_base.music_text_style, test_base.music_font_size * 1.2, 32.4, 10.799999999999999, AlphaSkiaTextAlign.LEFT, AlphaSkiaTextBaseline.ALPHABETIC)
    canvas.end_rotate()
    canvas.begin_path()
    canvas.move_to(489.00750732421875, 137.9199951171875)
    canvas.line_to(493.00750732421875, 129.9199951171875)
    canvas.line_to(485.00750732421875, 129.9199951171875)
    canvas.close_path()
    canvas.fill()
    canvas.color = AlphaSkiaCanvas.rgba_to_color(165, 165, 165, 255)
    canvas.fill_rect(495.00750732421875, 132, 15, 1.04)
    canvas.color = AlphaSkiaCanvas.rgba_to_color(0, 0, 0, 255)
    canvas.fill_text("\ue0a4", test_base.music_text_style, test_base.music_font_size * 1, 498.00750732421875, 132.9199951171875, AlphaSkiaTextAlign.LEFT, AlphaSkiaTextBaseline.ALPHABETIC)
    canvas.fill_text("\ue0a4", test_base.music_text_style, test_base.music_font_size * 1, 498.00750732421875, 123.91999511718751, AlphaSkiaTextAlign.LEFT, AlphaSkiaTextBaseline.ALPHABETIC)
    canvas.fill_text("\ue0a4", test_base.music_text_style, test_base.music_font_size * 1, 498.00750732421875, 114.91999511718751, AlphaSkiaTextAlign.LEFT, AlphaSkiaTextBaseline.ALPHABETIC)
    canvas.fill_text("\ue0a4", test_base.music_text_style, test_base.music_font_size * 1, 498.00750732421875, 101.41999511718751, AlphaSkiaTextAlign.LEFT, AlphaSkiaTextBaseline.ALPHABETIC)
    canvas.fill_text("\ue0a4", test_base.music_text_style, test_base.music_font_size * 1, 498.00750732421875, 92.4199951171875, AlphaSkiaTextAlign.LEFT, AlphaSkiaTextBaseline.ALPHABETIC)
    canvas.color = AlphaSkiaCanvas.rgba_to_color(165, 165, 165, 255)
    canvas.fill_rect(535.5050048828125, 132, 15, 1.04)
    canvas.fill_rect(535.5050048828125, 141, 15, 1.04)
    canvas.color = AlphaSkiaCanvas.rgba_to_color(0, 0, 0, 255)
    canvas.fill_text("\ue0a4", test_base.music_text_style, test_base.music_font_size * 1, 538.5050048828125, 141.9199951171875, AlphaSkiaTextAlign.LEFT, AlphaSkiaTextBaseline.ALPHABETIC)
    canvas.fill_text("\ue0a4", test_base.music_text_style, test_base.music_font_size * 1, 538.5050048828125, 123.91999511718751, AlphaSkiaTextAlign.LEFT, AlphaSkiaTextBaseline.ALPHABETIC)
    canvas.fill_text("\ue0a4", test_base.music_text_style, test_base.music_font_size * 1, 538.5050048828125, 110.41999511718751, AlphaSkiaTextAlign.LEFT, AlphaSkiaTextBaseline.ALPHABETIC)
    canvas.begin_rotate(558.0025024414062, 95.41999511718751, 90)
    canvas.fill_text("\ueaa4", test_base.music_text_style, test_base.music_font_size * 1.2, 0, 10.799999999999999, AlphaSkiaTextAlign.LEFT, AlphaSkiaTextBaseline.ALPHABETIC)
    canvas.fill_text("\ueaa4", test_base.music_text_style, test_base.music_font_size * 1.2, 10.799999999999999, 10.799999999999999, AlphaSkiaTextAlign.LEFT, AlphaSkiaTextBaseline.ALPHABETIC)
    canvas.fill_text("\ueaa4", test_base.music_text_style, test_base.music_font_size * 1.2, 21.599999999999998, 10.799999999999999, AlphaSkiaTextAlign.LEFT, AlphaSkiaTextBaseline.ALPHABETIC)
    canvas.fill_text("\ueaa4", test_base.music_text_style, test_base.music_font_size * 1.2, 32.4, 10.799999999999999, AlphaSkiaTextAlign.LEFT, AlphaSkiaTextBaseline.ALPHABETIC)
    canvas.fill_text("\ueaa4", test_base.music_text_style, test_base.music_font_size * 1.2, 43.199999999999996, 10.799999999999999, AlphaSkiaTextAlign.LEFT, AlphaSkiaTextBaseline.ALPHABETIC)
    canvas.end_rotate()
    canvas.begin_path()
    canvas.move_to(558.0025024414062, 87.41999511718751)
    canvas.line_to(562.0025024414062, 95.41999511718751)
    canvas.line_to(554.0025024414062, 95.41999511718751)
    canvas.close_path()
    canvas.fill()
    canvas.fill_text("\ue262", test_base.music_text_style, test_base.music_font_size * 1, 569.0025024414062, 101.41999511718751, AlphaSkiaTextAlign.LEFT, AlphaSkiaTextBaseline.ALPHABETIC)
    canvas.color = AlphaSkiaCanvas.rgba_to_color(165, 165, 165, 255)
    canvas.fill_rect(576.0025024414062, 132, 15, 1.04)
    canvas.fill_rect(576.0025024414062, 141, 15, 1.04)
    canvas.color = AlphaSkiaCanvas.rgba_to_color(0, 0, 0, 255)
    canvas.fill_text("\ue0a4", test_base.music_text_style, test_base.music_font_size * 1, 579.0025024414062, 141.9199951171875, AlphaSkiaTextAlign.LEFT, AlphaSkiaTextBaseline.ALPHABETIC)
    canvas.fill_text("\ue0a4", test_base.music_text_style, test_base.music_font_size * 1, 579.0025024414062, 123.91999511718751, AlphaSkiaTextAlign.LEFT, AlphaSkiaTextBaseline.ALPHABETIC)
    canvas.fill_text("\ue0a4", test_base.music_text_style, test_base.music_font_size * 1, 579.0025024414062, 110.41999511718751, AlphaSkiaTextAlign.LEFT, AlphaSkiaTextBaseline.ALPHABETIC)
    canvas.fill_text("\ue0a4", test_base.music_text_style, test_base.music_font_size * 1, 579.0025024414062, 101.41999511718751, AlphaSkiaTextAlign.LEFT, AlphaSkiaTextBaseline.ALPHABETIC)
    canvas.fill_text("\ue0a4", test_base.music_text_style, test_base.music_font_size * 1, 579.0025024414062, 92.4199951171875, AlphaSkiaTextAlign.LEFT, AlphaSkiaTextBaseline.ALPHABETIC)
    canvas.color = AlphaSkiaCanvas.rgba_to_color(153, 51, 204, 100)
    canvas.fill_rect(624, 87.9199951171875, 1, 36.000000000000014)
    canvas.color = AlphaSkiaCanvas.rgba_to_color(0, 0, 0, 255)
    canvas.line_width = 0.96
    canvas.begin_path()
    canvas.move_to(457.510009765625, 92.4199951171875)
    canvas.line_to(457.510009765625, 141.9199951171875)
    canvas.stroke()
    canvas.line_width = 1
    canvas.line_width = 0.96
    canvas.begin_path()
    canvas.move_to(507.00750732421875, 65.4199951171875)
    canvas.line_to(507.00750732421875, 132.9199951171875)
    canvas.stroke()
    canvas.line_width = 1
    canvas.line_width = 0.96
    canvas.begin_path()
    canvas.move_to(547.5050048828125, 83.41999511718751)
    canvas.line_to(547.5050048828125, 141.9199951171875)
    canvas.stroke()
    canvas.line_width = 1
    canvas.line_width = 0.96
    canvas.begin_path()
    canvas.move_to(588.0025024414062, 65.4199951171875)
    canvas.line_to(588.0025024414062, 141.9199951171875)
    canvas.stroke()
    canvas.line_width = 1
    canvas.color = AlphaSkiaCanvas.rgba_to_color(0, 0, 0, 100)
    canvas.color = AlphaSkiaCanvas.rgba_to_color(165, 165, 165, 255)
    canvas.fill_rect(625, 87, 82, 1.04)
    canvas.fill_rect(625, 96, 82, 1.04)
    canvas.fill_rect(625, 105, 82, 1.04)
    canvas.fill_rect(625, 114, 82, 1.04)
    canvas.fill_rect(625, 123, 82, 1.04)
    canvas.color = AlphaSkiaCanvas.rgba_to_color(0, 0, 0, 100)
    canvas.color = AlphaSkiaCanvas.rgba_to_color(0, 0, 0, 255)
    canvas.color = AlphaSkiaCanvas.rgba_to_color(0, 0, 0, 100)
    canvas.color = AlphaSkiaCanvas.rgba_to_color(0, 0, 0, 255)
    canvas.color = AlphaSkiaCanvas.rgba_to_color(153, 51, 204, 100)
    canvas.color = AlphaSkiaCanvas.rgba_to_color(0, 0, 0, 255)
    canvas.color = AlphaSkiaCanvas.rgba_to_color(200, 0, 0, 255)
    test_base.text_baseline = AlphaSkiaTextBaseline.TOP
    test_base.text_style = test_base.get_text_style(["Noto Sans", "Noto Music", "Noto Color Emoji"], 400, False)
    test_base.font_size = 11
    canvas.fill_text("4", test_base.text_style, test_base.font_size, 625, 76.5699951171875, test_base.text_align, test_base.text_baseline)
    test_base.text_baseline = AlphaSkiaTextBaseline.TOP
    canvas.color = AlphaSkiaCanvas.rgba_to_color(0, 0, 0, 255)
    canvas.fill_text("\ue4ef\ue4f0\ue4f0\ue4f0\ue4f1", test_base.music_text_style, test_base.music_font_size * 1, 636.2920074462891, 105.91999511718751, AlphaSkiaTextAlign.LEFT, AlphaSkiaTextBaseline.ALPHABETIC)
    canvas.fill_text("\ue083", test_base.music_text_style, test_base.music_font_size * 1, 666.2920074462891, 74, AlphaSkiaTextAlign.CENTER, AlphaSkiaTextBaseline.ALPHABETIC)
    canvas.color = AlphaSkiaCanvas.rgba_to_color(0, 0, 0, 100)
    canvas.color = AlphaSkiaCanvas.rgba_to_color(0, 0, 0, 255)
    canvas.color = AlphaSkiaCanvas.rgba_to_color(0, 0, 0, 100)
    canvas.color = AlphaSkiaCanvas.rgba_to_color(0, 0, 0, 255)
    canvas.color = AlphaSkiaCanvas.rgba_to_color(0, 0, 0, 100)
    canvas.color = AlphaSkiaCanvas.rgba_to_color(0, 0, 0, 255)
    canvas.color = AlphaSkiaCanvas.rgba_to_color(153, 51, 204, 100)
    canvas.fill_rect(706, 87.9199951171875, 1, 36.000000000000014)
    canvas.color = AlphaSkiaCanvas.rgba_to_color(0, 0, 0, 255)
    canvas.color = AlphaSkiaCanvas.rgba_to_color(0, 0, 0, 100)
    canvas.color = AlphaSkiaCanvas.rgba_to_color(165, 165, 165, 255)
    canvas.fill_rect(707, 87, 163, 1.04)
    canvas.fill_rect(707, 96, 163, 1.04)
    canvas.fill_rect(707, 105, 163, 1.04)
    canvas.fill_rect(707, 114, 163, 1.04)
    canvas.fill_rect(707, 123, 163, 1.04)
    canvas.color = AlphaSkiaCanvas.rgba_to_color(0, 0, 0, 100)
    canvas.color = AlphaSkiaCanvas.rgba_to_color(0, 0, 0, 255)
    canvas.color = AlphaSkiaCanvas.rgba_to_color(0, 0, 0, 100)
    canvas.color = AlphaSkiaCanvas.rgba_to_color(0, 0, 0, 255)
    canvas.color = AlphaSkiaCanvas.rgba_to_color(153, 51, 204, 100)
    canvas.color = AlphaSkiaCanvas.rgba_to_color(0, 0, 0, 255)
    canvas.color = AlphaSkiaCanvas.rgba_to_color(200, 0, 0, 255)
    test_base.text_baseline = AlphaSkiaTextBaseline.TOP
    test_base.text_style = test_base.get_text_style(["Noto Sans", "Noto Music", "Noto Color Emoji"], 400, False)
    test_base.font_size = 11
    canvas.fill_text("7", test_base.text_style, test_base.font_size, 707, 76.5699951171875, test_base.text_align, test_base.text_baseline)
    test_base.text_baseline = AlphaSkiaTextBaseline.TOP
    canvas.color = AlphaSkiaCanvas.rgba_to_color(0, 0, 0, 255)
    canvas.color = AlphaSkiaCanvas.rgba_to_color(165, 165, 165, 255)
    canvas.color = AlphaSkiaCanvas.rgba_to_color(0, 0, 0, 255)
    canvas.fill_text("\ue0a4", test_base.music_text_style, test_base.music_font_size * 1, 718.2920074462891, 96.91999511718751, AlphaSkiaTextAlign.LEFT, AlphaSkiaTextBaseline.ALPHABETIC)
    canvas.color = AlphaSkiaCanvas.rgba_to_color(165, 165, 165, 255)
    canvas.color = AlphaSkiaCanvas.rgba_to_color(0, 0, 0, 255)
    canvas.fill_text("\ue0a4", test_base.music_text_style, test_base.music_font_size * 1, 754.8440055847168, 96.91999511718751, AlphaSkiaTextAlign.LEFT, AlphaSkiaTextBaseline.ALPHABETIC)
    canvas.color = AlphaSkiaCanvas.rgba_to_color(165, 165, 165, 255)
    canvas.color = AlphaSkiaCanvas.rgba_to_color(0, 0, 0, 255)
    canvas.fill_text("\ue0a4", test_base.music_text_style, test_base.music_font_size * 1, 791.3960037231445, 96.91999511718751, AlphaSkiaTextAlign.LEFT, AlphaSkiaTextBaseline.ALPHABETIC)
    canvas.color = AlphaSkiaCanvas.rgba_to_color(165, 165, 165, 255)
    canvas.color = AlphaSkiaCanvas.rgba_to_color(0, 0, 0, 255)
    canvas.fill_text("\ue0a4", test_base.music_text_style, test_base.music_font_size * 1, 827.9480018615723, 96.91999511718751, AlphaSkiaTextAlign.LEFT, AlphaSkiaTextBaseline.ALPHABETIC)
    canvas.color = AlphaSkiaCanvas.rgba_to_color(153, 51, 204, 100)
    canvas.fill_rect(869, 87.9199951171875, 1, 36.000000000000014)
    canvas.color = AlphaSkiaCanvas.rgba_to_color(0, 0, 0, 255)
    canvas.line_width = 0.96
    canvas.begin_path()
    canvas.move_to(718.2920074462891, 96.91999511718751)
    canvas.line_to(718.2920074462891, 123.91999511718751)
    canvas.stroke()
    canvas.line_width = 1
    canvas.line_width = 0.96
    canvas.begin_path()
    canvas.move_to(754.8440055847168, 96.91999511718751)
    canvas.line_to(754.8440055847168, 123.91999511718751)
    canvas.stroke()
    canvas.line_width = 1
    canvas.line_width = 0.96
    canvas.begin_path()
    canvas.move_to(791.3960037231445, 96.91999511718751)
    canvas.line_to(791.3960037231445, 123.91999511718751)
    canvas.stroke()
    canvas.line_width = 1
    canvas.line_width = 0.96
    canvas.begin_path()
    canvas.move_to(827.9480018615723, 96.91999511718751)
    canvas.line_to(827.9480018615723, 123.91999511718751)
    canvas.stroke()
    canvas.line_width = 1
    canvas.color = AlphaSkiaCanvas.rgba_to_color(0, 0, 0, 100)
    canvas.color = AlphaSkiaCanvas.rgba_to_color(165, 165, 165, 255)
    canvas.fill_rect(870, 87, 60, 1.04)
    canvas.fill_rect(870, 96, 60, 1.04)
    canvas.fill_rect(870, 105, 60, 1.04)
    canvas.fill_rect(870, 114, 60, 1.04)
    canvas.fill_rect(870, 123, 60, 1.04)
    canvas.color = AlphaSkiaCanvas.rgba_to_color(0, 0, 0, 100)
    canvas.color = AlphaSkiaCanvas.rgba_to_color(0, 0, 0, 255)
    canvas.color = AlphaSkiaCanvas.rgba_to_color(0, 0, 0, 100)
    canvas.color = AlphaSkiaCanvas.rgba_to_color(0, 0, 0, 255)
    canvas.color = AlphaSkiaCanvas.rgba_to_color(153, 51, 204, 100)
    canvas.color = AlphaSkiaCanvas.rgba_to_color(0, 0, 0, 255)
    canvas.color = AlphaSkiaCanvas.rgba_to_color(200, 0, 0, 255)
    test_base.text_baseline = AlphaSkiaTextBaseline.TOP
    test_base.text_style = test_base.get_text_style(["Noto Sans", "Noto Music", "Noto Color Emoji"], 400, False)
    test_base.font_size = 11
    canvas.fill_text("8", test_base.text_style, test_base.font_size, 870, 76.5699951171875, test_base.text_align, test_base.text_baseline)
    test_base.text_baseline = AlphaSkiaTextBaseline.TOP
    canvas.color = AlphaSkiaCanvas.rgba_to_color(0, 0, 0, 255)
    canvas.color = AlphaSkiaCanvas.rgba_to_color(165, 165, 165, 255)
    canvas.color = AlphaSkiaCanvas.rgba_to_color(0, 0, 0, 255)
    canvas.fill_text("\ue0a4", test_base.music_text_style, test_base.music_font_size * 1, 881.2920074462891, 96.91999511718751, AlphaSkiaTextAlign.LEFT, AlphaSkiaTextBaseline.ALPHABETIC)
    canvas.color = AlphaSkiaCanvas.rgba_to_color(153, 51, 204, 100)
    canvas.fill_rect(922, 87.9199951171875, 1, 36.000000000000014)
    canvas.fill_rect(926, 87.9199951171875, 4, 36.000000000000014)
    canvas.color = AlphaSkiaCanvas.rgba_to_color(0, 0, 0, 255)
    canvas.line_width = 0.96
    canvas.begin_path()
    canvas.move_to(881.2920074462891, 96.91999511718751)
    canvas.line_to(881.2920074462891, 123.91999511718751)
    canvas.stroke()
    canvas.line_width = 1
    canvas.color = AlphaSkiaCanvas.rgba_to_color(0, 0, 0, 100)
    canvas.color = AlphaSkiaCanvas.rgba_to_color(0, 0, 0, 255)
    canvas.fill_text("\ueaa4", test_base.music_text_style, test_base.music_font_size * 1.2, 722.7920074462891, 161.4199951171875, AlphaSkiaTextAlign.LEFT, AlphaSkiaTextBaseline.ALPHABETIC)
    canvas.fill_text("\ueaa4", test_base.music_text_style, test_base.music_font_size * 1.2, 733.592007446289, 161.4199951171875, AlphaSkiaTextAlign.LEFT, AlphaSkiaTextBaseline.ALPHABETIC)
    canvas.fill_text("\ueaa4", test_base.music_text_style, test_base.music_font_size * 1.2, 744.3920074462891, 161.4199951171875, AlphaSkiaTextAlign.LEFT, AlphaSkiaTextBaseline.ALPHABETIC)
    canvas.fill_text("\ueaa4", test_base.music_text_style, test_base.music_font_size * 1.2, 755.192007446289, 161.4199951171875, AlphaSkiaTextAlign.LEFT, AlphaSkiaTextBaseline.ALPHABETIC)
    canvas.fill_text("\ueaa4", test_base.music_text_style, test_base.music_font_size * 1.2, 765.9920074462891, 161.4199951171875, AlphaSkiaTextAlign.LEFT, AlphaSkiaTextBaseline.ALPHABETIC)
    canvas.fill_text("\ueaa4", test_base.music_text_style, test_base.music_font_size * 1.2, 776.7920074462891, 161.4199951171875, AlphaSkiaTextAlign.LEFT, AlphaSkiaTextBaseline.ALPHABETIC)
    canvas.fill_text("\ueaa4", test_base.music_text_style, test_base.music_font_size * 1.2, 787.592007446289, 161.4199951171875, AlphaSkiaTextAlign.LEFT, AlphaSkiaTextBaseline.ALPHABETIC)
    canvas.fill_text("\ueaa4", test_base.music_text_style, test_base.music_font_size * 1.2, 798.3920074462891, 161.4199951171875, AlphaSkiaTextAlign.LEFT, AlphaSkiaTextBaseline.ALPHABETIC)
    canvas.fill_text("\ueaa4", test_base.music_text_style, test_base.music_font_size * 1.2, 809.192007446289, 161.4199951171875, AlphaSkiaTextAlign.LEFT, AlphaSkiaTextBaseline.ALPHABETIC)
    canvas.fill_text("\ueaa4", test_base.music_text_style, test_base.music_font_size * 1.2, 819.9920074462891, 161.4199951171875, AlphaSkiaTextAlign.LEFT, AlphaSkiaTextBaseline.ALPHABETIC)
    canvas.color = AlphaSkiaCanvas.rgba_to_color(165, 165, 165, 255)
    canvas.fill_rect(48, 216, 259, 1.04)
    canvas.fill_rect(48, 227, 259, 1.04)
    canvas.fill_rect(48, 238, 259, 1.04)
    canvas.fill_rect(48, 249, 66.07400512695312, 1.04)
    canvas.fill_rect(122.510009765625, 249, 31.81214141845703, 1.04)
    canvas.fill_rect(162.7581558227539, 249, 31.81214141845703, 1.04)
    canvas.fill_rect(203.0063018798828, 249, 31.8121337890625, 1.04)
    canvas.fill_rect(243.2544403076172, 249, 25.2957763671875, 1.04)
    canvas.fill_rect(276.98622131347656, 249, 30.013778686523438, 1.04)
    canvas.fill_rect(48, 260, 259, 1.04)
    canvas.fill_rect(48, 271, 259, 1.04)
    canvas.color = AlphaSkiaCanvas.rgba_to_color(0, 0, 0, 255)
    canvas.color = AlphaSkiaCanvas.rgba_to_color(153, 51, 204, 100)
    canvas.fill_rect(48, 216.3199951171875, 1, 54.99999999999994)
    canvas.color = AlphaSkiaCanvas.rgba_to_color(0, 0, 0, 255)
    canvas.fill_text("\ue06d", test_base.music_text_style, test_base.music_font_size * 0.9230769230769231, 54, 243.8199951171875, AlphaSkiaTextAlign.LEFT, AlphaSkiaTextBaseline.ALPHABETIC)
    test_base.text_baseline = AlphaSkiaTextBaseline.MIDDLE
    test_base.text_style = test_base.get_text_style(["Noto Sans", "Noto Music", "Noto Color Emoji"], 400, False)
    test_base.font_size = 13
    test_base.text_style = test_base.get_text_style(["Noto Sans", "Noto Music", "Noto Color Emoji"], 400, False)
    test_base.font_size = 11
    canvas.fill_text("", test_base.text_style, test_base.font_size, 124.510009765625, 249.3199951171875, test_base.text_align, test_base.text_baseline)
    test_base.text_style = test_base.get_text_style(["Noto Sans", "Noto Music", "Noto Color Emoji"], 400, False)
    test_base.font_size = 13
    canvas.fill_text("9", test_base.text_style, test_base.font_size, 114.07400512695312, 249.3199951171875, test_base.text_align, test_base.text_baseline)
    test_base.text_baseline = AlphaSkiaTextBaseline.TOP
    canvas.begin_path()
    canvas.begin_path()
    canvas.move_to(150.32215017408072, 206.7199951171875)
    canvas.line_to(147.32215017408072, 212.7199951171875)
    canvas.line_to(153.32215017408072, 212.7199951171875)
    canvas.close_path()
    canvas.fill()
    canvas.begin_path()
    canvas.move_to(123.510009765625, 249.3199951171875)
    canvas.bezier_curve_to(136.91607996985286, 249.3199951171875, 150.32215017408072, 249.3199951171875, 150.32215017408072, 212.7199951171875)
    canvas.stroke()
    test_base.text_style = test_base.get_text_style(["Noto Sans", "Noto Music", "Noto Color Emoji"], 400, False)
    test_base.font_size = 13
    canvas.fill_text("\u00bc", test_base.text_style, test_base.font_size, 145.47965139478384, 192.7199951171875, test_base.text_align, test_base.text_baseline)
    test_base.text_baseline = AlphaSkiaTextBaseline.MIDDLE
    test_base.text_style = test_base.get_text_style(["Noto Sans", "Noto Music", "Noto Color Emoji"], 400, False)
    test_base.font_size = 13
    test_base.text_style = test_base.get_text_style(["Noto Sans", "Noto Music", "Noto Color Emoji"], 400, False)
    test_base.font_size = 11
    canvas.fill_text("", test_base.text_style, test_base.font_size, 164.7581548127526, 249.3199951171875, test_base.text_align, test_base.text_baseline)
    test_base.text_style = test_base.get_text_style(["Noto Sans", "Noto Music", "Noto Color Emoji"], 400, False)
    test_base.font_size = 13
    canvas.fill_text("9", test_base.text_style, test_base.font_size, 154.32215017408072, 249.3199951171875, test_base.text_align, test_base.text_baseline)
    test_base.text_baseline = AlphaSkiaTextBaseline.TOP
    canvas.begin_path()
    canvas.begin_path()
    canvas.move_to(190.5702952212083, 200.7199951171875)
    canvas.line_to(187.5702952212083, 206.7199951171875)
    canvas.line_to(193.5702952212083, 206.7199951171875)
    canvas.close_path()
    canvas.fill()
    canvas.begin_path()
    canvas.move_to(163.7581548127526, 249.3199951171875)
    canvas.bezier_curve_to(177.16422501698045, 249.3199951171875, 190.5702952212083, 249.3199951171875, 190.5702952212083, 206.7199951171875)
    canvas.stroke()
    test_base.text_style = test_base.get_text_style(["Noto Sans", "Noto Music", "Noto Color Emoji"], 400, False)
    test_base.font_size = 13
    canvas.fill_text("\u00bd", test_base.text_style, test_base.font_size, 185.55879772364972, 186.7199951171875, test_base.text_align, test_base.text_baseline)
    test_base.text_baseline = AlphaSkiaTextBaseline.MIDDLE
    test_base.text_style = test_base.get_text_style(["Noto Sans", "Noto Music", "Noto Color Emoji"], 400, False)
    test_base.font_size = 13
    test_base.text_style = test_base.get_text_style(["Noto Sans", "Noto Music", "Noto Color Emoji"], 400, False)
    test_base.font_size = 11
    canvas.fill_text("", test_base.text_style, test_base.font_size, 205.0062998598802, 249.3199951171875, test_base.text_align, test_base.text_baseline)
    test_base.text_style = test_base.get_text_style(["Noto Sans", "Noto Music", "Noto Color Emoji"], 400, False)
    test_base.font_size = 13
    canvas.fill_text("9", test_base.text_style, test_base.font_size, 194.5702952212083, 249.3199951171875, test_base.text_align, test_base.text_baseline)
    test_base.text_baseline = AlphaSkiaTextBaseline.TOP
    canvas.begin_path()
    canvas.begin_path()
    canvas.move_to(230.81844026833588, 188.7199951171875)
    canvas.line_to(227.81844026833588, 194.7199951171875)
    canvas.line_to(233.81844026833588, 194.7199951171875)
    canvas.close_path()
    canvas.fill()
    canvas.begin_path()
    canvas.move_to(204.0062998598802, 249.3199951171875)
    canvas.bezier_curve_to(217.41237006410802, 249.3199951171875, 230.81844026833588, 249.3199951171875, 230.81844026833588, 194.7199951171875)
    canvas.stroke()
    test_base.text_style = test_base.get_text_style(["Noto Sans", "Noto Music", "Noto Color Emoji"], 400, False)
    test_base.font_size = 13
    canvas.fill_text("full", test_base.text_style, test_base.font_size, 221.2114380100351, 174.7199951171875, test_base.text_align, test_base.text_baseline)
    test_base.text_baseline = AlphaSkiaTextBaseline.MIDDLE
    test_base.text_style = test_base.get_text_style(["Noto Sans", "Noto Music", "Noto Color Emoji"], 400, False)
    test_base.font_size = 13
    test_base.text_style = test_base.get_text_style(["Noto Sans", "Noto Music", "Noto Color Emoji"], 400, False)
    test_base.font_size = 11
    canvas.fill_text("", test_base.text_style, test_base.font_size, 245.25444490700775, 249.3199951171875, test_base.text_align, test_base.text_baseline)
    test_base.text_style = test_base.get_text_style(["Noto Sans", "Noto Music", "Noto Color Emoji"], 400, False)
    test_base.font_size = 13
    canvas.fill_text("9", test_base.text_style, test_base.font_size, 234.81844026833588, 249.3199951171875, test_base.text_align, test_base.text_baseline)
    test_base.text_baseline = AlphaSkiaTextBaseline.TOP
    canvas.begin_path()
    canvas.begin_path()
    canvas.move_to(264.55021897449996, 176.7199951171875)
    canvas.line_to(261.55021897449996, 182.7199951171875)
    canvas.line_to(267.55021897449996, 182.7199951171875)
    canvas.close_path()
    canvas.fill()
    canvas.begin_path()
    canvas.move_to(244.25444490700775, 249.3199951171875)
    canvas.bezier_curve_to(254.40233194075387, 249.3199951171875, 264.55021897449996, 249.3199951171875, 264.55021897449996, 182.7199951171875)
    canvas.stroke()
    test_base.text_style = test_base.get_text_style(["Noto Sans", "Noto Music", "Noto Color Emoji"], 400, False)
    test_base.font_size = 13
    canvas.fill_text("1\u00bd", test_base.text_style, test_base.font_size, 255.82071915760542, 162.7199951171875, test_base.text_align, test_base.text_baseline)
    test_base.text_baseline = AlphaSkiaTextBaseline.MIDDLE
    test_base.text_style = test_base.get_text_style(["Noto Sans", "Noto Music", "Noto Color Emoji"], 400, False)
    test_base.font_size = 13
    test_base.text_style = test_base.get_text_style(["Noto Sans", "Noto Music", "Noto Color Emoji"], 400, False)
    test_base.font_size = 11
    canvas.fill_text("", test_base.text_style, test_base.font_size, 278.98622361317183, 249.3199951171875, test_base.text_align, test_base.text_baseline)
    test_base.text_style = test_base.get_text_style(["Noto Sans", "Noto Music", "Noto Color Emoji"], 400, False)
    test_base.font_size = 13
    canvas.fill_text("9", test_base.text_style, test_base.font_size, 268.55021897449996, 249.3199951171875, test_base.text_align, test_base.text_baseline)
    test_base.text_baseline = AlphaSkiaTextBaseline.TOP
    canvas.begin_path()
    canvas.begin_path()
    canvas.move_to(302, 164.7199951171875)
    canvas.line_to(299, 170.7199951171875)
    canvas.line_to(305, 170.7199951171875)
    canvas.close_path()
    canvas.fill()
    canvas.begin_path()
    canvas.move_to(277.98622361317183, 249.3199951171875)
    canvas.bezier_curve_to(289.99311180658594, 249.3199951171875, 302, 249.3199951171875, 302, 170.7199951171875)
    canvas.stroke()
    test_base.text_style = test_base.get_text_style(["Noto Sans", "Noto Music", "Noto Color Emoji"], 400, False)
    test_base.font_size = 13
    canvas.fill_text("2", test_base.text_style, test_base.font_size, 298.28199768066406, 150.7199951171875, test_base.text_align, test_base.text_baseline)
    canvas.color = AlphaSkiaCanvas.rgba_to_color(153, 51, 204, 100)
    canvas.fill_rect(306, 216.3199951171875, 1, 54.99999999999994)
    canvas.color = AlphaSkiaCanvas.rgba_to_color(0, 0, 0, 255)
    canvas.color = AlphaSkiaCanvas.rgba_to_color(165, 165, 165, 255)
    canvas.fill_rect(307, 216, 126, 1.04)
    canvas.fill_rect(307, 227, 12.074005126953125, 1.04)
    canvas.fill_rect(327.510009765625, 227, 12.9197998046875, 1.04)
    canvas.fill_rect(348.8658142089844, 227, 84.13418579101562, 1.04)
    canvas.fill_rect(307, 238, 126, 1.04)
    canvas.fill_rect(307, 249, 54.785614013671875, 1.04)
    canvas.fill_rect(370.22161865234375, 249, 18.865989685058594, 1.04)
    canvas.fill_rect(397.5236129760742, 249, 35.47638702392578, 1.04)
    canvas.fill_rect(307, 260, 126, 1.04)
    canvas.fill_rect(307, 271, 126, 1.04)
    canvas.color = AlphaSkiaCanvas.rgba_to_color(0, 0, 0, 255)
    canvas.color = AlphaSkiaCanvas.rgba_to_color(153, 51, 204, 100)
    canvas.color = AlphaSkiaCanvas.rgba_to_color(0, 0, 0, 255)
    test_base.text_baseline = AlphaSkiaTextBaseline.MIDDLE
    test_base.text_style = test_base.get_text_style(["Noto Sans", "Noto Music", "Noto Color Emoji"], 400, False)
    test_base.font_size = 13
    test_base.text_style = test_base.get_text_style(["Noto Sans", "Noto Music", "Noto Color Emoji"], 400, False)
    test_base.font_size = 11
    canvas.fill_text("", test_base.text_style, test_base.font_size, 329.510009765625, 227.3199951171875, test_base.text_align, test_base.text_baseline)
    test_base.text_style = test_base.get_text_style(["Noto Sans", "Noto Music", "Noto Color Emoji"], 400, False)
    test_base.font_size = 13
    canvas.fill_text("3", test_base.text_style, test_base.font_size, 319.0740051269531, 227.3199951171875, test_base.text_align, test_base.text_baseline)
    test_base.text_baseline = AlphaSkiaTextBaseline.TOP
    test_base.text_baseline = AlphaSkiaTextBaseline.MIDDLE
    test_base.text_style = test_base.get_text_style(["Noto Sans", "Noto Music", "Noto Color Emoji"], 400, False)
    test_base.font_size = 13
    test_base.text_style = test_base.get_text_style(["Noto Sans", "Noto Music", "Noto Color Emoji"], 400, False)
    test_base.font_size = 11
    canvas.fill_text("", test_base.text_style, test_base.font_size, 350.86581383925926, 227.3199951171875, test_base.text_align, test_base.text_baseline)
    test_base.text_style = test_base.get_text_style(["Noto Sans", "Noto Music", "Noto Color Emoji"], 400, False)
    test_base.font_size = 13
    canvas.fill_text("3", test_base.text_style, test_base.font_size, 340.4298092005874, 227.3199951171875, test_base.text_align, test_base.text_baseline)
    test_base.text_baseline = AlphaSkiaTextBaseline.TOP
    test_base.text_baseline = AlphaSkiaTextBaseline.MIDDLE
    test_base.text_style = test_base.get_text_style(["Noto Sans", "Noto Music", "Noto Color Emoji"], 400, False)
    test_base.font_size = 13
    test_base.text_style = test_base.get_text_style(["Noto Sans", "Noto Music", "Noto Color Emoji"], 400, False)
    test_base.font_size = 11
    canvas.fill_text("", test_base.text_style, test_base.font_size, 372.2216179128936, 249.3199951171875, test_base.text_align, test_base.text_baseline)
    test_base.text_style = test_base.get_text_style(["Noto Sans", "Noto Music", "Noto Color Emoji"], 400, False)
    test_base.font_size = 13
    canvas.fill_text("3", test_base.text_style, test_base.font_size, 361.7856132742217, 249.3199951171875, test_base.text_align, test_base.text_baseline)
    test_base.text_baseline = AlphaSkiaTextBaseline.TOP
    test_base.text_baseline = AlphaSkiaTextBaseline.MIDDLE
    test_base.text_style = test_base.get_text_style(["Noto Sans", "Noto Music", "Noto Color Emoji"], 400, False)
    test_base.font_size = 13
    test_base.text_style = test_base.get_text_style(["Noto Sans", "Noto Music", "Noto Color Emoji"], 400, False)
    test_base.font_size = 11
    canvas.fill_text("", test_base.text_style, test_base.font_size, 399.52361605132126, 249.3199951171875, test_base.text_align, test_base.text_baseline)
    test_base.text_style = test_base.get_text_style(["Noto Sans", "Noto Music", "Noto Color Emoji"], 400, False)
    test_base.font_size = 13
    canvas.fill_text("5", test_base.text_style, test_base.font_size, 389.0876114126494, 249.3199951171875, test_base.text_align, test_base.text_baseline)
    test_base.text_baseline = AlphaSkiaTextBaseline.TOP
    canvas.color = AlphaSkiaCanvas.rgba_to_color(153, 51, 204, 100)
    canvas.fill_rect(432, 216.3199951171875, 1, 54.99999999999994)
    canvas.color = AlphaSkiaCanvas.rgba_to_color(0, 0, 0, 255)
    canvas.color = AlphaSkiaCanvas.rgba_to_color(165, 165, 165, 255)
    canvas.fill_rect(433, 216, 25.292007446289062, 1.04)
    canvas.fill_rect(466.72801208496094, 216, 32.061492919921875, 1.04)
    canvas.fill_rect(507.2255096435547, 216, 72.55899047851562, 1.04)
    canvas.fill_rect(588.2205047607422, 216, 36.77949523925781, 1.04)
    canvas.fill_rect(433, 227, 25.292007446289062, 1.04)
    canvas.fill_rect(466.72801208496094, 227, 32.061492919921875, 1.04)
    canvas.fill_rect(507.2255096435547, 227, 72.55899047851562, 1.04)
    canvas.fill_rect(588.2205047607422, 227, 36.77949523925781, 1.04)
    canvas.fill_rect(433, 238, 25.292007446289062, 1.04)
    canvas.fill_rect(466.72801208496094, 238, 32.061492919921875, 1.04)
    canvas.fill_rect(507.2255096435547, 238, 32.061492919921875, 1.04)
    canvas.fill_rect(547.7230072021484, 238, 32.061492919921875, 1.04)
    canvas.fill_rect(588.2205047607422, 238, 36.77949523925781, 1.04)
    canvas.fill_rect(433, 249, 65.78950500488281, 1.04)
    canvas.fill_rect(507.2255096435547, 249, 32.061492919921875, 1.04)
    canvas.fill_rect(547.7230072021484, 249, 32.061492919921875, 1.04)
    canvas.fill_rect(588.2205047607422, 249, 36.77949523925781, 1.04)
    canvas.fill_rect(433, 260, 65.78950500488281, 1.04)
    canvas.fill_rect(507.2255096435547, 260, 32.061492919921875, 1.04)
    canvas.fill_rect(547.7230072021484, 260, 32.061492919921875, 1.04)
    canvas.fill_rect(588.2205047607422, 260, 36.77949523925781, 1.04)
    canvas.fill_rect(433, 271, 192, 1.04)
    canvas.color = AlphaSkiaCanvas.rgba_to_color(0, 0, 0, 255)
    canvas.color = AlphaSkiaCanvas.rgba_to_color(153, 51, 204, 100)
    canvas.color = AlphaSkiaCanvas.rgba_to_color(0, 0, 0, 255)
    canvas.begin_path()
    canvas.move_to(449, 207.8199951171875)
    canvas.line_to(449, 244.8199951171875)
    canvas.stroke()
    canvas.begin_path()
    canvas.move_to(449, 207.8199951171875)
    canvas.line_to(453, 215.8199951171875)
    canvas.line_to(445, 215.8199951171875)
    canvas.close_path()
    canvas.fill()
    test_base.text_baseline = AlphaSkiaTextBaseline.MIDDLE
    test_base.text_style = test_base.get_text_style(["Noto Sans", "Noto Music", "Noto Color Emoji"], 400, False)
    test_base.font_size = 13
    test_base.text_style = test_base.get_text_style(["Noto Sans", "Noto Music", "Noto Color Emoji"], 400, False)
    test_base.font_size = 11
    canvas.fill_text("", test_base.text_style, test_base.font_size, 468.72801208496094, 216.3199951171875, test_base.text_align, test_base.text_baseline)
    test_base.text_style = test_base.get_text_style(["Noto Sans", "Noto Music", "Noto Color Emoji"], 400, False)
    test_base.font_size = 13
    canvas.fill_text("0", test_base.text_style, test_base.font_size, 458.29200744628906, 216.3199951171875, test_base.text_align, test_base.text_baseline)
    test_base.text_style = test_base.get_text_style(["Noto Sans", "Noto Music", "Noto Color Emoji"], 400, False)
    test_base.font_size = 11
    canvas.fill_text("", test_base.text_style, test_base.font_size, 468.72801208496094, 227.3199951171875, test_base.text_align, test_base.text_baseline)
    test_base.text_style = test_base.get_text_style(["Noto Sans", "Noto Music", "Noto Color Emoji"], 400, False)
    test_base.font_size = 13
    canvas.fill_text("1", test_base.text_style, test_base.font_size, 458.29200744628906, 227.3199951171875, test_base.text_align, test_base.text_baseline)
    test_base.text_style = test_base.get_text_style(["Noto Sans", "Noto Music", "Noto Color Emoji"], 400, False)
    test_base.font_size = 11
    canvas.fill_text("", test_base.text_style, test_base.font_size, 468.72801208496094, 238.3199951171875, test_base.text_align, test_base.text_baseline)
    test_base.text_style = test_base.get_text_style(["Noto Sans", "Noto Music", "Noto Color Emoji"], 400, False)
    test_base.font_size = 13
    canvas.fill_text("0", test_base.text_style, test_base.font_size, 458.29200744628906, 238.3199951171875, test_base.text_align, test_base.text_baseline)
    test_base.text_baseline = AlphaSkiaTextBaseline.TOP
    canvas.begin_rotate(488.7895050048828, 258.8199951171875, -90)
    canvas.fill_text("\ueaa4", test_base.music_text_style, test_base.music_font_size * 1.2, 0, 10.799999999999999, AlphaSkiaTextAlign.LEFT, AlphaSkiaTextBaseline.ALPHABETIC)
    canvas.fill_text("\ueaa4", test_base.music_text_style, test_base.music_font_size * 1.2, 10.799999999999999, 10.799999999999999, AlphaSkiaTextAlign.LEFT, AlphaSkiaTextBaseline.ALPHABETIC)
    canvas.fill_text("\ueaa4", test_base.music_text_style, test_base.music_font_size * 1.2, 21.599999999999998, 10.799999999999999, AlphaSkiaTextAlign.LEFT, AlphaSkiaTextBaseline.ALPHABETIC)
    canvas.fill_text("\ueaa4", test_base.music_text_style, test_base.music_font_size * 1.2, 32.4, 10.799999999999999, AlphaSkiaTextAlign.LEFT, AlphaSkiaTextBaseline.ALPHABETIC)
    canvas.fill_text("\ueaa4", test_base.music_text_style, test_base.music_font_size * 1.2, 43.199999999999996, 10.799999999999999, AlphaSkiaTextAlign.LEFT, AlphaSkiaTextBaseline.ALPHABETIC)
    canvas.end_rotate()
    canvas.begin_path()
    canvas.move_to(489, 266.8199951171875)
    canvas.line_to(493, 258.8199951171875)
    canvas.line_to(485, 258.8199951171875)
    canvas.close_path()
    canvas.fill()
    test_base.text_baseline = AlphaSkiaTextBaseline.MIDDLE
    test_base.text_style = test_base.get_text_style(["Noto Sans", "Noto Music", "Noto Color Emoji"], 400, False)
    test_base.font_size = 13
    test_base.text_style = test_base.get_text_style(["Noto Sans", "Noto Music", "Noto Color Emoji"], 400, False)
    test_base.font_size = 11
    canvas.fill_text("", test_base.text_style, test_base.font_size, 509.2255096435547, 216.3199951171875, test_base.text_align, test_base.text_baseline)
    test_base.text_style = test_base.get_text_style(["Noto Sans", "Noto Music", "Noto Color Emoji"], 400, False)
    test_base.font_size = 13
    canvas.fill_text("0", test_base.text_style, test_base.font_size, 498.7895050048828, 216.3199951171875, test_base.text_align, test_base.text_baseline)
    test_base.text_style = test_base.get_text_style(["Noto Sans", "Noto Music", "Noto Color Emoji"], 400, False)
    test_base.font_size = 11
    canvas.fill_text("", test_base.text_style, test_base.font_size, 509.2255096435547, 227.3199951171875, test_base.text_align, test_base.text_baseline)
    test_base.text_style = test_base.get_text_style(["Noto Sans", "Noto Music", "Noto Color Emoji"], 400, False)
    test_base.font_size = 13
    canvas.fill_text("1", test_base.text_style, test_base.font_size, 498.7895050048828, 227.3199951171875, test_base.text_align, test_base.text_baseline)
    test_base.text_style = test_base.get_text_style(["Noto Sans", "Noto Music", "Noto Color Emoji"], 400, False)
    test_base.font_size = 11
    canvas.fill_text("", test_base.text_style, test_base.font_size, 509.2255096435547, 238.3199951171875, test_base.text_align, test_base.text_baseline)
    test_base.text_style = test_base.get_text_style(["Noto Sans", "Noto Music", "Noto Color Emoji"], 400, False)
    test_base.font_size = 13
    canvas.fill_text("0", test_base.text_style, test_base.font_size, 498.7895050048828, 238.3199951171875, test_base.text_align, test_base.text_baseline)
    test_base.text_style = test_base.get_text_style(["Noto Sans", "Noto Music", "Noto Color Emoji"], 400, False)
    test_base.font_size = 11
    canvas.fill_text("", test_base.text_style, test_base.font_size, 509.2255096435547, 249.3199951171875, test_base.text_align, test_base.text_baseline)
    test_base.text_style = test_base.get_text_style(["Noto Sans", "Noto Music", "Noto Color Emoji"], 400, False)
    test_base.font_size = 13
    canvas.fill_text("2", test_base.text_style, test_base.font_size, 498.7895050048828, 249.3199951171875, test_base.text_align, test_base.text_baseline)
    test_base.text_style = test_base.get_text_style(["Noto Sans", "Noto Music", "Noto Color Emoji"], 400, False)
    test_base.font_size = 11
    canvas.fill_text("", test_base.text_style, test_base.font_size, 509.2255096435547, 260.3199951171875, test_base.text_align, test_base.text_baseline)
    test_base.text_style = test_base.get_text_style(["Noto Sans", "Noto Music", "Noto Color Emoji"], 400, False)
    test_base.font_size = 13
    canvas.fill_text("3", test_base.text_style, test_base.font_size, 498.7895050048828, 260.3199951171875, test_base.text_align, test_base.text_baseline)
    test_base.text_baseline = AlphaSkiaTextBaseline.TOP
    canvas.begin_path()
    canvas.move_to(530, 229.8199951171875)
    canvas.line_to(530, 266.8199951171875)
    canvas.stroke()
    canvas.begin_path()
    canvas.move_to(530, 229.8199951171875)
    canvas.line_to(534, 237.8199951171875)
    canvas.line_to(526, 237.8199951171875)
    canvas.close_path()
    canvas.fill()
    test_base.text_baseline = AlphaSkiaTextBaseline.MIDDLE
    test_base.text_style = test_base.get_text_style(["Noto Sans", "Noto Music", "Noto Color Emoji"], 400, False)
    test_base.font_size = 13
    test_base.text_style = test_base.get_text_style(["Noto Sans", "Noto Music", "Noto Color Emoji"], 400, False)
    test_base.font_size = 11
    canvas.fill_text("", test_base.text_style, test_base.font_size, 549.7230072021484, 238.3199951171875, test_base.text_align, test_base.text_baseline)
    test_base.text_style = test_base.get_text_style(["Noto Sans", "Noto Music", "Noto Color Emoji"], 400, False)
    test_base.font_size = 13
    canvas.fill_text("2", test_base.text_style, test_base.font_size, 539.2870025634766, 238.3199951171875, test_base.text_align, test_base.text_baseline)
    test_base.text_style = test_base.get_text_style(["Noto Sans", "Noto Music", "Noto Color Emoji"], 400, False)
    test_base.font_size = 11
    canvas.fill_text("", test_base.text_style, test_base.font_size, 549.7230072021484, 249.3199951171875, test_base.text_align, test_base.text_baseline)
    test_base.text_style = test_base.get_text_style(["Noto Sans", "Noto Music", "Noto Color Emoji"], 400, False)
    test_base.font_size = 13
    canvas.fill_text("2", test_base.text_style, test_base.font_size, 539.2870025634766, 249.3199951171875, test_base.text_align, test_base.text_baseline)
    test_base.text_style = test_base.get_text_style(["Noto Sans", "Noto Music", "Noto Color Emoji"], 400, False)
    test_base.font_size = 11
    canvas.fill_text("", test_base.text_style, test_base.font_size, 549.7230072021484, 260.3199951171875, test_base.text_align, test_base.text_baseline)
    test_base.text_style = test_base.get_text_style(["Noto Sans", "Noto Music", "Noto Color Emoji"], 400, False)
    test_base.font_size = 13
    canvas.fill_text("0", test_base.text_style, test_base.font_size, 539.2870025634766, 260.3199951171875, test_base.text_align, test_base.text_baseline)
    test_base.text_baseline = AlphaSkiaTextBaseline.TOP
    canvas.begin_rotate(569.7845001220703, 215.8199951171875, 90)
    canvas.fill_text("\ueaa4", test_base.music_text_style, test_base.music_font_size * 1.2, 0, 10.799999999999999, AlphaSkiaTextAlign.LEFT, AlphaSkiaTextBaseline.ALPHABETIC)
    canvas.fill_text("\ueaa4", test_base.music_text_style, test_base.music_font_size * 1.2, 10.799999999999999, 10.799999999999999, AlphaSkiaTextAlign.LEFT, AlphaSkiaTextBaseline.ALPHABETIC)
    canvas.fill_text("\ueaa4", test_base.music_text_style, test_base.music_font_size * 1.2, 21.599999999999998, 10.799999999999999, AlphaSkiaTextAlign.LEFT, AlphaSkiaTextBaseline.ALPHABETIC)
    canvas.fill_text("\ueaa4", test_base.music_text_style, test_base.music_font_size * 1.2, 32.4, 10.799999999999999, AlphaSkiaTextAlign.LEFT, AlphaSkiaTextBaseline.ALPHABETIC)
    canvas.fill_text("\ueaa4", test_base.music_text_style, test_base.music_font_size * 1.2, 43.199999999999996, 10.799999999999999, AlphaSkiaTextAlign.LEFT, AlphaSkiaTextBaseline.ALPHABETIC)
    canvas.end_rotate()
    canvas.begin_path()
    canvas.move_to(570, 207.8199951171875)
    canvas.line_to(574, 215.8199951171875)
    canvas.line_to(566, 215.8199951171875)
    canvas.close_path()
    canvas.fill()
    test_base.text_baseline = AlphaSkiaTextBaseline.MIDDLE
    test_base.text_style = test_base.get_text_style(["Noto Sans", "Noto Music", "Noto Color Emoji"], 400, False)
    test_base.font_size = 13
    test_base.text_style = test_base.get_text_style(["Noto Sans", "Noto Music", "Noto Color Emoji"], 400, False)
    test_base.font_size = 11
    canvas.fill_text("", test_base.text_style, test_base.font_size, 590.2205047607422, 216.3199951171875, test_base.text_align, test_base.text_baseline)
    test_base.text_style = test_base.get_text_style(["Noto Sans", "Noto Music", "Noto Color Emoji"], 400, False)
    test_base.font_size = 13
    canvas.fill_text("0", test_base.text_style, test_base.font_size, 579.7845001220703, 216.3199951171875, test_base.text_align, test_base.text_baseline)
    test_base.text_style = test_base.get_text_style(["Noto Sans", "Noto Music", "Noto Color Emoji"], 400, False)
    test_base.font_size = 11
    canvas.fill_text("", test_base.text_style, test_base.font_size, 590.2205047607422, 227.3199951171875, test_base.text_align, test_base.text_baseline)
    test_base.text_style = test_base.get_text_style(["Noto Sans", "Noto Music", "Noto Color Emoji"], 400, False)
    test_base.font_size = 13
    canvas.fill_text("2", test_base.text_style, test_base.font_size, 579.7845001220703, 227.3199951171875, test_base.text_align, test_base.text_baseline)
    test_base.text_style = test_base.get_text_style(["Noto Sans", "Noto Music", "Noto Color Emoji"], 400, False)
    test_base.font_size = 11
    canvas.fill_text("", test_base.text_style, test_base.font_size, 590.2205047607422, 238.3199951171875, test_base.text_align, test_base.text_baseline)
    test_base.text_style = test_base.get_text_style(["Noto Sans", "Noto Music", "Noto Color Emoji"], 400, False)
    test_base.font_size = 13
    canvas.fill_text("2", test_base.text_style, test_base.font_size, 579.7845001220703, 238.3199951171875, test_base.text_align, test_base.text_baseline)
    test_base.text_style = test_base.get_text_style(["Noto Sans", "Noto Music", "Noto Color Emoji"], 400, False)
    test_base.font_size = 11
    canvas.fill_text("", test_base.text_style, test_base.font_size, 590.2205047607422, 249.3199951171875, test_base.text_align, test_base.text_baseline)
    test_base.text_style = test_base.get_text_style(["Noto Sans", "Noto Music", "Noto Color Emoji"], 400, False)
    test_base.font_size = 13
    canvas.fill_text("2", test_base.text_style, test_base.font_size, 579.7845001220703, 249.3199951171875, test_base.text_align, test_base.text_baseline)
    test_base.text_style = test_base.get_text_style(["Noto Sans", "Noto Music", "Noto Color Emoji"], 400, False)
    test_base.font_size = 11
    canvas.fill_text("", test_base.text_style, test_base.font_size, 590.2205047607422, 260.3199951171875, test_base.text_align, test_base.text_baseline)
    test_base.text_style = test_base.get_text_style(["Noto Sans", "Noto Music", "Noto Color Emoji"], 400, False)
    test_base.font_size = 13
    canvas.fill_text("0", test_base.text_style, test_base.font_size, 579.7845001220703, 260.3199951171875, test_base.text_align, test_base.text_baseline)
    test_base.text_baseline = AlphaSkiaTextBaseline.TOP
    canvas.color = AlphaSkiaCanvas.rgba_to_color(153, 51, 204, 100)
    canvas.fill_rect(624, 216.3199951171875, 1, 54.99999999999994)
    canvas.color = AlphaSkiaCanvas.rgba_to_color(0, 0, 0, 255)
    canvas.color = AlphaSkiaCanvas.rgba_to_color(165, 165, 165, 255)
    canvas.fill_rect(625, 216, 82, 1.04)
    canvas.fill_rect(625, 227, 82, 1.04)
    canvas.fill_rect(625, 238, 82, 1.04)
    canvas.fill_rect(625, 249, 82, 1.04)
    canvas.fill_rect(625, 260, 82, 1.04)
    canvas.fill_rect(625, 271, 82, 1.04)
    canvas.color = AlphaSkiaCanvas.rgba_to_color(0, 0, 0, 255)
    canvas.color = AlphaSkiaCanvas.rgba_to_color(153, 51, 204, 100)
    canvas.color = AlphaSkiaCanvas.rgba_to_color(0, 0, 0, 255)
    canvas.color = AlphaSkiaCanvas.rgba_to_color(0, 0, 0, 100)
    canvas.color = AlphaSkiaCanvas.rgba_to_color(0, 0, 0, 255)
    canvas.color = AlphaSkiaCanvas.rgba_to_color(0, 0, 0, 100)
    canvas.color = AlphaSkiaCanvas.rgba_to_color(0, 0, 0, 255)
    canvas.color = AlphaSkiaCanvas.rgba_to_color(0, 0, 0, 100)
    canvas.color = AlphaSkiaCanvas.rgba_to_color(0, 0, 0, 255)
    canvas.color = AlphaSkiaCanvas.rgba_to_color(153, 51, 204, 100)
    canvas.fill_rect(706, 216.3199951171875, 1, 54.99999999999994)
    canvas.color = AlphaSkiaCanvas.rgba_to_color(0, 0, 0, 255)
    canvas.color = AlphaSkiaCanvas.rgba_to_color(165, 165, 165, 255)
    canvas.fill_rect(707, 216, 163, 1.04)
    canvas.fill_rect(707, 227, 12.074005126953125, 1.04)
    canvas.fill_rect(727.510009765625, 227, 28.11599349975586, 1.04)
    canvas.fill_rect(764.0620079040527, 227, 28.11599349975586, 1.04)
    canvas.fill_rect(800.6140060424805, 227, 28.115989685058594, 1.04)
    canvas.fill_rect(837.1660003662109, 227, 32.83399963378906, 1.04)
    canvas.fill_rect(707, 238, 163, 1.04)
    canvas.fill_rect(707, 249, 163, 1.04)
    canvas.fill_rect(707, 260, 163, 1.04)
    canvas.fill_rect(707, 271, 163, 1.04)
    canvas.color = AlphaSkiaCanvas.rgba_to_color(0, 0, 0, 255)
    canvas.color = AlphaSkiaCanvas.rgba_to_color(153, 51, 204, 100)
    canvas.color = AlphaSkiaCanvas.rgba_to_color(0, 0, 0, 255)
    test_base.text_baseline = AlphaSkiaTextBaseline.MIDDLE
    test_base.text_style = test_base.get_text_style(["Noto Sans", "Noto Music", "Noto Color Emoji"], 400, False)
    test_base.font_size = 13
    test_base.text_style = test_base.get_text_style(["Noto Sans", "Noto Music", "Noto Color Emoji"], 400, False)
    test_base.font_size = 11
    canvas.fill_text("", test_base.text_style, test_base.font_size, 729.510009765625, 227.3199951171875, test_base.text_align, test_base.text_baseline)
    test_base.text_style = test_base.get_text_style(["Noto Sans", "Noto Music", "Noto Color Emoji"], 400, False)
    test_base.font_size = 13
    canvas.fill_text("3", test_base.text_style, test_base.font_size, 719.0740051269531, 227.3199951171875, test_base.text_align, test_base.text_baseline)
    test_base.text_baseline = AlphaSkiaTextBaseline.TOP
    test_base.text_baseline = AlphaSkiaTextBaseline.MIDDLE
    test_base.text_style = test_base.get_text_style(["Noto Sans", "Noto Music", "Noto Color Emoji"], 400, False)
    test_base.font_size = 13
    test_base.text_style = test_base.get_text_style(["Noto Sans", "Noto Music", "Noto Color Emoji"], 400, False)
    test_base.font_size = 11
    canvas.fill_text("", test_base.text_style, test_base.font_size, 766.0620079040527, 227.3199951171875, test_base.text_align, test_base.text_baseline)
    test_base.text_style = test_base.get_text_style(["Noto Sans", "Noto Music", "Noto Color Emoji"], 400, False)
    test_base.font_size = 13
    canvas.fill_text("3", test_base.text_style, test_base.font_size, 755.6260032653809, 227.3199951171875, test_base.text_align, test_base.text_baseline)
    test_base.text_baseline = AlphaSkiaTextBaseline.TOP
    test_base.text_baseline = AlphaSkiaTextBaseline.MIDDLE
    test_base.text_style = test_base.get_text_style(["Noto Sans", "Noto Music", "Noto Color Emoji"], 400, False)
    test_base.font_size = 13
    test_base.text_style = test_base.get_text_style(["Noto Sans", "Noto Music", "Noto Color Emoji"], 400, False)
    test_base.font_size = 11
    canvas.fill_text("", test_base.text_style, test_base.font_size, 802.6140060424805, 227.3199951171875, test_base.text_align, test_base.text_baseline)
    test_base.text_style = test_base.get_text_style(["Noto Sans", "Noto Music", "Noto Color Emoji"], 400, False)
    test_base.font_size = 13
    canvas.fill_text("3", test_base.text_style, test_base.font_size, 792.1780014038086, 227.3199951171875, test_base.text_align, test_base.text_baseline)
    test_base.text_baseline = AlphaSkiaTextBaseline.TOP
    test_base.text_baseline = AlphaSkiaTextBaseline.MIDDLE
    test_base.text_style = test_base.get_text_style(["Noto Sans", "Noto Music", "Noto Color Emoji"], 400, False)
    test_base.font_size = 13
    test_base.text_style = test_base.get_text_style(["Noto Sans", "Noto Music", "Noto Color Emoji"], 400, False)
    test_base.font_size = 11
    canvas.fill_text("", test_base.text_style, test_base.font_size, 839.1660041809082, 227.3199951171875, test_base.text_align, test_base.text_baseline)
    test_base.text_style = test_base.get_text_style(["Noto Sans", "Noto Music", "Noto Color Emoji"], 400, False)
    test_base.font_size = 13
    canvas.fill_text("3", test_base.text_style, test_base.font_size, 828.7299995422363, 227.3199951171875, test_base.text_align, test_base.text_baseline)
    test_base.text_baseline = AlphaSkiaTextBaseline.TOP
    canvas.color = AlphaSkiaCanvas.rgba_to_color(153, 51, 204, 100)
    canvas.fill_rect(869, 216.3199951171875, 1, 54.99999999999994)
    canvas.color = AlphaSkiaCanvas.rgba_to_color(0, 0, 0, 255)
    canvas.color = AlphaSkiaCanvas.rgba_to_color(165, 165, 165, 255)
    canvas.fill_rect(870, 216, 60, 1.04)
    canvas.fill_rect(870, 227, 12.074005126953125, 1.04)
    canvas.fill_rect(890.510009765625, 227, 39.489990234375, 1.04)
    canvas.fill_rect(870, 238, 60, 1.04)
    canvas.fill_rect(870, 249, 60, 1.04)
    canvas.fill_rect(870, 260, 60, 1.04)
    canvas.fill_rect(870, 271, 60, 1.04)
    canvas.color = AlphaSkiaCanvas.rgba_to_color(0, 0, 0, 255)
    canvas.color = AlphaSkiaCanvas.rgba_to_color(153, 51, 204, 100)
    canvas.color = AlphaSkiaCanvas.rgba_to_color(0, 0, 0, 255)
    test_base.text_baseline = AlphaSkiaTextBaseline.MIDDLE
    test_base.text_style = test_base.get_text_style(["Noto Sans", "Noto Music", "Noto Color Emoji"], 400, False)
    test_base.font_size = 13
    test_base.text_style = test_base.get_text_style(["Noto Sans", "Noto Music", "Noto Color Emoji"], 400, False)
    test_base.font_size = 11
    canvas.fill_text("", test_base.text_style, test_base.font_size, 892.510009765625, 227.3199951171875, test_base.text_align, test_base.text_baseline)
    test_base.text_style = test_base.get_text_style(["Noto Sans", "Noto Music", "Noto Color Emoji"], 400, False)
    test_base.font_size = 13
    canvas.fill_text("3", test_base.text_style, test_base.font_size, 882.0740051269531, 227.3199951171875, test_base.text_align, test_base.text_baseline)
    test_base.text_baseline = AlphaSkiaTextBaseline.TOP
    canvas.color = AlphaSkiaCanvas.rgba_to_color(153, 51, 204, 100)
    canvas.fill_rect(922, 216.3199951171875, 1, 54.99999999999994)
    canvas.fill_rect(926, 216.3199951171875, 4, 54.99999999999994)
    canvas.color = AlphaSkiaCanvas.rgba_to_color(0, 0, 0, 255)
    canvas.color = AlphaSkiaCanvas.rgba_to_color(153, 51, 204, 100)
    test_base.text_style = test_base.get_text_style(["Noto Serif", "Noto Music", "Noto Color Emoji"], 400, True)
    test_base.font_size = 12
    test_base.text_baseline = AlphaSkiaTextBaseline.BOTTOM
    test_base.text_align = AlphaSkiaTextAlign.CENTER
    canvas.begin_rotate(42, 179.6199951171875, -90.1)
    canvas.fill_text("s.guit.", test_base.text_style, test_base.font_size, 0, 0, test_base.text_align, test_base.text_baseline)
    canvas.end_rotate()
    test_base.text_baseline = AlphaSkiaTextBaseline.TOP
    test_base.text_align = AlphaSkiaTextAlign.LEFT
    canvas.fill_rect(48, 123.91999511718751, 1, 93)
    return canvas.end_render()


def draw_music_sheet_part4(canvas: AlphaSkiaCanvas) -> AlphaSkiaImage:
    canvas.begin_render(709, 14, test_base.render_scale)
    canvas.color = AlphaSkiaCanvas.rgba_to_color(153, 204, 30, 255)
    test_base.text_align = AlphaSkiaTextAlign.LEFT
    test_base.text_baseline = AlphaSkiaTextBaseline.TOP
    test_base.text_style = test_base.get_text_style(["Noto Sans", "Noto Music", "Noto Color Emoji"], 700, False)
    test_base.font_size = 12
    test_base.text_align = AlphaSkiaTextAlign.CENTER
    canvas.fill_text("Copyright", test_base.text_style, test_base.font_size, 650, 0, test_base.text_align, test_base.text_baseline)
    test_base.text_align = AlphaSkiaTextAlign.LEFT
    test_base.text_baseline = AlphaSkiaTextBaseline.TOP
    return canvas.end_render()


def draw_music_sheet_part5(canvas: AlphaSkiaCanvas) -> AlphaSkiaImage:
    canvas.begin_render(779, 12, test_base.render_scale)
    canvas.color = AlphaSkiaCanvas.rgba_to_color(0, 0, 0, 255)
    test_base.text_style = test_base.get_text_style(["Noto Sans", "Noto Music", "Noto Color Emoji"], 700, False)
    test_base.font_size = 12
    test_base.text_align = AlphaSkiaTextAlign.LEFT
    test_base.text_baseline = AlphaSkiaTextBaseline.TOP
    test_base.text_style = test_base.get_text_style(["Noto Sans", "Noto Music", "Noto Color Emoji"], 700, False)
    test_base.font_size = 12
    test_base.text_align = AlphaSkiaTextAlign.CENTER
    canvas.fill_text("rendered by alphaTab", test_base.text_style, test_base.font_size, 650, 0, test_base.text_align, test_base.text_baseline)
    test_base.text_align = AlphaSkiaTextAlign.LEFT
    test_base.text_baseline = AlphaSkiaTextBaseline.TOP
    return canvas.end_render()


total_width = 1300
total_height = 482
parts = [
    (draw_music_sheet_part1, (0, 35, 1300, 124)),
    (draw_music_sheet_part2, (0, 159, 1300, 12)),
    (draw_music_sheet_part3, (0, 171, 1300, 285)),
    (draw_music_sheet_part4, (0, 456, 709, 14)),
    (draw_music_sheet_part5, (0, 470, 779.2159881591797, 12)),
]
