#!/usr/bin/env python3
"""Draws Ultima's app icons as SVG: a rounded tile in the app's colours with a
white line glyph, the same family for every Ultima app.
    python3 tools/make-app-icons.py   ->  system_files/usr/share/icons/hicolor/scalable/apps/
"""
import os

OUT = os.path.join(os.path.dirname(__file__), "..", "system_files/usr/share/icons/hicolor/scalable/apps")

# name: (top colour, bottom colour, glyph drawn in white on a 128 grid)
S = 'fill="none" stroke="#fff" stroke-width="8" stroke-linecap="round" stroke-linejoin="round"'
F = 'fill="#fff"'
ICONS = {
    "files": ("#ffcf5c", "#f59e0b", f'<path {F} fill-opacity=".55" d="M28 40a8 8 0 0 1 8-8h18l8 8h30a8 8 0 0 1 8 8v4H28z"/><rect {F} x="28" y="50" width="72" height="46" rx="8"/>'),
    "store": ("#5aa9ff", "#2563eb", f'<path {S} d="M34 48h60l-5 44a6 6 0 0 1-6 5H45a6 6 0 0 1-6-5z"/><path {S} d="M50 50v-8a14 14 0 0 1 28 0v8"/>'),
    "terminal": ("#3b4256", "#141824", f'<path {S} d="M36 46l18 16-18 16"/><path {S} d="M62 82h30"/>'),
    "settings": ("#9aa3b8", "#5b6478", f'<circle {S} cx="64" cy="64" r="13"/><path {S} d="M64 28v10M64 90v10M28 64h10M90 64h10M38.5 38.5l7 7M82.5 82.5l7 7M38.5 89.5l7-7M82.5 45.5l7-7"/>'),
    "taskmanager": ("#4ade80", "#15803d", f'<path {S} d="M28 70h16l8-22 14 44 10-30 6 8h18"/>'),
    "photos": ("#fb7185", "#c026d3", f'<rect {S} x="30" y="34" width="68" height="60" rx="10"/><circle {F} cx="78" cy="52" r="7"/><path {S} d="M34 86l20-22 14 14 8-8 18 16"/>'),
    "documents": ("#f87171", "#b91c1c", f'<path {S} d="M42 28h30l18 18v50a6 6 0 0 1-6 6H42a6 6 0 0 1-6-6V34a6 6 0 0 1 6-6z"/><path {S} d="M70 28v18h18M50 68h28M50 84h20"/>'),
    "texteditor": ("#60a5fa", "#1e40af", f'<path {S} d="M34 40h60M34 58h60M34 76h36"/><path {S} d="M78 94l20-20 6 6-20 20h-6z"/>'),
    "archives": ("#c084fc", "#7e22ce", f'<rect {S} x="30" y="36" width="68" height="18" rx="5"/><path {S} d="M36 54v34a6 6 0 0 0 6 6h44a6 6 0 0 0 6-6V54M56 68h16"/>'),
    "calculator": ("#64748b", "#1e293b", f'<rect {S} x="36" y="26" width="56" height="76" rx="10"/><path {S} d="M48 44h32"/><circle {F} cx="50" cy="64" r="5"/><circle {F} cx="64" cy="64" r="5"/><circle {F} cx="78" cy="64" r="5"/><circle {F} cx="50" cy="82" r="5"/><circle {F} cx="64" cy="82" r="5"/><circle {F} cx="78" cy="82" r="5"/>'),
    "screenshot": ("#22d3ee", "#0e7490", f'<path {S} d="M30 50V36a6 6 0 0 1 6-6h14M78 30h14a6 6 0 0 1 6 6v14M98 78v14a6 6 0 0 1-6 6H78M50 98H36a6 6 0 0 1-6-6V78"/><circle {S} cx="64" cy="64" r="12"/>'),
    "gamecenter": ("#a78bfa", "#6d28d9", f'<path {S} d="M40 46h48a16 16 0 0 1 15 20l-5 18a9 9 0 0 1-15 4l-9-10H54l-9 10a9 9 0 0 1-15-4l-5-18a16 16 0 0 1 15-20z"/><path {S} d="M46 60v12M40 66h12"/><circle {F} cx="80" cy="60" r="5"/><circle {F} cx="90" cy="70" r="5"/>'),
    "seclab": ("#34d399", "#065f46", f'<path {S} d="M64 26l32 12v22c0 22-14 36-32 42-18-6-32-20-32-42V38z"/><path {S} d="M50 64l10 10 20-20"/>'),
    "devcenter": ("#38bdf8", "#4338ca", f'<path {S} d="M48 44L28 64l20 20M80 44l20 20-20 20M70 36L58 92"/>'),
    "hwcheck": ("#fbbf24", "#c2410c", f'<rect {S} x="40" y="40" width="48" height="48" rx="8"/><path {S} d="M54 28v12M74 28v12M54 88v12M74 88v12M28 54h12M28 74h12M88 54h12M88 74h12"/><path {S} d="M54 64l7 7 13-13"/>'),
    "timetravel": ("#2dd4bf", "#0f766e", f'<path {S} d="M36 64a28 28 0 1 0 8-20"/><path {S} d="M34 34v14h14"/><path {S} d="M64 48v18l12 8"/>'),
    "spaces": ("#f472b6", "#7c3aed", f'<rect {S} x="30" y="30" width="30" height="30" rx="7"/><rect {S} x="68" y="30" width="30" height="30" rx="7"/><rect {S} x="30" y="68" width="30" height="30" rx="7"/><rect {F} x="64" y="64" width="38" height="38" rx="9"/>'),
    "coach": ("#4ade80", "#0d9488", f'<rect {S} x="28" y="44" width="64" height="40" rx="8"/><path {S} d="M100 58v12"/><path {S} d="M62 50l-12 16h16l-10 14"/>'),
    "handoff": ("#60a5fa", "#0d9488", f'<rect {S} x="26" y="36" width="44" height="34" rx="5"/><path {S} d="M38 84h20"/><rect {S} x="80" y="44" width="24" height="44" rx="6"/><path {S} d="M66 92c10 0 14-4 14-4"/>'),
    "run": ("#fb923c", "#db2777", f'<path {F} d="M50 36v56l44-28z"/>'),
    "windowsapps": ("#38bdf8", "#1d4ed8", f'<rect {S} x="28" y="32" width="72" height="62" rx="9"/><path {S} d="M28 48h72"/><path {S} d="M64 58v24M54 72l10 10 10-10"/>'),
}

TEMPLATE = """<svg xmlns="http://www.w3.org/2000/svg" width="128" height="128" viewBox="0 0 128 128">
<defs><linearGradient id="g" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{a}"/><stop offset="1" stop-color="{b}"/></linearGradient>
<linearGradient id="h" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#fff" stop-opacity=".28"/><stop offset=".5" stop-color="#fff" stop-opacity="0"/></linearGradient></defs>
<rect x="6" y="6" width="116" height="116" rx="30" fill="url(#g)"/>
<rect x="6" y="6" width="116" height="116" rx="30" fill="url(#h)"/>
<rect x="6.5" y="6.5" width="115" height="115" rx="29.5" fill="none" stroke="#fff" stroke-opacity=".18"/>
{glyph}
</svg>
"""

if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    for name, (a, b, glyph) in ICONS.items():
        with open(os.path.join(OUT, f"ultima-{name}.svg"), "w") as f:
            f.write(TEMPLATE.format(a=a, b=b, glyph=glyph))
    print(f"{len(ICONS)} icons written to {os.path.normpath(OUT)}")
