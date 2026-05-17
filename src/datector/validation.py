from datetime import datetime
from typing import Iterable


def possible_formats(
    v1: int,
    v2: int,
    v3: int,
) -> Iterable[tuple[int, int, int]]:
    if v1 > 31:
        yield (v1, v2, v3)
        return

    if v3 > 31:
        yield (v3, v2, v1)
        yield (v3, v1, v2)
        return

    yield (v3, v2, v1)  # DD/MM/YYYY
    yield (v3, v1, v2)  # MM/DD/YYYY
    yield (v1, v2, v3)  # YYYY/MM/DD


def is_valid_calendar_date(
    year: int,
    month: int,
    day: int,
) -> bool:
    if not (1 <= month <= 12):
        return False

    if not (1 <= day <= 31):
        return False

    try:
        datetime(
            year=year,
            month=month,
            day=day,
        )
        return True

    except ValueError:
        return False


def is_valid_date(
    v1: int,
    v2: int,
    v3: int,
) -> bool:
    for year, month, day in possible_formats(
        v1,
        v2,
        v3,
    ):
        if is_valid_calendar_date(
            year,
            month,
            day,
        ):
            return True

    return False