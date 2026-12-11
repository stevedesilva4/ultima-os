"""Shared look and helpers for Ultima's own apps (Welcome, Game Center,
Security Lab, Dev Center, Hardware Check).

Every app is plain Python + PyQt6, so anyone can read and change it.
Text is in English and Kiswahili; the language follows ~/.config/ultima/lang
(written by Welcome) or the system locale.
"""
import json
import locale
import os
import shlex
import shutil
import subprocess

from PyQt6.QtCore import Qt
from PyQt6.QtGui import QFont, QIcon
from PyQt6.QtWidgets import (QApplication, QFrame, QHBoxLayout, QLabel,
                             QListWidget, QListWidgetItem, QPushButton,
                             QStackedWidget, QVBoxLayout, QWidget,
                             QMessageBox, QScrollArea)

CONF = os.path.join(os.environ.get("XDG_CONFIG_HOME", os.path.expanduser("~/.config")), "ultima")
BRAND_A, BRAND_B, BRAND_BG = "#12a594", "#d6409f", "#05211e"


def lang():
    """'sw' for Kiswahili, otherwise 'en'."""
    try:
        with open(os.path.join(CONF, "lang")) as f:
            v = f.read().strip()
            if v in ("en", "sw"):
                return v
    except OSError:
        pass
    loc = os.environ.get("LANG", "") or (locale.getlocale()[0] or "")
    return "sw" if loc.startswith("sw") else "en"


def set_lang(v):
    os.makedirs(CONF, exist_ok=True)
    with open(os.path.join(CONF, "lang"), "w") as f:
        f.write(v + "\n")


class T:
    """Translations: T(strings)('key') returns the text in the user's language,
    falling back to English for anything not yet translated."""
    def __init__(self, strings, language=None):
        self.s, self.l = strings, language or lang()

    def __call__(self, key, **kw):
        row = self.s.get(key, {})
        text = row.get(self.l) or row.get("en") or key
        return text.format(**kw) if kw else text


def have(cmd):
    return shutil.which(cmd) is not None


def flatpak_installed(app_id):
    if not have("flatpak"):
        return False
    r = subprocess.run(["flatpak", "info", app_id], capture_output=True)
    return r.returncode == 0


