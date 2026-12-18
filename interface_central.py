"""Identidade visual fixa da Central de Instalação.

O módulo concentra as duas paletas oficiais (clara e escura), a escolha
das fontes e pequenos componentes Tkinter desenhados em Canvas. As cores
não são editáveis pelo usuário: cada tema tem valores fixos e testados
para manter bom contraste.
"""
from __future__ import annotations

import math
import tkinter as tk
import tkinter.font as tkfont

THEMES = ("light", "dark")
DEFAULT_THEME = "light"

PALETTES = {
    "light": {
        "bg": "#F2F6F5",
        "surface": "#FFFFFF",
        "surface_alt": "#E8F0ED",
        "panel": "#E6EEEC",
        "card": "#FFFFFF",
        "card_hover": "#F4FAF8",
        "hover": "#DDECE8",
        "text": "#102A2E",
        "muted": "#50686B",
        "faint": "#708688",
        "accent": "#0B6B66",
        "accent_hover": "#085550",
        "on_accent": "#FFFFFF",
        "accent_soft": "#DCEFEA",
        "accent_soft_hover": "#CDE7E1",
        "on_accent_soft": "#084F4B",
        "icon_bg": "#E2F1EE",
        "icon_fg": "#0B625E",
        "border": "#D4E1DD",
        "border_strong": "#B3C8C2",
        "focus": "#0B6B66",
        "tour_highlight": "#D32F2F",
        "log_bg": "#0B1C1F",
        "log_fg": "#D9EBE7",
        "log_muted": "#92AAA5",
        "log_select": "#1D5555",
        "success": "#14775E",
        "warning": "#9A5B06",
        "error": "#B42318",
        "segment_bg": "#E3ECE9",
        "segment_border": "#D4E1DD",
        "segment_active_bg": "#FFFFFF",
        "segment_active_fg": "#0B5652",
        "segment_fg": "#51696C",
        "entry_bg": "#FFFFFF",
        "entry_fg": "#102A2E",
        "entry_disabled_bg": "#EDF3F1",
        "list_select_bg": "#DCEFEA",
        "list_select_fg": "#102A2E",
        "menu_bg": "#FFFFFF",
        "menu_fg": "#102A2E",
        "menu_active_bg": "#DCEFEA",
        "menu_active_fg": "#084F4B",
        "scrollbar_bg": "#E6EEEC",
        "scrollbar_thumb": "#B3C8C2",
        "scrollbar_hover": "#8CA9A2",
        "placeholder": "#6D8385",
    },
    "dark": {
        "bg": "#0B181B",
        "surface": "#102327",
        "surface_alt": "#122B30",
        "panel": "#0C1D20",
        "card": "#13292E",
        "card_hover": "#183238",
        "hover": "#1A373D",
        "text": "#ECF7F4",
        "muted": "#9BB6B3",
        "faint": "#7E9A97",
        "accent": "#5ED3C7",
        "accent_hover": "#7FE2D7",
        "on_accent": "#04211F",
        "accent_soft": "#123D3B",
        "accent_soft_hover": "#184B48",
        "on_accent_soft": "#A6F0E7",
        "icon_bg": "#183B3F",
        "icon_fg": "#7FE2D7",
        "border": "#203E46",
        "border_strong": "#315962",
        "focus": "#8BE7DD",
        "tour_highlight": "#FF5252",
        "log_bg": "#061214",
        "log_fg": "#D9EBE7",
        "log_muted": "#8FA8A4",
        "log_select": "#1F5654",
        "success": "#6FE0B0",
        "warning": "#F3BE6A",
        "error": "#FF8C8C",
        "segment_bg": "#0E2024",
        "segment_border": "#24424A",
        "segment_active_bg": "#1D3D43",
        "segment_active_fg": "#ECF7F4",
        "segment_fg": "#9BB6B3",
        "entry_bg": "#0D1E22",
        "entry_fg": "#ECF7F4",
        "entry_disabled_bg": "#0B181B",
        "list_select_bg": "#1B4645",
        "list_select_fg": "#ECF7F4",
        "menu_bg": "#13292E",
        "menu_fg": "#ECF7F4",
        "menu_active_bg": "#1D4A48",
        "menu_active_fg": "#ECF7F4",
        "scrollbar_bg": "#102327",
        "scrollbar_thumb": "#2A4A52",
        "scrollbar_hover": "#3A626B",
        "placeholder": "#7E9A97",
    },
}

