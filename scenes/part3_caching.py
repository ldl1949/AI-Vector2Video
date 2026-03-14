"""
Part 3: Caching Accelerates Repeat Builds
Shows how the shared cache cluster speeds up builds:
1. First build - objects are compiled and cached
2. Second build - cache hits skip recompilation
3. Another developer - benefits from the same cache
4. Dramatic speedup visualization
"""
from manim import *
import numpy as np

# Incredibuild Brand Colors (from incredibuild.com)
IB_GREEN = "#01EB9C"           # Primary accent
IB_DARK = "#0A0A0B"            # Background
IB_BORDER = "#505054"          # Subtle borders
IB_MUTED = "#B0B0B5"           # Muted text
INCREDIBUILD_ORANGE = IB_GREEN  # Primary accent (coordinator)
INCREDIBUILD_BLUE = "#4A9EFF"   # Developer machines
INCREDIBUILD_GREEN = "#01EB9C"  # CI machines / success
INCREDIBUILD_PURPLE = "#9966FF" # Cache cluster
TASK_YELLOW = "#FFD700"
CACHE_CYAN = "#00CED1"


class MachineIcon(VGroup):
    """Visual representation of a computer/server."""

    def __init__(
        self,
        label: str = "",
        machine_type: str = "default",
        scale: float = 1.0,
        **kwargs
    ):
        super().__init__(**kwargs)

        colors = {
            "coordinator": INCREDIBUILD_ORANGE,
            "developer": INCREDIBUILD_BLUE,
            "ci": INCREDIBUILD_GREEN,
            "cache": INCREDIBUILD_PURPLE,
            "default": WHITE
        }
        self.machine_color = colors.get(machine_type, WHITE)

        self.monitor = RoundedRectangle(
            width=1.4 * scale,
            height=1.0 * scale,
            corner_radius=0.08 * scale,
            color=self.machine_color,
            stroke_width=3
        )

        self.screen = Rectangle(
            width=1.2 * scale,
            height=0.75 * scale,
            color=self.machine_color,
            fill_opacity=0.15,
            stroke_width=0
        )
        self.screen.move_to(self.monitor.get_center() + UP * 0.05 * scale)

        stand_neck = Rectangle(
            width=0.2 * scale,
            height=0.2 * scale,
            color=self.machine_color,
            fill_opacity=0.5,
            stroke_width=2
        )
        stand_neck.next_to(self.monitor, DOWN, buff=0)

        stand_base = Rectangle(
            width=0.6 * scale,
            height=0.08 * scale,
            color=self.machine_color,
            fill_opacity=0.5,
            stroke_width=2
        )
        stand_base.next_to(stand_neck, DOWN, buff=0)

        self.add(self.monitor, self.screen, stand_neck, stand_base)

        if label:
            self.label_text = Text(label, font_size=18 * scale, color=self.machine_color)
            self.label_text.next_to(stand_base, DOWN, buff=0.12 * scale)
            self.add(self.label_text)

        self.scale_factor = scale


