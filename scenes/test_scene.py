"""
Test scene to verify Manim installation is working correctly.
Run with: manim -pql scenes/test_scene.py TestScene
"""
from manim import *


class TestScene(Scene):
    """A simple test scene to verify Manim is working."""

    def construct(self):
        # Create a circle
        circle = Circle(radius=2, color=BLUE)

        # Create text
        text = Text("Incredibuild Animation", font_size=48)
        text.next_to(circle, UP, buff=0.5)

        # Animate
        self.play(Create(circle), run_time=2)
        self.play(Write(text), run_time=1.5)
        self.play(
            circle.animate.set_fill(BLUE, opacity=0.5),
            run_time=1
        )
        self.wait(1)

        # Transform to square
        square = Square(side_length=4, color=GREEN)
        self.play(Transform(circle, square), run_time=2)
        self.wait(1)


class LogoScene(Scene):
    """Scene for testing logo/branding animations."""

    def construct(self):
        # Placeholder for Incredibuild branding
        title = Text("Incredibuild", font_size=72, color=YELLOW)
        subtitle = Text("Build Acceleration", font_size=36, color=WHITE)
        subtitle.next_to(title, DOWN, buff=0.3)

        group = VGroup(title, subtitle)

        self.play(FadeIn(title, shift=UP), run_time=1.5)
        self.play(FadeIn(subtitle, shift=UP), run_time=1)
        self.wait(2)

        self.play(
            group.animate.scale(0.5).to_edge(UP),
            run_time=1.5
        )
        self.wait(1)
