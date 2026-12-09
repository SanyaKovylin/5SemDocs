"""Анимация второй части доклада «Игры чётности II».

Источник содержания: ``Article/src/parity_games_part2.tex``.
Конвенция: игрок 0 --- круг, игрок 1 --- квадрат; приоритет внутри
вершины; мера подписана рядом. Порядок мер лексикографический,
старшая координата соответствует старшему нечётному приоритету.

Запуск (из ``Article/animations``):

    .venv/bin/manim-slides render -- -qh part2_scene.py ParityGamesPart2
"""

from manim import (
    ArcBetweenPoints, Arc, Arrow, BLACK, BLUE_C, Circle, Create,
    Dot, DOWN, FadeIn, FadeOut, GREEN, GREY, GREY_B,
    Indicate, LaggedStart, LEFT, Line, MathTex, MoveAlongPath, ORANGE, PI,
    RoundedRectangle, RED, RIGHT, ShowPassingFlash, Square, Text, Transform,
    UP, VGroup, WHITE, Write, YELLOW,
)
from manim_slides import Slide

import os
import sys

if os.environ.get("LAYOUT_AUDIT"):
    sys.path.insert(0, "/home/Sanya/Docs/Manim/manim-animation")
    from scripts.layout_audit import CheckedSlide as _BaseSlide
    from scripts.layout_audit import LayoutAudit as _LayoutAudit

    # QA only: FadeOut leaves invisible mobjects in scene.mobjects; the
    # upstream audit still counts their bounding boxes. Ignore them.
    def _visible(mob):
        return any(
            sub.get_fill_opacity() > 0.01 or sub.get_stroke_opacity() > 0.01
            for sub in mob.family_members_with_points()
        )

    _orig_scannable = _LayoutAudit._scannable

    def _scannable(self):
        return [(m, bb) for m, bb in _orig_scannable(self) if _visible(m)]

    _LayoutAudit._scannable = _scannable
else:
    _BaseSlide = Slide

FONT = "DejaVu Sans"
MONO = "DejaVu Sans Mono"

C0 = GREEN
C1 = ORANGE
ACCENT = BLUE_C
HOT = YELLOW
BAD = RED
EDGE = GREY_B
DIM = GREY

# AUDIT-OK: edge_pq edge_qp : parallel arcs share endpoint bounding boxes
# AUDIT-OK: node_r loop_r : loop lies outside the vertex
# AUDIT-OK: node_q₀ loop_q0 : loop lies outside the vertex
# AUDIT-OK: node_q₁ loop_q1 : loop lies outside the vertex
# AUDIT-OK: edge_q0q1 loop_q0 : loop lies outside the vertex
# AUDIT-OK: edge_q0q1 loop_q1 : loop lies outside the vertex
# AUDIT-OK: edge_q0q1 token : token moves along the edge
# AUDIT-OK: loop_q1 token : token moves along the loop


# --------------------------------------------------------------------------
# Примитивы
# --------------------------------------------------------------------------

def txt(s, size=26, color=WHITE, font=FONT, **kw):
    return Text(s, font=font, font_size=size, color=color, **kw)


def mtex(s, size=30, color=WHITE, **kw):
    return MathTex(s, font_size=size, color=color, **kw)


def caption(s, size=24, color=WHITE):
    t = txt(s, size=size, color=color)
    if t.width > 13.2:
        t.scale_to_fit_width(13.2)
    t.move_to(DOWN * 3.2)
    return t


def bullet(s, size=23, color=WHITE):
    dot = Text("•", font=FONT, font_size=size, color=ACCENT)
    body = txt(s, size=size, color=color)
    g = VGroup(dot, body).arrange(RIGHT, buff=0.18, aligned_edge=UP)
    g.audit_group = id(g)
    return g


def card(head, body, color, width=5.3, height=1.7, head_size=23, body_size=19):
    rect = RoundedRectangle(
        width=width, height=height, corner_radius=0.12,
        stroke_color=color, stroke_width=2,
        fill_color=color, fill_opacity=0.07,
    )
    h = txt(head, head_size, color)
    b = txt(body, body_size, WHITE, line_spacing=0.55)
    if b.width > width - 0.4:
        b.scale_to_fit_width(width - 0.4)
    h.move_to(rect.get_top() + DOWN * 0.28)
    b.move_to(rect.get_center() + DOWN * 0.18)
    return VGroup(rect, h, b)


def unit(a, b):
    d = b - a
    n = (d[0] ** 2 + d[1] ** 2 + d[2] ** 2) ** 0.5
    return d / n


def make_node(name, prio, player, pos, radius=0.38):
    common = dict(
        stroke_color=WHITE, stroke_width=2.6,
        fill_color=BLACK, fill_opacity=1,
    )
    if player == 0:
        body = Circle(radius=radius, **common)
    else:
        body = Square(side_length=2 * radius, **common)
    body.move_to(pos)
    name_t = txt(name, 24, WHITE).move_to(pos + UP * 0.09)
    prio_t = txt(str(prio), 17, DIM).move_to(pos + DOWN * (radius * 0.48))
    node = VGroup(body, name_t, prio_t)
    node.body = body
    node.name = f"node_{name}"
    return node


def make_edge(src, dst, curve=0.0, radius=0.38, color=EDGE):
    a = src.get_center()
    b = dst.get_center()
    u = unit(a, b)
    start = a + u * (radius + 0.03)
    end = b - u * (radius + 0.05)
    if abs(curve) > 0.01:
        arr = ArcBetweenPoints(start, end, angle=curve)
        arr.add_tip(tip_length=0.13)
        arr.set_stroke(color, 2.3)
    else:
        arr = Arrow(
            start, end, buff=0, tip_length=0.13,
            stroke_width=2.3, color=color,
        )
    return arr


def self_loop(node, side="left", radius=0.38, color=EDGE):
    """Петля снаружи вершины; side задаёт направление от центра."""
    c = node.get_center()
    if side == "left":
        a1, a2 = PI * 0.72, PI * 1.28
    elif side == "right":
        a1, a2 = PI * -0.28, PI * 0.28
    elif side == "down":
        a1, a2 = PI * 1.28, PI * 1.72
    else:
        a1, a2 = PI * 0.28, PI * 0.72
    loop = Arc(
        radius=radius + 0.30, start_angle=a1, angle=a2 - a1,
        stroke_color=color, stroke_width=2.3,
    ).move_to(c)
    loop.add_tip(tip_length=0.13)
    return loop


