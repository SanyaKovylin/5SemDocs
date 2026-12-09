# Проект `Article`: игры чётности

Красивая и предсказуемая структура проекта:

```text
Article/
├── README.md
├── Makefile
├── .gitignore
├── plan.md
├── src/
│   ├── parity_games_brief.tex
│   └── parity_games_detailed.tex
├── build/
│   ├── parity_games_brief.pdf
│   ├── parity_games_detailed.pdf
│   ├── *.aux, *.out, *.toc
│   └── logs/
└── sources/
    ├── automata-toolbox.pdf
    ├── zielonka1998.pdf
    ├── jurdzinski_lacic_succinct_pm.pdf
    ├── alg_course_08_parity_games_slides/
    │   ├── index.html, viewer.js, manifest.json
    │   ├── <имя_слайда>/image.svg
    │   ├── steps.md
    │   └── steps.txt
    └── _raw/
```

## Назначение папок

- `src/` --- исходные TeX-файлы на русском языке.
- `plan.md` --- план содержания обеих тем с привязкой разделов к источникам и версиям конспекта.
- `build/` --- готовые PDF и служебные файлы компиляции.
- `build/logs/` --- архив старых журналов компиляции.
- `sources/` --- исходные статьи и учебные материалы.
- `sources/alg_course_08_parity_games_slides/` --- полная локальная копия слайдов лекции~8 (MIM UW) и перечень всех 182 состояний шагов (`steps.md`, `steps.txt`). Для просмотра нужно запустить в этом каталоге локальный сервер, например `python3 -m http.server 8000`, и открыть `http://localhost:8000/?step=1`.
- `sources/_raw/` --- технические копии и промежуточные текстовые выгрузки.

## Сборка

Из корня проекта:

```bash
make -C Article all
```

Отдельно можно собрать только краткую или только подробную версию:

```bash
make -C Article brief
make -C Article detailed
```

Результаты появляются в `build/`:

- `build/parity_games_brief.pdf`;
- `build/parity_games_detailed.pdf`.

## Полезные команды

```bash
make -C Article clean   # удалить служебные файлы, оставив PDF
make -C Article tree    # показать структуру проекта
```
