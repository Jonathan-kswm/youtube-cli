import pytest
import importlib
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


@pytest.mark.parametrize("url", [URL_FOR_TEST])
def test_download_downloads(url):
    ytdownload.download(url)
    time.sleep(15)
    matches = list(DOWNLOADS.glob(f"{EXPECTED_TITLE}*"))
    assert matches,f"no file named {EXPECTED_TITLE!r} in {DOWNLOADS}"