class CacheCluster(VGroup):
    """Visual representation of the 3-machine cache cluster."""

    def __init__(self, scale: float = 1.0, **kwargs):
        super().__init__(**kwargs)

        # Three cache machines in a triangle
        self.machines = VGroup()
        positions = [
            UP * 0.8 * scale,
            DOWN * 0.5 * scale + LEFT * 0.8 * scale,
            DOWN * 0.5 * scale + RIGHT * 0.8 * scale,
        ]

        for i, pos in enumerate(positions):
            machine = MachineIcon(label="", machine_type="cache", scale=0.5 * scale)
            machine.move_to(pos)
            self.machines.add(machine)

        # Connections between cache machines
        self.connections = VGroup()
        for i in range(3):
            j = (i + 1) % 3
            line = Line(
                self.machines[i].get_center(),
                self.machines[j].get_center(),
                color=INCREDIBUILD_PURPLE,
                stroke_width=2 * scale,
                stroke_opacity=0.6
            )
            self.connections.add(line)

        # Database icon in center
        self.db_icon = VGroup()
        cylinder_body = Rectangle(
            width=0.5 * scale,
            height=0.4 * scale,
            color=CACHE_CYAN,
            fill_opacity=0.8,
            stroke_width=2
        )
        cylinder_top = Ellipse(
            width=0.5 * scale,
            height=0.15 * scale,
            color=CACHE_CYAN,
            fill_opacity=0.9,
            stroke_width=2
        )
        cylinder_top.next_to(cylinder_body, UP, buff=-0.02 * scale)
        self.db_icon.add(cylinder_body, cylinder_top)

        self.add(self.connections, self.machines, self.db_icon)

        # Label
        self.cluster_label = Text("Cache Cluster", font_size=20 * scale, color=INCREDIBUILD_PURPLE)
        self.cluster_label.next_to(self, DOWN, buff=0.3 * scale)
        self.add(self.cluster_label)


class BuildTask(VGroup):
    """Visual representation of a build task."""

    def __init__(self, label: str = "", scale: float = 1.0, cached: bool = False, **kwargs):
        super().__init__(**kwargs)

        color = CACHE_CYAN if cached else TASK_YELLOW

        self.box = RoundedRectangle(
            width=0.5 * scale,
            height=0.35 * scale,
            corner_radius=0.05 * scale,
            color=color,
            fill_opacity=0.9,
            stroke_width=2,
            stroke_color=WHITE
        )

        if label:
            self.label = Text(label, font_size=12 * scale, color=BLACK)
            self.label.move_to(self.box.get_center())
            self.add(self.box, self.label)
        else:
            self.add(self.box)

        self.is_cached = cached


class CacheEntry(VGroup):
    """Visual representation of a cached object."""

    def __init__(self, label: str = "", scale: float = 1.0, **kwargs):
        super().__init__(**kwargs)

        self.box = RoundedRectangle(
            width=0.45 * scale,
            height=0.3 * scale,
            corner_radius=0.04 * scale,
            color=CACHE_CYAN,
            fill_opacity=0.85,
            stroke_width=2,
            stroke_color=WHITE
        )

        if label:
            self.label = Text(label, font_size=10 * scale, color=BLACK)
            self.label.move_to(self.box.get_center())
            self.add(self.box, self.label)
        else:
            self.add(self.box)


class Part3_CacheIntro(Scene):
    """Introduce the cache cluster concept."""

    def construct(self):
        # Title
        title = Text("Incredibuild", font_size=36, color=INCREDIBUILD_ORANGE, weight=BOLD)
        title.to_edge(UP, buff=0.3)
        self.add(title)

        section_title = Text("Shared Build Cache", font_size=40, color=INCREDIBUILD_PURPLE, weight=BOLD)
        section_title.next_to(title, DOWN, buff=0.5)

        self.play(Write(section_title), run_time=1)

        # Cache cluster appears
        cache_cluster = CacheCluster(scale=1.2)
        cache_cluster.move_to(ORIGIN)

        self.play(FadeIn(cache_cluster, scale=0.7), run_time=1.2)

        # Explanation
        explain = VGroup(
            Text("Stores compiled objects across all builds", font_size=24, color=WHITE),
            Text("Shared by all developers and CI systems", font_size=24, color=WHITE),
        )
        explain.arrange(DOWN, buff=0.25)
        explain.to_edge(DOWN, buff=0.8)

        self.play(FadeIn(explain[0]), run_time=0.6)
        self.play(FadeIn(explain[1]), run_time=0.6)

        self.wait(2)

        self.play(
            FadeOut(section_title),
            FadeOut(explain),
            cache_cluster.animate.scale(0.6).move_to(RIGHT * 4 + UP * 1),
            run_time=1
        )


