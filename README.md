# Incredibuild Animation Project

This project uses [Manim Community](https://docs.manim.community/en/stable/) (v0.19.2) to create animated videos for Incredibuild.

## Prerequisites

1. **Python 3.13+** (installed)
2. **Manim** (installed via pip)
3. **FFmpeg** (required for video rendering)

### Installing FFmpeg on Windows

Choose one of these methods:

**Option 1: Using winget (Recommended)**
```bash
winget install Gyan.FFmpeg
```

**Option 2: Using Chocolatey**
```bash
choco install ffmpeg
```

**Option 3: Manual Installation**
1. Download from https://ffmpeg.org/download.html
2. Extract to a folder (e.g., `C:\ffmpeg`)
3. Add `C:\ffmpeg\bin` to your system PATH

## Project Structure

```
Incredibuild Animation/
├── scenes/                    # Animation scenes
│   ├── __init__.py
│   ├── test_scene.py         # Test scene for verification
│   └── components/           # Reusable components
│       ├── __init__.py
│       └── common.py         # Common utilities & brand elements
├── media/                    # Generated output (auto-created)
│   ├── videos/
│   └── images/
├── assets/                   # Static assets (logos, images)
├── manim.cfg                 # Manim configuration
└── README.md
```

## Running Animations

### Basic Commands

```bash
# Preview a scene (low quality for fast rendering)
manim -pql scenes/test_scene.py TestScene

# Render in high quality
manim -pqh scenes/test_scene.py TestScene

# Render at production quality (4K)
manim -pqp scenes/test_scene.py TestScene

# Render without preview
manim -qh scenes/test_scene.py TestScene
```

### Quality Flags
- `-ql` : Low quality (480p, 15fps) - fast preview
- `-qm` : Medium quality (720p, 30fps)
- `-qh` : High quality (1080p, 60fps)
- `-qp` : Production quality (4K, 60fps)
- `-p`  : Preview after rendering

## Creating New Scenes

1. Create a new Python file in `scenes/`
2. Import from manim: `from manim import *`
3. Create a class that inherits from `Scene`
4. Implement the `construct` method

Example:
```python
from manim import *
from components.common import INCREDIBUILD_ORANGE, create_section_title

class MyScene(Scene):
    def construct(self):
        title = create_section_title("My Animation")
        self.play(Write(title))
        self.wait(2)
```

## Available Components

See `scenes/components/common.py` for:
- Brand colors (`INCREDIBUILD_ORANGE`, `INCREDIBUILD_BLUE`, etc.)
- `create_section_title()` - Styled titles
- `create_subtitle()` - Styled subtitles
- `create_bullet_list()` - Bullet point lists
- `BuildNode` - Node visualization for build graphs
- `ServerIcon` - Server/computer visual
- `ProgressBar` - Animated progress bar

## Resources

- [Manim Documentation](https://docs.manim.community/en/stable/)
- [Manim Example Gallery](https://docs.manim.community/en/stable/examples.html)
- [Manim Tutorials](https://docs.manim.community/en/stable/tutorials_guides.html)