# Pares usados para validar a legibilidade das duas paletas (WCAG AA).
CONTRAST_PAIRS = (
    ("text", "bg"),
    ("text", "surface"),
    ("text", "card"),
    ("muted", "bg"),
    ("muted", "surface"),
    ("muted", "card"),
    ("muted", "surface_alt"),
    ("accent", "bg"),
    ("accent", "card"),
    ("on_accent", "accent"),
    ("on_accent_soft", "accent_soft"),
    ("icon_fg", "icon_bg"),
    ("segment_active_fg", "segment_active_bg"),
    ("segment_fg", "segment_bg"),
    ("entry_fg", "entry_bg"),
    ("success", "card"),
    ("warning", "card"),
    ("error", "card"),
    ("log_fg", "log_bg"),
    ("log_muted", "log_bg"),
)


def resolve_fonts(root) -> dict:
    """Escolhe as melhores fontes disponíveis, com fallback para Windows 10."""
    available = set(tkfont.families(root))

    def first(*names: str) -> str:
        return next((name for name in names if name in available), "Segoe UI")

    return {
        "display": first(
            "Segoe UI Variable Display", "Segoe UI Semibold", "Segoe UI"
        ),
        "ui": first("Segoe UI Variable Text", "Segoe UI"),
        "mono": first("Cascadia Mono", "Consolas", "Courier New"),
    }


def font_tuple(fonts: dict, role: str, size: int, weight: str | None = None):
    """Monta uma fonte Tkinter a partir do conjunto resolvido."""
    family = fonts[role]
    return (family, size, weight) if weight else (family, size)


def _relative_luminance(color: str) -> float:
    channels = [int(color[i : i + 2], 16) / 255 for i in (1, 3, 5)]

    def linear(value: float) -> float:
        return value / 12.92 if value <= 0.04045 else ((value + 0.055) / 1.055) ** 2.4

    red, green, blue = (linear(value) for value in channels)
    return 0.2126 * red + 0.7152 * green + 0.0722 * blue


def contrast_ratio(foreground: str, background: str) -> float:
    """Razão de contraste WCAG entre duas cores hexadecimais."""
    first = _relative_luminance(foreground)
    second = _relative_luminance(background)
    lighter, darker = max(first, second), min(first, second)
    return (lighter + 0.05) / (darker + 0.05)


def rounded_rect(canvas: tk.Canvas, x1, y1, x2, y2, radius, **kwargs):
    """Desenha um retângulo de cantos arredondados e devolve o item criado."""
    radius = max(0, min(radius, (x2 - x1) / 2, (y2 - y1) / 2))
    if radius == 0:
        return canvas.create_rectangle(x1, y1, x2, y2, **kwargs)
    points = []
    corners = (
        (x2 - radius, y1 + radius, -90, 0),
        (x2 - radius, y2 - radius, 0, 90),
        (x1 + radius, y2 - radius, 90, 180),
        (x1 + radius, y1 + radius, 180, 270),
    )
    for cx, cy, start, end in corners:
        for step in range(7):
            angle = math.radians(start + (end - start) * step / 6)
            points.extend((cx + radius * math.cos(angle), cy + radius * math.sin(angle)))
    return canvas.create_polygon(points, **kwargs)


