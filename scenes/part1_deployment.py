"""
Part 1: Deployment & Grid Setup
Shows how easy it is to deploy Incredibuild:
1. Install coordinator on one machine
2. Install agents on developer and CI machines
3. Formation of the Acceleration Grid
4. Setup of the Cache Cluster (3 dedicated machines)
"""
from manim import *
import numpy as np

# Incredibuild Brand Colors (from incredibuild.com)
IB_GREEN = "#01EB9C"           # Primary accent (buttons, highlights)
IB_DARK = "#0A0A0B"            # Background
IB_BORDER = "#505054"          # Subtle borders
IB_MUTED = "#B0B0B5"           # Muted text
# Machine type colors
INCREDIBUILD_ORANGE = IB_GREEN  # Primary accent (coordinator)
INCREDIBUILD_BLUE = "#4A9EFF"   # Developer machines
INCREDIBUILD_GREEN = "#01EB9C"  # CI machines / success
INCREDIBUILD_PURPLE = "#9966FF" # Cache cluster


class MachineIcon(VGroup):
    """Visual representation of a computer/server."""

    def __init__(
        self,
        label: str = "",
        machine_type: str = "default",  # "coordinator", "developer", "ci", "cache"
        scale: float = 1.0,
        **kwargs
    ):
        super().__init__(**kwargs)

        # Color based on type
        colors = {
            "coordinator": INCREDIBUILD_ORANGE,
            "developer": INCREDIBUILD_BLUE,
            "ci": INCREDIBUILD_GREEN,
            "cache": INCREDIBUILD_PURPLE,
            "default": WHITE
        }
        color = colors.get(machine_type, WHITE)

        # Monitor
        monitor = RoundedRectangle(
            width=1.4 * scale,
            height=1.0 * scale,
            corner_radius=0.08 * scale,
            color=color,
            stroke_width=3
        )

        # Screen (inner rectangle)
        screen = Rectangle(
            width=1.2 * scale,
            height=0.75 * scale,
            color=color,
            fill_opacity=0.15,
            stroke_width=0
        )
        screen.move_to(monitor.get_center() + UP * 0.05 * scale)

        # Stand
        stand_neck = Rectangle(
            width=0.2 * scale,
            height=0.2 * scale,
            color=color,
            fill_opacity=0.5,
            stroke_width=2
        )
        stand_neck.next_to(monitor, DOWN, buff=0)

        stand_base = Rectangle(
            width=0.6 * scale,
            height=0.08 * scale,
            color=color,
            fill_opacity=0.5,
            stroke_width=2
        )
        stand_base.next_to(stand_neck, DOWN, buff=0)

        self.add(monitor, screen, stand_neck, stand_base)

        # Label below
        if label:
            self.label = Text(label, font_size=20 * scale, color=color)
            self.label.next_to(stand_base, DOWN, buff=0.15 * scale)
            self.add(self.label)

        self.color = color
        self.monitor = monitor


class AgentBadge(VGroup):
    """Small badge indicating Incredibuild agent is installed."""

    def __init__(self, scale: float = 1.0, **kwargs):
        super().__init__(**kwargs)

        circle = Circle(
            radius=0.18 * scale,
            color=INCREDIBUILD_ORANGE,
            fill_opacity=1,
            stroke_width=0
        )

        # Checkmark
        check = VMobject(color=WHITE, stroke_width=3 * scale)
        check.set_points_as_corners([
            [-0.08 * scale, 0, 0],
            [-0.02 * scale, -0.06 * scale, 0],
            [0.1 * scale, 0.08 * scale, 0]
        ])

        self.add(circle, check)


class Part1_DeploymentIntro(Scene):
    """Opening scene - Title and setup."""

    def construct(self):
        # Title
        title = Text("Incredibuild", font_size=72, color=INCREDIBUILD_ORANGE, weight=BOLD)
        subtitle = Text("Simple Deployment, Massive Acceleration", font_size=36, color=WHITE)
        subtitle.next_to(title, DOWN, buff=0.4)

        self.play(FadeIn(title, scale=0.8), run_time=1.5)
        self.play(FadeIn(subtitle, shift=UP * 0.3), run_time=1)
        self.wait(1.5)

        # Transition out
        self.play(
            title.animate.scale(0.5).to_edge(UP, buff=0.3),
            FadeOut(subtitle),
            run_time=1.2
        )
        self.wait(0.5)


