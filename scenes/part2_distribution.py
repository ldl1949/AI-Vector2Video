"""
Part 2: Build Distribution
Shows how a build gets distributed across the acceleration grid:
1. Developer initiates a build
2. Build is broken into tasks
3. Coordinator distributes tasks to available machines
4. Parallel processing across the grid
5. Results return and aggregate
6. Build completes faster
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


class MachineIcon(VGroup):
    """Visual representation of a computer/server."""

    def __init__(
        self,
        label: str = "",
        machine_type: str = "default",
        scale: float = 1.0,
        show_label: bool = True,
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

        # Monitor
        self.monitor = RoundedRectangle(
            width=1.4 * scale,
            height=1.0 * scale,
            corner_radius=0.08 * scale,
            color=self.machine_color,
            stroke_width=3
        )

        # Screen
        self.screen = Rectangle(
            width=1.2 * scale,
            height=0.75 * scale,
            color=self.machine_color,
            fill_opacity=0.15,
            stroke_width=0
        )
        self.screen.move_to(self.monitor.get_center() + UP * 0.05 * scale)

        # Stand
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

        if label and show_label:
            self.label_text = Text(label, font_size=18 * scale, color=self.machine_color)
            self.label_text.next_to(stand_base, DOWN, buff=0.12 * scale)
            self.add(self.label_text)

        self.scale_factor = scale

    def set_processing(self, processing: bool):
        """Visual indicator that machine is processing."""
        if processing:
            return self.screen.animate.set_fill(self.machine_color, opacity=0.5)
        else:
            return self.screen.animate.set_fill(self.machine_color, opacity=0.15)


class BuildTask(VGroup):
    """Visual representation of a build task/compilation unit."""

    def __init__(self, label: str = "", scale: float = 1.0, **kwargs):
        super().__init__(**kwargs)

        self.box = RoundedRectangle(
            width=0.5 * scale,
            height=0.35 * scale,
            corner_radius=0.05 * scale,
            color=TASK_YELLOW,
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


class Part2_GridOverview(Scene):
    """Show the existing grid, ready for action."""

    def construct(self):
        # Title
        title = Text("Incredibuild", font_size=36, color=INCREDIBUILD_ORANGE, weight=BOLD)
        title.to_edge(UP, buff=0.3)
        self.add(title)

        section_title = Text("How Builds Get Distributed", font_size=32, color=WHITE)
        section_title.next_to(title, DOWN, buff=0.4)

        self.play(Write(section_title), run_time=1)

        # Create the grid layout
        # Coordinator in center-top area
        coordinator = MachineIcon(label="Coordinator", machine_type="coordinator", scale=0.7)
        coordinator.move_to(UP * 1.5)

        # Developer machine (the one initiating the build) - left side, prominent
        dev_main = MachineIcon(label="Your Machine", machine_type="developer", scale=0.85)
        dev_main.move_to(LEFT * 4.5 + DOWN * 0.5)

        # Other grid machines arranged around
        grid_machines = VGroup()
        grid_data = [
            ("Agent 1", "developer", LEFT * 1.5 + DOWN * 1.8),
            ("Agent 2", "developer", RIGHT * 0.5 + DOWN * 2.2),
            ("Agent 3", "ci", RIGHT * 2.5 + DOWN * 1.5),
            ("Agent 4", "ci", RIGHT * 4 + DOWN * 0.5),
            ("Agent 5", "developer", RIGHT * 3 + UP * 0.8),
            ("Agent 6", "ci", LEFT * 0.5 + DOWN * 0.5),
        ]

        for label, m_type, pos in grid_data:
            machine = MachineIcon(label=label, machine_type=m_type, scale=0.55)
            machine.move_to(pos)
            grid_machines.add(machine)

        # Connections (subtle)
        connections = VGroup()
        all_machines = [dev_main, *grid_machines]
        for machine in all_machines:
            line = Line(
                coordinator.get_center(),
                machine.get_center(),
                color=GREY_D,
                stroke_width=1.5,
                stroke_opacity=0.3
            )
            connections.add(line)

        # Animate grid appearing
        self.play(FadeIn(coordinator, scale=0.8), run_time=0.8)
        self.play(
            FadeIn(dev_main, scale=0.8),
            run_time=0.6
        )
        self.play(
            LaggedStart(*[FadeIn(m, scale=0.8) for m in grid_machines], lag_ratio=0.1),
            run_time=1.2
        )
        self.play(
            LaggedStart(*[Create(c) for c in connections], lag_ratio=0.05),
            run_time=0.8
        )

        # Highlight "Your Machine"
        highlight_box = SurroundingRectangle(dev_main, color=INCREDIBUILD_BLUE, buff=0.2)
        self.play(Create(highlight_box), run_time=0.5)

        self.wait(1.5)

        self.play(
            FadeOut(section_title),
            FadeOut(highlight_box),
            run_time=0.8
        )


class Part2_InitiateBuild(Scene):
    """Developer hits build - tasks are created."""

    def construct(self):
        # Title
        title = Text("Incredibuild", font_size=36, color=INCREDIBUILD_ORANGE, weight=BOLD)
        title.to_edge(UP, buff=0.3)
        self.add(title)

        # Grid setup (same as before)
        coordinator = MachineIcon(label="Coordinator", machine_type="coordinator", scale=0.7)
        coordinator.move_to(UP * 1.5)

        dev_main = MachineIcon(label="Your Machine", machine_type="developer", scale=0.85)
        dev_main.move_to(LEFT * 4.5 + DOWN * 0.5)

        grid_machines = VGroup()
        grid_data = [
            ("Agent 1", "developer", LEFT * 1.5 + DOWN * 1.8),
            ("Agent 2", "developer", RIGHT * 0.5 + DOWN * 2.2),
            ("Agent 3", "ci", RIGHT * 2.5 + DOWN * 1.5),
            ("Agent 4", "ci", RIGHT * 4 + DOWN * 0.5),
            ("Agent 5", "developer", RIGHT * 3 + UP * 0.8),
            ("Agent 6", "ci", LEFT * 0.5 + DOWN * 0.5),
        ]

        for lbl, m_type, pos in grid_data:
            machine = MachineIcon(label=lbl, machine_type=m_type, scale=0.55)
            machine.move_to(pos)
            grid_machines.add(machine)

        connections = VGroup()
        all_machines = [dev_main, *grid_machines]
        for machine in all_machines:
            line = Line(
                coordinator.get_center(),
                machine.get_center(),
                color=GREY_D,
                stroke_width=1.5,
                stroke_opacity=0.3
            )
            connections.add(line)

        self.add(coordinator, dev_main, grid_machines, connections)

        # Step 1: Developer hits "Build"
        step1 = Text("Step 1: You hit Build", font_size=28, color=WHITE)
        step1.next_to(title, DOWN, buff=0.4)
        self.play(Write(step1), run_time=0.8)

        # Build button animation
        build_btn = VGroup(
            RoundedRectangle(width=1.2, height=0.4, corner_radius=0.1, color=INCREDIBUILD_GREEN, fill_opacity=0.8),
            Text("BUILD", font_size=18, color=WHITE, weight=BOLD)
        )
        build_btn.move_to(dev_main.get_center() + UP * 1.2)

        self.play(FadeIn(build_btn, scale=0.8), run_time=0.4)
        self.play(
            build_btn.animate.scale(0.9),
            run_time=0.1
        )
        self.play(
            build_btn.animate.scale(1/0.9),
            Flash(build_btn, color=INCREDIBUILD_GREEN, line_length=0.3),
            run_time=0.3
        )

        self.wait(0.3)

        # Transition to show tasks being created
        self.play(FadeOut(build_btn), run_time=0.3)

        # Step 2: Build is analyzed and split into tasks
        step2 = Text("Step 2: Build is split into tasks", font_size=28, color=WHITE)
        step2.next_to(title, DOWN, buff=0.4)
        self.play(Transform(step1, step2), run_time=0.5)

        # Create task objects emerging from dev machine
        tasks = VGroup()
        task_labels = [".cpp", ".cpp", ".cpp", ".cpp", ".cpp", ".cpp", ".h", ".obj", ".cpp", ".cpp", ".cpp", ".cpp"]

        for i, lbl in enumerate(task_labels):
            task = BuildTask(label=lbl, scale=0.9)
            task.move_to(dev_main.get_center())
            tasks.add(task)

        # Animate tasks appearing and spreading out
        task_spread_positions = [
            dev_main.get_center() + UP * 0.8 + RIGHT * 0.3,
            dev_main.get_center() + UP * 1.1,
            dev_main.get_center() + UP * 0.9 + LEFT * 0.3,
            dev_main.get_center() + UP * 0.6 + RIGHT * 0.5,
            dev_main.get_center() + UP * 1.3 + RIGHT * 0.1,
            dev_main.get_center() + UP * 0.7 + LEFT * 0.5,
            dev_main.get_center() + UP * 1.0 + RIGHT * 0.6,
            dev_main.get_center() + UP * 1.2 + LEFT * 0.4,
            dev_main.get_center() + UP * 0.5 + RIGHT * 0.2,
            dev_main.get_center() + UP * 1.4 + LEFT * 0.2,
            dev_main.get_center() + UP * 0.85 + RIGHT * 0.45,
            dev_main.get_center() + UP * 1.15 + LEFT * 0.55,
        ]

        self.play(
            LaggedStart(
                *[FadeIn(task, scale=0.3) for task in tasks],
                lag_ratio=0.08
            ),
            run_time=1
        )

        self.play(
            *[task.animate.move_to(pos) for task, pos in zip(tasks, task_spread_positions)],
            run_time=0.8
        )

        # Count indicator
        task_count = Text(f"{len(tasks)} compilation tasks", font_size=22, color=TASK_YELLOW)
        task_count.next_to(dev_main, UP, buff=2)

        self.play(FadeIn(task_count), run_time=0.5)
        self.wait(1)

        # Store for next scene
        self.tasks = tasks
        self.task_count = task_count


class Part2_Distribution(Scene):
    """Tasks get distributed to grid machines."""

    def construct(self):
        # Title
        title = Text("Incredibuild", font_size=36, color=INCREDIBUILD_ORANGE, weight=BOLD)
        title.to_edge(UP, buff=0.3)
        self.add(title)

        # Grid setup
        coordinator = MachineIcon(label="Coordinator", machine_type="coordinator", scale=0.7)
        coordinator.move_to(UP * 1.5)

        dev_main = MachineIcon(label="Your Machine", machine_type="developer", scale=0.85)
        dev_main.move_to(LEFT * 4.5 + DOWN * 0.5)

        grid_machines = []
        grid_data = [
            ("Agent 1", "developer", LEFT * 1.5 + DOWN * 1.8),
            ("Agent 2", "developer", RIGHT * 0.5 + DOWN * 2.2),
            ("Agent 3", "ci", RIGHT * 2.5 + DOWN * 1.5),
            ("Agent 4", "ci", RIGHT * 4 + DOWN * 0.5),
            ("Agent 5", "developer", RIGHT * 3 + UP * 0.8),
            ("Agent 6", "ci", LEFT * 0.5 + DOWN * 0.5),
        ]

        for lbl, m_type, pos in grid_data:
            machine = MachineIcon(label=lbl, machine_type=m_type, scale=0.55)
            machine.move_to(pos)
            grid_machines.append(machine)

        connections = VGroup()
        all_machines = [dev_main, *grid_machines]
        for machine in all_machines:
            line = Line(
                coordinator.get_center(),
                machine.get_center(),
                color=GREY_D,
                stroke_width=1.5,
                stroke_opacity=0.3
            )
            connections.add(line)

        self.add(coordinator, dev_main, *grid_machines, connections)

        # Tasks already visible from previous scene
        tasks = VGroup()
        task_labels = [".cpp", ".cpp", ".cpp", ".cpp", ".cpp", ".cpp", ".h", ".obj", ".cpp", ".cpp", ".cpp", ".cpp"]
        task_spread_positions = [
            dev_main.get_center() + UP * 0.8 + RIGHT * 0.3,
            dev_main.get_center() + UP * 1.1,
            dev_main.get_center() + UP * 0.9 + LEFT * 0.3,
            dev_main.get_center() + UP * 0.6 + RIGHT * 0.5,
            dev_main.get_center() + UP * 1.3 + RIGHT * 0.1,
            dev_main.get_center() + UP * 0.7 + LEFT * 0.5,
            dev_main.get_center() + UP * 1.0 + RIGHT * 0.6,
            dev_main.get_center() + UP * 1.2 + LEFT * 0.4,
            dev_main.get_center() + UP * 0.5 + RIGHT * 0.2,
            dev_main.get_center() + UP * 1.4 + LEFT * 0.2,
            dev_main.get_center() + UP * 0.85 + RIGHT * 0.45,
            dev_main.get_center() + UP * 1.15 + LEFT * 0.55,
        ]

        for i, (lbl, pos) in enumerate(zip(task_labels, task_spread_positions)):
            task = BuildTask(label=lbl, scale=0.9)
            task.move_to(pos)
            tasks.add(task)

        self.add(tasks)

        # Step indicator
        step3 = Text("Step 3: Tasks distributed across the grid", font_size=28, color=WHITE)
        step3.next_to(title, DOWN, buff=0.4)
        self.play(Write(step3), run_time=0.8)

        # First, tasks go to coordinator
        self.play(
            *[task.animate.move_to(coordinator.get_center()) for task in tasks],
            run_time=0.8
        )

        # Then coordinator distributes to all machines
        # Assign tasks to machines (2 tasks per machine)
        machine_targets = [dev_main] + grid_machines  # 7 machines total
        task_destinations = []

        for i, task in enumerate(tasks):
            target_machine = machine_targets[i % len(machine_targets)]
            # Offset slightly so tasks don't stack exactly
            offset = UP * 0.3 + RIGHT * (0.15 * (i // len(machine_targets)))
            task_destinations.append(target_machine.get_center() + offset)

        # Animate distribution with trails
        self.play(
            *[task.animate.move_to(dest) for task, dest in zip(tasks, task_destinations)],
            run_time=1.2
        )

        # Highlight active connections
        active_connections = VGroup()
        for machine in machine_targets:
            active_line = Line(
                coordinator.get_center(),
                machine.get_center(),
                color=INCREDIBUILD_ORANGE,
                stroke_width=3,
                stroke_opacity=0.8
            )
            active_connections.add(active_line)

        self.play(
            *[Create(line) for line in active_connections],
            run_time=0.6
        )

        self.wait(1)

        # Store references
        self.tasks = tasks
        self.grid_machines = grid_machines
        self.dev_main = dev_main
        self.active_connections = active_connections


class Part2_ParallelProcessing(Scene):
    """All machines process in parallel."""

    def construct(self):
        # Title
        title = Text("Incredibuild", font_size=36, color=INCREDIBUILD_ORANGE, weight=BOLD)
        title.to_edge(UP, buff=0.3)
        self.add(title)

        # Grid setup
        coordinator = MachineIcon(label="Coordinator", machine_type="coordinator", scale=0.7)
        coordinator.move_to(UP * 1.5)

        dev_main = MachineIcon(label="Your Machine", machine_type="developer", scale=0.85)
        dev_main.move_to(LEFT * 4.5 + DOWN * 0.5)

        grid_machines = []
        grid_data = [
            ("Agent 1", "developer", LEFT * 1.5 + DOWN * 1.8),
            ("Agent 2", "developer", RIGHT * 0.5 + DOWN * 2.2),
            ("Agent 3", "ci", RIGHT * 2.5 + DOWN * 1.5),
            ("Agent 4", "ci", RIGHT * 4 + DOWN * 0.5),
            ("Agent 5", "developer", RIGHT * 3 + UP * 0.8),
            ("Agent 6", "ci", LEFT * 0.5 + DOWN * 0.5),
        ]

        for lbl, m_type, pos in grid_data:
            machine = MachineIcon(label=lbl, machine_type=m_type, scale=0.55)
            machine.move_to(pos)
            grid_machines.append(machine)

        connections = VGroup()
        all_display_machines = [dev_main, *grid_machines]
        for machine in all_display_machines:
            line = Line(
                coordinator.get_center(),
                machine.get_center(),
                color=INCREDIBUILD_ORANGE,
                stroke_width=3,
                stroke_opacity=0.8
            )
            connections.add(line)

        self.add(coordinator, dev_main, *grid_machines, connections)

        # Tasks on machines
        tasks = VGroup()
        task_labels = [".cpp", ".cpp", ".cpp", ".cpp", ".cpp", ".cpp", ".h", ".obj", ".cpp", ".cpp", ".cpp", ".cpp"]
        machine_targets = [dev_main] + grid_machines

        for i, lbl in enumerate(task_labels):
            task = BuildTask(label=lbl, scale=0.9)
            target_machine = machine_targets[i % len(machine_targets)]
            offset = UP * 0.3 + RIGHT * (0.15 * (i // len(machine_targets)))
            task.move_to(target_machine.get_center() + offset)
            tasks.add(task)

        self.add(tasks)

        # Step indicator
        step4 = Text("Step 4: Parallel compilation across all machines", font_size=28, color=WHITE)
        step4.next_to(title, DOWN, buff=0.4)
        self.play(Write(step4), run_time=0.8)

        # Activate all machine screens (processing indicator)
        processing_anims = []
        for machine in all_display_machines:
            processing_anims.append(machine.screen.animate.set_fill(machine.machine_color, opacity=0.6))

        self.play(*processing_anims, run_time=0.5)

        # Processing animation - tasks pulse/glow
        for _ in range(2):
            self.play(
                *[task.animate.scale(1.15) for task in tasks],
                run_time=0.3
            )
            self.play(
                *[task.animate.scale(1/1.15) for task in tasks],
                run_time=0.3
            )

        # Show progress bars on each machine (positioned below the monitor, not the label)
        progress_bars = VGroup()
        for machine in all_display_machines:
            bar_bg = Rectangle(width=0.8, height=0.12, color=WHITE, stroke_width=1)
            bar_bg.set_fill(GREY_D, opacity=0.5)
            # Position below the monitor body, not the whole VGroup (which includes the label)
            bar_bg.next_to(machine.monitor, DOWN, buff=0.35)

            bar_fill = Rectangle(width=0.01, height=0.1, color=INCREDIBUILD_GREEN)
            bar_fill.set_fill(INCREDIBUILD_GREEN, opacity=1)
            bar_fill.align_to(bar_bg, LEFT).shift(RIGHT * 0.02)

            progress_bars.add(VGroup(bar_bg, bar_fill))

        self.play(
            *[FadeIn(pb[0]) for pb in progress_bars],
            run_time=0.3
        )

        # Animate progress bars filling (at slightly different rates for realism)
        fill_anims = []
        for i, pb in enumerate(progress_bars):
            target_width = 0.76
            fill_anims.append(pb[1].animate.stretch_to_fit_width(target_width))

        self.play(*fill_anims, run_time=2.5)

        # Tasks turn green (completed)
        self.play(
            *[task.box.animate.set_fill(INCREDIBUILD_GREEN, opacity=0.9) for task in tasks],
            run_time=0.5
        )

        self.wait(0.5)

        # Store for next scene
        self.tasks = tasks
        self.progress_bars = progress_bars


class Part2_ResultsReturn(Scene):
    """Results return to the originating machine."""

    def construct(self):
        # Title
        title = Text("Incredibuild", font_size=36, color=INCREDIBUILD_ORANGE, weight=BOLD)
        title.to_edge(UP, buff=0.3)
        self.add(title)

        # Grid setup
        coordinator = MachineIcon(label="Coordinator", machine_type="coordinator", scale=0.7)
        coordinator.move_to(UP * 1.5)

        dev_main = MachineIcon(label="Your Machine", machine_type="developer", scale=0.85)
        dev_main.move_to(LEFT * 4.5 + DOWN * 0.5)

        grid_machines = []
        grid_data = [
            ("Agent 1", "developer", LEFT * 1.5 + DOWN * 1.8),
            ("Agent 2", "developer", RIGHT * 0.5 + DOWN * 2.2),
            ("Agent 3", "ci", RIGHT * 2.5 + DOWN * 1.5),
            ("Agent 4", "ci", RIGHT * 4 + DOWN * 0.5),
            ("Agent 5", "developer", RIGHT * 3 + UP * 0.8),
            ("Agent 6", "ci", LEFT * 0.5 + DOWN * 0.5),
        ]

        for lbl, m_type, pos in grid_data:
            machine = MachineIcon(label=lbl, machine_type=m_type, scale=0.55)
            machine.move_to(pos)
            machine.screen.set_fill(machine.machine_color, opacity=0.6)
            grid_machines.append(machine)

        dev_main.screen.set_fill(dev_main.machine_color, opacity=0.6)

        connections = VGroup()
        all_display_machines = [dev_main, *grid_machines]
        for machine in all_display_machines:
            line = Line(
                coordinator.get_center(),
                machine.get_center(),
                color=INCREDIBUILD_ORANGE,
                stroke_width=3,
                stroke_opacity=0.8
            )
            connections.add(line)

        self.add(coordinator, dev_main, *grid_machines, connections)

        # Completed tasks (green)
        tasks = VGroup()
        task_labels = [".cpp", ".cpp", ".cpp", ".cpp", ".cpp", ".cpp", ".h", ".obj", ".cpp", ".cpp", ".cpp", ".cpp"]
        machine_targets = [dev_main] + grid_machines

        for i, lbl in enumerate(task_labels):
            task = BuildTask(label=lbl, scale=0.9)
            task.box.set_fill(INCREDIBUILD_GREEN, opacity=0.9)
            target_machine = machine_targets[i % len(machine_targets)]
            offset = UP * 0.3 + RIGHT * (0.15 * (i // len(machine_targets)))
            task.move_to(target_machine.get_center() + offset)
            tasks.add(task)

        self.add(tasks)

        # Step indicator
        step5 = Text("Step 5: Results return to your machine", font_size=28, color=WHITE)
        step5.next_to(title, DOWN, buff=0.4)
        self.play(Write(step5), run_time=0.8)

        # Animate results returning
        # First to coordinator
        self.play(
            *[task.animate.move_to(coordinator.get_center()) for task in tasks],
            run_time=0.6
        )

        # Then to dev_main
        self.play(
            *[task.animate.move_to(dev_main.get_center() + UP * 0.5) for task in tasks],
            run_time=0.6
        )

        # Tasks merge into final result
        final_result = VGroup(
            RoundedRectangle(
                width=1.0,
                height=0.6,
                corner_radius=0.1,
                color=INCREDIBUILD_GREEN,
                fill_opacity=0.9,
                stroke_width=3,
                stroke_color=WHITE
            ),
            Text(".exe", font_size=20, color=WHITE, weight=BOLD)
        )
        final_result.move_to(dev_main.get_center() + UP * 0.5)

        self.play(
            *[task.animate.move_to(final_result.get_center()).scale(0.5) for task in tasks],
            run_time=0.5
        )
        self.play(
            FadeOut(tasks),
            FadeIn(final_result, scale=1.5),
            run_time=0.5
        )

        # Reset machine screens
        reset_anims = [m.screen.animate.set_fill(m.machine_color, opacity=0.15) for m in all_display_machines]
        self.play(*reset_anims, run_time=0.4)

        # Fade connections back to subtle
        self.play(
            *[c.animate.set_stroke(GREY_D, width=1.5, opacity=0.3) for c in connections],
            run_time=0.4
        )

        self.wait(1)


class Part2_BuildComplete(Scene):
    """Build complete - summary."""

    def construct(self):
        # Title
        title = Text("Incredibuild", font_size=36, color=INCREDIBUILD_ORANGE, weight=BOLD)
        title.to_edge(UP, buff=0.3)
        self.add(title)

        # Success message
        success = Text("Build Complete!", font_size=56, color=INCREDIBUILD_GREEN, weight=BOLD)
        success.move_to(UP * 1)

        self.play(FadeIn(success, scale=0.8), run_time=0.8)

        # Key point
        key_points = VGroup(
            Text("✓ Your machine sends tasks to the grid", font_size=26, color=WHITE),
            Text("✓ All machines compile in parallel", font_size=26, color=WHITE),
            Text("✓ Results automatically return to you", font_size=26, color=WHITE),
            Text("✓ No changes to your build process required", font_size=26, color=INCREDIBUILD_ORANGE),
        )
        key_points.arrange(DOWN, aligned_edge=LEFT, buff=0.35)
        key_points.move_to(DOWN * 1)

        for point in key_points:
            self.play(FadeIn(point, shift=RIGHT * 0.3), run_time=0.5)
            self.wait(0.2)

        self.wait(1.5)

        # Transition
        speedup_tease = Text(
            "The result? Dramatically faster builds.",
            font_size=28,
            color=GREY_B
        )
        speedup_tease.to_edge(DOWN, buff=0.8)

        self.play(FadeIn(speedup_tease), run_time=0.8)
        self.wait(2)