def launch(argv):
    """Start a program without waiting for it."""
    try:
        subprocess.Popen(argv, start_new_session=True,
                         stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        return True
    except OSError:
        return False


def in_terminal(command, hold=True):
    """Run a shell command in a Terminal window so the person can watch it."""
    if have("konsole"):
        argv = ["konsole"] + (["--hold"] if hold else []) + ["-e", "bash", "-lc", command]
    elif have("ptyxis"):
        argv = ["ptyxis", "--", "bash", "-lc", command + ("; read -rp 'Press Enter to close'" if hold else "")]
    else:
        argv = ["xterm", "-hold", "-e", "bash", "-lc", command]
    return launch(argv)


def q(s):
    return shlex.quote(s)


STYLE = """
* { font-family: 'Inter', 'Noto Sans', sans-serif; font-size: 10.5pt; }
QWidget#root { background: palette(window); }
QFrame#hero { border-radius: 14px;
  background: qlineargradient(x1:0, y1:0, x2:1, y2:1, stop:0 #0d5f57, stop:0.55 #123a52, stop:1 #6a1f57); }
QFrame#hero QLabel { color: white; }
QLabel#h1 { font-size: 19pt; font-weight: 700; }
QLabel#h2 { font-size: 13pt; font-weight: 650; }
QLabel#muted { color: palette(placeholder-text); }
QFrame#card { border: 1px solid palette(mid); border-radius: 12px; background: palette(base); }
QPushButton { padding: 7px 14px; border-radius: 8px; }
QPushButton#primary { background: #12a594; color: white; border: none; font-weight: 600; }
QPushButton#primary:hover { background: #0f8f80; }
QPushButton#primary:disabled { background: #7aa9a3; }
QListWidget#nav { border: none; background: transparent; outline: 0; }
QListWidget#nav::item { padding: 9px 12px; border-radius: 8px; margin: 1px 6px; }
QListWidget#nav::item:selected { background: rgba(18,165,148,0.22); color: palette(text); }
QLabel#ok { color: #1f9d55; font-weight: 600; }
QLabel#warn { color: #d97706; font-weight: 600; }
QLabel#bad { color: #e5484d; font-weight: 600; }
QLabel#code { font-family: 'JetBrains Mono', monospace; }
"""


def app(argv, name, icon):
    a = QApplication(argv)
    a.setApplicationName(name)
    a.setDesktopFileName(icon)
    a.setWindowIcon(QIcon.fromTheme(icon, QIcon.fromTheme("ultima-os")))
    a.setFont(QFont("Inter", 10))
    a.setStyleSheet(STYLE)
    return a


def label(text, kind=None, wrap=True):
    lb = QLabel(text)
    lb.setWordWrap(wrap)
    lb.setTextFormat(Qt.TextFormat.RichText)
    lb.setOpenExternalLinks(True)
    if kind:
        lb.setObjectName(kind)
    return lb


def hero(title, subtitle, icon=None):
    f = QFrame(); f.setObjectName("hero")
    h = QHBoxLayout(f); h.setContentsMargins(22, 18, 22, 18); h.setSpacing(16)
    if icon:
        ic = QLabel(); ic.setPixmap(QIcon.fromTheme(icon, QIcon.fromTheme("ultima-os")).pixmap(56, 56))
        h.addWidget(ic)
    v = QVBoxLayout(); v.setSpacing(2)
    v.addWidget(label(title, "h1")); v.addWidget(label(subtitle))
    h.addLayout(v, 1)
    return f


def card(title, body, buttons=(), icon=None):
    """A rounded card with a title, text and buttons [(text, callback, primary)]."""
    f = QFrame(); f.setObjectName("card")
    h = QHBoxLayout(f); h.setContentsMargins(16, 12, 16, 12); h.setSpacing(14)
    if icon:
        ic = QLabel(); ic.setPixmap(QIcon.fromTheme(icon, QIcon.fromTheme("application-x-executable")).pixmap(40, 40))
        ic.setAlignment(Qt.AlignmentFlag.AlignTop)
        h.addWidget(ic)
    v = QVBoxLayout(); v.setSpacing(3)
    v.addWidget(label(f"<b>{title}</b>"))
    if body:
        v.addWidget(label(body, "muted"))
    h.addLayout(v, 1)
    f.buttons = []
    for text, cb, primary in buttons:
        b = QPushButton(text)
        if primary:
            b.setObjectName("primary")
        b.clicked.connect(cb)
        b.setCursor(Qt.CursorShape.PointingHandCursor)
        h.addWidget(b, 0, Qt.AlignmentFlag.AlignVCenter)
        f.buttons.append(b)
    return f


def scroll(widgets, top=None):
    """A scrolling page of widgets."""
    inner = QWidget()
    v = QVBoxLayout(inner); v.setContentsMargins(20, 18, 20, 18); v.setSpacing(10)
    if top is not None:
        v.addWidget(top)
    for w in widgets:
        v.addWidget(w)
    v.addStretch(1)
    sa = QScrollArea(); sa.setWidgetResizable(True); sa.setFrameShape(QFrame.Shape.NoFrame)
    sa.setWidget(inner)
    return sa


class SideApp(QWidget):
    """Window with a sidebar of sections on the left, like Windows 11/12 Settings."""
    def __init__(self, title, icon, w=980, h=660):
        super().__init__()
        self.setObjectName("root")
        self.setWindowTitle(title)
        self.setWindowIcon(QIcon.fromTheme(icon, QIcon.fromTheme("ultima-os")))
        self.resize(w, h)
        lay = QHBoxLayout(self); lay.setContentsMargins(0, 0, 0, 0); lay.setSpacing(0)
        side = QVBoxLayout(); side.setContentsMargins(10, 16, 4, 16)
        head = QHBoxLayout()
        ic = QLabel(); ic.setPixmap(QIcon.fromTheme(icon, QIcon.fromTheme("ultima-os")).pixmap(28, 28))
        head.addWidget(ic); head.addWidget(label(f"<b>{title}</b>", wrap=False)); head.addStretch(1)
        side.addLayout(head); side.addSpacing(10)
        self.nav = QListWidget(); self.nav.setObjectName("nav"); self.nav.setFixedWidth(210)
        side.addWidget(self.nav, 1)
        lay.addLayout(side)
        self.pages = QStackedWidget()
        lay.addWidget(self.pages, 1)
        self.nav.currentRowChanged.connect(self.pages.setCurrentIndex)
        self.builders = []

    def add(self, name, icon, builder):
        """builder() returns the page widget; it is rebuilt by refresh()."""
        it = QListWidgetItem(QIcon.fromTheme(icon), name)
        self.nav.addItem(it)
        self.builders.append(builder)
        self.pages.addWidget(builder())
        if self.nav.count() == 1:
            self.nav.setCurrentRow(0)

    def refresh(self):
        i = self.nav.currentRow()
        for n, b in enumerate(self.builders):
            old = self.pages.widget(n)
            self.pages.removeWidget(old); old.deleteLater()
            self.pages.insertWidget(n, b())
        self.pages.setCurrentIndex(i)


def ask(parent, title, text):
    return QMessageBox.question(parent, title, text) == QMessageBox.StandardButton.Yes


def info(parent, title, text):
    QMessageBox.information(parent, title, text)


def save_json(name, data):
    os.makedirs(CONF, exist_ok=True)
    with open(os.path.join(CONF, name), "w") as f:
        json.dump(data, f, indent=2)
