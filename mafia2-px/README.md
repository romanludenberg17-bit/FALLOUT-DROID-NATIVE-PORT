# ReMaf2 X — лаунчер Mafia II (слой совместимости Windows, не нативный порт)

Версия **1.1.0** (versionCode 2), пакет `com.rommy.mafia2x`.

## Что это
Однокнопочный лаунчер Mafia II на основе форка Winlator Bionic (Bannerlator, GPL-3),
закреплённого на коммите `8b118469563c46304eb23f6015e311d906aa3604`.

* Новый экран (`com.rommy.remaf.RemafActivity`, Compose, нуар/золото): установка, выбор папки, графика,
  управление, движок, «о проекте».
* Автоопределение чипа (Snapdragon / Dimensity / Helio / Exynos / Tensor / прочие) и уровня GPU —
  пресеты разрешения, лимита FPS, FEX, DXVK (1.10.3 на Mali, 2.3.1 gplasync на остальных), драйвера Adreno.
* Два движка: **DD** (по умолчанию) и **Experimental**, скачиваются при первом запуске
  (релиз `bionic-layers-20261129-v19` репозитория The412Banner/winlator-contents), проверка SHA-256, докачка.
* Системные файлы (imagefs, шаблон контейнера, direct3d, extra_libs) тоже скачиваются при первом
  запуске → APK ≈171 МБ.
* Управление: 3 раскладки (Пешком / За рулём / Геймпад), кнопки в стиле официальных портов (серые диски, белые иконки —
  `tools/make_control_icons.py`), редактор раскладки, обзор камерой свайпом (aimMode=auto).
* В игре — свой экран загрузки и меню паузы (`RemafInGame.kt`) вместо технической шторки; кнопка ❚❚ = `OPEN_GAME_MENU`.
* 1.1.0: исправлен бесконечный «Завершить установку» (архив системы удаляется после распаковки, а проверка его требовала).

## Сборка
```bash
./build.sh            # -> ../output/ReMaf2 X 1.0.0.apk (подпись v1+v2 ключом ../mafia2/.signing_keys)
```
Нужны: JDK 17+, Android SDK (build-tools, NDK), rustup, Python 3 + Pillow, git, сеть до github.com и maven.

Файлы:
* `remaf.patch` — все изменения исходников относительно базового коммита (без png/icp);
* `trim.list` — тяжёлые ассеты, удаляемые из APK;
* `tools/make_icon.py`, `tools/make_profiles.py`, `tools/make_control_icons.py` — иконка приложения, раскладки, иконки кнопок.

## Лицензии
База — Bannerlator / Winlator (GPL-3.0); Wine и слой совместимости — LGPL-2.1; DXVK/VKD3D — zlib/LGPL;
FEX — MIT; Mesa Turnip — MIT. Это производная работа под GPL-3.0: исходники — этот каталог + базовый репозиторий.
Уведомления о лицензиях показаны на вкладке «О проекте».
