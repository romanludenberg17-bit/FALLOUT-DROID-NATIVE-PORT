package com.wastelanddroid.util;

import android.content.Context;

/**
 * The app's language (launcher, setup, Android screens and the engine's own words):
 * "ru" or "en", chosen on the first setup screen and in Settings, kept in the prefs
 * ({@link #KEY}). Until chosen: Russian on a phone set to Russian, Ukrainian or Belarusian,
 * English elsewhere. {@code L.t("Русский", "English")} picks the text for it.
 */
public final class L {
    public static final String KEY = "app_lang";
    /** Set once the language was chosen by the player (the setup's first step). */
    public static final String CHOSEN = "app_lang_chosen";
    private static volatile String lang;
    private static volatile boolean changed;

    private L() {
    }

    private static String phoneDefault() {
        String p = java.util.Locale.getDefault().getLanguage();
        return (p.equals("ru") || p.equals("uk") || p.equals("be")) ? "ru" : "en";
    }

    /** Reads the language once per process (Splash, Main and the game activity call it). */
    public static void init(Context context) {
        lang = Prefs.get(context).getString(KEY, phoneDefault());
    }

    public static String lang() {
        String l = lang;
        return l != null ? l : phoneDefault();
    }

    public static boolean en() {
        return "en".equals(lang());
    }

    public static String t(String ru, String en) {
        return en() ? en : ru;
    }

    public static boolean chosen(Context context) {
        return Prefs.get(context).getBoolean(CHOSEN, false);
    }

    public static void set(Context context, String l) {
        String v = "en".equals(l) ? "en" : "ru";
        if (!v.equals(lang())) changed = true;
        lang = v;
        Prefs.get(context).edit().putString(KEY, v).putBoolean(CHOSEN, true).apply();
    }

    /** True once after the language changed (the launcher page reloads in it). */
    public static boolean consumeChanged() {
        boolean c = changed;
        changed = false;
        return c;
    }
}
