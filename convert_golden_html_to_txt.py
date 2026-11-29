#!/usr/bin/env python3
"""
A script to convert all the html files under `documents/golden_html`
to single line text files. The result will be stored under `documents/txt`
"""

import os
import sys
import pathlib

from html_extract_main import extract_main
from dbk_html2txt import dbk_html2text
from preproc import preprocess

PROGNAME = os.path.basename(sys.argv[0])


def output_path(input_path: pathlib.Path) -> pathlib.Path:
    # input_path.parent returns a Path
    # DONOT call .replace() on it. It will move/delete/alter the filesystem
    # Convert to str first and replace.
    return pathlib.Path(
        str(input_path.parent).replace("golden_html", "txt"),
        f"{input_path.stem}.txt",
    )


def main():
    p = pathlib.Path("./documents/golden_html")
    for file in p.glob("**/*.html"):
        with open(file, "r") as f:
            html = f.read()

            opath = output_path(file)
            opath.parent.mkdir(parents=True, exist_ok=True)

            _ = opath.write_text(preprocess(dbk_html2text(extract_main(html))))
    return


if __name__ == "__main__":
    main()