class PillButton(tk.Canvas):
    """Botão arredondado com estados de foco, hover e desabilitado."""

    def __init__(
        self,
        parent,
        text: str,
        command,
        *,
        tokens: dict,
        font=("Segoe UI", 10, "bold"),
        kind: str = "secondary",
        height: int = 36,
        padding: int = 16,
        min_width: int = 0,
        state: str = "normal",
        bg: str | None = None,
    ):
        self._tokens = tokens
        self._text = text
        self._command = command
        self._kind = kind
        self._state = state
        self._requested_height = height
        self._hovered = False
        self._focused = False
        self._font = tkfont.Font(root=parent, font=font)
        width = max(min_width, self._font.measure(text) + padding * 2)
        super().__init__(
            parent,
            width=width,
            height=height,
            bg=bg or parent["bg"],
            highlightthickness=0,
            bd=0,
            takefocus=1,
            cursor="hand2" if state != "disabled" else "arrow",
        )
        self._requested_width = width
        self.bind("<Configure>", self._on_configure)
        self.bind("<Enter>", self._on_enter)
        self.bind("<Leave>", self._on_leave)
        self.bind("<ButtonRelease-1>", self._on_release)
        self.bind("<FocusIn>", self._on_focus_in)
        self.bind("<FocusOut>", self._on_focus_out)
        self.bind("<space>", self._on_key)
        self.bind("<Return>", self._on_key)
        self._redraw()

    def _on_configure(self, event):
        self._requested_width = event.width
        self._requested_height = event.height
        self._redraw()

    def _on_enter(self, _event=None):
        if self._state == "disabled":
            return
        self._hovered = True
        self._redraw()

    def _on_leave(self, _event=None):
        self._hovered = False
        self._redraw()

    def _on_focus_in(self, _event=None):
        self._focused = True
        self._redraw()

    def _on_focus_out(self, _event=None):
        self._focused = False
        self._hovered = False
        self._redraw()

    def _on_release(self, event):
        if self._state == "disabled":
            return "break"
        if 0 <= event.x <= self.winfo_width() and 0 <= event.y <= self.winfo_height():
            self.focus_set()
            self._invoke()
        return "break"

    def _on_key(self, _event=None):
        if self._state == "disabled":
            return "break"
        self._invoke()
        return "break"

    def _invoke(self):
        if self._state == "disabled":
            return
        if callable(self._command):
            self._command()

    def _palette(self) -> tuple[str, str, str]:
        tokens = self._tokens
        if self._state == "disabled":
            if self._kind == "primary":
                return tokens["surface_alt"], tokens["faint"], tokens["surface_alt"]
            return tokens["surface_alt"], tokens["faint"], tokens["border"]
        if self._kind == "primary":
            background = tokens["accent_hover"] if self._hovered else tokens["accent"]
            return background, tokens["on_accent"], background
        if self._kind == "soft":
            background = (
                tokens["accent_soft_hover"] if self._hovered else tokens["accent_soft"]
            )
            return background, tokens["on_accent_soft"], background
        if self._kind == "ghost":
            background = tokens["surface_alt"] if self._hovered else tokens["bg"]
            return background, tokens["text"], background
        if self._hovered:
            return tokens["surface_alt"], tokens["text"], tokens["border_strong"]
        return tokens["surface"], tokens["text"], tokens["border"]

    def _redraw(self):
        if not self.winfo_exists():
            return
        self.delete("all")
        actual_width = self.winfo_width()
        actual_height = self.winfo_height()
        width = actual_width if actual_width > 1 else self._requested_width
        height = actual_height if actual_height > 1 else self._requested_height
        background, foreground, border = self._palette()
        radius = min(12, height * 0.32)
        rounded_rect(
            self,
            1,
            1,
            width - 1,
            height - 1,
            radius,
            fill=background,
            outline=border,
            width=1,
        )
        if self._focused and self._state != "disabled":
            rounded_rect(
                self,
                1.5,
                1.5,
                width - 1.5,
                height - 1.5,
                radius,
                fill="",
                outline=self._tokens["focus"],
                width=2,
            )
        self.create_text(
            width / 2,
            height / 2 + 1,
            text=self._text,
            fill=foreground,
            font=self._font,
        )

    def configure(self, cnf=None, **kw):
        if isinstance(cnf, dict):
            kw = {**cnf, **kw}
            cnf = None
        if "state" in kw:
            self._state = kw.pop("state")
            self.configure(cursor="hand2" if self._state != "disabled" else "arrow")
            if self._state == "disabled":
                self._hovered = False
            self._redraw()
        if "text" in kw:
            self._text = kw.pop("text")
            self._redraw()
        if cnf is not None:
            return super().configure(cnf)
        if kw:
            return super().configure(**kw)
        return None

    config = configure

    def cget(self, key):
        if key == "state":
            return self._state
        if key == "text":
            return self._text
        return super().cget(key)