class Part3_FirstBuild(Scene):
    """First build - objects get compiled and cached."""

    def construct(self):
        # Title
        title = Text("Incredibuild", font_size=36, color=INCREDIBUILD_ORANGE, weight=BOLD)
        title.to_edge(UP, buff=0.3)
        self.add(title)

        # Cache cluster (smaller, on the right)
        cache_cluster = CacheCluster(scale=0.8)
        cache_cluster.move_to(RIGHT * 4.5 + UP * 0.5)
        self.add(cache_cluster)

        # Developer machine
        dev1 = MachineIcon(label="Developer A", machine_type="developer", scale=0.8)
        dev1.move_to(LEFT * 4 + DOWN * 0.5)
        self.add(dev1)

        # Coordinator (simplified, small)
        coord = MachineIcon(label="", machine_type="coordinator", scale=0.5)
        coord.move_to(UP * 2)
        self.add(coord)

        # Connection lines
        conn1 = Line(dev1.get_center(), coord.get_center(), color=GREY_D, stroke_width=1.5, stroke_opacity=0.4)
        conn2 = DashedLine(coord.get_center(), cache_cluster.get_center(), color=INCREDIBUILD_PURPLE, stroke_width=2, stroke_opacity=0.5)
        self.add(conn1, conn2)

        # Step indicator
        step = Text("First Build: Cache is Empty", font_size=28, color=WHITE)
        step.next_to(title, DOWN, buff=0.4)
        self.play(Write(step), run_time=0.8)

        # Empty cache indicator
        empty_label = Text("Empty", font_size=16, color=GREY_B)
        empty_label.next_to(cache_cluster.db_icon, RIGHT, buff=0.2)
        self.play(FadeIn(empty_label), run_time=0.4)

        # Create build tasks
        tasks = VGroup()
        task_names = ["main.cpp", "utils.cpp", "render.cpp", "audio.cpp", "net.cpp", "ui.cpp"]

        for name in task_names:
            task = BuildTask(label=name[:6], scale=1.0)
            task.move_to(dev1.get_center() + UP * 0.5)
            tasks.add(task)

        # Tasks appear
        self.play(
            LaggedStart(*[FadeIn(t, scale=0.5) for t in tasks], lag_ratio=0.1),
            run_time=0.8
        )

        # Spread tasks out
        spread_positions = [
            dev1.get_center() + UP * 1.2 + LEFT * 0.3,
            dev1.get_center() + UP * 1.5,
            dev1.get_center() + UP * 1.3 + RIGHT * 0.3,
            dev1.get_center() + UP * 0.9 + LEFT * 0.4,
            dev1.get_center() + UP * 1.1 + RIGHT * 0.4,
            dev1.get_center() + UP * 1.6 + LEFT * 0.1,
        ]

        self.play(
            *[t.animate.move_to(p) for t, p in zip(tasks, spread_positions)],
            run_time=0.6
        )

        # Tasks get compiled (turn green)
        compile_text = Text("Compiling...", font_size=20, color=TASK_YELLOW)
        compile_text.next_to(dev1, DOWN, buff=0.3)
        self.play(FadeIn(compile_text), run_time=0.3)

        self.play(
            *[t.box.animate.set_fill(INCREDIBUILD_GREEN, opacity=0.9) for t in tasks],
            run_time=1.5
        )

        compiled_text = Text("Compiled!", font_size=20, color=INCREDIBUILD_GREEN)
        compiled_text.next_to(dev1, DOWN, buff=0.3)
        self.play(Transform(compile_text, compiled_text), run_time=0.3)

        self.wait(0.5)

        # Now store in cache
        store_text = Text("Storing in cache...", font_size=20, color=CACHE_CYAN)
        store_text.move_to(compile_text.get_center())

        self.play(
            FadeOut(compile_text),
            FadeIn(store_text),
            run_time=0.3
        )

        # Animate tasks flowing to cache
        # Create cache entries
        cache_entries = VGroup()
        for name in task_names:
            entry = CacheEntry(label=name[:4], scale=1.0)
            cache_entries.add(entry)

        # Tasks transform and flow to cache
        cache_positions = [
            cache_cluster.db_icon.get_center() + UP * 0.3 + LEFT * 0.25,
            cache_cluster.db_icon.get_center() + UP * 0.3 + RIGHT * 0.25,
            cache_cluster.db_icon.get_center() + LEFT * 0.3,
            cache_cluster.db_icon.get_center() + RIGHT * 0.3,
            cache_cluster.db_icon.get_center() + DOWN * 0.3 + LEFT * 0.25,
            cache_cluster.db_icon.get_center() + DOWN * 0.3 + RIGHT * 0.25,
        ]

        # Move tasks toward cache cluster
        self.play(
            *[t.animate.move_to(cache_cluster.get_center()) for t in tasks],
            run_time=0.8
        )

        # Transform into cache entries
        for entry, pos in zip(cache_entries, cache_positions):
            entry.move_to(pos)

        self.play(
            FadeOut(tasks),
            FadeOut(empty_label),
            LaggedStart(*[FadeIn(e, scale=0.5) for e in cache_entries], lag_ratio=0.1),
            run_time=0.8
        )

        # Cache now populated
        cached_label = Text("6 objects cached", font_size=16, color=CACHE_CYAN)
        cached_label.next_to(cache_cluster, DOWN, buff=0.6)
        self.play(
            FadeOut(store_text),
            FadeIn(cached_label),
            run_time=0.5
        )

        self.wait(1.5)

        # Store references
        self.cache_entries = cache_entries
        self.cached_label = cached_label


