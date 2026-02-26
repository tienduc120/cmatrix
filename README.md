# cmatrix

A Matrix-style digital rain animation that runs across all connected monitors simultaneously, built with Python and Pygame.

## Features

- Cascading green character rain effect inspired by *The Matrix*
- Automatically detects and spans **all connected monitors**
- Each monitor runs in its own process for smooth, independent animation
- Frameless fullscreen window with fade trail effect
- Exit with `Esc` or `Q`

## Requirements

- Python 3.x
- [pygame](https://www.pygame.org/)
- [screeninfo](https://github.com/rr-/screeninfo)

## Installation

```bash
pip install pygame screeninfo
```

## Usage

```bash
python matrix.py
```

Press `Esc` or `Q` to quit.

## How It Works

- `screeninfo` enumerates all monitors and their positions/dimensions
- A separate `multiprocessing.Process` is spawned for each monitor
- Each process renders falling columns of random ASCII/alphanumeric characters using Pygame
- A semi-transparent black overlay is blitted each frame to create the fading trail effect
- The "head" of each column is rendered in bright green (`200, 255, 200`)

## Make Windows Shortcut Hotkey

- Right-click on Desktop → New > Shortcut
- Add Location:
```bash
pythonw C:\Users\tiend\matrix.py
```