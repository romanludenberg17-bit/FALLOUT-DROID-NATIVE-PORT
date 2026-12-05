package com.wastelanddroid.controls;

import android.content.Context;
import com.wastelanddroid.input.ScreenKey;
import com.wastelanddroid.input.ScreenKeyStore;
import java.util.ArrayList;
import java.util.Arrays;
import java.util.Collections;
import java.util.List;

public final class PcLayout {
    private static final int A = 30;
    private static final int CAPS = 58;
    private static final int D = 32;
    private static final int E = 18;
    private static final int ESC = 1;
    private static final int F = 33;
    private static final int F9 = 67;
    private static final int K1 = 2;
    private static final int K2 = 3;
    private static final int K3 = 4;
    private static final int LAYOUT_VERSION = 4;
    private static final int LCTRL = 29;
    private static final int LSHIFT = 42;
    private static final int R = 19;
    private static final int S = 31;
    private static final int SPACE = 57;
    private static final int T = 20;
    private static final int TAB = 15;
    private static final int V = 47;
    private static final int W = 17;
    private static final int Z = 44;
    public static final int BTN_LEFT = 272;
    public static final int BTN_RIGHT = 273;
    public static final int BTN_MIDDLE = 274;
    private static final int F5 = 63;
    public static final Object[][] CHOICES = {new Object[]{Integer.valueOf(BTN_LEFT), com.wastelanddroid.util.L.t("Левая мышь — огонь", "Left mouse — fire")}, new Object[]{Integer.valueOf(BTN_RIGHT), com.wastelanddroid.util.L.t("Правая мышь — прицел", "Right mouse — aim")}, new Object[]{Integer.valueOf(BTN_MIDDLE), com.wastelanddroid.util.L.t("Средняя мышь", "Middle mouse")}, new Object[]{18, com.wastelanddroid.util.L.t("E — действие", "E — activate")}, new Object[]{19, com.wastelanddroid.util.L.t("R — перезарядка", "R — reload")}, new Object[]{57, com.wastelanddroid.util.L.t("Пробел — прыжок", "Space — jump")}, new Object[]{29, com.wastelanddroid.util.L.t("Ctrl — присед", "Ctrl — crouch")}, new Object[]{42, com.wastelanddroid.util.L.t("Shift — бег", "Shift — run")}, new Object[]{58, com.wastelanddroid.util.L.t("Caps — шаг", "Caps — walk")}, new Object[]{15, com.wastelanddroid.util.L.t("Tab — Пип-бой", "Tab — Pip-Boy")}, new Object[]{47, "V — V.A.T.S."}, new Object[]{33, com.wastelanddroid.util.L.t("F — вид от 1/3 лица", "F — 1st/3rd person view")}, new Object[]{44, com.wastelanddroid.util.L.t("Z — взять предмет", "Z — grab an item")}, new Object[]{20, com.wastelanddroid.util.L.t("T — ожидание", "T — wait")}, new Object[]{1, com.wastelanddroid.util.L.t("Esc — меню", "Esc — menu")}, new Object[]{Integer.valueOf(F5), com.wastelanddroid.util.L.t("F5 — быстрое сохранение", "F5 — quick save")}, new Object[]{67, com.wastelanddroid.util.L.t("F9 — быстрая загрузка", "F9 — quick load")}, new Object[]{2, com.wastelanddroid.util.L.t("1 — слот 1", "1 — slot 1")}, new Object[]{3, com.wastelanddroid.util.L.t("2 — слот 2", "2 — slot 2")}, new Object[]{4, com.wastelanddroid.util.L.t("3 — слот 3", "3 — slot 3")}, new Object[]{5, com.wastelanddroid.util.L.t("4 — слот 4", "4 — slot 4")}, new Object[]{6, com.wastelanddroid.util.L.t("5 — слот 5", "5 — slot 5")}, new Object[]{7, com.wastelanddroid.util.L.t("6 — слот 6", "6 — slot 6")}, new Object[]{8, com.wastelanddroid.util.L.t("7 — слот 7", "7 — slot 7")}, new Object[]{9, com.wastelanddroid.util.L.t("8 — слот 8", "8 — slot 8")}, new Object[]{17, com.wastelanddroid.util.L.t("W — вперёд", "W — forward")}, new Object[]{31, com.wastelanddroid.util.L.t("S — назад", "S — back")}, new Object[]{30, com.wastelanddroid.util.L.t("A — влево", "A — left")}, new Object[]{32, com.wastelanddroid.util.L.t("D — вправо", "D — right")}, new Object[]{28, com.wastelanddroid.util.L.t("Enter — ввод", "Enter — enter")}, new Object[]{41, com.wastelanddroid.util.L.t("~ — консоль", "~ — console")}};

