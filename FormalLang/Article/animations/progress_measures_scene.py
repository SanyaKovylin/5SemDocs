from manim import (
    Scene, Create, FadeIn, FadeOut, Transform, LEFT, RIGHT, UP, DOWN,
    VGroup, WHITE,
)

from arena_style import (
    make_vertex, make_edge, make_loop, caption, label,
    highlight, C_PLAYER0, C_PLAYER1, C_TARGET,
)


def mu_table(rows):
    """Таблица значений меры: список строк текста."""
    lines = [label(r, font_size=30) for r in rows]
    group = VGroup(*lines).arrange(DOWN, aligned_edge=LEFT, buff=0.25)
    group.to_corner(DOWN + LEFT, buff=0.8)
    return group


class ProgressMeasuresScene(Scene):
    """Алгоритм малых прогресс-меров на 2-вершинной арене из конспекта.

    a (игрок 0, p=2, петля), b (игрок 1, p=1), ребро b->a.
    Единственный нечётный приоритет 1; M = {0, 1, top}.
    Итог без петли у b: mu(a)=0, mu(b)=1, обе вершины в W0.
    Вариант с петлёй b->b: mu(b)=top, вершина b в W1.
    """

    def construct(self):
        title = label("Алгоритм малых прогресс-меров", font_size=44)
        title.to_edge(UP, buff=1.0)
        self.play(FadeIn(title))

        # Кадр 1: арена и таблица
        a = make_vertex("a", 2, 0, LEFT * 1.6 + UP * 0.5)
        b = make_vertex("b", 1, 1, RIGHT * 1.6 + UP * 0.5)
        loop_a = make_loop(a)
        edge_ba = make_edge(b, a)

        self.play(Create(VGroup(a, b)), run_time=1.0)
        self.play(Create(VGroup(loop_a, edge_ba)), run_time=1.0)
        table0 = mu_table(["шаг 0:", "μ(a) = 0", "μ(b) = 0"])
        self.play(FadeIn(table0))
        cap = caption("Арена: петля у a (чётный приоритет 2), ребро b->a (приоритет 1); M = {0, 1, ⊤}")
        self.play(FadeIn(cap))
        self.wait(2.5)
        self.play(FadeOut(cap))

        # Кадр 2: условие прогресса
        cap = caption("Условие прогресса: для нечётного b требуется μ(b) > μ(a)")
        cond = label("μ(b) >₁ μ(a)", font_size=34, color=C_TARGET)
        cond.next_to(edge_ba, DOWN, buff=0.4)
        self.play(FadeIn(cap), FadeIn(cond))
        self.wait(2.5)
        self.play(FadeOut(cap), FadeOut(cond))

        # Кадр 3: подъём
        cap = caption("Подъём: минимальное значение с μ(b) > 0 — это 1")
        table1 = mu_table(["шаг 1:", "μ(a) = 0", "μ(b) = 1"])
        self.play(FadeIn(cap))
        self.play(Transform(table0, table1), run_time=1.2)
        self.play(highlight(b, C_TARGET).animate, run_time=0.8)
        self.wait(2.0)
        self.play(FadeOut(cap))

        # Кадр 4: стабилизация
        cap = caption("Стабилизация: μ(a)=0, μ(b)=1; обе вершины не равны ⊤ и лежат в W0")
        self.play(FadeIn(cap))
        self.play(
            highlight(a, C_PLAYER0).animate,
            highlight(b, C_PLAYER0).animate,
            run_time=1.0,
        )
        self.wait(2.5)
        self.play(FadeOut(cap))

        # Кадр 5: вариант с петлёй у b
        cap = caption("Вариант: ребро b->a заменяем петлёй b->b; требуется μ(b) > μ(b)")
        self.play(FadeIn(cap))
        loop_b = make_loop(b)
        self.play(FadeOut(edge_ba), Create(loop_b), run_time=1.2)
        cond = label("μ(b) >₁ μ(b) — невыполнимо", font_size=34, color=C_TARGET)
        cond.next_to(b, RIGHT, buff=0.6)
        self.play(FadeIn(cond))
        self.wait(2.5)
        self.play(FadeOut(cap), FadeOut(cond))

        # Кадр 6: исчерпание меры
        cap = caption("Исчерпание меры: μ(b) = ⊤, вершина b выигрывается игроком 1")
        table2 = mu_table(["шаг 2:", "μ(a) = 0", "μ(b) = ⊤"])
        self.play(FadeIn(cap))
        self.play(Transform(table0, table2), run_time=1.2)
        self.play(highlight(b, C_PLAYER1).animate, run_time=0.8)
        self.wait(2.5)
        self.play(FadeOut(cap))

        # Кадр 7: итоговое правило
        cap = caption("Правило: μ(v) = ⊤ — игрок 1, иначе игрок 0; здесь W0 = {a}, W1 = {b}")
        self.play(FadeIn(cap))
        self.wait(3.5)
        self.play(FadeOut(cap), FadeOut(title))
