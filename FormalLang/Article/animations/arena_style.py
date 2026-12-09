"""Общий стиль арен игр чётности для анимаций Manim.

Конвенция совпадает с конспектами:
- вершины игрока 0 --- круги, игрока 1 --- квадраты;
- над вершиной --- метка приоритета;
- аттрактор игрока 1 --- оранжевый, игрока 0 --- зелёный;
- выигрышные области: игрок 0 --- зелёный, игрок 1 --- оранжевый.
"""
from manim import (
    VGroup, Circle, Square, Text, Arrow, ArcBetweenPoints, Arc, BLACK, WHITE,
    GREEN, ORANGE, GREY, YELLOW, UP, DOWN, LEFT, RIGHT,
)

FONT = "DejaVu Sans"
VERTEX_RADIUS = 0.42
EDGE_TIP = 0.12

C_PLAYER0 = GREEN
C_PLAYER1 = ORANGE
C_TARGET = YELLOW


def label(text, font_size=28, color=WHITE):
    return Text(text, font=FONT, font_size=font_size, color=color)


def caption(text, font_size=32, color=WHITE):
    t = Text(text, font=FONT, font_size=font_size, color=color)
    while t.width > 13.0:
        t.scale(0.9)
    t.to_edge(DOWN, buff=0.5)
    return t


def make_vertex(name, priority, player, pos, stroke=WHITE, label_dir=UP):
    """Вершина арены: имя внутри, приоритет сбоку label_dir."""
    common = dict(stroke_color=stroke, stroke_width=3, fill_opacity=1, fill_color=BLACK)
    if player == 0:
        body = Circle(radius=VERTEX_RADIUS, **common)
    else:
        body = Square(side_length=2 * VERTEX_RADIUS, **common)
    body.move_to(pos)
    name_t = label(name, font_size=26)
    name_t.move_to(pos)
    prio_t = label(f"p={priority}", font_size=20, color=GREY)
    prio_t.next_to(body, direction=label_dir, buff=0.15)
    return VGroup(body, name_t, prio_t)


def vertex_body(vgroup):
    return vgroup[0]


def _unit(a, b):
    d = b - a
    norm = (d[0] ** 2 + d[1] ** 2 + d[2] ** 2) ** 0.5
    return d / norm


def make_edge(src, dst, curved=0.0):
    a = vertex_body(src).get_center()
    b = vertex_body(dst).get_center()
    u = _unit(a, b)
    start = a + VERTEX_RADIUS * u
    end = b - VERTEX_RADIUS * u
    if curved > 0.0:
        arr = ArcBetweenPoints(start, end, angle=curved)
        arr.add_tip(tip_length=EDGE_TIP)
    else:
        arr = Arrow(start, end, buff=0, tip_length=EDGE_TIP, stroke_width=2.5)
    arr.set_color(WHITE)
    return arr


def make_loop(vgroup):
    """Петля вокруг вершины (дуга слева от неё)."""
    center = vertex_body(vgroup).get_center()
    loop = Arc(radius=VERTEX_RADIUS * 1.25, angle=4.2)
    loop.move_to(center)
    loop.add_tip(tip_length=EDGE_TIP)
    loop.set_color(WHITE)
    return loop


def highlight(vgroup, color, opacity=0.45):
    body = vertex_body(vgroup)
    body.set_fill(color, opacity=opacity)
    return vgroup


def dim(vgroup):
    body = vertex_body(vgroup)
    body.set_stroke(GREY, opacity=0.35)
    body.set_fill(GREY, opacity=0.15)
    for sub in vgroup[1:]:
        sub.set_opacity(0.35)
    return vgroup
