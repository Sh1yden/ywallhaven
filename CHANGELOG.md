# Changelog

Все значимые изменения в проекте будут документироваться в этом файле.

Формат основан на [Keep a Changelog](https://keepachangelog.com/ru/1.0.0/),
и этот проект придерживается [Semantic Versioning](https://semver.org/lang/ru/).

## [Released]

### Планируется

- [x] Фикс фильтра relevance.
- [x] Скрытие range toplist пока не выбран этот фильтр.
- [x] Исправление page, short в right_panel.
- [x] Исправление размера кнопки download.
- [x] Полноценная панель настроек: тема, API-ключ, мода, уровень
  лога, порт, флаги обновлений (сохранение в config.json).
- [x] Тема оформления: переключатель тёмная/светлая.
- [x] Фуллскрин: дублирующее превью в углу (единый фон слоёв).
- [x] Выбор разрешения при отсутствии dimension в поиске
  (дозапрос деталей).
- [x] Надёжные уведомления о скачивании / отмене / ошибке.
- [x] Уведомления о проверке обновлений переведены на SnackBar.
- [x] Реальная логика в `cleanup()` (закрытие клиентов, чистка
  temp-файлов апдейта, ротация лога апдейтера).
- [x] Тесты апдейтера и `WallhavenAPI` (моки httpx).
- [x] Наполнение `README.md`
- [x] fix LICENSE.
- [x] Auto Update btn & file
- [x] Убрать поле API-ключа из левой панели (ключ вводится только
  в настройках).
- [x] Разблокировка NSFW/Sketchy сразу после ввода ключа
  в настройках, без перезапуска.
- [x] Теги у NSFW-обоев (передача `apikey` в запрос деталей).
- [x] Сделать красивое оформление приложения
  - [x] Система заготовленных тем (9 builtin: dark_default, light_default, midnight, forest, ocean, sunset, arctic, kanagawa_wave, kanagawa_lotus из rebelot/kanagawa.nvim)
  - [x] Система собственных тем (пользовательских) в определённом формате (themes/*.json, гибрид seed+colors, import через UI)
- [x] Улучшить внешний вид приложения (C3 редизайн: header Card, surface tokens, responsive grid, skeleton, empty states, chips)
- [x] Fix updater'a(логи при его запуске чек)
- [x] Изменить иконку собранного exe на свою
- [x] Изменить иконку запущенного приложения со стандартной на свою
- [x] Добавить закрытие всплывающих меню по клику вне его(исключительно меню скачки картинки, когда выбираешь его разрешения)
  - [x] Фиксануть кнопки cancel, потому что после этой фичи они перестали работать
- [x] Исправить размеры предпросмотра картинок в левой панели, + в мидл панели
- [x] Получше залогировать приложение
- [x] Изменение github actions:
  - [x] Изменение структуры сборки релиза, а именно: `2exe -> folder name: "ywallhaven" -> zip archive name: "ywallhaven_portable"`.
  - [x] Добавление к релизу контрольной суммы(sha256).
  - [x] Добавить подпись приложению, так чтобы виндовс не ругалась.
- [x] Крутая кнопочка установить как обои(должна быть около кнопки скачать, установить обои на вин):

```
import ctypes

def set_wallpaper(image_path: str):
    SPI_SETDESKWALLPAPER = 20
    SPIF_UPDATEINIFILE = 0x01
    SPIF_SENDCHANGE = 0x02
    ctypes.windll.user32.SystemParametersInfoW(
        SPI_SETDESKWALLPAPER, 0, str(Path(image_path).resolve()), SPIF_UPDATEINIFILE | SPIF_SENDCHANGE
    )
```

- [x] Проверить обработку rate limits.
- [x] Добавить сортировку по разрешению и соотношению сторон.
- [x] Добавить возможность увеличения фото на preview.
- [x] Убрать тихие исключения по типу `except Exception: pass`.
- [x] Связывание UI через page.pubsub: упростить передачу сигналов между панелями.
- [x] Замена lru_cache на cachetools.TTLCache: освободит память от старых запросов и предотвратит показ протухшей выдачи.
- [x] Исправление утечки памяти при использовании приложения(исключительно как я понимаю из-за галлереи, когда начинаешь подгружать, листая вниз,
галлерею начинается накапливание потребления озу до 500-600мб, в простое без подгрузов при запуске приложения, оно кушает около 100-200мб).
- [x] Оптимизация подгрузки эллементов, их независимость(например подгруз в основной галлереи, мидл панели,
не должен влиять на работоспособность всего приложения, не должно оно подвисать, кнопки должны дальше функционировать).
- [x] Добавить информирование пользователя о ошибках приложения и сервиса wallhaven.
- [x] Пофиксить пустой поиск + apply сразу остаёмся без галлереи
- [x] Добавить поиск по цвету от тыка по кружочку в правой панели под превью около тегов(кружочки уже есть, но нет функциональности)
- [x] Пофиксить применение тем, не применяются после кнопки save(приходиться перезаходить в приложение)
- [x] Кроссплатформенные обои: фасад с бэкендами Windows (без смены
  поведения) / Linux (каскад gsettings, plasma-apply/qdbus,
  xfconf-query, feh/nitrogen) / Android-заглушка; кнопка видна
  на win+linux, UI ушёл от `sys.platform`.
- [x] Linux-сборка: `*-linux.spec` (onedir), `build.py --target`,
  `make_appdir.py` (AppDir), джоба `build-linux` (win не тронута).
- [x] Автоапдейт Linux: ассет `YWallhaven-*-x86_64.AppImage`
  по платформе, таргет замены из `$APPIMAGE`, проверка прав,
  posix-рестарт, `chmod +x` (вшитый хелпер в AppDir).
- [x] Двуязычное тело релиза (EN+RU): таблица файлов + проверка
  `certutil`/`sha256sum`, строка про автосборку убрана.
- [x] Восстановлен `run.py` (шим для спеков, win-сборка была
  сломана на main).
- [x] Вырезан десктопный GUI-стек из Linux-бандла (мгновенное
  закрытие AppImage из-за `LD_LIBRARY_PATH` + старый GTK).
- [x] Почищен `LD_LIBRARY_PATH` для внешнего Flet-клиента
  (старые `libfontconfig`/`libfreetype` из бандла роняли
  системный `libpangoft2`; процесс свои либы резолвит
  как раньше).
- [x] Похудение Linux-бандла 185М → 108М: вырезаны ICU-данные
  (никто не ссылает), дубль Flet-клиента (`flet_desktop/app`),
  `uvloop`; `pyinstaller` перенесен в dev-зависимости.
- [x] Бэкенд обоев для Noctalia: детект сессии (бинарь + процесс),
  команда `wallpaper-set <путь>` без коннектора (ALL невалиден),
  оригинал без ресайза (`wants_original`); `gsettings` скипается
  на Wayland без GNOME (ложный успех); честная подсказка
  установки при отсутствии сеттера.
- [x] Избранное и коллекции: `favorites.json` (атомарная запись,
  пересоздание битого), CRUD + обложки + настройки слайдшоу,
  режим коллекций (сердечко в хедере, плитка создания),
  `+`/сердечко на миниатюрах с сапрессией тапов, пикер
  и диалог создания, скачивание целиком (ZIP/папка + прогресс),
  слайдшоу-движок (пауза в фулскрине, пропуск ошибок),
  папки как read-only коллекции (unlink не трогает файлы).
- [x] Апдейтер Linux доведен: хелпер больше не падает на логе
  в read-only маунте (фолбэк в temp), сервис кладет лог рядом
  с приложением только если туда можно писать.
- [x] Починен мертвый HTTP-клиент после режима коллекций:
  `will_unmount` панелей больше не закрывает клиент (закрытие
  только через `close_all` на дисконнекте), иначе галерея,
  скачивания и обои умирали с `client has been closed`.
- [x] Удаление обоев из открытой коллекции (крестик в углу тайла,
  без confirm; папки read-only не трогаются) и множественный
  выбор: long-press → чекбоксы, из хедера — удаление / скачивание /
  перенос в коллекцию / слайдшоу для выделения; выделение
  сбрасывается после «удалить выбранные» и открытия пикера
  переноса.
- [x] Фиксы создания коллекций: busy-guard на Create (двойной тап
  не создает twin-коллекцию), пикер закрывается после успешного
  создания из него, в новую коллекцию переносится весь выбранный
  список обоев.
- [x] Убраны визуальные ghost-дубли плиток (две одинаковые
  коллекции и два «+») после выхода из коллекции: GridView больше
  не переезжает между родителями — стабильный слот «заголовок +
  сетка» в `CollectionsPanel`, режимы меняют только содержимое
  заголовка и строки сетки.
- [x] Галочка на месте «+» в галерее, когда обои уже добавлены
  в какую-нибудь коллекцию (синхронизация по шине, как у сердечка);
  клик открывает тот же пикер, но коллекции с этими обоями
  помечаются «✓» и недоступны — повторно добавить в ту же нельзя.
- [x] Синхронизировать README.
- [ ] Немного переделать расположение кнопок в приложении(визуал позже опишу тут).
- [x] Предупреждение при включении слайд-режима: confirm-диалог и
  SnackBar о конфликте с системной автосменой обоев (коллекции и
  папки).
- [x] Фикс интервала авто смены обоев.
- [x] Убрать лишние банальные коментарии из кода(например которые описывают что делают бибилиотеки из python).
- [ ] В будущем переписать flet_app.py. Божественный файл, монолит. Исправить.
- [ ] Модульный синглтон config = Config("dev") в app/core/config.py создаётся при импорте,
при этом main.py заново открывает config.json, чтобы узнать MODE.
Логика размазана по двум местам, режим хардкодится на уровне модуля.
- [x] wallhaven_schema заполнить и использовать по назначению: схемы
  `TagInfo`/`WallpaperInfo`/`SearchResponse`/`WallpaperResponse`,
  валидация ответов `/search` и `/w/{id}` с фолбэком на сырые
  данные при ошибке валидации (ключи ответа не меняются).
- [x] Дублирование изменения размера изображения убрано:
  `wallpaper.resize_image()` -- единая реализация (PNG для
  RGBA/LA/P, JPEG q85 иначе), `pick_or_resize` переиспользует
  общие `_open_static`/`_fit`; `flet_app._resize_image` удалён,
  `flet_app` импортирует `resize_image`.
- [x] ZIP-скачивание коллекции больше не собирает архив в памяти:
  `build_zip` пишет zip в любой бинарный поток — desktop стримит
  сразу в выбранный файл (путь спрашивается до скачивания, огрызок
  удаляется при провале), mobile/web получают `BytesIO` под
  `save_file(src_bytes=...)`, ветка по `page.platform` (не
  `sys.platform`); локальные обои упаковываются с диска,
  компрессия не блокирует event loop.
- [ ] Полное чтение файла в байты. fetch_bytes и resolve_bytes загружают весь файл в память. Для одиночных обоев это нормально,
для массового скачивания папки — могут быть утечки памяти.
- [x] Валидация `LOG_LVL`: неизвестное значение откатывается к `INFO`
  с предупреждением, `WARN`/`FATAL` канонизируются, конфиг не
  пересоздаётся и `APIK` не теряется.
- [x] API-ключ больше не попадает в DEBUG-лог: удалён полный дамп
  `config.data` из `main.py`.
- [x] Жизненный цикл `AsyncClient`: клиенты панелей регистрируются
  в `resources` и закрываются через `close_all` на дисконнекте,
  `UpdaterService` закрывается явно.
- [x] CI: джоба `test` — матрица `ubuntu-latest` + `windows-latest`,
  общий suite и native-тесты; `build` и `build-linux` зависят от
  неё, падение тестов блокирует релиз.
- [ ] Добавить настройки масштабирования приложения.

## [0.14.3] - 2026-12-25

### Добавлено

- Схемы ответов Wallhaven API (`wallhaven_schema.py`): `TagInfo`,
  `WallpaperInfo`, `SearchResponse`, `WallpaperResponse`
  (`extra="allow"`, у всех полей есть значения по умолчанию).
  Ответы `/search` и `/w/{id}` валидируются в `wallhaven_api.py`;
  при `ValidationError` пишется warning и берутся сырые данные,
  ключи ответа для UI не изменились.
- Подтверждение включения слайдшоу в настройках коллекции и
  папки (`collection_settings.py`): confirm-диалог перед
  сохранением и SnackBar о конфликте с системной автосменой
  обоев. Выключение сохраняется сразу, без диалога.

### Изменено

- Единая реализация ресайза изображения: `wallpaper.resize_image()`
  (PNG для RGBA/LA/P, JPEG q85 иначе), общие помощники
  `_open_static`/`_fit`; `pick_or_resize` переиспользует их,
  `flet_app._resize_image` удалён.
- `LOG_LVL`: неизвестное значение откатывается к `INFO`
  с предупреждением, `WARN`/`FATAL` и регистр канонизируются;
  конфиг не пересоздаётся и `APIK` не теряется.
  `config.example.json`: пример `LOG_LVL: "INFO"` и пояснение.
- `scripts/build.py`: версия берётся из VCS-метаданных
  (`setuptools_scm`), затем из метаданных пакета, затем из
  `git describe`; устаревший `app/core/_version.py` больше не
  перекрывает новые теги.
- Убраны лишние комментарии и номера строк в логах FilePicker
  (`flet_app.py`, `settings.py`), переформатирована кнопка
  проверки обновлений.

### Исправлено

- `Colors.BLACK54` -> `Colors.BLACK_54` в оверлеях
  (`collections_panel.py`, `middle_panel.py`, `settings.py`).
- Удалён DEBUG-дамп `config.data` из `main.py`: API-ключ больше
  не попадает в лог.

### Тесты

- `resize_image` и отсутствие дубля в `flet_app`,
  валидация и фолбэк схем Wallhaven, подтверждение слайдшоу,
  нормализация `LOG_LVL`, форматеры логов.

## [0.14.2] - 2026-10-18

### Добавлено

- Удаление обоев из открытой коллекции (`collections_panel.py`,
  `flet_app.py`): крестик в углу тайла без confirm; папки
  read-only не трогаются. Множественный выбор: long-press
  включает чекбоксы, из хедера — удаление / скачивание /
  перенос в коллекцию / слайдшоу для выделения; выделение
  сбрасывается после «удалить выбранные» и после открытия
  пикера переноса (после download/move-add сохраняется).
- Галочка на месте «+» на миниатюрах галереи
  (`middle_panel.py`, `favorites.py`): когда обои уже есть
  хоть в одной коллекции, `ADD` меняется на `CHECK_CIRCLE`;
  синхронизация по `TOPIC_FAVORITES`, как у сердечка. Клик
  открывает тот же пикер (`flet_app.py`), где коллекции с
  этими обоями помечаются «✓» и disabled — повторно добавить
  в ту же нельзя (для одиночных обоев; при переносе выделения
  частичное попадание допустимо, снек честно считает
  `Added X/Y`).
- Метод хранилища `FavoritesStore.collections_containing()`
  — список коллекций, где лежат обои (включая Избранное).

### Исправлено

- Ghost-дубли плиток после выхода из коллекции: GridView
  больше не переезжает между родителями — стабильный слот
  «заголовок + сетка» в `CollectionsPanel`, режимы меняют
  только содержимое заголовка и строки сетки.
- Twin-коллекция при двойном тапе Create: busy-guard в
  диалоге создания; второй `pop_dialog` после успешного
  создания закрывает пикер под диалогом, вся выделенная
  пачка обоев уходит в созданную коллекцию.
- Мёртвый HTTP-клиент после режима коллекций: `will_unmount`
  панелей больше не закрывает клиент (закрытие только через
  `close_all` на дисконнекте), иначе галерея, скачивания
  и обои падали с `client has been closed`.
- Тесты: remove-zone/preview, long-press, publish_selected,
  exit_selection, стабильность слота грида, состояние
  галочки (Избранное/пользовательская коллекция),
  `collections_containing`. Итог: `332 passed, 1 skipped`.

## [0.14.1] - 2026-10-16

### Исправлено

- Автоапдейт на Linux умирал до замены (`updater/main.py`,
  `updater.py`): хелпер получал `--log` внутрь read-only
  FUSE-маунта и падал с `PermissionError` в `FileHandler`
  (доказано прогоном на read-only папке) — приложение при
  этом закрывалось, версия не менялась, лога не оставалось.
  Логгер хелпера теперь с фолбэком `requested → temp →
  stderr`, сервис кладет лог рядом с приложением только
  если туда можно писать (`_log_path`).
- Тесты: фолбэк логгера, end-to-end хелпера с незаписываемым
  логом, выбор пути лога. Итог: `310 passed, 1 skipped`.

## [0.14.0] - 2026-10-16

### Добавлено

- Избранное и коллекции (`favorites.py`, `bus.py`, панели
  `collections_panel.py`/`collection_settings.py`): локальный
  `favorites.json` рядом с `config.json` (атомарная запись,
  пересоздание битого, хранятся метаданные — не бинари);
  системное Избранное (неудаляемое, обложка-сердечко,
  плейсхолдер «добавьте обои в избранное»); CRUD коллекций
  с обложками (значок/обои изнутри/последние) и настройками
  слайдшоу; режим коллекций по сердечку в хедере (мидл —
  свернутые плитки + плитка создания, правая — свойства,
  левая — настройки; галерея при возврате не перезагружается).
- `+`/сердечко на миниатюрах галереи (`middle_panel.py`):
  плюс открывает пикер коллекций, сердечко тумблерит
  Избранное в один клик с заливкой состояния; тапы кнопок
  не открывают превью (сапрессия 300мс); состояния синкаются
  по `TOPIC_FAVORITES`.
- Скачивание коллекции целиком (`collection_io.py`): диалог
  с прогрессом, `ZIP file` через `save_file` или `Folder`
  через `get_directory_path`; битые пропускаются с отчетом
  `M/N`, конфликты имен — суффиксы.
- Слайдшоу-движок (`slideshow.py`): тики по интервалу
  (кламп ≥10с), порядок по порядку/случайно, пропуск ошибок
  без смерти цикла, пауза в фулскрине, стоп на смене
  режима/селекта/дисконнекте; папки крутятся тем же движком
  со своими настройками.
- Папки как read-only коллекции: скан `jpg/png/webp/gif`
  с `file:`-id, unlink только отвязывает (файлы целы).
- Бэкенд обоев для Noctalia (`wallpaper.py`): детект сессии
  (бинарь + `/proc`), `wallpaper-set <путь>` без коннектора,
  оригинал без ресайза (`wants_original` — Noctalia сама
  режет и тянет палитру); `gsettings` скипается на Wayland
  без GNOME; новые `fail_message` на бэкендах.
- Похудение Linux-бандла 185М → 108М
  (`ywallhaven-linux.spec`): вырезаны ICU-данные, дубль
  Flet-клиента, `uvloop`; `pyinstaller` перенесен
  в dev-зависимости (CI на обычном `uv sync` — сборке
  нужен сам PyInstaller).
- Шина выросла до 17 топиков: `mode`, `favorites`,
  `collection_select/delete/clear/create/download`,
  `favorite_toggle`, `collection_pick`.
- Тесты: хранилище (14), сетка/настройки (9), миниатюры (4),
  скачивание/движок (13), спек (4), свойства (4). Итог:
  `306 passed, 1 skipped`.

### Изменено

- `MiddlePanel(store=None)` — стор опционален, старые вызовы
  без правок; окно тайлов чистит и карту кнопок.
- `favorites.json` в `.gitignore` рядом с `config.json`.
- Чистка temp-файлов апдейта покрывает и `.AppImage`
  (паттерн `update.*`).

## [0.13.2] - 2026-10-15

### Исправлено

- AppImage снова мгновенно закрывался после `0.13.1`:
  системный `libpangoft2` требовал новый `FcConfigSetDefaultSubstitute`,
  а загрузчик подсовывал ему старый `libfontconfig` из бандла.
  Добивать список исключений спека дальше бессмысленно —
  вместо этого окружение дочернего Flet-клиента чистится
  точечно (`app/interface/client_env.py`: из `LD_LIBRARY_PATH`
  убираются только записи бандла), процесс свои библиотеки
  резолвит как раньше (TLS, Pillow, sqlite не тронуты).
- Патч применяется до `flet.run()` в `app/main.py`
  (клиент спавнится внутри `run` — позже уже поздно),
  только во frozen-сборке, идемпотентно, с гардом
  на отсутствие шва `flet_desktop`.
- Тесты `tests/test_client_env.py` (6): чистка env, скип
  вне frozen, шов против настоящего `flet_desktop`,
  идемпотентность. Итог: `254 passed, 1 skipped`.

## [0.13.1] - 2026-10-15

### Исправлено

- Мгновенное закрытие AppImage после старта
  (`ywallhaven-linux.spec`): PyInstaller стаскивал в `_internal`
  чужой стек GTK/X11, bootloader прописывал на него
  `LD_LIBRARY_PATH`, и внешний Flet-клиент грузил старые
  `libglib`/`libgtk` вместо системных — смерть с `undefined
  symbol: g_once_init_enter_pointer` без своих логов. Введён
  фильтр `GUI_LIB_PREFIXES` (бандл −35МБ); оставлено нужное
  процессу: кодеки картинок, `freetype`/`fontconfig`,
  `ssl`/`crypto`, `sqlite`, `libstdc++`.
- Проверка регрессии: `tests/test_linux_spec.py` сторожит
  список (десктопное дропается, рантаймное хранится).

### Изменено

- Релиз `0.13.0` помечен пре-релизом: сломанный AppImage
  не должен разъезжаться автоапдейтом до выхода `0.13.1`.

## [0.13.0] - 2026-10-15

### Добавлено

- Поиск по цвету из правой панели (`bus.py`, `right_panel.py`,
  `left_panel.py`): кружки цветов кликабельны через новый топик
  `ywallhaven/color` (`{"color": hex}`), левая панель выставляет
  фильтр `colors` и делает `_apply()`; произвольные hex обоев,
  которых нет в пресетах, добавляются динамической опцией
  дропдауна; мусорный hex игнорируется без падения.
- Фасад обоев с бэкендами (`wallpaper.py`): `WindowsBackend`
  (прежний `SystemParametersInfoW`, без смены поведения),
  `LinuxBackend` (рантайм-каскад по `XDG_CURRENT_DESKTOP`:
  `plasma-apply/qdbus -> xfconf-query -> gsettings -> feh/nitrogen`,
  всё через `subprocess` без `shell`, с таймаутом и логом кодов),
  `AndroidBackend`-заглушка до полноценного Android-клиента;
  размер экрана на Linux честно `None` (ветка без ресайза).
- Linux-пайплайн (`ywallhaven-linux.spec` onedir,
  `ywallhaven-updater-linux.spec` onefile, `scripts/build.py`
  `--target win|linux`, `scripts/make_appdir.py` stdlib-only):
  `dist/ywallhaven/` + хелпер рядом → `dist/AppDir/` (`AppRun`,
  `*.desktop`, `icon.png`) → `YWallhaven-<tag>-x86_64.AppImage`
  через `appimagetool`; win-путь не менялся.
- Автоапдейт Linux, уровень full replace (`updater.py`,
  `updater/main.py`): выбор ассета по платформе
  (`YWallhaven-*.AppImage` по префиксу/суффиксу), суффикс
  темп-файла `.AppImage`, таргет замены из `$APPIMAGE` (бинарь
  в сквоше read-only), явная ошибка при незаписываемом пути
  вместо молчаливого провала, posix-рестарт через
  `start_new_session`, `chmod +x` до/после замены.
- Двуязычное тело релиза (`build-release.yml`, джобы
  `build` + `build-linux` + `release`): `EN` первым, `RU` вторым;
  общий `SHA256SUMS.txt` по 5 файлам; проверка `certutil`
  на Windows и `sha256sum -c` на Linux.
- Тесты: пустой поиск (3: фолбэк, сохранение relevance,
  публикация дефолта), цвет (6: топик, нормализация hex,
  кликабельность, приём в левой панели, кастомная опция),
  темы (3: `update()` на смонтированной, deferred без падения,
  `Save` с чипом/ошибкой), обои Linux (9: диспетчер, каскады,
  `_run`), апдейтер Linux (8: ассет, суффикс, старт хелпера,
  `$APPIMAGE`, права, рестарт), AppDir (5), чистка AppImage
  (1). Итог: `245 passed, 1 skipped` (штатный скип `test_version`
  при сгенерированном `_version.py`).

### Исправлено

- Пустой поиск + Apply больше не оставляет пустую галерею
  (`left_panel.py`): `relevance` без запроса фолбэчится
  в `date_added` с синхронизацией дропдауна и чисткой висящего
  `error` — дефолтная лента как при старте (диагноз по живому
  API: `q="" + relevance` отдаёт `data:[]` при `total>0`, что
  `middle_panel` читал как конец ленты с `has_more=False`).
- Темы применяются сразу после Save без перезапуска
  (`themes/__init__.py`, `settings.py`, `flet_app.py`): убран
  гард по приватному `_Control__uid` (в `flet 0.86` его нет —
  `page.update()` тихо скипался), чип темы в хедере запинен
  и обновляется, провал применения даёт красный `SnackBar`
  вместо ложного `Settings saved`.
- Восстановлен `run.py` (шим `from app.main import main`,
  случайно удалён в docs-коммите — win-сборка по спеку
  была сломана на main).
- Убран `creationflags` (win-only) из posix-ветки запуска
  хелпера апдейтера — латентный краш на Linux.

### Изменено

- `wallpaper.is_supported()` теперь платформенный (`win32`
  - Linux → `True`); правая панель и `flet_app` проверяют
  бэкенд сервиса вместо `sys.platform == "win32"`.
- CI: одна джоба → `build` (win) + `build-linux`
  (`ubuntu-22.04`, `libfuse2`, `appimagetool`) + `release`
  (общий `SHA256SUMS.txt`, двуязычный `body`).
- Паттерн чистки темп-файлов апдейта `update.exe` → `update.*`
  (покрывает `.AppImage`).
- Контракт `UpdaterService.find_asset`: win — точное имя,
  остальные — `YWallhaven-*.AppImage`.

## [0.12.0] - 2026-10-03

### Добавлено

- Зум к курсору (`right_panel.py`): `Transform(matrix, origin)`
  вместо `scale` — колесо и pinch целятся в точку указателя,
  кнопки reuse последний якорь (без якоря — центр диапазона
  `1.0–5.0`); сброс чистит `transform` целиком.
- Медленный полл 60с на все виды дауна при пустой сетке
  (`middle_panel.py`): раньше перепроверялся только исчерпанный
  transient, `app_error`/`site_error` (включая WiFi-off) висели
  мёртво до ручного Retry.
- Диагностический `debug("Manual gallery retry pressed")` первой
  строкой `retry_now` — нажатие видно в логе даже при новом провале.
- Ленивый updater-лог (`logger_config.py`): `FileHandler(delay=True)`
  — нет записей, нет файла; чистка нулевых `updater-*.jsonl` при setup.
- Тесты: лог нажатия Retry, полл для `site_error`/`app_error`,
  отсутствие полла на заполненной сетке, якорь колеса/pinch/кнопок,
  отсутствие файла без записей, игнор тихих записей, чистка пустых.
  Итог: `208 passed, 1 skipped`.

### Исправлено

- Ручной Retry из плейсхолдера не давал видимого эффекта:
  добавлен след в логе, сброс `_load_wanted` против дублей очереди,
  автополл покрывает все outage-виды (диагноз по живому логу
  пользователя: нажатия в нём не было — приложение просто закрыли).
- Пустые `updater-*.jsonl` на каждый запуск без активности апдейтера.

### Изменено

- Зум-контейнер работает через матрицу `diagonal3_values(z, z, 1.0)`
  вместо скаляра `scale`; `transform=None` означает `1.0`.
- `retry_now` сбрасывает `_load_wanted` перед планированием `load_more`.

## [0.11.0] - 2026-10-03

### Добавлено

- Зум фото в фуллскрине (`right_panel.py`): колесо мыши `±0.25`
  (`GestureDetector.on_scroll`), pinch-to-zoom бонусом
  (`on_scale_start/update`), кнопки `− / + / Reset` в ряду около `<X>`
  (шаг `0.5`, диапазон `1.0–5.0`); тап по фону при `zoom>1`
  игнорируется (защита от микскликов); сброс зума на навигации
  и закрытии. `InteractiveViewer` не подошёл (нет программного
  управления абсолютным скейлом в `0.86.5`).
- Шина событий `page.pubsub` (`bus.py`, 7 топиков `ywallhaven/*`):
  панели отвязаны друг от друга (`LeftPanel()`/`MiddlePanel()`/
  `SettingsPanel()` без DI-параметров, `RightPanel(on_navigate=...)`);
  подписки в `did_mount`, отписки в `will_unmount`; `on_navigate`
  оставлен прямым колбэком осознанно (pubsub не возвращает результат).
- Окно галереи `TILE_WINDOW=120` (~5 страниц, `middle_panel.py`):
  старые тайлы выкидываются спереди с переиндексацией, рост
  `100МБ → 500МБ+` отрезан; `close_fullscreen` сбрасывает `src` обеих
  картинок (раньше только `visible=False` держал битмапы в кэше).
- Портативный релиз: `scripts/package_release.py` (stdlib only) —
  `dist/ywallhaven/` → `ywallhaven_portable-{tag}.zip` (папка внутри)
  - `SHA256SUMS.txt`; workflow публикует 4 файла
  (`exe`, `updater.exe`, `zip`, `txt`), голые `exe` оставлены ради
  старых updater (ищут ровно `ywallhaven.exe`). Подписи нет
  (сертификата нет).
- Даун-хендлинг Wallhaven: коды `521-524` в `TRANSIENT_STATUSES`,
  `classify_error()` (`site_down/site_error/app_error`),
  плейсхолдер в пустой сетке (`CLOUD_OFF` + код и чья вина + `Retry`),
  красный `SnackBar` один раз, автополл 60с пока пусто, тихое скрытие
  на успехе; `scripts/smoke_wallhaven.py` живой чек без моков.
- Elevated-запуск хелпера обновления на `win32` через `runas`
  (UAC-запрос вместо `WinError 740` из голого `Popen`); отмена UAC →
  `elevation cancelled by the user`.
- Тесты: `test_bus.py` (5), bus-тесты панелей (middle 4, right 8,
  left 4), зум (7), окно галереи (3), упаковка релиза (4), elevation
  (5). Итог: `199 passed, 1 skipped`.

### Исправлено

- `WinError 740` при старте `ywallhaven-updater.exe` из неэлевированного
  приложения (даун/скачивание ни при чём: `verified → launch → 740`).
- `HTTP 521` больше не даёт `critical Internal error` без ретраев
  и молчаливый пустой экран при мёртвом Wallhaven.
- Устаревший ассёрт `scheduled==3` после ввода полла при исчерпании
  ретраев (`3 retry + 1 poll`).

### Изменено

- Конструкторы панелей без перекрёстных ссылок; навигация `←/→`
  осталась единственным прямым колбэком.
- Сетка держит максимум 120 тайлов; старые preview-индексы после
  выгрузки клампятся в диапазон.
- `test_search_retries_429_then_succeeds` восстановлен после
  случайного затирания при вставке новых тестов.

## [0.10.0] - 2026-09-19

### Добавлено

- Кнопка `Set as Wallpaper` рядом с Download в правой панели
  (`wallpaper.py`, `right_panel.py:190`, `flet_app.py:382-424`):
  физический размер монитора через `GetSystemMetrics` (не `page.window`),
  оригинал при совпадении `ratio` (~0.01), иначе ресайз `PIL thumbnail
  LANCZOS` в `JPG`; animated `gif/webp` отклоняются со `SnackBar`;
  единый temp-файл `TEMP/ywallhaven-wallpaper.jpg` (перезапись, чистка
  только в `cleanup()`); на не-`win32` кнопка скрыта полностью.
  Установка через `SystemParametersInfoW(20, 0, path, 0x01|0x02)`.
- TTL кэша деталей обоев `900с` без новых зависимостей
  (`wallhaven_api.py:34,39-40`): `OrderedDict[str,(monotonic,dict)]`,
  `MAX=256`, возврат копией вместо ссылки (фикс алиасинга
  `wallpaper["tags"]`), ленивая чистка протухшего на `hit`/`set`,
  сброс при смене `apik` сохранён.
- Единый retry-helper для `search/get/fetch_bytes`
  (`wallhaven_api.py:66-146`): `Retry-After` (секунды или HTTP-date)
  в приоритете, иначе `0.5*2^attempt+jitter`, cap `8.0с`,
  `MAX_RETRIES=3`; `X-RateLimit-Remaining` в debug-лог.
- Тесты: новый `tests/test_wallpaper.py` (31: гейт платформы, все ветки
  `pick_or_resize`, `write_temp`/`cleanup_temp` на `tmp_path`, моки
  `windll`, все ветки `set_wallpaper_from_url`); добивка TTL
  (протухание, копия-не-алиас, prune на `set`), ретраев `middle_panel`
  (`1/2/4с`, лимит 3, `has_more` жив) и `caplog` T5
  (`tests/test_wallhaven_api.py`, `tests/test_middle_panel.py`,
  `tests/test_themes.py`). Итог: `150 passed, 1 skipped`.

### Исправлено

- Тихие `except Exception: pass` переведены на логирование с сохранением
  fallback (`config.py:54-58`, `flet_app.py:269,520-531`,
  `themes/loader.py:55-91`, `themes/__init__.py:92-97`,
  `right_panel.py:161-163`, `settings.py:232,509`,
  `scripts/build.py:41`): `error` — fallback темы, `warning` — теги/темы,
  `debug` — ресайз/deferred. Осознанно тихо оставлены
  `logger_config.py:165`, `main.py`, `left_panel.py:356`.
- `search_wallpapers` больше не возвращает `[]` на ошибке: non-transient
  (`500/4xx`) сразу `raise`, transient (`429/502/503/504`) — bounded retry;
  `middle_panel.py` различает `[]==конец` vs `[]==ошибка` и не ставит
  `has_more=False` на ошибке; убран парсинг `str(e)` и мёртвый ретрай `500`.
- Два новых `caplog`-теста на `DEBUG` переведены на точечный уровень
  `logger="ywallhaven"` (`test_middle_panel.py`, `test_themes.py`):
  `_build_ui` поднимает уровень логгера до `INFO`, голый `set_level`
  `DEBUG`-записи отфильтровывал.

### Изменено

- Контракт `WallhavenAPI.search`: ошибка больше неотличима от конца выдачи;
  старый тест `500 -> []` заменён на `raises` (`test_wallhaven_api.py:76`).
- `get_wallpaper` возвращает копию (`_copy_details`: верх + копия `tags`)
  и на `hit`, и на `miss` — первый caller больше не держит алиас на кэш.
- `MiddlePanel._is_transient_error` — только `status_code` из
  `TRANSIENT_STATUSES`; ошибка без response даёт `False` (в отличие от
  `WallhavenAPI._is_transient`, где `None -> True`) — зафиксировано тестом.

## [0.9.2] - 2026-09-09

### Исправлено

- Диалог выбора разрешения переведён с ручного барана `page.overlay` на
  управляемый `page.show_dialog()`/`pop_dialog()` с `barrier_color=TRANSPARENT`
  и `on_dismiss` (`right_panel.py`): кнопки Cancel снова работают, закрытие
  по клику вне — через штатный dismiss диалога.
- Диалог обновления показывает конкретную причину отказа запуска хелпера:
  `updater helper unavailable (<причина>)` вместо общего сообщения.

### Добавлено

- Отдельный лог апдейтера `get_updater_logger()` (`logger_config.py`):
  собственный JSONL-файл `updater-YYYY-MM-DD-NN.jsonl`, уровень лога из
  конфига, сообщения продолжают копиться и в основной лог.
- `UpdaterService.last_launch_error` — конкретная причина отказа запуска
  хелпера (не frozen, файл равен текущему exe, helper не найден, файл
  пропал до запуска, `OSError`); подробные debug/info/error логи всего
  пайплайна обновления: скачивание (start/done), проверка sha256,
  запуск helper (`updater.py`, `update_dialog.py`).
- Тесты: `last_launch_error`, запуск helper (мок `Popen`), отдельный
  файл updater-лога (`tests/test_updater.py`).

### Изменено

- `flet` `0.86.4` → `0.86.5` (`pyproject.toml`, `uv.lock`).
- Иконки переехали `assets/` → `docs/assets/` (`flet_app.py`,
  `scripts/build.py`, `ywallhaven.spec`, `.gitignore`).
- README переписан: галерея скриншотов тем, установка, разделы для
  разработчиков, структура конфига; добавлены `docs/` и
  `docs/SHOWING THEMES.md`.

## [0.9.1] - 2026-09-07

### Исправлено

- Диалог выбора разрешения (`right_panel.py:272`): `page.overlay.update()` → `page.update()` для корректного закрытия барабана и диалога по клику вне.

### Изменено

- Версия bump `0.9.0` → `0.9.1` (стабилизация релиза, обновление `changelog`).

## [0.9.0] - 2026-09-07

### Добавлено

- Кэш деталей обоев (LRU, 256) в `WallhavenAPI.get_wallpaper`
  (`wallhaven_api.py`): теги уже открытых обоев рендерятся мгновенно,
  без повторного запроса; transient-retry 429/502/503/504 в запросе
  деталей; кэш сбрасывается при смене API-ключа.
- Предзагрузка следующей страницы галереи (`middle_panel.py`):
  `_prefetch_next_page` тянет страницу в фоне, скролл к низу берёт её
  из кэша; анти-дубль через флаг `_load_wanted` вместо спама retry-тасков.
- Превью в правой панели показывает миниатюру мгновенно через
  `placeholder_src` + `gapless_playback` (`right_panel.py`).
- Тайминги в логи (DEBUG): рендер страницы галереи, сборка UI, рендер
  превью.
- Тесты кэша деталей и пагинационного кэша (`test_wallhaven_api.py`,
  `test_middle_panel.py`).

### Изменено

- Меню выбора разрешения закрывается по клику вне: не-модальный
  `AlertDialog` + прозрачный барьер в `page.overlay` (`right_panel.py`).
- Тайлы галереи широкие (`child_aspect_ratio = 16/9`) вместо квадратных —
  миниатюры 16:9 кропаются меньше, без серых полос снизу.
- Иконки: `scripts/build.py` генерирует `assets/icon.ico` из `icon.png`;
  `ywallhaven.spec` — `icon=` для exe и `.ico` в данных; `page.window.icon`
  ставит иконку окна приложения (`flet_app.py`).
- `assets/icon.ico` добавлен в `.gitignore` (артефакт сборки).

### Исправлено

- Теги долго подгружались или не появлялись при троттлинге Wallhaven —
  кэш деталей и ретраи устраняют повторяющиеся запросы.

## [0.8.9] - 2026-09-06

### Исправлено

- `unknown control: FilePicker` и `TimeoutException FilePicker.save_file` (`flet_app.py:88`, `app/main.py:108`): `FilePicker` в `flet==0.86.4` — `Service`, а не `control`, регистрация через `page._services` (`service.py:16`), `page.overlay.append` даёт `unknown control`. Пикеры больше не в `page.overlay`, регистрация через `_bind_file_pickers` с пиннингом `page._ywallhaven_file_picker/_theme_picker` (2 сильные ссылки против `unregister_services` GC). Откачен `AppView.WEB_BROWSER` → `AppView.FLET_APP` (`app/main.py:108`).

## [0.8.8] - 2026-09-06

### Исправлено

- Роллинг обоев ломался: `middle_panel` `load_more` (`middle_panel.py:110`) `502 Bad Gateway` (`wallhaven_api.py:88`) маскировался как `No more wallpapers found` → `has_more=False` и пустая сетка. `wallhaven_api` теперь пробрасывает `429/502/503/504` как `raise` (warning `Transient`), `middle_panel` ретрай `page.run_task(_retry_with_delay 1.0)` без `has_more=False`.
- Превью миниатюр `middle_panel.py:182` теперь `Image(error_content=Icon(BROKEN_IMAGE))` fallback при `th.wallhaven.cc` `statusCode 0`.

## [0.8.7] - 2026-09-06

### Исправлено

- Скачивание падало `TimeoutException FilePicker(9).save_file` + `Image has no attribute 'LANCZOS'` (`flet_app.py:308`, `136`): `Pillow 11` удалил `Image.LANCZOS` → `Resampling.LANCZOS`, `FilePicker` один на `save_file`+`pick_files` давал таймаут 10с при конкурентном `invokeMethod`. Возвращены 2 `FilePicker` (`file_picker` для `save_file`, `theme_picker` для `pick_files`), оба `page.overlay.append` до `page.add` (как до `0.8.4` когда `save` работал), без `unknown control`.

## [0.8.6] - 2026-09-06

### Исправлено

- Улучшена логируемость `FilePicker` и отлов `unknown control: FilePicker` там, где он используется (по запросу): `flet_app.py:241` создание `FilePicker()` + `page.overlay.append` с логом `flet_version`/`overlay before/after`/`uid` и `exc_info`, `flet_app.py:220` `on_page_error` с проверкой `FilePicker`/`unknown control` и логом `overlay`+`exc_info`, `flet_app.py:304` `save_file` и `settings.py:237` `pick_files` с логом `overlay`/`web` и `exc_info` до/после вызова.

## [0.8.5] - 2026-09-06

### Исправлено

- `themes` не создавалась во frozen-сборке (`loader.py:_theme_dir`): приоритет `cwd → MEIPASS → exe.parent` ставил `_MEIPASS/themes` (вшит, всегда существует) впереди `exe.parent/themes`, импорты писались в temp extraction и терялись. Приоритет изменён `exe.parent → cwd → repo → MEIPASS`, добавлен `_seed_examples` копирование `README/.example` в пустую папку, лог `Themes dir`.
- Автоочистка повреждённого кэша Flet клиента (`flet_app.py:_log_flet_client_diagnostics` → автоочистка A): при пустой папке или отсутствии `*.exe`/`flet*` внутри `~/.flet/client/flet-desktop-*-0.86.4` кэш удаляется и перекачивается, иначе только лог (без удаления здорового 30МБ).

## [0.8.4] - 2026-09-06

### Исправлено

- `unknown control: FilePicker` поверх левой панели (`settings.py:64`, `flet_app.py:192`): `SettingsPanel` держал отдельный `_theme_picker` с `did_mount` → `page.overlay.append` после `page.add`, клиент получал 2 `FilePicker` сервиса (`FilePicker(9)` + `10`) → `unknown control`. Оставлен **один** `FilePicker` (`file_picker`) для `save_file` и `pick_files`, `SettingsPanel(theme_picker=file_picker)`, `did_mount`/`will_unmount` удалены, убран `import shutil`.

## [0.8.3] - 2026-09-06

### Исправлено

- Апдейтер `WinError 5 Отказано в доступе` при `os.replace` в `C:\Programs\...` (`updater/main.py:155`, `ywallhaven-updater.spec`): `C:\Programs` требует UAC, helper запускался без повышения. Добавлен retry 3× с `chmod 777` + `sleep 0.7` + лог `exists/writable/stat` до `replace`, и `uac_admin=True` в `ywallhaven-updater.spec` (манифест `requireAdministrator`).

## [0.8.2] - 2026-09-06

### Исправлено

- `unknown control: FilePicker` на левой панели (`settings.py:64`, `flet_app.py:192`): `SettingsPanel` создавал `_theme_picker = FilePicker()` и добавлял в `page.overlay` в `did_mount()` (после `page.add`), клиент Flutter не знал сервис. Перенесён в `flet_app._build_ui` — `theme_picker = FilePicker(); page.overlay.append(theme_picker)` до `page.add`, `SettingsPanel(theme_picker=theme_picker)`.

### Изменено

- `themes` примеры сделаны неактивными: `example_ocean.json` → `example_ocean.json.example`, `example_light_paper.json` → `example_light_paper.json.example`; `loader` `glob("*.json")` их не грузит → `Dropdown` только 9 builtin без мусора. `themes/README.md` — подсказка переименовать `*.example` → `*.json`.
- `ywallhaven.spec` — `datas=[('assets/icon.png','assets'),('themes','themes')]` чтобы `README.md` + `.example` попадали в `dist`/`_MEI*`.
- `.gitignore` — `!themes/*.example` вместо `!themes/example_*.json`.

## [0.8.1] - 2026-09-06

### Исправлено

- `FilePicker.__init__() got an unexpected keyword argument 'on_result'` (`app/interface/components/settings.py:64`): `FilePicker` в `flet==0.86.4` не принимает `on_result` в конструкторе, `pick_files` теперь `async` возвращает `list[FilePickerFile]`. Заменено на `FilePicker()` + `await picker.pick_files()` в `SettingsPanel._on_import_theme`/`_handle_theme_files`.
- Апдейтер падал с `Source file missing: ...ywallhaven-0.8.0-update.exe` (`updater/main.py:139`): `main.py:cleanup` (`_cleanup_update_files`) удалял свежий `*update.exe` сразу после `Popen` helper, до проверки `is_file` в хелпере (гонка 0.6с). Добавлен пропуск файлов новее 10 минут + лог `src exists/size` перед `Popen` в `UpdaterService.launch_updater` и листинг `parent.glob` в хелпере.
- Тест `test_main.py::test_cleanup_update_files_removes_leftovers` обновлён: `os.utime` на 700с назад для проверки удаления.

## [0.8.0] - 2026-09-06

### Добавлено

- Система заготовленных тем: 9 builtin — `dark_default`, `light_default`, `midnight`, `forest`, `ocean`, `sunset`, `arctic`, `kanagawa_wave` (dark), `kanagawa_lotus` (light) из `rebelot/kanagawa.nvim` (`lua/kanagawa/colors.lua`, `themes.lua`).
- Система пользовательских тем: `themes/*.json` гибрид `seed` + `colors` (до 40 ключей `ColorScheme` в snake_case, валидация hex), примеры `themes/example_ocean.json`, `themes/example_light_paper.json`, дока `themes/README.md`.
- Модуль `app/interface/themes` (`schema.py`, `builtin.py`, `loader.py`, `__init__.py`): реестр `list_themes`/`get_theme`/`apply_theme`/`reload_user_themes`, `ThemeDefinition.to_flet_theme()` (`Theme(color_scheme_seed)` / `Theme(color_scheme=ColorScheme)`).
- Импорт тем через UI: `SettingsPanel` — кнопка `Import` + `FilePicker` (валидация `ThemeDefinition`, копирование в `themes/<id>.json`, `SnackBar`, обновление `Dropdown`).
- Документация тем в `README.md` (секция 🎨 Темы) и `config.example.json` (`THEME: dark_default` + список 9 + legacy note).
- Тесты `tests/test_themes.py` (14): builtin valid, Kanagawa wave/dark lotus/light, hex/id/color валидация, `to_flet_theme` seed/hybrid/auto, loader ignore/duplicate, registry legacy, `apply_theme` mode.

### Изменено

- `ConfigSchema.THEME` default `dark` → `dark_default` (`app/schemas/config_schema.py:22`); миграция `dark/light` → `dark_default/light_default` в `app/core/config.py:40` и `update()`.
- `flet_app.py` — применение темы через `apply_theme(page, THEME)` + `page.theme`/`dark_theme` + `theme_mode`, header → `SurfaceContainer` Card (16, чип темы, `Divider`), обёртки панелей `Border OUTLINE_VARIANT`, `middle` `SURFACE_CONTAINER_LOW`, responsive `on_resized` (`<900:2/<1200:3/else 4`).
- `left_panel.py` / `right_panel.py` / `middle_panel.py` — `DEEP_PURPLE_500/GREY_500` → `SURFACE_CONTAINER*` токены, секции `Icon PRIMARY + Divider`, `TextField filled`, `FilledButton 48`, тайлы `borderRadius 12 + чип resolution`, empty state с иконкой.
- `settings.py` — `Dropdown` теперь все темы (builtin+user, sorted), `Import` рядом с темой, `_sync_from_config` → `reload_user_themes`.
- `.gitignore` — `themes/user_*.json`, `custom_*.json` игнор, `!example_*.json`.

### Исправлено

- `ThemeDefinition` лимит `colors` 20→40, `surface_variant` удалён (нет в Flet 0.86 `ColorScheme`), `sorted(glob)` для детерминизма, `FilePickerResultEvent` импорт.
- `loader._candidate_theme_dirs` порядок `cwd` > `repo` > `MEIPASS` > `exe` для tmp_path в тестах.

## [0.7.3] - 2026-08-14

### Исправлено

- Автообновление падало при скачивании: HTTP-клиент `UpdaterService`
  закрывался сразу после проверки релизов (`finally` в
  `check_and_offer`), а диалог получал уже закрытый клиент —
  «Cannot send a request, as the client has been closed». Клиент
  теперь живёт, пока открыт диалог, и закрывается при его закрытии
  или после запуска апдейтера.

### Добавлено

- Регрессионные тесты `tests/test_update_flow.py`: клиент остаётся
  открытым при предложении релиза, закрывается при ошибке/пустом
  ответе проверки, при закрытии диалога и перед `window.destroy()`.

## [0.7.2] - 2026-08-14

### Исправлено

- Поле API-ключа убрано из левой панели — ключ вводится только
  в настройках, фильтры и поиск берут его из `config.json`.
- NSFW/Sketchy разблокируются сразу после ввода ключа в настройках,
  без перезапуска приложения.
- Теги у NSFW-обоев — API-ключ теперь передаётся и в запрос деталей,
  и в запрос тегов.
- `NameError: name 'sys' is not defined` в `UpdaterService.launch_updater`
  (модуль не импортировал `sys`).
- Битый `config.json` (невалидный JSON) валил приложение при старте —
  чтение MODE/LOG_LVL выполнялось вне обработки ошибок; теперь битый
  файл пересоздаётся как задокументировано.

### Добавлено

- Покрытие тестами: до 61 теста (60 passed + 1 skipped). Новые наборы:
  `error_handling` (guard, хуки), форматтеры логов, реестр ресурсов,
  `main` (cleanup/ротация лога), фильтры левой панели (purity без
  ключа и с ключом), edge-кейсы апдейтера и конфига. Итог покрытия:
  `config.py` 100%, `updater.py` 82%, `wallhaven_api.py` 97%,
  `error_handling.py` 98%, суммарно по `app/` 51% (UI-слой по природе
  не покрыт).

## [0.7.1] - 2026-08-14

### Исправлено

- Сохранение настроек падало с `'Config' object has no attribute
  'update'` — метод `Config.update` был объявлен на уровне модуля,
  а не внутри класса.
- Автообновление: 404 от GitHub API — лишний слэш в URL
  (`/releases/?per_page=10`), релизы теперь запрашиваются без него.
- Автообновление: `UpdaterError` вместо вводящего в заблуждение
  «everything up to date» при сетевых ошибках.
- `cleanup()`: HTTP-клиенты закрываются через `page.on_disconnect`
  в живом цикле — «Event loop is closed» больше не возникает.

### Добавлено

- Расширенное логирование: диагностический INFO-блок при старте
  (версия, Python, платформа, пути, пид), глобальный перехват
  исключений (`sys.excepthook`, потоки, asyncio) и UI-обработчиков
  с полным traceback.
- Логи действий: сохранение настроек с диффом изменённых полей,
  проверки обновлений, скачивания, полноэкранный просмотр,
  тайминги запросов Wallhaven API (ms, размер ответа).
- JSON-записи логов дополнены полной датой, `pid` и версией
  приложения.
- API-ключ больше не попадает в логи (маскируется).
- Регрессионные тесты `tests/test_config.py` (метод `update`
  внутри класса + персист в файл).

## [0.7.0] - 2026-08-14

### Добавлено

- Полноценная панель настроек: тема, API-ключ, мода, уровень лога,
  порт, флаги обновлений — сохранение в `config.json`.
- Переключатель темы оформления (тёмная/светлая), поле `THEME`
  в конфиге.
- Дозагрузка размеров для обоев без `dimension_x/y` при выборе
  разрешения.
- SnackBar-уведомления о статусе скачивания и проверки обновлений.
- Реальная логика в `cleanup()`: чистка temp-файлов апдейта
  и ротация `ywallhaven_updater.log`.
- Тесты `tests/test_wallhaven_api.py` (моки httpx).
- Метод `Config.update()` для персиста настроек из панели.

### Изменено

- Фон полноэкранного просмотра использует тот же источник, что
  и основной слой, — слои не рассинхронизируются.
- Уведомления показываются через `page.show_dialog()` (SnackBar
  в Flet 0.86).

### Исправлено

- Фуллскрин: дублирующее превью в углу экрана.
- Не все обои показывали выбор разрешения при отсутствии
  `dimension_x/y` в ответе поиска.
- Ненадёжные уведомления об успехе/неуспехе скачивания.
- Мелкий нечитаемый диалог «Up to date» при проверке обновлений.

## [0.6.1] - 2026-08-13

### Исправлено

- `TypeError: check_and_offer()` — падение при стартовой проверке
  обновлений (`flet_app.py`, `settings.py`).
- Иконка приложения не попадала в exe (`datas` в `ywallhaven.spec`).
- `build-release.yml` — явные права `contents: write` для
  `GITHUB_TOKEN` (создание релиза падало с 403).

## [0.6.0] - 2026-08-13

### Добавлено

- Автообновление с GitHub Releases: `UpdaterService`, диалог с прогрессом
  и проверкой SHA-256, helper `ywallhaven-updater.exe`.
- Динамическая версия из git-тегов через `hatch-vcs`.
- `scripts/build.py` — сборка `ywallhaven.exe` и `ywallhaven-updater.exe`.
- Тесты `tests/test_updater.py` (версии, пре-релизы, целостность, апдейт).
- Поля конфига `CHECK_UPDATES` и `CHECK_PRERELEASES`.
- Кнопка «Check for updates» и версия приложения в настройках.
- Тихая проверка обновлений при старте.
- CI-сборка на GitHub Actions с авто-релизом по тегу (суффикс
  `-rc`/`-beta`/`-alpha` → pre-release).

### Изменено

- `.gitignore` — spec-файлы версионируются.
- README.md — инструкция по сборке и автообновлению.

## [0.5.0] - 2026-08-07

### Добавлено

- Выбор разрешения при скачивании (диалог: оригинал + подходящие пресеты).
- Кнопка скачивания в правой панели с выбором разрешения.
- Подгрузка тегов отдельным запросом к Wallhaven API — теги видны в правой панели.

### Изменено

- Скачивание по двойному клику переведено на единый механизм с выбором разрешения.
- Список свойств в правой панели вынесен в прокручиваемый вид — кнопка Download всегда в зоне видимости.
- Кнопки переключения и закрытия полноэкранного просмотра перенесены под изображение по центру.
- Фильтр relevance применяется только при наличии поискового запроса; блок сортировки по релевантности скрыт, пока фильтр не выбран.

### Исправлено

- `NameError`, из-за которого при каждом переподключении сессии `flet_main` запускался заново.
- `AttributeError: TextField.error_text` при вводе запроса — атрибут переименован в `error` для Flet 0.86.4.
- Ссылки `page`/`short` в правой панели.
- Размер кнопки загрузки в диалоге.

## [0.4.0] - 2026-08-05

### Добавлено

- Поле ввода API-ключа Wallhaven в `left_panel.py`.
- Фильтры поиска в `left_panel.py`.
- Полноценный поиск по Wallhaven API из левой панели.
- Кнопка скачивания изображения.
- Скачивание по двойному клику на превью.
- Новые теги для поиска в `wallhaven_api.py`.

### Изменено

- Переработан метод поиска в `wallhaven_api.py`.
- Доработана логика связи панелей в `flet_app.py`.

### Исправлено

- Ошибки отображения результатов поиска в `middle_panel.py`.

## [0.3.0] - 2026-08-05

### Добавлено

- Просмотр превью изображения и его свойств в `right_panel.py`.
- Полноразмерный просмотр по клику на превью.
- `app_mode` в конфиге — управление выводом консоли в prod-режиме.

### Изменено

- Все комментарии в коде переведены на английский язык, добавлены новые.
- `config.py`, `logger.py`, `logger_config.py` доработаны под поддержку `app_mode`.

### Исправлено

- Ошибка консоли в режиме `AppView.FLET_APP` (`main.py`).
- Ошибка прокрутки (scroll) в интерфейсе.

## [0.2.0] - 2026-08-04

### Добавлено

- `run.py` для запуска и сборки приложения под Win11.
- Асинхронные методы — приложение переведено на асинхронный режим.
- `wallhaven_api.py` — сервис для работы с Wallhaven API.
- `middle_panel.py`, реализован на уровне MVP.
- Заготовка `app_mode`.
- Схема и класс-менеджер конфигурации (`config_schema.py`).
- Пример файла конфигурации `config.example.json`.
- Автосоздание конфиг-файла при его отсутствии.
- Автоматическая подстановка значений конфига в приложение.
- Заглушки правой и левой панелей интерфейса.

### Изменено

- `ConfigSchema.py` переименован в `config_schema.py`.
- `app/__init__.py` перенесён в `app/schemas/wallhaven_schema.py`.
- Обновлена структура пакета `app/schemas`.

## [0.1.0] - 2026-08-01

### Добавлено

- Инициализирована основная структура проекта.
- Модуль логирования (`logger.py`, `logger_config.py`).
- Класс конфигурации (`config.py`), схема `ConfigSchema.py`.
- Базовые пакеты `app/core`, `app/schemas`.
- `.python-version`.
- `pyproject.toml` и `uv.lock` — переход на менеджер пакетов `uv`.

### Изменено

- `.gitignore` дополнен новыми правилами.

## [0.0.0] - 2026-07-30

### Добавлено

- Инициализация репозитория.
- Лицензия MIT (`LICENSE`).
- `.gitignore`.
- Черновой `README.md`.

[Released]: https://github.com/Sh1yden/ywallhaven/compare/v0.14.3...HEAD
[0.14.3]: https://github.com/Sh1yden/ywallhaven/compare/v0.14.2...v0.14.3
[0.14.2]: https://github.com/Sh1yden/ywallhaven/compare/v0.14.1...v0.14.2
[0.14.1]: https://github.com/Sh1yden/ywallhaven/compare/v0.14.0...v0.14.1
[0.14.0]: https://github.com/Sh1yden/ywallhaven/compare/v0.13.2...v0.14.0
[0.13.2]: https://github.com/Sh1yden/ywallhaven/compare/v0.13.1...v0.13.2
[0.13.1]: https://github.com/Sh1yden/ywallhaven/compare/v0.13.0...v0.13.1
[0.13.0]: https://github.com/Sh1yden/ywallhaven/compare/v0.12.0...v0.13.0
[0.12.0]: https://github.com/Sh1yden/ywallhaven/compare/v0.11.0...v0.12.0
[0.11.0]: https://github.com/Sh1yden/ywallhaven/compare/v0.10.0...v0.11.0
[0.10.0]: https://github.com/Sh1yden/ywallhaven/compare/v0.9.2...v0.10.0
[0.9.2]: https://github.com/Sh1yden/ywallhaven/compare/v0.9.1...v0.9.2
[0.9.1]: https://github.com/Sh1yden/ywallhaven/compare/v0.9.0...v0.9.1
[0.9.0]: https://github.com/Sh1yden/ywallhaven/compare/v0.8.9...v0.9.0
[0.8.9]: https://github.com/Sh1yden/ywallhaven/compare/v0.8.8...v0.8.9
[0.8.8]: https://github.com/Sh1yden/ywallhaven/compare/v0.8.7...v0.8.8
[0.8.7]: https://github.com/Sh1yden/ywallhaven/compare/v0.8.6...v0.8.7
[0.8.6]: https://github.com/Sh1yden/ywallhaven/compare/v0.8.5...v0.8.6
[0.8.5]: https://github.com/Sh1yden/ywallhaven/compare/v0.8.4...v0.8.5
[0.8.4]: https://github.com/Sh1yden/ywallhaven/compare/v0.8.3...v0.8.4
[0.8.3]: https://github.com/Sh1yden/ywallhaven/compare/v0.8.2...v0.8.3
[0.8.2]: https://github.com/Sh1yden/ywallhaven/compare/v0.8.1...v0.8.2
[0.8.1]: https://github.com/Sh1yden/ywallhaven/compare/v0.8.0...v0.8.1
[0.8.0]: https://github.com/Sh1yden/ywallhaven/compare/v0.7.3...v0.8.0
[0.7.3]: https://github.com/Sh1yden/ywallhaven/compare/v0.7.2...v0.7.3
[0.7.2]: https://github.com/Sh1yden/ywallhaven/compare/v0.7.1...v0.7.2
[0.7.1]: https://github.com/Sh1yden/ywallhaven/compare/v0.7.0...v0.7.1
[0.7.0]: https://github.com/Sh1yden/ywallhaven/compare/v0.6.1...v0.7.0
[0.6.1]: https://github.com/Sh1yden/ywallhaven/compare/v0.6.0...v0.6.1
[0.6.0]: https://github.com/Sh1yden/ywallhaven/compare/v0.5.0...v0.6.0
[0.5.0]: https://github.com/Sh1yden/ywallhaven/compare/v0.4.0...v0.5.0
[0.4.0]: https://github.com/Sh1yden/ywallhaven/compare/v0.3.0...v0.4.0
[0.3.0]: https://github.com/Sh1yden/ywallhaven/compare/v0.2.0...v0.3.0
[0.2.0]: https://github.com/Sh1yden/ywallhaven/compare/v0.1.0...v0.2.0
[0.1.0]: https://github.com/Sh1yden/ywallhaven/compare/v0.0.0...v0.1.0
[0.0.0]: https://github.com/Sh1yden/ywallhaven/releases/tag/v0.0.0