    public static boolean isMouse(int i) {
        return i >= 272 && i <= 279;
    }

    private PcLayout() {
    }

    private static ScreenKey key(int i, float f, float f2, int i2, String str, int i3, boolean z) {
        return new ScreenKey(Collections.singletonList(Integer.valueOf(i)), f, f2, i2, "", str, "", 1.0f, i3, z, true);
    }

    private static int sz(Context context, float f) {
        android.util.DisplayMetrics dm = context.getResources().getDisplayMetrics();
        return Math.round(f * (Math.min(dm.widthPixels, dm.heightPixels) / dm.density));
    }

    private static ScreenKey key(Context context, int i, float f, float f2, float f3, String str, int i2) {
        return key(i, f, f2, sz(context, f3), str, i2, false);
    }

    public static List<ScreenKey> defaults(Context context) {
        ArrayList arrayList = new ArrayList();
        arrayList.add(new ScreenKey(Arrays.asList(17, 0, 32, 0, 31, 0, 30, 0), 0.14f, 0.7f, sz(context, 0.34f), "", "", "", 1.0f, 6, false, true));
        arrayList.add(key(context, BTN_LEFT, 0.9f, 0.68f, 0.21f, com.wastelanddroid.util.L.t("ОГОНЬ", "FIRE"), 2));
        arrayList.add(key(context, BTN_RIGHT, 0.92f, 0.36f, 0.14f, com.wastelanddroid.util.L.t("ПРИЦЕЛ", "AIM"), 2));
        arrayList.add(key(context, 18, 0.76f, 0.86f, 0.14f, com.wastelanddroid.util.L.t("ВЗЯТЬ", "TAKE"), 2));
        arrayList.add(key(context, 57, 0.775f, 0.56f, 0.13f, com.wastelanddroid.util.L.t("ПРЫЖОК", "JUMP"), 2));
        arrayList.add(key(context, 19, 0.655f, 0.88f, 0.12f, com.wastelanddroid.util.L.t("ПЕРЕЗ.", "RELOAD"), 2));
        arrayList.add(key(context, 47, 0.66f, 0.66f, 0.12f, "V.A.T.S.", 2));
        arrayList.add(key(context, 29, 0.05f, 0.4f, 0.12f, com.wastelanddroid.util.L.t("ПРИСЕСТЬ", "CROUCH"), 2));
        arrayList.add(key(context, 58, 0.05f, 0.22f, 0.1f, com.wastelanddroid.util.L.t("БЕГ/ШАГ", "RUN/WALK"), 2));
        arrayList.add(key(context, 1, 0.06f, 0.08f, 0.075f, com.wastelanddroid.util.L.t("МЕНЮ", "MENU"), 0));
        arrayList.add(key(context, F5, 0.18f, 0.08f, 0.075f, com.wastelanddroid.util.L.t("СОХР", "SAVE"), 0));
        arrayList.add(key(context, 67, 0.3f, 0.08f, 0.075f, com.wastelanddroid.util.L.t("ЗАГР", "LOAD"), 0));
        arrayList.add(key(context, 20, 0.42f, 0.08f, 0.075f, com.wastelanddroid.util.L.t("ЖДАТЬ", "WAIT"), 0));
        arrayList.add(key(context, 33, 0.78f, 0.08f, 0.075f, com.wastelanddroid.util.L.t("ВИД", "VIEW"), 0));
        arrayList.add(key(context, 15, 0.9f, 0.08f, 0.075f, com.wastelanddroid.util.L.t("ПИП-БОЙ", "PIP-BOY"), 0));
        for (int i = 1; i <= 8; i++) {
            arrayList.add(key(context, i + 1, (i * 0.045f) + 0.24f, 0.94f, 0.08f, String.valueOf(i), 2));
        }
        return arrayList;
    }

    /** Installs the default PC layout when no layout is saved yet. */
    public static void installIfEmpty(Context context) {
        if (ScreenKeyStore.load(context).isEmpty()) {
            ScreenKeyStore.save(context, defaults(context));
        }
    }
}
