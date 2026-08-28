# TODO: mvp is a command line tool that takes a youtube url that downloads from a url input
#       then look at adding arguments
import argparse
import os

from static_ffmpeg import add_paths
from yt_dlp import YoutubeDL


add_paths(weak=True) # paths for ffmpeg


def _node_runtime_dir() -> str:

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


def main(argv: list[str] | None = None) -> None:
    parser = argparse.ArgumentParser(
        prog="ytdown", description="Download a YouTube video as mp4."
    )
    parser.add_argument("url", help="URL of the YouTube video to download")
    args = parser.parse_args(argv)
    download(args.url)


if __name__ == "__main__":
    main()
