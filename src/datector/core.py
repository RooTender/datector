import re

from .months import (
    build_month_lookup,
    build_month_pattern,
)

from .validation import is_valid_date


DATE_PATTERN = re.compile(
    r"\b(\d{1,4})[\W_]+(\d{1,2})[\W_]+(\d{1,4})\b"
)

WORD_PATTERN = re.compile(
    r"\b[^\W\d_]+\b",
    re.UNICODE,
)


class Datector:
    def __init__(
        self,
        locale: str | None = None,
    ):
        self.locale = locale

        self.month_lookup = build_month_lookup(
            locale=self.locale,
        )

        self.month_pattern = (
            build_month_pattern(
                self.month_lookup
            )
        )

    def find_dates(
        self,
        text: str,
    ) -> list[str]:
        matches = []

        for match in DATE_PATTERN.finditer(text):
            v1 = int(match.group(1))
            v2 = int(match.group(2))
            v3 = int(match.group(3))

            if is_valid_date(v1, v2, v3):
                matches.append(
                    match.group(0)
                )

        if self.month_pattern:
            matches.extend(
                match.group(0)
                for match in self.month_pattern.finditer(text)
            )

        return matches

    def find_months(
        self,
        text: str,
    ) -> list[str]:
        if not self.month_lookup:
            return []

        matches = []

        for match in WORD_PATTERN.finditer(text):
            token = match.group(0)

            if (
                token.lower()
                in self.month_lookup
            ):
                matches.append(token)

        return matches