class Part3_SecondBuild(Scene):
    """Second build - cache hits, no recompilation needed."""

    def construct(self):
        # Title
        title = Text("Incredibuild", font_size=36, color=INCREDIBUILD_ORANGE, weight=BOLD)
        title.to_edge(UP, buff=0.3)
        self.add(title)

        # Cache cluster with entries
        cache_cluster = CacheCluster(scale=0.8)
        cache_cluster.move_to(RIGHT * 4.5 + UP * 0.5)

        cache_entries = VGroup()
        task_names = ["main", "util", "rend", "audi", "net", "ui"]
        cache_positions = [
            cache_cluster.db_icon.get_center() + UP * 0.3 + LEFT * 0.25,
            cache_cluster.db_icon.get_center() + UP * 0.3 + RIGHT * 0.25,
            cache_cluster.db_icon.get_center() + LEFT * 0.3,
            cache_cluster.db_icon.get_center() + RIGHT * 0.3,
            cache_cluster.db_icon.get_center() + DOWN * 0.3 + LEFT * 0.25,
            cache_cluster.db_icon.get_center() + DOWN * 0.3 + RIGHT * 0.25,
        ]

        for name, pos in zip(task_names, cache_positions):
            entry = CacheEntry(label=name, scale=1.0)
            entry.move_to(pos)
            cache_entries.add(entry)

        self.add(cache_cluster, cache_entries)

        # Developer A machine (same developer, rebuilding)
        dev1 = MachineIcon(label="Developer A", machine_type="developer", scale=0.8)
        dev1.move_to(LEFT * 4 + DOWN * 0.5)
        self.add(dev1)

        # Coordinator
        coord = MachineIcon(label="", machine_type="coordinator", scale=0.5)
        coord.move_to(UP * 2)
        self.add(coord)

        # Connections
        conn1 = Line(dev1.get_center(), coord.get_center(), color=GREY_D, stroke_width=1.5, stroke_opacity=0.4)
        conn2 = DashedLine(coord.get_center(), cache_cluster.get_center(), color=INCREDIBUILD_PURPLE, stroke_width=2, stroke_opacity=0.5)
        self.add(conn1, conn2)

        cached_label = Text("6 objects cached", font_size=16, color=CACHE_CYAN)
        cached_label.next_to(cache_cluster, DOWN, buff=0.6)
        self.add(cached_label)

        # Step indicator
        step = Text("Second Build: Cache Hits!", font_size=28, color=CACHE_CYAN)
        step.next_to(title, DOWN, buff=0.4)
        self.play(Write(step), run_time=0.8)

        # Build tasks appear
        tasks = VGroup()
        for name in ["main", "util", "rend", "audi", "net", "ui"]:
            task = BuildTask(label=name, scale=1.0)
            task.move_to(dev1.get_center() + UP * 0.5)
            tasks.add(task)

        spread_positions = [
            dev1.get_center() + UP * 1.2 + LEFT * 0.3,
            dev1.get_center() + UP * 1.5,
            dev1.get_center() + UP * 1.3 + RIGHT * 0.3,
            dev1.get_center() + UP * 0.9 + LEFT * 0.4,
            dev1.get_center() + UP * 1.1 + RIGHT * 0.4,
            dev1.get_center() + UP * 1.6 + LEFT * 0.1,
        ]

        self.play(
            LaggedStart(*[FadeIn(t, scale=0.5) for t in tasks], lag_ratio=0.1),
            run_time=0.6
        )

        self.play(
            *[t.animate.move_to(p) for t, p in zip(tasks, spread_positions)],
            run_time=0.5
        )

        # Check cache
        check_text = Text("Checking cache...", font_size=20, color=CACHE_CYAN)
        check_text.next_to(dev1, DOWN, buff=0.3)
        self.play(FadeIn(check_text), run_time=0.3)

        # Highlight connection to cache
        self.play(
            conn2.animate.set_stroke(CACHE_CYAN, width=4, opacity=1),
            run_time=0.4
        )

        # Cache hit indicators
        hit_flashes = []
        for entry in cache_entries:
            flash = Flash(entry, color=CACHE_CYAN, line_length=0.2, flash_radius=0.3)
            hit_flashes.append(flash)

        self.play(*hit_flashes, run_time=0.6)

        # All tasks instantly become cache-retrieved (cyan)
        hit_text = Text("Cache HIT! (all 6 objects)", font_size=20, color=CACHE_CYAN, weight=BOLD)
        hit_text.move_to(check_text.get_center())

        self.play(
            FadeOut(check_text),
            FadeIn(hit_text),
            *[t.box.animate.set_fill(CACHE_CYAN, opacity=0.9) for t in tasks],
            run_time=0.5
        )

        # Add "CACHED" badges to tasks
        cached_badges = VGroup()
        for task in tasks:
            badge = Text("✓", font_size=14, color=WHITE, weight=BOLD)
            badge.move_to(task.get_corner(UR) + LEFT * 0.05 + DOWN * 0.05)
            cached_badges.add(badge)

        self.play(
            LaggedStart(*[FadeIn(b, scale=2) for b in cached_badges], lag_ratio=0.1),
            run_time=0.5
        )

        # No compilation needed message
        skip_text = Text("No recompilation needed!", font_size=24, color=INCREDIBUILD_GREEN)
        skip_text.move_to(ORIGIN + DOWN * 2.5)

        self.play(FadeIn(skip_text, scale=0.8), run_time=0.5)

        self.wait(2)


