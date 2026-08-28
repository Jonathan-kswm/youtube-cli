# TODO: mvp is a command line tool that takes a youtube url that downloads from a url input
#       then look at adding arguments
import argparse
import os
from pathlib import Path

from static_ffmpeg import add_paths
from yt_dlp import YoutubeDL


add_paths(weak=True) # paths for ffmpeg

DEFAULT_DOWNLOAD_DIR = Path.home() / "Downloads"


def _node_runtime_dir() -> str:

    import nodejs_wheel.executable as _exe

    root = os.path.dirname(_exe.__file__)
    return root if os.name == "nt" else os.path.join(root, "bin")


def _build_opts(directory: str | os.PathLike[str] | None = None) -> dict:

    target = Path(directory).expanduser() if directory else DEFAULT_DOWNLOAD_DIR

    return {
        "format": "bestvideo[height<=1080]+bestaudio/best",
        "merge_output_format": "mp4",
        "outtmpl": str(target / "%(title)s.%(ext)s"),
        "noplaylist": True,
        "js_runtimes": {"node": {"path": _node_runtime_dir()}},
    }


def download(url: str, directory: str | os.PathLike[str] | None = None):

    with YoutubeDL(_build_opts(directory)) as ydl:
        # metadata only, no download
        info = ydl.extract_info(url, download=False)
        print(info["title"], info["duration"])

        # actually fetch it
        ydl.download([url])


def main(argv: list[str] | None = None) -> None:
    parser = argparse.ArgumentParser(
        prog="ytdown", description="Download a YouTube video as mp4."
    )
    parser.add_argument("url", help="URL of the YouTube video to download")
    parser.add_argument(
        "-d",
        "--directory",
        help=f"directory to save the video into (default: {DEFAULT_DOWNLOAD_DIR})",
    )

    args = parser.parse_args(argv)
    download(args.url, args.directory)


if __name__ == "__main__":
    main()
