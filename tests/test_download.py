import pytest
import importlib
import shutil
import subprocess
import sys
import ytdownload
import time
from pathlib import Path

def test_download_has_entrypoint():
    assert callable(ytdownload.download)


def test_download_module_is_reimportable():
    importlib.reload(ytdownload)


URL_FOR_TEST = "https://www.youtube.com/watch?v=QYh6mYIJG2Y&list=RDEMv2ri5oFfHCd4TUQiJNAflg&index=2"
DOWNLOADS = Path(__file__).resolve().parent.parent / "downloads"
EXPECTED_TITLE = "Ariana Grande - 7 rings (Official Video)"


def _matches():
    return list(DOWNLOADS.glob(f"{EXPECTED_TITLE}*"))


@pytest.mark.parametrize("url", [URL_FOR_TEST])
def test_download_downloads(url):
    # start clean so we're asserting on a fresh download, not a stale file
    for stale in _matches():
        stale.unlink()
    assert not _matches(), f"{EXPECTED_TITLE!r} unexpectedly already in {DOWNLOADS}"

    try:
        ytdownload.download(url)
        time.sleep(5)
        assert _matches(), f"no file named {EXPECTED_TITLE!r} in {DOWNLOADS}"
    finally:
        # leave downloads/ as we found it
        for created in _matches():
            created.unlink()


def _ytdown_bin():
    return shutil.which("ytdown") or str(Path(sys.executable).parent / "ytdown")


@pytest.mark.parametrize("url", [URL_FOR_TEST])
def test_ytdown_cli_downloads(url):
    """`ytdown <url>` (the argparse console script) downloads the video."""
    for stale in _matches():
        stale.unlink()
    assert not _matches(), f"{EXPECTED_TITLE!r} unexpectedly already in {DOWNLOADS}"

    try:
        result = subprocess.run(
            [_ytdown_bin(), url],
            cwd=DOWNLOADS.parent,
            capture_output=True,
            text=True,
            timeout=300,
        )
        assert result.returncode == 0, result.stderr
        assert _matches(), f"no file named {EXPECTED_TITLE!r} in {DOWNLOADS}"
    finally:
        for created in _matches():
            created.unlink()


DOWNLOAD_PATH = ""