class RoundCheck(tk.Canvas):
    """Caixa de seleção arredondada, com foco visível e tecla espaço."""

    def __init__(
        self,
        parent,
        variable: tk.BooleanVar,
        command=None,
        *,
        tokens: dict,
        font=("Segoe UI", 10),
        text: str = "",
        bg: str | None = None,
        size: int = 20,
        state: str = "normal",
    ):
        self._tokens = tokens
        self._variable = variable
        self._command = command
        self._text = text
        self._size = size
        self._state = state
        self._font = tkfont.Font(root=parent, font=font)
        self._pad = 3
        self._gap = 9
        text_width = self._gap + self._font.measure(text) if text else 0
        width = self._pad * 2 + size + text_width
        height = max(size, self._font.metrics("linespace")) + self._pad * 2
        super().__init__(
            parent,
            width=width,
            height=height,
            bg=bg or parent["bg"],
            highlightthickness=0,
            bd=0,
            takefocus=1,
            cursor="hand2" if state != "disabled" else "arrow",
        )
        self._trace = self._variable.trace_add("write", self._on_variable)
        self.bind("<Button-1>", self._on_click)
        self.bind("<space>", self._on_key)
        self.bind("<Return>", self._on_key)
        self.bind("<FocusIn>", self._on_focus_change)
        self.bind("<FocusOut>", self._on_focus_change)
        self.bind("<Destroy>", self._on_destroy)
        self._redraw()

    def _on_variable(self, *_args):
        if self.winfo_exists():
            self._redraw()

    def _on_focus_change(self, _event=None):
        self._redraw()

    def _on_destroy(self, event):
        if event.widget is not self:
            return
        try:
            self._variable.trace_remove("write", self._trace)
        except (tk.TclError, ValueError):
            pass

    def _on_click(self, _event=None):
        if self._state == "disabled":
            return "break"
        self.focus_set()
        self._toggle()
        return "break"

    def _on_key(self, _event=None):
        if self._state == "disabled":
            return "break"
        self._toggle()
        return "break"

    def _toggle(self):
        if self._state == "disabled":
            return
        self._variable.set(not self._variable.get())
        if callable(self._command):
            self._command()

    def _redraw(self):
        if not self.winfo_exists():
            return
        self.delete("all")
        tokens = self._tokens
        width = int(self["width"])
        height = int(self["height"])
        box_x = self._pad
        box_y = (height - self._size) / 2
        checked = bool(self._variable.get())
        disabled = self._state == "disabled"
        radius = self._size * 0.28
        if checked:
            if disabled:
                fill, mark = tokens["border_strong"], tokens["surface"]
            else:
                fill, mark = tokens["accent"], tokens["on_accent"]
        else:
            fill = tokens["entry_disabled_bg"] if disabled else tokens["entry_bg"]
            mark = ""
        rounded_rect(
            self,
            box_x,
            box_y,
            box_x + self._size,
            box_y + self._size,
            radius,
            fill=fill,
            outline=fill if checked else tokens["border_strong"],
            width=1,
        )
        if self.focus_get() is self and not disabled:
            rounded_rect(
                self,
                box_x - 2,
                box_y - 2,
                box_x + self._size + 2,
                box_y + self._size + 2,
                radius + 2,
                fill="",
                outline=tokens["focus"],
                width=1.5,
            )
        if checked:
            stroke = max(1.6, self._size * 0.11)
            self.create_line(
                box_x + self._size * 0.25,
                box_y + self._size * 0.52,
                box_x + self._size * 0.43,
                box_y + self._size * 0.70,
                box_x + self._size * 0.76,
                box_y + self._size * 0.33,
                fill=mark,
                width=stroke,
                capstyle="round",
                joinstyle="round",
            )
        if self._text:
            self.create_text(
                box_x + self._size + self._gap,
                height / 2,
                text=self._text,
                anchor="w",
                fill=tokens["faint"] if disabled else tokens["text"],
                font=self._font,
            )

    def configure(self, cnf=None, **kw):
        if isinstance(cnf, dict):
            kw = {**cnf, **kw}
            cnf = None
        if "state" in kw:
            self._state = kw.pop("state")
            self.configure(cursor="hand2" if self._state != "disabled" else "arrow")
            self._redraw()
        if cnf is not None:
            return super().configure(cnf)
        if kw:
            return super().configure(**kw)
        return None

    config = configure

    def cget(self, key):
        if key == "state":
            return self._state
        return super().cget(key)


