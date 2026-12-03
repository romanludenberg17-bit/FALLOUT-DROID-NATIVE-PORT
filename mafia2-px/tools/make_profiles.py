# Generates the bundled Mafia II control layouts (controls-1..3.icp) into <out dir>.
import json, sys, os
out = sys.argv[1]
GOLD = 0xFFE4E4E4 - (1 << 32)   # accent: neutral light grey (port look)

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
# icon ids: see make_control_icons.py
FIRE, AIM, JUMP, COVER, RELOAD, HAND, SPRINT, MELEE, WNEXT, WPREV, MAP, PAUSE, MORE = range(40, 53)
GAS, BRAKE, HANDBRAKE, HORN, LIGHTS, EXITCAR, LEFT, RIGHT, KEYBOARD, ENTER, LIMITER, EYE, CROUCH, ESC = range(53, 67)

def ib(x, y, key, icon, caption="", scale=1.0, toggle=False, swipe=False, shape="CIRCLE"):
    d = btn(x, y, key, caption, scale, shape, toggle, swipe)
    d["iconId"] = icon
    return d

top = [
    ib(0.040, 0.095, "OPEN_GAME_MENU", PAUSE, "", 0.72),
    ib(0.110, 0.095, "KEY_ESC", ESC, "", 0.72),
    ib(0.180, 0.095, "KEY_TAB", MAP, "", 0.72),
    ib(0.250, 0.095, "KEY_ENTER", ENTER, "", 0.72),
    ib(0.445, 0.095, "MOUSE_SCROLL_DOWN", WPREV, "", 0.72),
    ib(0.555, 0.095, "MOUSE_SCROLL_UP", WNEXT, "", 0.72),
    dict(el("EXPANDABLE_BUTTON", 0.960, 0.095,
       ["KEY_F", "KEY_M", "KEY_H", "KEY_L", "KEY_C", "KEY_X", "KEY_CTRL_L", "KEY_ALT_L", "KEY_1", "KEY_2", "KEY_3"],
       "", "CIRCLE", 0.72, expandableChildCount=11, expandableLayout="LIST", expandableDirection="DOWN"), iconId=MORE),
]

foot = [look, move] + top + [
    ib(0.880, 0.725, "MOUSE_LEFT_BUTTON", FIRE, "ОГОНЬ", 1.55),
    ib(0.760, 0.860, "MOUSE_RIGHT_BUTTON", AIM, "ПРИЦЕЛ", 1.10),
    ib(0.752, 0.650, "KEY_R", RELOAD, "", 0.88),
    ib(0.805, 0.455, "KEY_Q", COVER, "УКРЫТИЕ", 1.00),
    ib(0.935, 0.425, "KEY_SPACE", JUMP, "ПРЫЖОК", 1.00),
    ib(0.660, 0.500, "KEY_E", HAND, "ДЕЙСТВИЕ", 1.05),
    ib(0.060, 0.400, "KEY_SHIFT_L", SPRINT, "БЕГ", 0.92, toggle=True),
]

car = [look,
    ib(0.080, 0.715, "KEY_A", LEFT, "", 1.45, swipe=True),
    ib(0.225, 0.715, "KEY_D", RIGHT, "", 1.45, swipe=True),
] + top + [
    ib(0.900, 0.700, "KEY_W", GAS, "ГАЗ", 1.55),
    ib(0.760, 0.820, "KEY_S", BRAKE, "ТОРМОЗ", 1.20),
    ib(0.790, 0.520, "KEY_SPACE", HANDBRAKE, "РУЧНИК", 1.00),
    ib(0.935, 0.400, "KEY_E", EXITCAR, "ВЫЙТИ", 0.95),
    ib(0.060, 0.390, "KEY_H", HORN, "", 0.82),
    ib(0.150, 0.390, "KEY_L", LIGHTS, "", 0.82),
    ib(0.240, 0.390, "KEY_SHIFT_L", LIMITER, "", 0.82, toggle=True),
    ib(0.640, 0.850, "MOUSE_LEFT_BUTTON", FIRE, "", 0.85),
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
    ib(0.33, 0.095, "OPEN_GAME_MENU", PAUSE, "", 0.72),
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
