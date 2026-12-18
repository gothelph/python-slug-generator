"""Сформировать короткое имя из произвольного заголовка."""

import argparse
import re
import unicodedata


def make_slug(title: str) -> str:
    normalized = unicodedata.normalize("NFKC", title).casefold()
    return re.sub(r"[\W_]+", "-", normalized).strip("-")


def main() -> None:
    parser = argparse.ArgumentParser(description="Короткое имя из заголовка")
    parser.add_argument("title", metavar="ЗАГОЛОВОК")
    args = parser.parse_args()

    slug = make_slug(args.title)
    if not slug:
        parser.error("В заголовке должна быть хотя бы одна буква или цифра.")
    print(slug)


if __name__ == "__main__":
    main()