class Part1_CoordinatorSetup(Scene):
    """Step 1: Install the Coordinator."""

    def construct(self):
        # Title at top
        title = Text("Incredibuild", font_size=36, color=INCREDIBUILD_ORANGE, weight=BOLD)
        title.to_edge(UP, buff=0.3)
        self.add(title)

        # Step indicator
        step_text = Text("Step 1: Install the Coordinator", font_size=32, color=WHITE)
        step_text.next_to(title, DOWN, buff=0.5)

        self.play(Write(step_text), run_time=1)
        self.wait(0.5)

        # Create coordinator machine
        coordinator = MachineIcon(
            label="Coordinator",
            machine_type="coordinator",
            scale=1.3
        )
        coordinator.move_to(ORIGIN)

        # Animate coordinator appearing
        self.play(
            FadeIn(coordinator, scale=0.5),
            run_time=1.5
        )

        # Highlight effect
        highlight = Circle(
            radius=1.5,
            color=INCREDIBUILD_ORANGE,
            stroke_width=4
        )
        highlight.move_to(coordinator.get_center())

        self.play(
            Create(highlight),
            run_time=0.8
        )
        self.play(
            highlight.animate.scale(1.3).set_opacity(0),
            run_time=0.8
        )
        self.remove(highlight)

        # Explanation text
        explain = Text(
            "One central machine manages the entire grid",
            font_size=24,
            color=GREY_B
        )
        explain.to_edge(DOWN, buff=0.8)

        self.play(FadeIn(explain), run_time=0.8)
        self.wait(2)

        # Keep for next scene
        self.play(
            FadeOut(step_text),
            FadeOut(explain),
            coordinator.animate.scale(0.8).move_to(ORIGIN),
            run_time=1
        )
        self.wait(0.5)


class Part1_AgentInstallation(Scene):
    """Step 2: Install agents on developer and CI machines."""

    def construct(self):
        # Title
        title = Text("Incredibuild", font_size=36, color=INCREDIBUILD_ORANGE, weight=BOLD)
        title.to_edge(UP, buff=0.3)
        self.add(title)

        # Coordinator in center (smaller)
        coordinator = MachineIcon(
            label="Coordinator",
            machine_type="coordinator",
            scale=0.9
        )
        coordinator.move_to(ORIGIN)
        self.add(coordinator)

        # Step indicator
        step_text = Text("Step 2: Install Agents on Your Machines", font_size=32, color=WHITE)
        step_text.next_to(title, DOWN, buff=0.5)

        self.play(Write(step_text), run_time=1)
        self.wait(0.5)

        # Developer machines - positioned on the left arc
        dev_machines = VGroup()
        dev_labels = ["Dev 1", "Dev 2", "Dev 3", "Dev 4"]
        dev_positions = [
            LEFT * 4 + UP * 1.5,
            LEFT * 4.5 + DOWN * 0.5,
            LEFT * 3.5 + DOWN * 2,
            LEFT * 2 + DOWN * 2.5,
        ]

        for i, (label, pos) in enumerate(zip(dev_labels, dev_positions)):
            machine = MachineIcon(label=label, machine_type="developer", scale=0.65)
            machine.move_to(pos)
            dev_machines.add(machine)

        # CI machines - positioned on the right arc
        ci_machines = VGroup()
        ci_labels = ["CI Server 1", "CI Server 2", "CI Server 3"]
        ci_positions = [
            RIGHT * 4 + UP * 1.5,
            RIGHT * 4.5 + DOWN * 0.5,
            RIGHT * 3.5 + DOWN * 2,
        ]

        for i, (label, pos) in enumerate(zip(ci_labels, ci_positions)):
            machine = MachineIcon(label=label, machine_type="ci", scale=0.65)
            machine.move_to(pos)
            ci_machines.add(machine)

        # Labels for groups
        dev_group_label = Text("Developer Machines", font_size=22, color=INCREDIBUILD_BLUE)
        dev_group_label.move_to(LEFT * 3.5 + UP * 3)

        ci_group_label = Text("CI/Build Servers", font_size=22, color=INCREDIBUILD_GREEN)
        ci_group_label.move_to(RIGHT * 3.5 + UP * 3)

        # Animate developer machines appearing
        self.play(FadeIn(dev_group_label), run_time=0.5)
        self.play(
            LaggedStart(
                *[FadeIn(m, scale=0.5) for m in dev_machines],
                lag_ratio=0.2
            ),
            run_time=1.5
        )

        # Animate CI machines appearing
        self.play(FadeIn(ci_group_label), run_time=0.5)
        self.play(
            LaggedStart(
                *[FadeIn(m, scale=0.5) for m in ci_machines],
                lag_ratio=0.2
            ),
            run_time=1.2
        )

        self.wait(0.5)

        # Install agent badges on all machines
        all_machines = [*dev_machines, *ci_machines]
        badges = []

        for machine in all_machines:
            badge = AgentBadge(scale=0.8)
            badge.move_to(machine.monitor.get_corner(UR) + LEFT * 0.1 + DOWN * 0.1)
            badges.append(badge)

        # Animate badges appearing with a "installation" effect
        install_text = Text("Installing Incredibuild Agent...", font_size=24, color=INCREDIBUILD_ORANGE)
        install_text.to_edge(DOWN, buff=0.8)

        self.play(FadeIn(install_text), run_time=0.5)

        self.play(
            LaggedStart(
                *[GrowFromCenter(badge) for badge in badges],
                lag_ratio=0.15
            ),
            run_time=2
        )

        # Replace install text with completion text
        complete_text = Text("All agents installed!", font_size=24, color=INCREDIBUILD_GREEN)
        complete_text.to_edge(DOWN, buff=0.8)

        self.play(
            FadeOut(install_text),
            FadeIn(complete_text),
            run_time=0.5
        )

        self.wait(1.5)

        # Store references for next scene transition
        self.coordinator = coordinator
        self.dev_machines = dev_machines
        self.ci_machines = ci_machines
        self.badges = badges


