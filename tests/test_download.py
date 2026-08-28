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
PROJECT_ROOT = Path(__file__).resolve().parent.parent
DOWNLOADS = Path.home() / "Downloads"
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
        # leave ~/Downloads as we found it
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
            cwd=PROJECT_ROOT,
            capture_output=True,
            text=True,
            timeout=300,
        )
        assert result.returncode == 0, result.stderr
        assert _matches(), f"no file named {EXPECTED_TITLE!r} in {DOWNLOADS}"
    finally:
        for created in _matches():
            created.unlink()


DOWNLOAD_PATH = "/tmp/ytdownload-test"


@pytest.mark.parametrize("url", [URL_FOR_TEST])
def test_default_download_path(url):
    """With no path given, ytdown writes to the desktop Downloads folder."""
    # start clean so we're asserting on a fresh download, not a stale file
    for stale in _matches():
        stale.unlink()
    assert not _matches(), (
        f"{EXPECTED_TITLE!r} unexpectedly already in {DOWNLOADS}"
    )

    try:
        ytdownload.download(url)
        time.sleep(5)
        assert _matches(), (
            f"no file named {EXPECTED_TITLE!r} in {DOWNLOADS}"
        )
    finally:
        # leave ~/Downloads as we found it
        for created in _matches():
            created.unlink()


CUSTOM_DOWNLOADS = Path(DOWNLOAD_PATH)


def _custom_matches():
    return list(CUSTOM_DOWNLOADS.glob(f"{EXPECTED_TITLE}*"))


@pytest.mark.parametrize("url", [URL_FOR_TEST])
def test_custom_download_path(url):
    """`ytdown <url> -d <path>` downloads the video into <path>."""
    CUSTOM_DOWNLOADS.mkdir(parents=True, exist_ok=True)

    # start clean so we're asserting on a fresh download, not a stale file
    for stale in _custom_matches():
        stale.unlink()
    assert not _custom_matches(), (
        f"{EXPECTED_TITLE!r} unexpectedly already in {CUSTOM_DOWNLOADS}"
    )

    try:
        result = subprocess.run(
            [_ytdown_bin(), url, "-d", str(CUSTOM_DOWNLOADS)],
            cwd=PROJECT_ROOT,
            capture_output=True,
            text=True,
            timeout=300,
        )
        assert result.returncode == 0, result.stderr
        assert _custom_matches(), (
            f"no file named {EXPECTED_TITLE!r} in {CUSTOM_DOWNLOADS}"
        )
        # -d must win over the default location
        assert not _matches(), (
            f"{EXPECTED_TITLE!r} also landed in {DOWNLOADS}"
        )
    finally:
        for created in _custom_matches():
            created.unlink()
        for created in _matches():
            created.unlink()
