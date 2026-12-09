from manim import Scene, Create, FadeIn, FadeOut, LEFT, RIGHT, UP, DOWN, VGroup, WHITE

from arena_style import (
    make_vertex, make_edge, make_loop, caption, label,
    highlight, dim, C_PLAYER0, C_PLAYER1, C_TARGET, GREY,
)


class ZielonkaScene(Scene):
    """Рекурсивный алгоритм Зелонки на 4-вершинной арене из конспекта.

    v1 (игрок 0, p=2), v2 (игрок 1, p=1), v3 (игрок 0, p=0), v4 (игрок 1, p=3).
    Рёбра: v1->v2,v3; v2->v1,v4; v3->v3,v1; v4->v2,v3.
    Итог: W0={v1,v3}, W1={v2,v4}.
    """

    def construct(self):
        title = label("Рекурсивный алгоритм Зелонки", font_size=44)
        title.to_edge(UP, buff=1.0)
        self.play(FadeIn(title))

        # Кадр 1: арена
        v1 = make_vertex("v1", 2, 0, LEFT * 2.2 + UP * 1.2)
        v2 = make_vertex("v2", 1, 1, RIGHT * 2.2 + UP * 1.2)
        v3 = make_vertex("v3", 0, 0, LEFT * 2.2 + DOWN * 1.2, label_dir=DOWN)
        v4 = make_vertex("v4", 3, 1, RIGHT * 2.2 + DOWN * 1.2, label_dir=DOWN)
        vertices = VGroup(v1, v2, v3, v4)

        edges = VGroup(
            make_edge(v1, v2),
            make_edge(v1, v3),
            make_edge(v2, v1, curved=0.6),
            make_edge(v2, v4),
            make_loop(v3),
            make_edge(v3, v1, curved=0.6),
            make_edge(v4, v2),
            make_edge(v4, v3),
        )

        self.play(Create(vertices), run_time=1.5)
        self.play(Create(edges), run_time=1.5)
        cap = caption("Арена: круги — игрок 0, квадраты — игрок 1; над вершиной — приоритет")
        self.play(FadeIn(cap))
        self.wait(1.5)
        self.play(FadeOut(cap))

        # Кадр 2: максимальный приоритет
        cap = caption("Шаг 1: максимальный приоритет d=3 нечётен, i=1; U={v4}")
        self.play(FadeIn(cap))
        self.play(highlight(v4, C_TARGET).animate, run_time=1.0)
        self.wait(2.0)
        self.play(FadeOut(cap))

        # Кадр 3: аттрактор игрока 1
        cap = caption("Шаг 2: A = Attr_1({v4}); вершина v2 входит, так как у игрока 1 есть ход v2->v4")
        self.play(FadeIn(cap))
        self.play(highlight(v2, C_PLAYER1).animate, run_time=1.0)
        self.play(highlight(v4, C_PLAYER1).animate, run_time=0.8)
        self.wait(2.0)
        self.play(FadeOut(cap))

        # Кадр 4: подигра
        cap = caption("Шаг 3: удаляем A; подигра на {v1, v3}: выигрывает игрок 0")
        self.play(FadeIn(cap))
        self.play(dim(v2).animate, dim(v4).animate, run_time=1.0)
        self.play(highlight(v1, C_PLAYER0).animate, highlight(v3, C_PLAYER0).animate, run_time=1.0)
        self.wait(2.0)
        self.play(FadeOut(cap))

        # Кадр 5: аттрактор игрока 0 в полной арене
        cap = caption("Шаг 4: возвращаемся к полной арене; B = Attr_0({v1, v3}) = {v1, v3}")
        self.play(FadeIn(cap))
        self.wait(2.0)
        self.play(FadeOut(cap))

        # Кадр 6: остаток
        cap = caption("Шаг 5: остаток {v2, v4} решает игрок 1: максимальный приоритет 3 нечётен")
        self.play(FadeIn(cap))
        self.play(
            highlight(v2, C_PLAYER1).animate,
            highlight(v4, C_PLAYER1).animate,
            run_time=1.0,
        )
        self.wait(2.0)
        self.play(FadeOut(cap))

        # Кадр 7: итог
        cap = caption("Итог: W0 = {v1, v3} (зелёные), W1 = {v2, v4} (оранжевые)")
        self.play(FadeIn(cap))
        self.wait(3.5)
        self.play(FadeOut(cap), FadeOut(title))