class SegmentedToggle(tk.Canvas):
    """Seletor segmentado para duas opções fixas (tema ou idioma)."""

    def __init__(
        self,
        parent,
        options: list[tuple[str, str]],
        value: str,
        on_change,
        *,
        tokens: dict,
        font=("Segoe UI", 9),
        bg: str | None = None,
    ):
        self._choices = list(options)
        self._value = value
        self._on_change = on_change
        self._tokens = tokens
        self._font = tkfont.Font(root=parent, font=font)
        self._font_active = tkfont.Font(root=parent, font=(font[0], font[1], "bold"))
        self._pad = 3
        self._segment_padding = 14
        self._widths = [
            max(self._font_active.measure(label), self._font.measure(label))
            + self._segment_padding * 2
            for _value, label in self._choices
        ]
        height = max(30, self._font.metrics("linespace") + 12)
        super().__init__(
            parent,
            width=sum(self._widths) + self._pad * 2,
            height=height,
            bg=bg or parent["bg"],
            highlightthickness=0,
            bd=0,
            takefocus=1,
            cursor="hand2",
        )
        self._height = height
        self._hover = None
        self.bind("<ButtonRelease-1>", self._on_click)
        self.bind("<Motion>", self._on_motion)
        self.bind("<Leave>", self._on_leave)
        self.bind("<Left>", lambda _e: self._step(-1))
        self.bind("<Right>", lambda _e: self._step(1))
        self.bind("<FocusIn>", lambda _e: self._redraw())
        self.bind("<FocusOut>", lambda _e: self._redraw())
        self._redraw()

    def _segment_at(self, x: float):
        if x < self._pad:
            return None
        cursor = self._pad
        for index, width in enumerate(self._widths):
            if cursor <= x <= cursor + width:
                return index
            cursor += width
        return None

    def _on_click(self, event):
        index = self._segment_at(event.x)
        if index is not None:
            self.focus_set()
            self._select(index)
        return "break"

    def _on_motion(self, event):
        hover = self._segment_at(event.x)
        if hover != self._hover:
            self._hover = hover
            self._redraw()

    def _on_leave(self, _event=None):
        if self._hover is not None:
            self._hover = None
            self._redraw()

    def _step(self, delta: int):
        current = next(
            (i for i, (value, _label) in enumerate(self._choices) if value == self._value),
            0,
        )
        self._select((current + delta) % len(self._choices))
        return "break"

    def _select(self, index: int):
        value = self._choices[index][0]
        if value == self._value:
            return
        previous = self._value
        self._value = value
        self._redraw()
        if callable(self._on_change):
            result = self._on_change(value)
            if result is False:
                self._value = previous
                self._redraw()

    def set_value(self, value: str):
        if any(option == value for option, _label in self._choices):
            self._value = value
            self._redraw()

    def _redraw(self):
        if not self.winfo_exists():
            return
        self.delete("all")
        tokens = self._tokens
        width = int(self["width"])
        height = self._height
        radius = (height - 2) / 2
        rounded_rect(
            self,
            1,
            1,
            width - 1,
            height - 1,
            radius,
            fill=tokens["segment_bg"],
            outline=tokens["segment_border"],
            width=1,
        )
        cursor = self._pad
        for index, ((value, label), segment_width) in enumerate(
            zip(self._choices, self._widths)
        ):
            if value == self._value:
                rounded_rect(
                    self,
                    cursor,
                    self._pad,
                    cursor + segment_width,
                    height - self._pad,
                    (height - self._pad * 2) / 2,
                    fill=tokens["segment_active_bg"],
                    outline="",
                )
            color = (
                tokens["segment_active_fg"]
                if value == self._value
                else tokens["text"]
                if self._hover == index
                else tokens["segment_fg"]
            )
            self.create_text(
                cursor + segment_width / 2,
                height / 2,
                text=label,
                fill=color,
                font=self._font_active if value == self._value else self._font,
            )
            cursor += segment_width
        if self.focus_get() is self:
            rounded_rect(
                self,
                1.5,
                1.5,
                width - 1.5,
                height - 1.5,
                radius,
                fill="",
                outline=tokens["focus"],
                width=2,
            )