class Part1_AccelerationGrid(Scene):
    """Step 3: Formation of the Acceleration Grid."""

    def construct(self):
        # Title
        title = Text("Incredibuild", font_size=36, color=INCREDIBUILD_ORANGE, weight=BOLD)
        title.to_edge(UP, buff=0.3)
        self.add(title)

        # Coordinator in center
        coordinator = MachineIcon(
            label="Coordinator",
            machine_type="coordinator",
            scale=0.9
        )
        coordinator.move_to(ORIGIN)

        # Developer machines
        dev_machines = VGroup()
        dev_labels = ["Dev 1", "Dev 2", "Dev 3", "Dev 4"]
        dev_positions = [
            LEFT * 4 + UP * 1.5,
            LEFT * 4.5 + DOWN * 0.5,
            LEFT * 3.5 + DOWN * 2,
            LEFT * 2 + DOWN * 2.5,
        ]

        for label, pos in zip(dev_labels, dev_positions):
            machine = MachineIcon(label=label, machine_type="developer", scale=0.65)
            machine.move_to(pos)
            badge = AgentBadge(scale=0.8)
            badge.move_to(machine.monitor.get_corner(UR) + LEFT * 0.1 + DOWN * 0.1)
            dev_machines.add(VGroup(machine, badge))

        # CI machines
        ci_machines = VGroup()
        ci_labels = ["CI Server 1", "CI Server 2", "CI Server 3"]
        ci_positions = [
            RIGHT * 4 + UP * 1.5,
            RIGHT * 4.5 + DOWN * 0.5,
            RIGHT * 3.5 + DOWN * 2,
        ]

        for label, pos in zip(ci_labels, ci_positions):
            machine = MachineIcon(label=label, machine_type="ci", scale=0.65)
            machine.move_to(pos)
            badge = AgentBadge(scale=0.8)
            badge.move_to(machine.monitor.get_corner(UR) + LEFT * 0.1 + DOWN * 0.1)
            ci_machines.add(VGroup(machine, badge))

        # Group labels
        dev_group_label = Text("Developer Machines", font_size=22, color=INCREDIBUILD_BLUE)
        dev_group_label.move_to(LEFT * 3.5 + UP * 3)

        ci_group_label = Text("CI/Build Servers", font_size=22, color=INCREDIBUILD_GREEN)
        ci_group_label.move_to(RIGHT * 3.5 + UP * 3)

        # Add everything
        self.add(coordinator, dev_machines, ci_machines, dev_group_label, ci_group_label)

        # Step indicator
        step_text = Text("The Acceleration Grid", font_size=36, color=INCREDIBUILD_ORANGE, weight=BOLD)
        step_text.next_to(title, DOWN, buff=0.5)

        self.play(Write(step_text), run_time=1)

        # Create connection lines from coordinator to all machines
        connections = VGroup()
        all_machine_groups = [*dev_machines, *ci_machines]

        for machine_group in all_machine_groups:
            machine = machine_group[0]  # The MachineIcon
            line = Line(
                coordinator.get_center(),
                machine.get_center(),
                color=INCREDIBUILD_ORANGE,
                stroke_width=2,
                stroke_opacity=0.6
            )
            connections.add(line)

        # Animate connections forming
        self.play(
            LaggedStart(
                *[Create(line) for line in connections],
                lag_ratio=0.1
            ),
            run_time=2
        )

        # Pulse effect on the grid
        pulse_circles = []
        for machine_group in all_machine_groups:
            machine = machine_group[0]
            pulse = Circle(
                radius=0.3,
                color=INCREDIBUILD_ORANGE,
                stroke_width=3,
                fill_opacity=0
            )
            pulse.move_to(machine.get_center())
            pulse_circles.append(pulse)

        self.play(
            *[GrowFromCenter(p) for p in pulse_circles],
            run_time=0.5
        )
        self.play(
            *[p.animate.scale(2).set_opacity(0) for p in pulse_circles],
            run_time=0.8
        )
        for p in pulse_circles:
            self.remove(p)

        # Grid explanation
        explain = Text(
            "All machines now work together as one unified build system",
            font_size=24,
            color=GREY_B
        )
        explain.to_edge(DOWN, buff=0.6)

        self.play(FadeIn(explain), run_time=0.8)
        self.wait(2)

        # Transition - fade out labels, keep grid
        self.play(
            FadeOut(step_text),
            FadeOut(explain),
            FadeOut(dev_group_label),
            FadeOut(ci_group_label),
            run_time=1
        )


