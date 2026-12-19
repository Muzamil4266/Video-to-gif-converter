# Video to GIF Converter

A simple Python script that converts video files to high-quality animated GIFs using FFmpeg. It provides a file picker dialog for easy video selection and saves the resulting GIF in the same folder with the same name.

## Features

- 🎬 **Wide format support** — MP4, MOV, AVI, MKV, WebM, FLV, WMV, M4V, and more
- 🖼️ **High-quality output** — Uses palette generation (`palettegen`) with Bayer dithering and rectangle diff mode for fast, good-looking GIFs
- 📁 **Simple workflow** — Pick a video via a native file dialog; the GIF is saved next to it with the same name
- 🔁 **Looping GIFs** — Output GIFs loop infinitely (`-loop 0`)
- ⚡ **No system FFmpeg required** — Uses `imageio-ffmpeg`, which bundles its own FFmpeg binary
- 🖥️ **Cross-platform GUI** — Built with Tkinter (included with most Python installations)

## Requirements

- Python 3.8+
- [imageio-ffmpeg](https://pypi.org/project/imageio-ffmpeg/)

Install the dependency:

```bash
pip install imageio-ffmpeg
```

> **Note:** Tkinter is used for the file dialog and message boxes. It ships with standard Python installers on Windows and macOS. On Linux, you may need to install it separately (e.g., `sudo apt install python3-tk`).

## Usage

Run the script:

```bash
python video_to_gif.py
```

1. A file dialog opens — select the video you want to convert.
2. The script converts the video to GIF using FFmpeg.
3. A message box confirms the output location when finished.

### Example

If you select:

```
C:\Videos\clip.mp4
```

The script produces:

```
C:\Videos\clip.gif
```

## How It Works

The conversion uses a single FFmpeg filter graph:

```text
split[s0][s1];
[s0]palettegen=stats_mode=diff[p];
[s1][p]paletteuse=dither=bayer:bayer_scale=5:diff_mode=rectangle
```

- **`split`** — Splits the video stream into two branches: one for palette generation and one for applying it.
- **`palettegen=stats_mode=diff`** — Builds an optimal color palette, focusing on the parts of the video that change.
- **`paletteuse`** — Applies the palette to the video with:
  - `dither=bayer` and `bayer_scale=5` — Bayer dithering for smooth gradients with a slight, film-like texture
  - `diff_mode=rectangle` — Only updates the changed regions of each frame, which speeds up processing and reduces file size

The output is written with `-loop 0`, so the GIF loops forever.

## Notes & Tips

- **File size:** GIFs of long or high-resolution videos can be very large. For smaller files, trim your video first or reduce its resolution/frame rate before converting.
- **Frame rate:** The GIF keeps the original video's frame rate, which can produce large files for high-FPS sources. To cap it, add `fps=15` to the filter chain (e.g., at the start of `vf`).
- **Resolution:** The original resolution is preserved. To resize, add `scale=480:-1` to the filter chain.
- **Overwrites:** The script overwrites an existing GIF with the same name without prompting (`-y` flag).
- **Errors:** If FFmpeg fails, the last 1000 characters of its error output are shown in an error dialog and printed to the console.

## Troubleshooting

| Problem | Solution |
|---|---|
| `ModuleNotFoundError: No module named 'imageio_ffmpeg'` | Run `pip install imageio-ffmpeg` |
| `ModuleNotFoundError: No module named 'tkinter'` | Install Tkinter (Linux: `sudo apt install python3-tk`) |
| Conversion fails with an FFmpeg error | Check that the input video is valid and not corrupted; the error dialog shows the relevant FFmpeg output |
| GIF is too large | Trim the video, lower the FPS, or downscale the resolution (see **Notes & Tips**) |

## License

This script is provided as-is for personal and educational use. FFmpeg (bundled via `imageio-ffmpeg`) is subject to its own license terms.
