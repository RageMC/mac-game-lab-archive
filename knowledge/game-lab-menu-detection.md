# Game-lab: menus vs gameplay
- The HUD fps is on during menus too, so fps alone is not gameplay. A menu is detected by OCR text of the last screenshot.
- OCR: tools/ocr-vision (Apple Vision, built with `swiftc -O tools/ocr-vision.swift -o tools/ocr-vision`). Tesseract misses white-on-red buttons ("Start game") without preprocessing.
- Menu labels: MENU_TEXT / ADVANCE_TEXT in tools/game-lab.py. The Metal HUD panel (top-right) is excluded.
- Advance clicks go through lab/<appid>/live-clicks, so the user-present, window and focus guards apply.
