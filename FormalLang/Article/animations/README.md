# Анимации алгоритмов игр чётности

Анимированные объяснения двух алгоритмов решения игр чётности: рекурсивный алгоритм Зелонки и алгоритм малых прогресс-меров. Визуальная конвенция и примеры совпадают с конспектами в `Article/src/`.

## Установка

```bash
python3 -m venv Article/animations/.venv
Article/animations/.venv/bin/pip install manim
```

Проверенная версия: **Manim Community 0.22.1** (Python 3.14).

## Рендер

Все команды выполняются из каталога `Article/animations/`:

```bash
cd Article/animations
.venv/bin/manim -pqh zielonka_scene.py ZielonkaScene
.venv/bin/manim -pqh progress_measures_scene.py ProgressMeasuresScene
```

Результаты (MP4) появляются в `Article/animations/media/videos/<имя_файла>/1080p60/`.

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
- `storyboard.md` — раскадровка обоих видео (содержание и тайминг кадров).