class Part1_CacheCluster(Scene):
    """Step 4: Setting up the Cache Cluster."""

    def construct(self):
        # Title
        title = Text("Incredibuild", font_size=36, color=INCREDIBUILD_ORANGE, weight=BOLD)
        title.to_edge(UP, buff=0.3)
        self.add(title)

        # Show existing grid (simplified/smaller)
        coordinator = MachineIcon(label="Coordinator", machine_type="coordinator", scale=0.6)
        coordinator.move_to(LEFT * 3 + UP * 0.5)

        # Smaller representation of the grid
        grid_machines = VGroup()
        grid_positions = [
            LEFT * 5 + UP * 1.5,
            LEFT * 5.5 + DOWN * 0.3,
            LEFT * 4.5 + DOWN * 1.5,
            LEFT * 1.5 + UP * 1.8,
            LEFT * 1 + DOWN * 0.3,
            LEFT * 1.5 + DOWN * 1.5,
        ]

        for i, pos in enumerate(grid_positions):
            m_type = "developer" if i < 3 else "ci"
            machine = MachineIcon(label="", machine_type=m_type, scale=0.4)
            machine.move_to(pos)
            grid_machines.add(machine)

        # Connections (simplified)
        grid_connections = VGroup()
        for machine in grid_machines:
            line = Line(
                coordinator.get_center(),
                machine.get_center(),
                color=INCREDIBUILD_ORANGE,
                stroke_width=1.5,
                stroke_opacity=0.4
            )
            grid_connections.add(line)

        # Grid label
        grid_label = Text("Acceleration Grid", font_size=20, color=INCREDIBUILD_ORANGE)
        grid_label.move_to(LEFT * 3 + DOWN * 2.5)

        # Add existing grid
        self.add(coordinator, grid_machines, grid_connections, grid_label)

        # Step indicator
        step_text = Text("Optional: Shared Cache Cluster", font_size=32, color=WHITE)
        step_text.next_to(title, DOWN, buff=0.5)

        self.play(Write(step_text), run_time=1)
        self.wait(0.5)

        # Cache cluster - 3 dedicated machines on the right
        cache_machines = VGroup()
        cache_positions = [
            RIGHT * 3.5 + UP * 1,
            RIGHT * 4.5 + DOWN * 0.5,
            RIGHT * 3 + DOWN * 1.5,
        ]

        for i, pos in enumerate(cache_positions):
            machine = MachineIcon(
                label=f"Cache {i + 1}",
                machine_type="cache",
                scale=0.7
            )
            machine.move_to(pos)
            cache_machines.add(machine)

        # Cache cluster label
        cache_label = Text("Cache Cluster", font_size=24, color=INCREDIBUILD_PURPLE, weight=BOLD)
        cache_label.move_to(RIGHT * 3.5 + DOWN * 2.5)

        # Animate cache machines appearing
        self.play(FadeIn(cache_label), run_time=0.5)
        self.play(
            LaggedStart(
                *[FadeIn(m, scale=0.5) for m in cache_machines],
                lag_ratio=0.3
            ),
            run_time=1.5
        )

        # Draw cluster connections (triangle between cache machines)
        cache_connections = VGroup()
        for i in range(3):
            j = (i + 1) % 3
            line = Line(
                cache_machines[i].get_center(),
                cache_machines[j].get_center(),
                color=INCREDIBUILD_PURPLE,
                stroke_width=3,
                stroke_opacity=0.7
            )
            cache_connections.add(line)

        self.play(
            LaggedStart(
                *[Create(line) for line in cache_connections],
                lag_ratio=0.2
            ),
            run_time=1
        )

        # Connection from grid to cache cluster
        grid_to_cache = DashedLine(
            coordinator.get_center(),
            cache_machines[0].get_center() + LEFT * 0.5,
            color=WHITE,
            stroke_width=2,
            dash_length=0.15
        )

        self.play(Create(grid_to_cache), run_time=1)

        # Explanation
        explain = VGroup(
            Text("3 dedicated machines for shared build cache", font_size=22, color=GREY_B),
            Text("Dramatically speeds up incremental builds", font_size=22, color=GREY_B),
        )
        explain.arrange(DOWN, buff=0.2)
        explain.to_edge(DOWN, buff=0.5)

        self.play(FadeIn(explain), run_time=0.8)
        self.wait(2.5)