class Part3_AnotherDeveloper(Scene):
    """Another developer benefits from the same cache."""

    def construct(self):
        # Title
        title = Text("Incredibuild", font_size=36, color=INCREDIBUILD_ORANGE, weight=BOLD)
        title.to_edge(UP, buff=0.3)
        self.add(title)

        # Cache cluster with entries (center-right)
        cache_cluster = CacheCluster(scale=0.8)
        cache_cluster.move_to(RIGHT * 3 + UP * 0.5)

        cache_entries = VGroup()
        task_names = ["main", "util", "rend", "audi", "net", "ui"]
        cache_positions = [
            cache_cluster.db_icon.get_center() + UP * 0.3 + LEFT * 0.25,
            cache_cluster.db_icon.get_center() + UP * 0.3 + RIGHT * 0.25,
            cache_cluster.db_icon.get_center() + LEFT * 0.3,
            cache_cluster.db_icon.get_center() + RIGHT * 0.3,
            cache_cluster.db_icon.get_center() + DOWN * 0.3 + LEFT * 0.25,
            cache_cluster.db_icon.get_center() + DOWN * 0.3 + RIGHT * 0.25,
        ]

        for name, pos in zip(task_names, cache_positions):
            entry = CacheEntry(label=name, scale=1.0)
            entry.move_to(pos)
            cache_entries.add(entry)

        self.add(cache_cluster, cache_entries)

        # Developer A (faded, already built)
        dev1 = MachineIcon(label="Dev A", machine_type="developer", scale=0.6)
        dev1.move_to(LEFT * 5 + UP * 1.5)
        dev1.set_opacity(0.4)

        # Developer B (new, prominent)
        dev2 = MachineIcon(label="Developer B", machine_type="developer", scale=0.8)
        dev2.move_to(LEFT * 4 + DOWN * 1)

        # Developer C
        dev3 = MachineIcon(label="Dev C", machine_type="developer", scale=0.6)
        dev3.move_to(LEFT * 5 + DOWN * 2.5)
        dev3.set_opacity(0.4)

        self.add(dev1, dev3)

        # Step indicator
        step = Text("Team Benefit: Shared Cache", font_size=28, color=WHITE)
        step.next_to(title, DOWN, buff=0.4)
        self.play(Write(step), run_time=0.8)

        # Developer B appears (new team member)
        new_dev_label = Text("New team member joins...", font_size=20, color=INCREDIBUILD_BLUE)
        new_dev_label.next_to(dev2, LEFT, buff=0.3)

        self.play(
            FadeIn(dev2, scale=0.8),
            FadeIn(new_dev_label),
            run_time=0.8
        )

        self.wait(0.5)

        # Connection to cache
        conn = DashedLine(
            dev2.get_center(),
            cache_cluster.get_center(),
            color=INCREDIBUILD_PURPLE,
            stroke_width=2
        )
        self.play(Create(conn), run_time=0.5)

        # Build tasks
        tasks = VGroup()
        for name in ["main", "util", "rend", "audi", "net", "ui"]:
            task = BuildTask(label=name, scale=0.9)
            task.move_to(dev2.get_center() + UP * 0.3)
            tasks.add(task)

        self.play(
            LaggedStart(*[FadeIn(t, scale=0.5) for t in tasks], lag_ratio=0.08),
            FadeOut(new_dev_label),
            run_time=0.6
        )

        # Instant cache hit
        self.play(
            conn.animate.set_stroke(CACHE_CYAN, width=4, opacity=1),
            *[Flash(e, color=CACHE_CYAN, line_length=0.15) for e in cache_entries],
            run_time=0.5
        )

        # Tasks turn cyan (cached)
        self.play(
            *[t.box.animate.set_fill(CACHE_CYAN, opacity=0.9) for t in tasks],
            run_time=0.4
        )

        # Instant result
        result_text = Text("Instant build from cache!", font_size=24, color=CACHE_CYAN, weight=BOLD)
        result_text.next_to(dev2, DOWN, buff=0.4)

        self.play(FadeIn(result_text, scale=0.8), run_time=0.5)

        self.wait(0.5)

        # Show all devs benefiting
        benefit_text = Text("Everyone benefits from compiled work", font_size=22, color=WHITE)
        benefit_text.to_edge(DOWN, buff=0.6)

        # Highlight all devs
        self.play(
            dev1.animate.set_opacity(1),
            dev3.animate.set_opacity(1),
            FadeIn(benefit_text),
            run_time=0.6
        )

        # Connections from all devs to cache
        conn1 = DashedLine(dev1.get_center(), cache_cluster.get_center(), color=CACHE_CYAN, stroke_width=2, stroke_opacity=0.6)
        conn3 = DashedLine(dev3.get_center(), cache_cluster.get_center(), color=CACHE_CYAN, stroke_width=2, stroke_opacity=0.6)

        self.play(Create(conn1), Create(conn3), run_time=0.5)

        self.wait(2)


