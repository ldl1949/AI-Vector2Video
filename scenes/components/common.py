"""
Common reusable components and utilities for Incredibuild animations.
"""
from manim import *


# Incredibuild Brand Colors (placeholder - update with actual brand colors)
INCREDIBUILD_ORANGE = "#FF6B00"
INCREDIBUILD_BLUE = "#0066CC"
INCREDIBUILD_DARK = "#1A1A2E"
INCREDIBUILD_LIGHT = "#F0F0F0"


def create_section_title(text: str, font_size: int = 64) -> Text:
    """Create a styled section title."""
    return Text(
        text,
        font_size=font_size,
        color=INCREDIBUILD_ORANGE,
        weight=BOLD
    )


def create_subtitle(text: str, font_size: int = 36) -> Text:
    """Create a styled subtitle."""
    return Text(
        text,
        font_size=font_size,
        color=WHITE
    )


def create_code_block(code: str, language: str = "python") -> Code:
    """Create a styled code block."""
    return Code(
        code=code,
        language=language,
        background="window",
        font_size=24,
        line_spacing=0.5
    )


def create_bullet_list(items: list[str], font_size: int = 28) -> VGroup:
    """Create a bullet point list."""
    bullets = VGroup()
    for item in items:
        bullet = Text(f"• {item}", font_size=font_size, color=WHITE)
        bullets.add(bullet)
    bullets.arrange(DOWN, aligned_edge=LEFT, buff=0.3)
    return bullets


class AnimatedArrow(VGroup):
    """An arrow that can animate its growth."""

    def __init__(self, start, end, color=WHITE, **kwargs):
        super().__init__(**kwargs)
        self.arrow = Arrow(start, end, color=color, buff=0)
        self.add(self.arrow)


class BuildNode(VGroup):
    """Represents a build node in compilation visualizations."""

    def __init__(
        self,
        label: str,
        color=INCREDIBUILD_BLUE,
        radius: float = 0.5,
        **kwargs
    ):
        super().__init__(**kwargs)
        self.circle = Circle(radius=radius, color=color)
        self.circle.set_fill(color, opacity=0.3)
        self.label = Text(label, font_size=20, color=WHITE)
        self.label.move_to(self.circle.get_center())
        self.add(self.circle, self.label)


class ServerIcon(VGroup):
    """Visual representation of a server/computer."""

    def __init__(self, scale: float = 1.0, color=INCREDIBUILD_BLUE, **kwargs):
        super().__init__(**kwargs)

        # Main body
        body = RoundedRectangle(
            width=1.5 * scale,
            height=1.0 * scale,
            corner_radius=0.1,
            color=color
        )
        body.set_fill(color, opacity=0.3)

        # Screen lines
        line1 = Line(LEFT * 0.5 * scale, RIGHT * 0.5 * scale, color=WHITE)
        line1.shift(UP * 0.2 * scale)
        line2 = Line(LEFT * 0.5 * scale, RIGHT * 0.3 * scale, color=WHITE)
        line2.shift(DOWN * 0.1 * scale)

        self.add(body, line1, line2)


class ProgressBar(VGroup):
    """Animated progress bar."""

    def __init__(
        self,
        width: float = 4.0,
        height: float = 0.3,
        color=INCREDIBUILD_ORANGE,
        **kwargs
    ):
        super().__init__(**kwargs)
        self.width = width
        self.height = height
        self.color = color

        # Background
        self.bg = Rectangle(
            width=width,
            height=height,
            color=WHITE,
            stroke_width=2
        )
        self.bg.set_fill(GREY_D, opacity=0.5)

        # Progress fill (starts at 0)
        self.fill = Rectangle(
            width=0.01,
            height=height * 0.8,
            color=color
        )
        self.fill.set_fill(color, opacity=1)
        self.fill.align_to(self.bg, LEFT)
        self.fill.shift(RIGHT * 0.05)

        self.add(self.bg, self.fill)

    def set_progress(self, progress: float) -> Animation:
        """Return animation to set progress (0.0 to 1.0)."""
        target_width = self.width * progress * 0.95
        return self.fill.animate.stretch_to_fit_width(max(0.01, target_width))
