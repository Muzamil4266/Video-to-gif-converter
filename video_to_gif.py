import subprocess
import sys
import tkinter as tk
from pathlib import Path
from tkinter import filedialog, messagebox

import imageio_ffmpeg  # pip install imageio-ffmpeg


def pick_video():
    root = tk.Tk()
    root.withdraw()
    root.attributes("-topmost", True)
    path = filedialog.askopenfilename(
        title="Select video",
        filetypes=[
            ("Video files", "*.mp4 *.mov *.avi *.mkv *.webm *.flv *.wmv *.m4v"),
            ("All files", "*.*"),
        ],
    )
    return root, path


def convert(video: Path, gif: Path):
    ffmpeg = imageio_ffmpeg.get_ffmpeg_exe()
    # original size + original fps
    # diff palette + bayer dither + rectangle diff = fast, good quality
    vf = (
        "split[s0][s1];"
        "[s0]palettegen=stats_mode=diff[p];"
        "[s1][p]paletteuse=dither=bayer:bayer_scale=5:diff_mode=rectangle"
    )
    cmd = [ffmpeg, "-y", "-i", str(video), "-vf", vf, "-loop", "0", str(gif)]
    result = subprocess.run(cmd, capture_output=True, text=True)
    if result.returncode != 0:
        raise RuntimeError(result.stderr[-1000:])


def main():
    root, path = pick_video()
    if not path:
        print("No file selected.")
        sys.exit(0)

    video = Path(path)
    gif = video.with_suffix(".gif")  # same folder, same name

    try:
        print(f"Converting: {video}")
        convert(video, gif)
        print(f"Saved: {gif}")
        messagebox.showinfo("Done", f"GIF saved:\n{gif}")
    except Exception as e:
        messagebox.showerror("Error", str(e))
        raise
    finally:
        root.destroy()


if __name__ == "__main__":
    main()