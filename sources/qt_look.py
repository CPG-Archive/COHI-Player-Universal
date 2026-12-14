####################################################
# COHI-Player-Universal
# 02.12.2026, CPG
# Author: Claus Peter Gallenmiller, cpg-radio@gmx.de
####################################################
"""Fixed look of the Qt user interface, independent of the desktop settings.

Started with sudo, Qt did not see the desktop session: it used X11 (XWayland),
the built-in Fusion style and its default font. Started as a normal user under
Raspberry Pi OS (labwc / Wayland) it would use Wayland and the qt5ct theme
instead - different fonts and buttons, and under Wayland the main window can no
longer be raised above the debug windows. This module restores the previous
look for COHI-Player and the configuration tool.

Usage (apply_qt_environment() must run BEFORE QApplication is created):

    style = apply_qt_environment()
    app = QApplication(sys.argv)
    apply_qt_style(app, style)

COHI_QT_DESKTOP=1 keeps the desktop settings. Linux only.
"""

import os
import sys

QT_STYLE = "Fusion"


def apply_qt_environment():
    """Set the environment for Qt; returns the style to use or None"""
    if not sys.platform.startswith("linux") or os.environ.get("COHI_QT_DESKTOP") == "1":
        return None
    if "QT_QPA_PLATFORM" not in os.environ:
        # X11 via XWayland; Wayland only as fallback if there is no X server
        os.environ["QT_QPA_PLATFORM"] = "xcb;wayland"
    os.environ.pop("QT_QPA_PLATFORMTHEME", None)
    os.environ.pop("QT_STYLE_OVERRIDE", None)
    return QT_STYLE


def apply_qt_style(app, style):
    if style:
        app.setStyle(style)