def measure_tex(name, value, size=23):
    a, b = value
    tex = mtex(rf"\mu({name})=({a},{b})", size)
    tex.name = f"measure_{name}"
    return tex


def edge_highlight(*edges, color=HOT, run_time=0.35):
    return [e.animate.set_color(color) for e in edges]


def edge_restore(*edges, run_time=0.35):
    return [e.animate.set_color(EDGE) for e in edges]


# --------------------------------------------------------------------------
# Сцена
# --------------------------------------------------------------------------

class ParityGamesPart2(_BaseSlide):
    def construct(self):
        self.camera.background_color = BLACK
        self.title = None
        self.arena = None
        self.nodes = {}
        self.edges = {}
        self.meas = {}

        self.beat_title()
        self.beat_frame()
        self.beat_idea()
        self.beat_arena()
        self.beat_measure_space()
        self.beat_progress()
        self.beat_lift_formula()
        self.beat_algorithm()
        self.beat_lift_step1()
        self.beat_lift_step2()
        self.beat_lift_step3()
        self.beat_top()
        self.beat_correctness()
        self.beat_complexity()
        self.beat_omega()
        self.beat_safra()
        self.beat_tree()
        self.beat_mu_calculus()
        self.beat_summary()
        self.beat_sources()

    # -- служебное ---------------------------------------------------------

    def set_title(self, s):
        new = txt(s, 37, WHITE).move_to(UP * 3.22)
        if self.title is None:
            self.title = new
            self.play(FadeIn(new, shift=DOWN * 0.12), run_time=0.5)
        else:
            self.play(Transform(self.title, new), run_time=0.5)

    def beat_end(self, *mobs):
        self.next_slide()
        if mobs:
            self.play(*[FadeOut(m) for m in mobs], run_time=0.4)

    def build_arena(self, radius=0.38, center=(-2.9, 0.0)):
        cx, cy = center
        pos = {
            "p": RIGHT * (cx - 1.4) + UP * (cy + 1.3),
            "q": RIGHT * (cx + 1.4) + UP * (cy + 1.3),
            "r": RIGHT * (cx - 1.4) + UP * (cy - 1.2),
            "s": RIGHT * (cx + 1.4) + UP * (cy - 1.2),
        }
        player = {"p": 0, "q": 1, "r": 0, "s": 0}
        prio = {"p": 2, "q": 1, "r": 0, "s": 3}
        nodes = {
            k: make_node(k, prio[k], player[k], pos[k], radius)
            for k in pos
        }
        edges = {
            "pq": make_edge(nodes["p"], nodes["q"], 0.34, radius),
            "qp": make_edge(nodes["q"], nodes["p"], 0.34, radius),
            "pr": make_edge(nodes["p"], nodes["r"], 0.0, radius),
            "qs": make_edge(nodes["q"], nodes["s"], 0.0, radius),
            "sp": make_edge(nodes["s"], nodes["p"], 0.0, radius),
        }
        loop = self_loop(nodes["r"], "left", radius)
        loop.name = "loop_r"
        for key, e in edges.items():
            e.name = f"edge_{key}"
        arena = VGroup(*edges.values(), loop, *nodes.values())
        return arena, nodes, edges, loop

    def add_measures(self, nodes, values=None):
        values = values or {k: (0, 0) for k in nodes}
        side = {"p": LEFT, "q": RIGHT, "r": LEFT, "s": RIGHT}
        labels = {}
        for k, node in nodes.items():
            lab = measure_tex(k, values[k])
            lab.next_to(node.body, side[k], buff=0.08)
            labels[k] = lab
        self.meas = labels
        return VGroup(*labels.values())

    # -- 1. титул ----------------------------------------------------------

    def beat_title(self):
        title = txt("Игры чётности II", 56, ACCENT).move_to(UP * 1.35)
        sub = txt(
            "Малые прогресс-меры и автоматная теория",
            31, WHITE,
        ).next_to(title, DOWN, buff=0.35)
        line = Line(LEFT * 4.6, RIGHT * 4.6, color=ACCENT, stroke_width=2)
        line.next_to(sub, DOWN, buff=0.38)
        meta = txt(
            "Доклад по формальным языкам и автоматам · 9 декабря 2026",
            21, DIM,
        ).next_to(line, DOWN, buff=0.35)

        self.play(Write(title), run_time=1.1)
        self.play(FadeIn(sub, shift=UP * 0.2), run_time=0.7)
        self.play(Create(line), FadeIn(meta), run_time=0.7)
        self.wait(1.2)
        self.next_slide()
        self.play(FadeOut(VGroup(title, sub, line, meta)), run_time=0.6)

    # -- 2. рамка ----------------------------------------------------------

    def beat_frame(self):
        self.set_title("Рамка второй части")

        chain = VGroup(
            txt("автомат / формула", 24, ACCENT),
            txt("↓", 22, DIM),
            txt("игра чётности", 24, WHITE),
            txt("↓", 22, DIM),
            txt("прогресс-меры", 24, WHITE),
            txt("↓", 22, DIM),
            txt("W₀ / W₁, стратегии", 24, C0),
            txt("↓", 22, DIM),
            txt("ответ про автомат", 24, WHITE),
        ).arrange(DOWN, buff=0.12).move_to(LEFT * 3.7 + DOWN * 0.05)

        left_card = card(
            "2/3 доклада",
            "малые прогресс-меры:\nлокальные подъёмы,\nW₀/W₁ и стратегии",
            C0, width=5.2, height=1.7,
        ).move_to(RIGHT * 3.5 + UP * 1.25)
        right_card = card(
            "1/3 доклада",
            "автоматы на словах и деревьях,\nдетерминизация,\nμ-исчисление",
            C1, width=5.2, height=1.7,
        ).move_to(RIGHT * 3.5 + DOWN * 1.0)

        cap = caption("Автоматная теория даёт вход, алгоритм — выход.")
        self.play(FadeIn(chain, shift=DOWN * 0.15), run_time=0.8)
        self.play(
            FadeIn(left_card, shift=LEFT * 0.2),
            FadeIn(right_card, shift=LEFT * 0.2),
            run_time=0.8,
        )
        self.play(FadeIn(cap), run_time=0.4)
        self.wait(1.2)
        self.beat_end(chain, left_card, right_card, cap)

    # -- 3. идея -----------------------------------------------------------

    def beat_idea(self):
        self.set_title("Идея прогресс-мер")

        items = VGroup(
            bullet("Каждой вершине — значение μ(v)."),
            bullet("Мера копит нечётное давление."),
            bullet("Рост до неподвижной точки."),
            bullet("Подъём идёт назад по рёбрам."),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.28)
        items.move_to(LEFT * 3.2 + UP * 0.2)

        box = RoundedRectangle(
            width=5.2, height=2.9, corner_radius=0.12,
            stroke_color=ACCENT, stroke_width=2,
            fill_color=ACCENT, fill_opacity=0.06,
        ).move_to(RIGHT * 3.5 + UP * 0.2)
        big = mtex(r"\mu: V \to M_\top", 42).move_to(box.get_top() + DOWN * 0.7)
        small = mtex(
            r"\mu(v)=(r_{p_k},\ldots,r_{p_1})", 27,
        ).move_to(box.get_center() + DOWN * 0.05)
        note = txt("⊤ — мера исчерпана", 21, HOT).move_to(box.get_bottom() + UP * 0.38)
        formula = VGroup(box, big, small, note)

        cap = caption("Прогресс-мера — счётчик нечётного давления на вершине.")
        self.play(LaggedStart(*[FadeIn(x, shift=RIGHT * 0.15) for x in items],
                              lag_ratio=0.18), run_time=1.0)
        self.play(FadeIn(formula, shift=UP * 0.15), run_time=0.8)
        self.play(FadeIn(cap), run_time=0.4)
        self.wait(1.2)
        self.beat_end(items, formula, cap)

    # -- 4. арена ----------------------------------------------------------

    def beat_arena(self):
        self.set_title("Сквозная арена")

        self.arena, self.nodes, self.edges, loop = self.build_arena()
        panel = VGroup(
            mtex(r"V_0=\{p,r,s\},\qquad V_1=\{q\}", 27),
            mtex(
                r"\Omega(p)=2,\ \Omega(q)=1,\ "
                r"\Omega(r)=0,\ \Omega(s)=3", 25,
            ),
            txt("нечётные приоритеты: 1 и 3", 23, HOT),
            txt("круги — игрок 0, квадраты — игрок 1", 21, DIM),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.28).move_to(
            RIGHT * 3.3 + UP * 0.35
        )
        cap = caption("Дальше эта арена используется и для меры, и для Lift.")

        self.play(
            LaggedStart(
                *[FadeIn(n, scale=0.85) for n in self.nodes.values()],
                lag_ratio=0.12,
            ),
            run_time=1.0,
        )
        self.play(
            LaggedStart(
                *[Create(e) for e in self.edges.values()],
                lag_ratio=0.1,
            ),
            run_time=1.0,
        )
        self.play(Create(loop), run_time=0.4)
        self.play(FadeIn(panel, shift=LEFT * 0.2), run_time=0.8)
        self.play(FadeIn(cap), run_time=0.4)
        self.wait(1.3)
        self.next_slide()
        self.play(FadeOut(panel), FadeOut(cap), run_time=0.4)

    # -- 5. пространство мер ----------------------------------------------

    def beat_measure_space(self):
        self.set_title("Пространство мер")

        order = VGroup(
            mtex("(0,0)", 26),
            txt("≺", 24, DIM),
            mtex("(0,1)", 26),
            txt("≺", 24, DIM),
            mtex("(1,0)", 26),
            txt("≺", 24, DIM),
            mtex("(1,1)", 26),
        ).arrange(RIGHT, buff=0.16)
        order.move_to(RIGHT * 3.3 + UP * 1.55)

        panel = VGroup(
            mtex(r"M=\{0,1\}\times\{0,1\}", 27),
            txt("порядок лексикографический:", 21, DIM),
            order,
            mtex(r"\mu(v)=(r_3,r_1)", 29),
            txt("r₃ — старший нечётный, r₁ — младший", 21),
            txt("M⊤ = M ∪ {⊤}, элемент ⊤ больше всех", 21, HOT),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.22)
        panel.move_to(RIGHT * 3.3 + DOWN * 0.15)

        cap = caption("Для n₁=n₃=1 мера — пара из {0,1}; сравнение — по усечению.")
        self.play(FadeIn(panel, shift=LEFT * 0.15), run_time=0.9)
        self.play(Indicate(order, color=HOT, scale_factor=1.04), run_time=1.0)
        self.play(FadeIn(cap), run_time=0.4)
        self.wait(1.1)
        self.next_slide()
        self.play(FadeOut(panel), FadeOut(cap), run_time=0.4)

    # -- 6. условие прогресса ---------------------------------------------

    def beat_progress(self):
        self.set_title("Условие прогресса")

        labels = self.add_measures(self.nodes)
        self.play(
            LaggedStart(*[FadeIn(l, shift=UP * 0.1) for l in labels],
                        lag_ratio=0.12),
            run_time=0.8,
        )

        head = VGroup(
            mtex(
                r"v\in V_0:\ \exists (v,w)\in E:\ "
                r"\mu(v)\succeq_{\Omega(v)}\mu(w)", 22,
            ),
            mtex(
                r"v\in V_1:\ \forall (v,w)\in E:\ "
                r"\mu(v)\succeq_{\Omega(v)}\mu(w)", 22,
            ),
            txt("при нечётном Ω(v) неравенство строгое", 21, HOT),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.16)
        head.move_to(RIGHT * 3.55 + UP * 1.85)

        rows = [
            (r"p\in V_0,\ \Omega(p)=2:\ (0)\succeq(0)\ \ (p\to r)",
             [self.edges["pr"]]),
            (r"q\in V_1,\ \Omega(q)=1:\ (1,1)\succ(0,0),(1,1)\succ(1,0)",
             [self.edges["qp"], self.edges["qs"]]),
            (r"r\in V_0,\ \Omega(r)=0:\ (0,0)\succeq(0,0)",
             []),
            (r"s\in V_0,\ \Omega(s)=3:\ (1)\succ(0)\ \ (s\to p)",
             [self.edges["sp"]]),
        ]
        row_group = VGroup()
        for formula, _ in rows:
            check = txt("✓", 21, C0)
            f = mtex(formula, 20)
            line = VGroup(check, f).arrange(RIGHT, buff=0.14, aligned_edge=UP)
            row_group.add(line)
        row_group.arrange(DOWN, aligned_edge=LEFT, buff=0.2)
        row_group.move_to(RIGHT * 3.55 + DOWN * 0.55)

        cap = caption("Кванторы повторяют игру: V₀ — «есть ребро», V₁ — «все рёбра».")
        self.play(FadeIn(head), run_time=0.7)
        for (formula, es), row in zip(rows, row_group):
            anims = [FadeIn(row, shift=RIGHT * 0.1)]
            if es:
                anims += [e.animate.set_color(HOT) for e in es]
            self.play(*anims, run_time=0.45)
            if es:
                self.play(*[e.animate.set_color(EDGE) for e in es], run_time=0.3)
        self.play(FadeIn(cap), run_time=0.4)
        self.wait(1.4)
        self.next_slide()
        self.play(
            FadeOut(head), FadeOut(row_group), FadeOut(labels),
            FadeOut(self.arena), FadeOut(cap),
            run_time=0.5,
        )
        self.arena = None
        self.meas = {}

    # -- 7. формула Lift ---------------------------------------------------

    def beat_lift_formula(self):
        self.set_title("Оператор Lift")

        lane1 = VGroup(
            txt("ребро прогрессивно", 20, ACCENT),
            mtex(r"\mu(v)\succeq_{\Omega(v)}\mu(w)", 32),
            txt("при нечётном Ω(v) — строго", 20, HOT),
        ).arrange(DOWN, buff=0.12).move_to(UP * 1.85)

        lane2 = VGroup(
            txt("подъём ребра", 20, ACCENT),
            mtex(
                r"\mathrm{lift}(\mu,v,w)=\min\{\sigma\ge\mu(v)\mid "
                r"\sigma\succeq_{\Omega(v)}\mu(w)\}", 28,
            ),
            txt("μ[v↦σ]: поднимаем только значение в v", 20, DIM),
        ).arrange(DOWN, buff=0.12).move_to(UP * 0.05)

        lane3 = VGroup(
            txt("подъём вершины", 20, ACCENT),
            mtex(
                r"\mathrm{Lift}(\mu,v)=\begin{cases}"
                r"\min\limits_{(v,w)\in E}\mathrm{lift}(\mu,v,w), & v\in V_0,\\[3pt]"
                r"\max\limits_{(v,w)\in E}\mathrm{lift}(\mu,v,w), & v\in V_1."
                r"\end{cases}", 28,
            ),
            txt("V₀ — минимум, V₁ — максимум", 20, C0),
        ).arrange(DOWN, buff=0.12).move_to(DOWN * 1.85)

        cap = caption("Если допустимого σ∈M нет, значение ребра равно ⊤.")
        for lane in (lane1, lane2, lane3):
            self.play(FadeIn(lane, shift=UP * 0.12), run_time=0.7)
        self.play(FadeIn(cap), run_time=0.4)
        self.wait(1.4)
        self.beat_end(lane1, lane2, lane3, cap)

    # -- 8. алгоритм -------------------------------------------------------

    def beat_algorithm(self):
        self.set_title("Алгоритм подъёма")

        box = RoundedRectangle(
            width=7.1, height=3.3, corner_radius=0.1,
            stroke_color=ACCENT, stroke_width=2,
            fill_color=BLACK, fill_opacity=0.6,
        ).move_to(LEFT * 3.0 + UP * 0.1)
        code = VGroup(
            txt("μ(v) ← (0,…,0)  для всех v", 20, WHITE, MONO),
            txt("пока ∃v: Lift(μ,v) > μ(v):", 20, WHITE, MONO),
            txt("    μ(v) ← Lift(μ,v)", 20, WHITE, MONO),
            txt("W₁ = {v | μ(v) = ⊤}", 20, C1, MONO),
            txt("W₀ = V \\ W₁", 20, C0, MONO),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.18)
        code.move_to(box.get_center())

        items = VGroup(
            bullet("Старт — минимум.", 21),
            bullet("Подъём только растёт.", 21),
            bullet("Стоп — неподвижная точка.", 21),
            bullet("⊤ — вершина у игрока 1.", 21),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.3)
        items.move_to(RIGHT * 3.6 + UP * 0.1)

        cap = caption("Порядок M⊤ конечен, поэтому подъёмы не могут длиться бесконечно.")
        self.play(FadeIn(box), run_time=0.5)
        self.play(LaggedStart(*[Write(l) for l in code], lag_ratio=0.15), run_time=1.4)
        self.play(FadeIn(items, shift=LEFT * 0.15), run_time=0.8)
        self.play(FadeIn(cap), run_time=0.4)
        self.wait(1.4)
        self.beat_end(box, code, items, cap)

    # -- 9-11. пример Lift -------------------------------------------------

    def lift_arena(self):
        self.arena, self.nodes, self.edges, loop = self.build_arena()
        labels = self.add_measures(self.nodes)
        self.play(
            LaggedStart(*[FadeIn(n, scale=0.85) for n in self.nodes.values()],
                        lag_ratio=0.1),
            run_time=0.8,
        )
        self.play(
            LaggedStart(*[Create(e) for e in self.edges.values()],
                        lag_ratio=0.08),
            run_time=0.8,
        )
        self.play(Create(loop), *[FadeIn(l) for l in labels], run_time=0.6)

    def step_panel(self, lines, accent=C0, title=None):
        group = VGroup()
        if title:
            group.add(txt(title, 22, accent))
        for item in lines:
            if isinstance(item, str):
                group.add(mtex(item, 24))
            else:
                group.add(item)
        group.arrange(DOWN, aligned_edge=LEFT, buff=0.22)
        group.move_to(RIGHT * 3.55 + UP * 0.45)
        group.name = "step_panel"
        return group

    def beat_lift_step1(self):
        self.set_title("Lift: шаг 1 — вершина q")
        self.lift_arena()

        panel = self.step_panel([
            r"\mu(q)=(0,0),\qquad \Omega(q)=1",
            r"q\to p:\ \mathrm{lift}=(0,1)",
            r"q\to s:\ \mathrm{lift}=(0,1)",
            r"\mathrm{Lift}(\mu,q)=\max=(0,1)",
        ], C1, "q ∈ V₁: нужны все рёбра")
        cap = caption("Порог — минимальное σ, делающее ребро прогрессивным.")

        self.play(FadeIn(panel, shift=LEFT * 0.15), run_time=0.7)
        self.play(
            Indicate(self.nodes["q"], color=HOT, scale_factor=1.12),
            run_time=0.8,
        )
        self.play(
            self.edges["qp"].animate.set_color(HOT),
            self.edges["qs"].animate.set_color(HOT),
            run_time=0.4,
        )
        self.play(
            self.edges["qp"].animate.set_color(EDGE),
            self.edges["qs"].animate.set_color(EDGE),
            run_time=0.3,
        )
        new = measure_tex("q", (0, 1)).move_to(self.meas["q"])
        self.play(Transform(self.meas["q"], new), run_time=0.8)
        self.play(FadeIn(cap), run_time=0.4)
        self.wait(1.3)
        self.next_slide()
        self.play(FadeOut(panel), FadeOut(cap), run_time=0.4)

    def beat_lift_step2(self):
        self.set_title("Lift: шаг 2 — вершина s")

        panel = self.step_panel([
            r"\mu(s)=(0,0),\qquad \Omega(s)=3",
            txt("усечение до координаты r₃", 22, HOT),
            r"s\to p:\ \sigma\succ_3(0)",
            r"\mathrm{lift}=(1,0)",
        ], C0, "s ∈ V₀: достаточно одного ребра")
        cap = caption("На нечётном приоритете нужно строгое падение.")

        self.play(FadeIn(panel, shift=LEFT * 0.15), run_time=0.7)
        self.play(
            Indicate(self.nodes["s"], color=HOT, scale_factor=1.12),
            run_time=0.8,
        )
        self.play(self.edges["sp"].animate.set_color(HOT), run_time=0.4)
        self.play(self.edges["sp"].animate.set_color(EDGE), run_time=0.3)
        new = measure_tex("s", (1, 0)).move_to(self.meas["s"])
        self.play(Transform(self.meas["s"], new), run_time=0.8)
        self.play(FadeIn(cap), run_time=0.4)
        self.wait(1.3)
        self.next_slide()
        self.play(FadeOut(panel), FadeOut(cap), run_time=0.4)

    def beat_lift_step3(self):
        self.set_title("Lift: шаг 3 — снова q")

        panel = self.step_panel([
            r"\mu(q)=(0,1),\qquad \mu(s)=(1,0)",
            r"q\to p:\ \mathrm{lift}=(0,1)",
            r"q\to s:\ \sigma\succ_1(1,0)\Rightarrow(1,1)",
            r"\mathrm{Lift}(\mu,q)=\max=(1,1)",
        ], C1, "теперь μ(s) изменилась")
        cap = caption("Дальнейших подъёмов нет: мера стабилизировалась.")

        self.play(FadeIn(panel, shift=LEFT * 0.15), run_time=0.7)
        self.play(
            Indicate(self.nodes["q"], color=HOT, scale_factor=1.12),
            run_time=0.8,
        )
        self.play(
            self.edges["qp"].animate.set_color(HOT),
            self.edges["qs"].animate.set_color(HOT),
            run_time=0.4,
        )
        self.play(
            self.edges["qp"].animate.set_color(EDGE),
            self.edges["qs"].animate.set_color(EDGE),
            run_time=0.3,
        )
        new = measure_tex("q", (1, 1)).move_to(self.meas["q"])
        self.play(Transform(self.meas["q"], new), run_time=0.8)

        stable = txt("неподвижная точка: Lift(μ,v)=μ(v)", 22, C0)
        stable.move_to(RIGHT * 3.55 + DOWN * 1.78)
        self.play(FadeIn(stable), run_time=0.5)

        green = [
            self.nodes[k].body.animate.set_stroke(C0, 3.2)
            for k in self.nodes
        ]
        self.play(*green, run_time=0.6)
        w0 = txt("все меры конечны  →  W₀ = V", 24, C0)
        w0.move_to(DOWN * 2.62)
        self.play(FadeIn(w0, shift=UP * 0.1), run_time=0.5)
        self.play(FadeIn(cap), run_time=0.4)
        self.wait(1.5)
        self.next_slide()
        self.play(
            FadeOut(panel), FadeOut(stable), FadeOut(w0),
            FadeOut(self.arena), FadeOut(VGroup(*self.meas.values())),
            FadeOut(cap),
            run_time=0.5,
        )
        self.arena = None
        self.meas = {}

    # -- 12. TOP -----------------------------------------------------------

    def top_arena_a(self):
        a = make_node("a", 2, 0, RIGHT * 1.0 + UP * 0.7, 0.32)
        b = make_node("b", 1, 1, LEFT * 1.0 + UP * 0.7, 0.32)
        e = make_edge(b, a, 0.0, 0.32)
        loop = self_loop(a, "right", 0.32)
        ma = mtex(r"\mu(a)=0", 22).next_to(a.body, DOWN, buff=0.12)
        mb = mtex(r"\mu(b)=1", 22).next_to(b.body, DOWN, buff=0.12)
        return VGroup(b, a, e, loop, mb, ma)

    def top_arena_b(self):
        b = make_node("b", 1, 1, UP * 0.7, 0.32)
        loop = self_loop(b, "right", 0.32)
        mb = mtex(r"\mu(b)=\top", 22, BAD).next_to(b.body, DOWN, buff=0.12)
        return VGroup(b, loop, mb)

    def beat_top(self):
        self.set_title("Когда мера ломается: ⊤")

        va = self.top_arena_a().move_to(LEFT * 3.5 + UP * 0.4)
        vb = self.top_arena_b().move_to(RIGHT * 3.5 + UP * 0.4)
        ca = txt("(а) ребро b→a:  W₀={a,b}", 21, C0)
        ca.move_to(LEFT * 3.5 + DOWN * 1.1)
        cb = txt("(б) петля b→b:  W₁={b}", 21, C1)
        cb.move_to(RIGHT * 3.5 + DOWN * 1.1)

        expl = VGroup(
            mtex(r"b\in V_1,\ \Omega(b)=1:\ \mu(b)\succ_1\mu(a)=0 "
                 r"\Rightarrow \mu(b)=1", 24),
            mtex(r"b\to b:\ \mu(b)\succ_1\mu(b)", 24, BAD),
            txt("такого конечного значения нет — остаётся ⊤", 22, DIM),
        ).arrange(DOWN, buff=0.16).move_to(DOWN * 2.05)

        cap = caption("⊤ означает: игрок 1 может бесконечно удерживать нечётный приоритет.")
        self.play(FadeIn(va, shift=UP * 0.12), FadeIn(ca), run_time=0.7)
        self.play(FadeIn(vb, shift=UP * 0.12), FadeIn(cb), run_time=0.7)
        self.play(FadeIn(expl), run_time=0.7)
        self.play(
            Indicate(vb[0], color=BAD, scale_factor=1.15),
            run_time=0.9,
        )
        self.play(FadeIn(cap), run_time=0.4)
        self.wait(1.4)
        self.beat_end(va, vb, ca, cb, expl, cap)

    # -- 13. корректность --------------------------------------------------

    def beat_correctness(self):
        self.set_title("Почему это работает")

        items = VGroup(
            bullet("μ(v)≠⊤: игрок 0 идёт по прогрессу.", 22),
            bullet("Вдоль партии мера не растёт.", 22),
            bullet("На нечётном приоритете — падает.", 22),
            bullet("Бесконечно падать нельзя.", 22),
            bullet("Значит, максимум чётен.", 22),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.26)
        items.move_to(LEFT * 3.4 + UP * 0.1)

        chain = VGroup(
            mtex("(1,1)", 24),
            txt("↓", 20, C0),
            mtex("(1,0)", 24),
            txt("↓", 20, C0),
            mtex("(0,1)", 24),
            txt("↓", 20, C0),
            mtex("(0,0)", 24),
        ).arrange(DOWN, buff=0.1)
        box = RoundedRectangle(
            width=2.6, height=3.7, corner_radius=0.1,
            stroke_color=C0, stroke_width=1.8,
            fill_color=C0, fill_opacity=0.05,
        )
        chain.move_to(box.get_center())
        crossed = Line(LEFT * 0.8, RIGHT * 0.8, color=BAD, stroke_width=3)
        crossed.next_to(chain, DOWN, buff=0.18)
        no = txt("∞", 26, BAD).move_to(crossed)
        right = VGroup(box, chain, crossed, no).move_to(RIGHT * 3.5 + UP * 0.2)

        cap = caption("Обратно: по выигрышной стратегии строится ранг вершины.")
        self.play(LaggedStart(*[FadeIn(x, shift=RIGHT * 0.12) for x in items],
                              lag_ratio=0.14), run_time=1.1)
        self.play(FadeIn(right, shift=LEFT * 0.15), run_time=0.8)
        self.play(ShowPassingFlash(
            Line(chain.get_top(), chain.get_bottom(), color=HOT,
                 stroke_width=4).copy(),
            time_width=0.6,
        ), run_time=0.9)
        self.play(FadeIn(cap), run_time=0.4)
        self.wait(1.4)
        self.beat_end(items, right, cap)

    # -- 14. сложность -----------------------------------------------------

    def beat_complexity(self):
        self.set_title("Сложность")

        f1 = mtex(
            r"|M|=\prod_{j=1}^{k}(n_{p_j}+1)"
            r"\le\left(\frac{n}{k}+1\right)^k"
            r"=O\!\left(\left(\frac{n}{\lfloor d/2\rfloor}\right)^{\lfloor d/2\rfloor}\right)",
            27,
        ).move_to(UP * 1.9)
        f2 = mtex(
            r"O\!\left(d\,m\,|M|\right)\qquad O(nd)",
            27,
        ).move_to(UP * 0.55)

        items = VGroup(
            bullet("При фиксированном d — полином от n.", 22),
            bullet("В общем случае показатель зависит от d.", 22),
            bullet("При d≈n оценка всё ещё экспоненциальна.", 22),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.3).move_to(DOWN * 1.3)

        cap = caption("k = ⌊d/2⌋ — число нечётных приоритетов.")
        self.play(FadeIn(f1, shift=UP * 0.12), run_time=0.8)
        self.play(FadeIn(f2), run_time=0.6)
        self.play(FadeIn(items), run_time=0.8)
        self.play(FadeIn(cap), run_time=0.4)
        self.wait(1.3)
        self.beat_end(f1, f2, items, cap)

    # -- 15. omega-автомат -------------------------------------------------

    def beat_omega(self):
        self.set_title("ω-слова и чётные автоматы")

        left = VGroup(
            txt("Inf(ρ) — состояния,\nвстречающиеся бесконечно часто.", 20),
            txt("Приём: max Inf(ρ) чётно.", 22, C0),
            txt("Бюхи: Inf(ρ) ∩ F ≠ ∅.", 19),
            txt("Кобюхи: Inf(ρ) ⊆ F.", 19),
            txt("Рабин, Мюллер, чётность — те же идеи.", 19),
            txt("Принятый язык — ω-регулярный.", 19, DIM),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.18)
        left.move_to(LEFT * 3.7 + UP * 0.1)

        q0 = make_node("q₀", 1, 0, RIGHT * 1.1 + UP * 1.25, 0.36)
        q1 = make_node("q₁", 2, 0, RIGHT * 4.7 + UP * 1.25, 0.36)
        e01 = make_edge(q0, q1, 0.32, 0.36)
        l0 = self_loop(q0, "down", 0.36)
        l1 = self_loop(q1, "up", 0.36)
        lab_a = txt("a", 20, ACCENT).move_to(e01.get_center() + UP * 0.38)
        lab_b = txt("b", 20, ACCENT).move_to(q0.get_center() + DOWN * 0.98)
        lab_ab = txt("a,b", 20, ACCENT).move_to(q1.get_center() + UP * 0.95)
        e01.name = "edge_q0q1"
        l0.name = "loop_q0"
        l1.name = "loop_q1"
        aut = VGroup(q0, q1, e01, l0, l1, lab_a, lab_b, lab_ab)

        tape = txt("a   b   a   a   a   …", 25, WHITE, MONO)
        tape.move_to(RIGHT * 3.4 + DOWN * 0.45)
        info = VGroup(
            mtex(r"\mathrm{Inf}(\rho)=\{q_1\}", 23),
            mtex(r"\max\mathrm{Inf}(\rho)=2", 21),
            txt("чётно  ⇒  принять", 21, C0),
        ).arrange(DOWN, buff=0.12)
        info.move_to(RIGHT * 3.4 + DOWN * 1.5)

        cap = caption("Состояния автомата — арена; принимающий пробег — партия.")
        self.play(FadeIn(left, shift=RIGHT * 0.12), run_time=0.8)
        self.play(
            LaggedStart(
                FadeIn(q0), FadeIn(q1), Create(e01), Create(l0),
                Create(l1), FadeIn(lab_a), FadeIn(lab_b), FadeIn(lab_ab),
                lag_ratio=0.1,
            ),
            run_time=1.2,
        )
        self.play(FadeIn(tape), run_time=0.5)

        token = Dot(q0.get_center(), radius=0.09, color=HOT)
        token.name = "token"
        self.play(FadeIn(token), run_time=0.3)
        self.play(MoveAlongPath(token, e01.copy().pointwise_become_partial(e01, 0.03, 0.88)), run_time=0.9)
        self.play(MoveAlongPath(token, l1.copy().pointwise_become_partial(l1, 0.1, 0.72)), run_time=1.0)
        self.play(FadeIn(info), run_time=0.6)
        self.play(FadeIn(cap), run_time=0.4)
        self.wait(1.4)
        self.beat_end(left, aut, tape, info, cap, token)

    # -- 16. Сафра ---------------------------------------------------------

    def beat_safra(self):
        self.set_title("Детерминизация и непустота")

        left = VGroup(
            bullet("Для ω-слов подмножеств мало.", 21),
            bullet("Сафра: дерево подмножеств.", 21),
            bullet("По нему — приоритеты автомата.", 21),
            bullet("Дополнение — сдвиг приоритетов.", 21),
            bullet("Непустота — игра чётности.", 21),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.28)
        left.move_to(LEFT * 3.5 + UP * 0.1)

        root = VGroup(
            Circle(radius=0.38, stroke_color=ACCENT, stroke_width=2.5,
                   fill_color=ACCENT, fill_opacity=0.12),
            txt("S", 22, WHITE),
        ).move_to(RIGHT * 3.1 + UP * 1.65)
        children = VGroup()
        for i, (x, hot) in enumerate([(1.7, False), (3.1, True), (4.5, False)]):
            c = VGroup(
                Circle(radius=0.3, stroke_color=C1 if hot else GREY,
                       stroke_width=2.2, fill_color=C1 if hot else BLACK,
                       fill_opacity=0.18 if hot else 1),
                txt(f"#{i+1}", 18, C1 if hot else WHITE),
            ).move_to(RIGHT * x + DOWN * 0.15)
            children.add(c)
        tree_edges = VGroup(*[
            Arrow(root.get_bottom(), c.get_top(), buff=0.08,
                  stroke_width=2, color=GREY, tip_length=0.1)
            for c in children
        ])
        tree = VGroup(tree_edges, root, children)

        cap = caption("Сафра сохраняет условие приёмки, которого нет у подмножеств.")
        self.play(FadeIn(left, shift=RIGHT * 0.12), run_time=0.8)
        self.play(FadeIn(root), run_time=0.4)
        self.play(
            LaggedStart(*[Create(e) for e in tree_edges], lag_ratio=0.15),
            run_time=0.7,
        )
        self.play(
            LaggedStart(*[FadeIn(c) for c in children], lag_ratio=0.15),
            run_time=0.7,
        )
        self.play(Indicate(children[1], color=C1, scale_factor=1.1), run_time=0.8)
        self.play(FadeIn(cap), run_time=0.4)
        self.wait(1.3)
        self.beat_end(left, tree, cap)

    # -- 17. деревья -------------------------------------------------------

    def beat_tree(self):
        self.set_title("Автоматы на деревьях: игра принятия")

        left = VGroup(
            mtex(r"(q,\sigma)\to(q_0',q_1')", 27),
            txt("Позиции игрока 0: (q,d).", 21),
            txt("Позиции игрока 1: (q₀′,q₁′,d).", 21),
            txt("Из (q,d) — выбор перехода.", 21),
            txt("Из (q₀′,q₁′,d) — выбор ветви.", 21),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.24)
        left.move_to(LEFT * 3.5 + UP * 0.2)

        n0 = VGroup(
            Circle(radius=0.38, stroke_color=ACCENT, stroke_width=2.5,
                   fill_color=ACCENT, fill_opacity=0.12),
            txt("(q,ε)", 18, WHITE),
        ).move_to(RIGHT * 3.2 + UP * 1.9)
        n1 = VGroup(
            Square(side_length=0.82, stroke_color=C1, stroke_width=2.5,
                   fill_color=C1, fill_opacity=0.12),
            txt("(q₀′,q₁′,ε)", 15, WHITE),
        ).move_to(RIGHT * 3.2 + UP * 0.8)
        n2 = VGroup(
            Circle(radius=0.34, stroke_color=ACCENT, stroke_width=2.3,
                   fill_color=ACCENT, fill_opacity=0.1),
            txt("(q₀′,0)", 16, WHITE),
        ).move_to(RIGHT * 2.2 + DOWN * 0.5)
        n3 = VGroup(
            Circle(radius=0.34, stroke_color=ACCENT, stroke_width=2.3,
                   fill_color=ACCENT, fill_opacity=0.1),
            txt("(q₁′,1)", 16, WHITE),
        ).move_to(RIGHT * 4.2 + DOWN * 0.5)
        e1 = Arrow(n0.get_bottom(), n1.get_top(), buff=0.06,
                   stroke_width=2.2, color=GREY, tip_length=0.12)
        e2 = Arrow(n1.get_bottom() + LEFT * 0.18, n2.get_top(),
                   buff=0.06, stroke_width=2.2, color=GREY, tip_length=0.12)
        e3 = Arrow(n1.get_bottom() + RIGHT * 0.18, n3.get_top(),
                   buff=0.06, stroke_width=2.2, color=GREY, tip_length=0.12)
        game = VGroup(e1, e2, e3, n0, n1, n2, n3)

        cap = caption("Дерево принимается ⇔ игрок 0 выигрывает из (q₀,ε).")
        self.play(FadeIn(left, shift=RIGHT * 0.12), run_time=0.8)
        self.play(FadeIn(n0), run_time=0.4)
        self.play(Create(e1), FadeIn(n1), run_time=0.5)
        self.play(
            Create(e2), Create(e3), FadeIn(n2), FadeIn(n3),
            run_time=0.6,
        )
        self.play(Indicate(n1, color=C1, scale_factor=1.1), run_time=0.7)
        self.play(FadeIn(cap), run_time=0.4)
        self.wait(1.3)
        self.beat_end(left, game, cap)

    # -- 18. mu-исчисление -------------------------------------------------

    def beat_mu_calculus(self):
        self.set_title("μ-исчисление и теорема Рабина")

        syntax = mtex(
            r"\varphi::=p\mid\neg p\mid X\mid"
            r"\varphi\land\psi\mid\varphi\lor\psi\mid"
            r"\Diamond\varphi\mid\Box\varphi\mid"
            r"\mu X.\varphi\mid\nu X.\varphi",
            25,
        ).move_to(UP * 2.0)

        left = VGroup(
            bullet("μ — наименьшая, ν — наибольшая точка.", 21),
            bullet("∨, ◇ — выбор проверяющего.", 21),
            bullet("∧, □ — выбор оппонента.", 21),
            bullet("ν чётный, μ нечётный приоритет.", 21),
            bullet("Истинность = выигрыш игрока 0.", 21),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.26)
        left.move_to(LEFT * 3.5 + DOWN * 0.25)

        outer = RoundedRectangle(
            width=4.6, height=2.6, corner_radius=0.12,
            stroke_color=C0, stroke_width=2,
            fill_color=C0, fill_opacity=0.05,
        ).move_to(RIGHT * 3.4 + DOWN * 0.2)
        inner = RoundedRectangle(
            width=3.1, height=1.3, corner_radius=0.1,
            stroke_color=C1, stroke_width=2,
            fill_color=C1, fill_opacity=0.06,
        ).move_to(outer.get_center() + DOWN * 0.15)
        lo = txt("νX — чётный", 20, C0).move_to(outer.get_top() + DOWN * 0.28)
        li = txt("μY — нечётный", 20, C1).move_to(inner.get_top() + DOWN * 0.24)
        body = mtex(r"\cdots X \cdots Y \cdots", 25).move_to(inner.get_center() + DOWN * 0.1)
        nesting = VGroup(outer, inner, lo, li, body)

        rabin = txt(
            "Рабин: MSO на бесконечных деревьях = чётные автоматы на деревьях.",
            21, WHITE,
        ).move_to(DOWN * 2.35)

        cap = caption("Вложенность фиксированных точек задаёт приоритеты игры.")
        self.play(FadeIn(syntax, shift=UP * 0.1), run_time=0.8)
        self.play(FadeIn(left), run_time=0.8)
        self.play(FadeIn(nesting, shift=LEFT * 0.15), run_time=0.8)
        self.play(FadeIn(rabin), run_time=0.6)
        self.play(FadeIn(cap), run_time=0.4)
        self.wait(1.4)
        self.beat_end(syntax, left, nesting, rabin, cap)

    # -- 19. сводка --------------------------------------------------------

    def beat_summary(self):
        self.set_title("Сводная цепочка")

        labels = [
            ("автомат /\nформула", ACCENT),
            ("игра\nчётности", WHITE),
            ("прогресс-\nмеры", WHITE),
            ("W₀ / W₁,\nстратегии", C0),
            ("ответ", C0),
        ]
        boxes = VGroup()
        for text, color in labels:
            r = RoundedRectangle(
                width=2.25, height=1.15, corner_radius=0.1,
                stroke_color=color, stroke_width=1.8,
                fill_color=color, fill_opacity=0.06,
            )
            t = txt(text, 20, color).move_to(r.get_center())
            boxes.add(VGroup(r, t))
        boxes.arrange(RIGHT, buff=0.32).move_to(UP * 1.1)
        arrows = VGroup(*[
            Arrow(
                boxes[i].get_right(), boxes[i + 1].get_left(),
                buff=0.06, stroke_width=2, color=GREY, tip_length=0.1,
            )
            for i in range(len(boxes) - 1)
        ])

        rows = VGroup(
            txt("ω-слова          →  непустота языка", 22),
            txt("деревья          →  принятие дерева", 22),
            txt("логика           →  модельная проверка", 22),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.24)
        rows.move_to(DOWN * 1.0)

        cap = caption("Автоматная теория — вход, алгоритм — выход.")
        self.play(FadeIn(boxes, shift=UP * 0.12), run_time=0.7)
        self.play(LaggedStart(*[Create(a) for a in arrows], lag_ratio=0.15),
                  run_time=0.8)
        self.play(FadeIn(rows), run_time=0.6)
        self.play(FadeIn(cap), run_time=0.4)
        self.wait(1.4)
        self.beat_end(boxes, arrows, rows, cap)

    # -- 20. источники -----------------------------------------------------

    def beat_sources(self):
        self.set_title("Источники")

        refs = VGroup(
            txt("M. Jurdziński. Small Progress Measures\n"
                "for Solving Parity Games. STACS 2000.", 20),
            txt("M. Bojańczyk, W. Czerwiński.\n"
                "An Automata Toolbox, главы 1–3.", 20),
            txt("E. Grädel, W. Thomas, T. Wilke (eds.).\n"
                "Automata, Logics, and Infinite Games.\n"
                "LNCS 2500, 2002.", 20),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.42)
        refs.move_to(LEFT * 0.4 + UP * 0.6)

        thanks = txt("Спасибо за внимание", 31, ACCENT)
        thanks.move_to(DOWN * 2.1)

        self.play(LaggedStart(*[FadeIn(r, shift=RIGHT * 0.12) for r in refs],
                              lag_ratio=0.2), run_time=1.0)
        self.play(FadeIn(thanks, shift=UP * 0.12), run_time=0.7)
        self.wait(2.0)
        self.next_slide()