class IconTile(tk.Canvas):
    """Bloco arredondado para o ícone do programa ou a extensão do arquivo."""

    def __init__(
        self,
        parent,
        *,
        tokens: dict,
        text: str,
        image=None,
        size: int = 52,
        font=("Segoe UI", 10, "bold"),
    ):
        super().__init__(
            parent,
            width=size,
            height=size,
            bg=parent["bg"],
            highlightthickness=0,
            bd=0,
        )
        self._image = image
        rounded_rect(
            self,
            1,
            1,
            size - 1,
            size - 1,
            size * 0.26,
            fill=tokens["icon_bg"],
            outline=tokens["icon_bg"],
        )
        if image is not None:
            self.create_image(size / 2, size / 2, image=image)
        else:
            self.create_text(
                size / 2,
                size / 2,
                text=text,
                fill=tokens["icon_fg"],
                font=font,
            )


def create_brand_mark(
    parent, tokens: dict, *, size: int = 46, bg: str | None = None
) -> tk.Canvas:
    """Marca da Central: seta de instalação descendo para uma bandeja."""
    canvas = tk.Canvas(
        parent,
        width=size,
        height=size,
        bg=bg or parent["bg"],
        highlightthickness=0,
        bd=0,
    )
    rounded_rect(
        canvas,
        1,
        1,
        size - 1,
        size - 1,
        size * 0.28,
        fill=tokens["accent"],
        outline=tokens["accent"],
    )
    scale = size / 48.0
    foreground = tokens["on_accent"]
    stroke = max(2.0, round(3.2 * scale, 2))
    canvas.create_line(
        24 * scale,
        11 * scale,
        24 * scale,
        29 * scale,
        fill=foreground,
        width=stroke,
        capstyle="round",
    )
    canvas.create_line(
        16.5 * scale,
        22 * scale,
        24 * scale,
        29.5 * scale,
        31.5 * scale,
        22 * scale,
        fill=foreground,
        width=stroke,
        capstyle="round",
        joinstyle="round",
    )
    canvas.create_line(
        12.5 * scale,
        32 * scale,
        12.5 * scale,
        36.5 * scale,
        35.5 * scale,
        36.5 * scale,
        35.5 * scale,
        32 * scale,
        fill=foreground,
        width=stroke,
        capstyle="round",
        joinstyle="round",
    )
    return canvas
