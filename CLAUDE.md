# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Project Overview

A [Manim Community](https://docs.manim.community/en/stable/) (v0.19.2) animation project for Incredibuild marketing videos. Three-part video series covering: deployment/grid setup, build distribution, and caching acceleration.

## Rendering Commands

```bash
# Quick preview (low quality, fast)
manim -pql scenes/test_scene.py TestScene

# High quality with preview
manim -pqh scenes/part1_deployment.py Part1_DeploymentIntro

# Render specific scene without preview
manim -qh scenes/part1_deployment.py Part1_CoordinatorSetup

# Production quality (4K)
manim -pqp scenes/part1_deployment.py Part1_Complete
```

Quality flags: `-ql` 480p/15fps, `-qm` 720p/30fps, `-qh` 1080p/60fps, `-qp` 4K/60fps. `-p` opens preview after render.

Output goes to `./media/videos/` and `./media/images/`.

## Architecture

Each part file (`part1_deployment.py`, `part2_distribution.py`, `part3_caching.py`) is self-contained — each defines its own brand colors, local helper classes, and multiple `Scene` subclasses that represent sequential scenes within that part.

**Scene naming convention**: `Part{N}_{SceneName}` — e.g., `Part1_CoordinatorSetup`, `Part1_AccelerationGrid`.

**Brand colors** are defined per-file (not imported from common.py) because each file re-maps the aliases (e.g., `INCREDIBUILD_ORANGE = IB_GREEN` to use the actual brand green `#01EB9C`). The `scenes/components/common.py` colors are outdated placeholder values — prefer the color constants in the part files.

**`scenes/components/common.py`**: Provides reusable Manim `VGroup` subclasses (`BuildNode`, `ServerIcon`, `ProgressBar`) and helper functions (`create_section_title`, `create_subtitle`, `create_bullet_list`). The part files define their own `MachineIcon` and `AgentBadge` classes rather than using `ServerIcon`.

## Key Manim Patterns Used

- `LaggedStart` for staggered animations (machines appearing, connections forming)
- `VGroup` subclasses for composite scene elements
- `.animate` property for inline transform animations
- `self.add()` for pre-placing elements that don't need entrance animations
- Scenes do not share state — each `Scene.construct()` rebuilds required objects from scratch
