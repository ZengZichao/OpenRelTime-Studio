"""从包内 SVG 栅格化 ``icon.png`` / ``icon.icns`` / ``icon.ico``。

SVG（``icons/OpenRelTime-Studio.svg``）是图标的唯一权威来源；位图与平台图标
文件只是派生物，供打包器与安装器使用。改了 SVG 之后重跑本脚本即可：

    python openreltime_studio/resources/make_icon.py

``icon.icns`` 只在 macOS 上生成（依赖系统自带的 ``sips`` / ``iconutil``）；
``icon.ico``（Windows 可执行文件用）与 ``icon.png`` 在任何平台都能生成。

所有打包位图按 :data:`~openreltime_studio.appicon.MACOS_ICON_FILL` 缩进画布
中心，使图标主体符合 macOS HIG 的图标网格（否则 Dock 图标会明显偏大）。
"""

from __future__ import annotations

import os
import struct
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent  # openreltime_studio/resources/
sys.path.insert(1, str(ROOT.parent.parent))

os.environ.setdefault("QT_QPA_PLATFORM", "offscreen")

from PySide6.QtCore import QBuffer, QIODevice  # noqa: E402
from PySide6.QtWidgets import QApplication  # noqa: E402

from openreltime_studio.appicon import MACOS_ICON_FILL, pixmap_from_svg  # noqa: E402

PNG = ROOT / "icon.png"
ICNS = ROOT / "icon.icns"
ICO = ROOT / "icon.ico"
ICNS_SIZE = 1024
ICO_SIZES = (16, 24, 32, 48, 64, 128, 256)


def build_png(app: QApplication) -> Path:
    pm = pixmap_from_svg(512, fill_ratio=MACOS_ICON_FILL)
    if pm is None:
        raise SystemExit("PySide6.QtSvg 不可用，无法从 SVG 渲染图标")
    pm.save(str(PNG))
    print("icon.png written:", PNG)
    return PNG


def build_icns(app: QApplication) -> Path | None:
    if sys.platform != "darwin":
        print("icon.icns 仅在 macOS 生成，已跳过")
        return None
    with tempfile.TemporaryDirectory() as tmp:
        iconset = Path(tmp) / "AppIcon.iconset"
        iconset.mkdir()
        for size in (16, 32, 64, 128, 256, 512, 1024):
            pm = pixmap_from_svg(size, fill_ratio=MACOS_ICON_FILL)
            if pm is None:
                return None
            pm.save(str(iconset / f"icon_{size}x{size}.png"))
            if size <= 512:
                pm2 = pixmap_from_svg(size * 2, fill_ratio=MACOS_ICON_FILL)
                if pm2 is not None:
                    pm2.save(str(iconset / f"icon_{size}x{size}@2x.png"))
        subprocess.run(
            ["iconutil", "-c", "icns", str(iconset), "-o", str(ICNS)],
            check=True,
        )
    print("icon.icns written:", ICNS, f"(from {ICNS_SIZE}px master)")
    return ICNS


def _png_bytes(size: int) -> bytes | None:
    """把 SVG 渲染成 ``size × size`` 的 PNG 字节（供 ICO 内嵌）。"""
    pm = pixmap_from_svg(size, fill_ratio=MACOS_ICON_FILL)
    if pm is None:
        return None
    buf = QBuffer()
    buf.open(QIODevice.OpenModeFlag.WriteOnly)
    pm.save(buf, "PNG")
    return bytes(buf.data().data())


def _write_ico(images: list[tuple[int, bytes]], path: Path) -> None:
    """按 ICO 容器格式打包 PNG 图像（Vista 起支持内嵌 PNG）。"""
    header = struct.pack("<HHH", 0, 1, len(images))
    offset = 6 + 16 * len(images)
    entries: list[bytes] = []
    for size, data in images:
        # 256 在 ICO 目录项里用 0 表示；颜色数 0 = true colour。
        dim = 0 if size >= 256 else size
        entries.append(
            struct.pack("<BBBBHHII", dim, dim, 0, 0, 1, 32, len(data), offset)
        )
        offset += len(data)
    path.write_bytes(header + b"".join(entries) + b"".join(d for _, d in images))


def build_ico(app: QApplication) -> Path | None:
    images: list[tuple[int, bytes]] = []
    for size in ICO_SIZES:
        data = _png_bytes(size)
        if data is None:
            print("PySide6.QtSvg 不可用，无法从 SVG 渲染图标")
            return None
        images.append((size, data))
    _write_ico(images, ICO)
    print("icon.ico written:", ICO, f"({len(images)} sizes)")
    return ICO


def main() -> None:
    app = QApplication.instance()
    if not isinstance(app, QApplication):
        app = QApplication([])
    build_png(app)
    build_icns(app)
    build_ico(app)


if __name__ == "__main__":
    main()