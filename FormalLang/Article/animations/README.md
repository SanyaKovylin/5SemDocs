# Анимации алгоритмов игр чётности

Анимированные объяснения двух алгоритмов решения игр чётности: рекурсивный алгоритм Зелонки и алгоритм малых прогресс-меров, а также слайд-дек второй части курса (прогресс-меры + автоматная теория). Визуальная конвенция и примеры совпадают с конспектами в `Article/src/`.

## Установка

```bash
python3 -m venv Article/animations/.venv
Article/animations/.venv/bin/pip install manim manim-slides
```

Проверенные версии: **Manim Community 0.22.1**, **manim-slides 5.7.1** (Python 3.14).

## Рендер

Все команды выполняются из каталога `Article/animations/`:

```bash
cd Article/animations
.venv/bin/manim -pqh zielonka_scene.py ZielonkaScene
.venv/bin/manim -pqh progress_measures_scene.py ProgressMeasuresScene
.venv/bin/manim-slides render -- -qh part2_scene.py ParityGamesPart2
```

Результаты (MP4) появляются в `Article/animations/media/videos/<имя_файла>/1080p60/`.

Дек `ParityGamesPart2` (20 слайдов-битов) собирается через `manim-slides` —
каждый вызов `next_slide()` в сцене становится отдельным слайдом. Готовый
плеер и разбивка на слайды:

```bash
.venv/bin/manim-slides present slides/ParityGamesPart2.json
```

Дополнительная проверка вёрстки (нужен репозиторий с `layout_audit.py`):

```bash
LAYOUT_AUDIT=1 .venv/bin/manim-slides render -- -ql --disable_caching part2_scene.py ParityGamesPart2
```

## Контрольные кадры

Итоговые кадры обоих видео для сверки с конспектами сохранены в `Article/animations/keyframes/`:

- `zielonka_final.png` — разбиение $W_0=\{v_1,v_3\}$ (зелёные), $W_1=\{v_2,v_4\}$ (оранжевые);
- `pm_final.png` — $\mu(a)=0$, $\mu(b)=\top$, $W_0=\{a\}$, $W_1=\{b\}$.

Извлечь кадры заново можно через ffmpeg:

```bash
ffmpeg -y -sseof -0.5 -i media/videos/zielonka_scene/1080p60/ZielonkaScene.mp4 -frames:v 1 keyframes/zielonka_final.png
ffmpeg -y -sseof -0.5 -i media/videos/progress_measures_scene/1080p60/ProgressMeasuresScene.mp4 -frames:v 1 keyframes/pm_final.png
```

## Файлы

- `arena_style.py` — общий стиль: вершины игроков 0/1, метки приоритетов, цветовая подсветка, русские подписи.
- `zielonka_scene.py` — анимация рекурсивного алгоритма Зелонки.
- `progress_measures_scene.py` — анимация малых прогресс-меров.
- `part2_scene.py` — слайд-дек второй части (`ParityGamesPart2`, 20 битов): малые прогресс-меры Джурджиньского, Lift, корректность, сложность, ω-автоматы, детерминизация Сафры, автоматы на деревьях, μ-исчисление и теорема Рабина.
- `storyboard.md` — раскадровка обоих видео (содержание и тайминг кадров).
