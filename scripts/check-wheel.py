"""Smoke-test the installed wheel, including its native extension and bundled Pdfium."""

import sys
from pathlib import Path

from tablers import Document, find_tables


def check_wheel(expected: str) -> None:
    """Check the interpreter after import and extract text from a real PDF."""
    version = f"{sys.version_info.major}.{sys.version_info.minor}"
    if sys.version_info >= (3, 13) and not sys._is_gil_enabled():
        version += "t"
    assert version == expected, f"Expected Python {expected}, got {version} after importing tablers"

    sample = Path(__file__).resolve().parents[1] / "tests/data/edge-test.pdf"
    with Document(path=sample) as document:
        tables = find_tables(document.get_page(0))
        assert tables[0].to_list()[0][0].text == "Notice Date"


if __name__ == "__main__":
    check_wheel(sys.argv[1])
