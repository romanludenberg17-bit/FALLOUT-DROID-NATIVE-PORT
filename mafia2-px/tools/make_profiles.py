# Generates the bundled Mafia II control layouts (controls-1..3.icp) into <out dir>.
import json, sys, os
out = sys.argv[1]
GOLD = 0xFFD6AC5C - (1 << 32)

def el(type_, x, y, bindings, text="", shape="CIRCLE", scale=1.0, toggle=False, **extra):
    b = list(bindings) + ["NONE"] * (4 - len(bindings)) if type_ != "EXPANDABLE_BUTTON" else list(bindings)
    d = {"type": type_, "shape": shape, "bindings": b, "scale": scale, "x": x, "y": y,
         "toggleSwitch": toggle, "swipeable": False, "text": text, "iconId": 0}
    d.update(extra)
    return d

def btn(x, y, key, text, scale=1.0, shape="CIRCLE", toggle=False, swipe=False):
    d = el("BUTTON", x, y, [key], text, shape, scale, toggle)
    d["swipeable"] = swipe
    return d

def profile(pid, name, elements):
    return {"id": pid, "name": name, "cursorSpeed": 1.0, "customAccentEnabled": True,
            "customAccentColor": GOLD, "noirStyle": True, "elements": elements}

look = el("MOUSE_AREA", 0.70, 0.50, ["NONE"], "", "RECT", 1.0, areaWidthRatio=0.60, areaHeightRatio=1.0,
          mouseSensitivity=1.35, customAreaAppearanceEnabled=True, customAreaColor=GOLD, customAreaOpacity=0.0)
move = el("DYNAMIC_STICK", 0.21, 0.62, ["KEY_W", "KEY_D", "KEY_S", "KEY_A"], "", "CIRCLE", 1.0,
          areaWidthRatio=0.42, areaHeightRatio=0.72, stickRadiusRatio=0.12, deadZone=0.18,
          customAreaAppearanceEnabled=True, customAreaColor=GOLD, customAreaOpacity=0.0)
top = [
    btn(0.045, 0.085, "KEY_ESC", "МЕНЮ", 0.8, "ROUND_RECT"),
    btn(0.135, 0.085, "KEY_TAB", "КАРТА", 0.8, "ROUND_RECT"),
    btn(0.225, 0.085, "KEY_ENTER", "ENTER", 0.8, "ROUND_RECT"),
    btn(0.60, 0.085, "MOUSE_SCROLL_DOWN", "◀ ОРУЖ", 0.8, "ROUND_RECT"),
    btn(0.70, 0.085, "MOUSE_SCROLL_UP", "ОРУЖ ▶", 0.8, "ROUND_RECT"),
    el("EXPANDABLE_BUTTON", 0.955, 0.10,
       ["KEY_M", "KEY_H", "KEY_L", "KEY_CTRL_L", "KEY_ALT_L", "KEY_C", "KEY_X", "KEY_1", "KEY_2", "KEY_3"],
       "ЕЩЁ", "CIRCLE", 0.8, expandableChildCount=10, expandableLayout="LIST", expandableDirection="DOWN"),
]

foot = [look, move] + top + [
    btn(0.885, 0.74, "MOUSE_LEFT_BUTTON", "ОГОНЬ", 1.35),
    btn(0.755, 0.84, "MOUSE_RIGHT_BUTTON", "ЦЕЛЬ", 1.05),
    btn(0.955, 0.50, "KEY_SPACE", "ПРЫЖ", 0.95),
    btn(0.845, 0.50, "KEY_E", "E", 0.95),
    btn(0.735, 0.62, "KEY_R", "R", 0.85),
    btn(0.955, 0.29, "KEY_Q", "Q", 0.85),
    btn(0.845, 0.29, "KEY_F", "F", 0.85),
    btn(0.06, 0.40, "KEY_SHIFT_L", "БЕГ", 0.9, toggle=True),
]