class Part1_Complete(Scene):
    """Final summary of the deployment."""

    def construct(self):
        # Title
        title = Text("Incredibuild", font_size=36, color=INCREDIBUILD_ORANGE, weight=BOLD)
        title.to_edge(UP, buff=0.3)
        self.add(title)

        # Summary title
        summary = Text("Deployment Complete!", font_size=48, color=INCREDIBUILD_GREEN, weight=BOLD)
        summary.move_to(UP * 2)

        self.play(FadeIn(summary, scale=0.8), run_time=1)

        # Checklist
        checks = VGroup(
            Text("✓ Coordinator installed", font_size=28, color=INCREDIBUILD_ORANGE),
            Text("✓ Agents deployed on all machines", font_size=28, color=INCREDIBUILD_BLUE),
            Text("✓ Acceleration Grid active", font_size=28, color=INCREDIBUILD_GREEN),
            Text("✓ Cache Cluster configured", font_size=28, color=INCREDIBUILD_PURPLE),
        )
        checks.arrange(DOWN, aligned_edge=LEFT, buff=0.4)
        checks.move_to(ORIGIN)

        for check in checks:
            self.play(FadeIn(check, shift=RIGHT * 0.3), run_time=0.6)
            self.wait(0.3)

        self.wait(1)

        # Final message
        final = Text(
            "Ready to accelerate your builds!",
            font_size=32,
            color=WHITE
        )
        final.to_edge(DOWN, buff=1)

        self.play(FadeIn(final), run_time=0.8)
        self.wait(2)