class Part3_SpeedComparison(Scene):
    """Visual comparison: with cache vs without cache."""

    def construct(self):
        # Title
        title = Text("Incredibuild", font_size=36, color=INCREDIBUILD_ORANGE, weight=BOLD)
        title.to_edge(UP, buff=0.3)
        self.add(title)

        section_title = Text("Build Time Comparison", font_size=32, color=WHITE)
        section_title.next_to(title, DOWN, buff=0.4)
        self.play(Write(section_title), run_time=0.8)

        # Two scenarios side by side
        # Left: Without cache (full compile)
        # Right: With cache (cache hit)

        left_label = Text("Without Cache", font_size=24, color=TASK_YELLOW)
        left_label.move_to(LEFT * 3.5 + UP * 1.5)

        right_label = Text("With Cache", font_size=24, color=CACHE_CYAN)
        right_label.move_to(RIGHT * 3.5 + UP * 1.5)

        self.play(FadeIn(left_label), FadeIn(right_label), run_time=0.5)

        # Progress bars
        bar_width = 5
        bar_height = 0.6

        # Left bar (slow)
        left_bar_bg = Rectangle(width=bar_width, height=bar_height, color=WHITE, stroke_width=2)
        left_bar_bg.set_fill(GREY_D, opacity=0.3)
        left_bar_bg.move_to(LEFT * 3.5 + UP * 0.5)

        left_bar_fill = Rectangle(width=0.01, height=bar_height * 0.8, color=TASK_YELLOW)
        left_bar_fill.set_fill(TASK_YELLOW, opacity=1)
        left_bar_fill.align_to(left_bar_bg, LEFT).shift(RIGHT * 0.05)

        left_time = Text("0:00", font_size=20, color=WHITE)
        left_time.next_to(left_bar_bg, DOWN, buff=0.2)

        # Right bar (fast)
        right_bar_bg = Rectangle(width=bar_width, height=bar_height, color=WHITE, stroke_width=2)
        right_bar_bg.set_fill(GREY_D, opacity=0.3)
        right_bar_bg.move_to(RIGHT * 3.5 + UP * 0.5)

        right_bar_fill = Rectangle(width=0.01, height=bar_height * 0.8, color=CACHE_CYAN)
        right_bar_fill.set_fill(CACHE_CYAN, opacity=1)
        right_bar_fill.align_to(right_bar_bg, LEFT).shift(RIGHT * 0.05)

        right_time = Text("0:00", font_size=20, color=WHITE)
        right_time.next_to(right_bar_bg, DOWN, buff=0.2)

        self.play(
            FadeIn(left_bar_bg), FadeIn(left_bar_fill), FadeIn(left_time),
            FadeIn(right_bar_bg), FadeIn(right_bar_fill), FadeIn(right_time),
            run_time=0.5
        )

        # Start indicator
        start_text = Text("Build Started", font_size=18, color=GREY_B)
        start_text.move_to(DOWN * 0.5)
        self.play(FadeIn(start_text), run_time=0.3)

        # Animate both bars, but right one finishes MUCH faster
        # Right bar completes quickly (cache hit)

        # Create time text replacements
        right_time_02 = Text("0:02", font_size=20, color=CACHE_CYAN)
        right_time_02.next_to(right_bar_bg, DOWN, buff=0.2)

        left_time_08 = Text("0:08", font_size=20, color=WHITE)
        left_time_08.next_to(left_bar_bg, DOWN, buff=0.2)

        self.play(
            right_bar_fill.animate.stretch_to_fit_width(bar_width * 0.95),
            Transform(right_time, right_time_02),
            left_bar_fill.animate.stretch_to_fit_width(bar_width * 0.15),
            Transform(left_time, left_time_08),
            run_time=1.5
        )

        # Right complete
        right_complete = Text("✓ Complete!", font_size=20, color=CACHE_CYAN, weight=BOLD)
        right_complete.next_to(right_bar_bg, RIGHT, buff=0.3)
        self.play(FadeIn(right_complete, scale=1.5), run_time=0.3)

        # Left continues...
        left_time_25 = Text("0:25", font_size=20, color=WHITE)
        left_time_25.next_to(left_bar_bg, DOWN, buff=0.2)
        self.play(
            left_bar_fill.animate.stretch_to_fit_width(bar_width * 0.5),
            Transform(left_time, left_time_25),
            run_time=1.5
        )

        left_time_42 = Text("0:42", font_size=20, color=WHITE)
        left_time_42.next_to(left_bar_bg, DOWN, buff=0.2)
        self.play(
            left_bar_fill.animate.stretch_to_fit_width(bar_width * 0.8),
            Transform(left_time, left_time_42),
            run_time=1.5
        )

        left_time_55 = Text("0:55", font_size=20, color=TASK_YELLOW)
        left_time_55.next_to(left_bar_bg, DOWN, buff=0.2)
        self.play(
            left_bar_fill.animate.stretch_to_fit_width(bar_width * 0.95),
            Transform(left_time, left_time_55),
            run_time=1
        )

        # Left complete
        left_complete = Text("✓ Complete", font_size=20, color=TASK_YELLOW)
        left_complete.next_to(left_bar_bg, RIGHT, buff=0.3)
        self.play(FadeIn(left_complete), run_time=0.3)

        self.play(FadeOut(start_text), run_time=0.2)

        # Comparison summary
        speedup = Text("27x faster with cache!", font_size=36, color=INCREDIBUILD_GREEN, weight=BOLD)
        speedup.move_to(DOWN * 1.5)

        self.play(FadeIn(speedup, scale=0.8), run_time=0.8)

        self.wait(2)


