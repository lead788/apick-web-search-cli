#!/usr/bin/env python3
"""웹 검색 명령줄 도구 — 검색어로 웹을 검색해 제목·주소·발췌문을 표로 받습니다. 조사 자동화의 기본 도구입니다."""
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

from apick_lib.engine import main  # noqa: E402


def run():
    with open(os.path.join(HERE, "recipe.json"), encoding="utf-8") as fh:
        recipe = json.load(fh)
    return main(recipe, sys.argv[1:])


if __name__ == "__main__":
    sys.exit(run())
