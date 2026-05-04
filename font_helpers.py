from PySide6.QtGui import QFont, QFontDatabase, QGuiApplication


_UNICODE_FONT_CANDIDATES = (
    "Noto Sans CJK SC",
    "Noto Sans CJK JP",
    "Source Han Sans SC",
    "Source Han Sans JP",
    "WenQuanYi Zen Hei",
    "Microsoft YaHei",
    "SimHei",
    "PingFang SC",
    "Arial Unicode MS",
    "DejaVu Sans",
    "Sans Serif",
)

_UNICODE_MONO_FONT_CANDIDATES = (
    "Noto Sans Mono CJK SC",
    "Noto Sans Mono CJK JP",
    "Sarasa Mono SC",
    "Source Han Mono SC",
    "WenQuanYi Zen Hei Mono",
    "DejaVu Sans Mono",
    "Monospace",
)


def make_unicode_font(point_size: int | None = None, monospace: bool = False) -> QFont:
    candidates = _UNICODE_MONO_FONT_CANDIDATES if monospace else _UNICODE_FONT_CANDIDATES
    if QGuiApplication.instance() is None:
        font = QFont()
        if point_size is not None:
            font.setPointSize(point_size)
        if monospace:
            font.setFixedPitch(True)
        return font

    font_database = QFontDatabase()
    available_families = set(font_database.families())

    for family in candidates:
        if family in available_families:
            font = QFont(family)
            break
    else:
        font = QFontDatabase.systemFont(
            QFontDatabase.SystemFont.FixedFont if monospace else QFontDatabase.SystemFont.GeneralFont
        )

    if point_size is not None:
        font.setPointSize(point_size)
    if monospace:
        font.setFixedPitch(True)
    return font
