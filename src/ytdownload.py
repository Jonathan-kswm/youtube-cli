# TODO: mvp is a command line tool that takes a youtube url that downloads from a url input
#       then look at adding arguments
import os

from static_ffmpeg import add_paths
from yt_dlp import YoutubeDL

# Ensure ffmpeg/ffprobe are available. Uses a system install if one is already
# on PATH; otherwise downloads the static-ffmpeg binaries on first run and adds
# them to PATH for this process.
add_paths(weak=True)


def _node_runtime_dir() -> str:
    """Directory holding the `node` binary bundled by nodejs-wheel-binaries.

    yt-dlp needs a JavaScript runtime to solve YouTube's signature challenges.
    Shipping node as a wheel means `uv sync` is all another machine needs.
    """
    import nodejs_wheel.executable as _exe

    root = os.path.dirname(_exe.__file__)
    return root if os.name == "nt" else os.path.join(root, "bin")


def download(url: str):
    opts = {
        "format": "bestvideo[height<=1080]+bestaudio/best",
        "merge_output_format": "mp4",
        "outtmpl": "downloads/%(title)s.%(ext)s",
        "noplaylist": True,
        "js_runtimes": {"node": {"path": _node_runtime_dir()}},
    }

    with YoutubeDL(opts) as ydl:
        # metadata only, no download
        info = ydl.extract_info(url, download=False)
        print(info["title"], info["duration"])

        # actually fetch it
        ydl.download([url])


if __name__ == "__main__":
    download()