car = [look,
    btn(0.075, 0.70, "KEY_A", "◀", 1.35, swipe=True),
    btn(0.215, 0.70, "KEY_D", "▶", 1.35, swipe=True),
] + top + [
    btn(0.90, 0.72, "KEY_W", "ГАЗ", 1.4),
    btn(0.77, 0.80, "KEY_S", "ТОРМ.", 1.15),
    btn(0.955, 0.47, "KEY_SPACE", "РУЧН", 1.05),
    btn(0.835, 0.47, "KEY_E", "E", 0.9),
    btn(0.145, 0.42, "KEY_SHIFT_L", "SHIFT", 0.85),
    btn(0.955, 0.27, "KEY_H", "H", 0.8),
    btn(0.835, 0.27, "MOUSE_LEFT_BUTTON", "ОГОНЬ", 0.8),
]

pad = [
    el("DYNAMIC_STICK", 0.17, 0.62, ["GAMEPAD_LEFT_THUMB_UP", "GAMEPAD_LEFT_THUMB_RIGHT", "GAMEPAD_LEFT_THUMB_DOWN", "GAMEPAD_LEFT_THUMB_LEFT"],
       "", "CIRCLE", 1.0, areaWidthRatio=0.34, areaHeightRatio=0.72, stickRadiusRatio=0.12, deadZone=0.12,
       customAreaAppearanceEnabled=True, customAreaColor=GOLD, customAreaOpacity=0.0),
    el("TRACKPAD", 0.62, 0.52, ["GAMEPAD_RIGHT_THUMB_UP", "GAMEPAD_RIGHT_THUMB_RIGHT", "GAMEPAD_RIGHT_THUMB_DOWN", "GAMEPAD_RIGHT_THUMB_LEFT"],
       "", "CIRCLE", 1.6, mouseSensitivity=1.2),
    btn(0.905, 0.80, "GAMEPAD_BUTTON_A", "A", 0.95),
    btn(0.965, 0.63, "GAMEPAD_BUTTON_B", "B", 0.95),
    btn(0.845, 0.63, "GAMEPAD_BUTTON_X", "X", 0.95),
    btn(0.905, 0.46, "GAMEPAD_BUTTON_Y", "Y", 0.95),
    btn(0.06, 0.25, "GAMEPAD_BUTTON_L2", "LT", 0.9, "ROUND_RECT"),
    btn(0.16, 0.25, "GAMEPAD_BUTTON_L1", "LB", 0.85, "ROUND_RECT"),
    btn(0.94, 0.25, "GAMEPAD_BUTTON_R2", "RT", 0.9, "ROUND_RECT"),
    btn(0.84, 0.25, "GAMEPAD_BUTTON_R1", "RB", 0.85, "ROUND_RECT"),
    btn(0.43, 0.085, "GAMEPAD_BUTTON_SELECT", "BACK", 0.75, "ROUND_RECT"),
    btn(0.57, 0.085, "GAMEPAD_BUTTON_START", "START", 0.75, "ROUND_RECT"),
    btn(0.48, 0.90, "GAMEPAD_BUTTON_L3", "L3", 0.75),
    btn(0.75, 0.86, "GAMEPAD_BUTTON_R3", "R3", 0.75),
    el("D_PAD", 0.39, 0.80, ["GAMEPAD_DPAD_UP", "GAMEPAD_DPAD_RIGHT", "GAMEPAD_DPAD_DOWN", "GAMEPAD_DPAD_LEFT"], "", "CIRCLE", 0.6),
]
# the left stick area must not swallow the D-pad: put the D-pad after the stick (later = on top)

os.makedirs(out, exist_ok=True)
for f in os.listdir(out):
    if f.endswith(".icp"): os.remove(os.path.join(out, f))
for pid, name, els in ((1, "Mafia II • Пешком", foot), (2, "Mafia II • За рулём", car), (3, "Mafia II • Геймпад", pad)):
    json.dump(profile(pid, name, els), open(os.path.join(out, "controls-%d.icp" % pid), "w"), ensure_ascii=False, indent=1)
print("ok")
