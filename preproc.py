#!/usr/bin/env python3
import os
import sys
import argparse
import re

PROGNAME = os.path.basename(sys.argv[0])


def is_codeblock(string: str):
    """
    {```\n```} is the smallest code block
    """
    if len(string) < 7:
        return False
    return string.startswith("```") and string.endswith("```")


def is_inline_codeblock(string: str):
    return string.startswith("`") and string.endswith("`")


def preprocess(string: str) -> str:
    """
    Returns a single line with lowercase alphanumeric non-code tokens
    and case-preserved, trailing chars removed code tokens
    """
    # Block finders
    CODEBLOCK = re.compile(r"(^```[\s\S]*?^```$)", flags=re.M)
    INLINE_CODE = re.compile(r"(`.+?`)")

    # Standard tokenization
    REGULAR_TOKEN = re.compile(r"[a-z0-9]+")

    # Remove trailing punctuations but preserves anything before that
    # 'check -cov' will be tokenized as 'check', '-cov'
    # 'clock = 69;' will become 'clock', '69'
    CODE_TOKEN = re.compile(r"[a-zA-Z0-9_\-]+[a-zA-Z0-9]")

    tokens: list[str] = []
    # Split into codeblock/non-codeblock
    for block in CODEBLOCK.split(string):
        if is_codeblock(block):
            tokens += CODE_TOKEN.findall(block)
        else:
            # Split non-codeblocks into inline/non-line code
            for tok in INLINE_CODE.split(block):
                if is_inline_codeblock(tok):
                    tokens += CODE_TOKEN.findall(tok)
                else:
                    tokens += REGULAR_TOKEN.findall(tok.lower())
    return " ".join(str(tok) for tok in tokens)


def main():
    parser = argparse.ArgumentParser()
    _ = parser.add_argument(
        "FILE",
        nargs="?",
        help="Defaults to STDIN",
        default="/dev/stdin",
        type=str,
    )
    _ = parser.add_argument(
        "-o",
        "--output",
        required=False,
        help="Defaults to STDOUT",
        default="/dev/stdout",
        type=str,
    )
    args = parser.parse_args()

    with open(args.FILE, "r") as f:
        txt = f.read()
        with open(args.output, "w") as of:
            _ = of.write(preprocess(txt))


if __name__ == "__main__":
    main()
