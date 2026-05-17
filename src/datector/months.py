import re

from babel.dates import get_month_names


def build_month_lookup(
    locale: str | None,
) -> dict[str, int]:
    if not locale:
        return {}

    lookup = {}

    for width in (
        "wide",
        "abbreviated",
    ):
        for context in (
            "format",
            "stand-alone",
        ):
            months = get_month_names(
                width=width,
                context=context,
                locale=locale,
            )

            for month_number, name in months.items():
                if not name:
                    continue

                lookup[name.lower()] = month_number

    return lookup


def build_month_pattern(
    month_lookup: dict[str, int],
) -> re.Pattern | None:
    if not month_lookup:
        return None

    parts = [
        rf"\b{re.escape(month)}\b"
        for month in sorted(
            month_lookup.keys(),
            key=len,
            reverse=True,
        )
    ]

    return re.compile(
        "|".join(parts),
        re.IGNORECASE,
    )