class Part3_Summary(Scene):
    """Summary of caching benefits."""

    def construct(self):
        # Title
        title = Text("Incredibuild", font_size=36, color=INCREDIBUILD_ORANGE, weight=BOLD)
        title.to_edge(UP, buff=0.3)
        self.add(title)

        # Summary title
        summary_title = Text("Cache Benefits", font_size=40, color=INCREDIBUILD_PURPLE, weight=BOLD)
        summary_title.next_to(title, DOWN, buff=0.5)

        self.play(FadeIn(summary_title, scale=0.8), run_time=0.8)

        # Benefits list
        benefits = VGroup(
            Text("✓ Compiled once, reused everywhere", font_size=26, color=WHITE),
            Text("✓ Shared across all developers", font_size=26, color=WHITE),
            Text("✓ Shared across CI/CD pipelines", font_size=26, color=WHITE),
            Text("✓ Incremental builds become instant", font_size=26, color=CACHE_CYAN),
            Text("✓ New team members build instantly", font_size=26, color=INCREDIBUILD_GREEN),
        )
        benefits.arrange(DOWN, aligned_edge=LEFT, buff=0.35)
        benefits.move_to(ORIGIN + DOWN * 0.3)

        for benefit in benefits:
            self.play(FadeIn(benefit, shift=RIGHT * 0.3), run_time=0.5)
            self.wait(0.2)

        self.wait(1)

        # Final tagline
        tagline = Text(
            "Build once. Cache forever. Speed always.",
            font_size=28,
            color=INCREDIBUILD_ORANGE
        )
        tagline.to_edge(DOWN, buff=0.8)

        self.play(FadeIn(tagline), run_time=0.8)
        self.wait(2)
