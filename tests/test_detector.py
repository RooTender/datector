import pytest

from datector import Datector


@pytest.fixture
def detector() -> Datector:
    return Datector()


@pytest.fixture
def pl_detector() -> Datector:
    return Datector(
        locale="pl_PL",
    )


@pytest.fixture
def en_detector() -> Datector:
    return Datector(
        locale="en_US",
    )


@pytest.fixture
def de_detector() -> Datector:
    return Datector(
        locale="de_DE",
    )


@pytest.mark.parametrize("valid_text, expected_date", [
    ("Test 16.05.2026 test", "16.05.2026"),
    ("Made in: 01-12-2024", "01-12-2024"),
    ("29/02/2024", "29/02/2024"),
    ("31.12.2025.", "31.12.2025"),

    ("2025-03-09", "2025-03-09"),
    ("2025/03/09", "2025/03/09"),
    ("2025.03.09", "2025.03.09"),

    ("2025|03|09", "2025|03|09"),
    ("2025_03_09", "2025_03_09"),
    ("2025~03~09", "2025~03~09"),
    ("2025:03:09", "2025:03:09"),

    ("2025---03---09", "2025---03---09"),
    ("2025   03   09", "2025   03   09"),

    ("09-03-25", "09-03-25"),
    ("25/03/09", "25/03/09"),

    ("Invoice date: 2025-03-09 included", "2025-03-09"),
    ("foo 16_05_2026 bar", "16_05_2026"),

    ("1/1/25", "1/1/25"),
    ("9999-12-31", "9999-12-31"),
])
def test_detects_valid_dates(
    detector: Datector,
    valid_text: str,
    expected_date: str,
):
    result = detector.find_dates(valid_text)

    assert expected_date in result


@pytest.mark.parametrize("invalid_text", [
    "30.02.2025",
    "31.11.2025",
    "12345678901234567890123456",
    "12-345-67-89",
    "20250215",
])
def test_ignores_invalid_dates_and_noise(
    detector: Datector,
    invalid_text: str,
):
    assert detector.find_dates(invalid_text) == []


@pytest.mark.parametrize("text, expected_month", [
    ("2 marca", "marca"),
    ("marzec", "marzec"),
])
def test_detects_polish_months(
    pl_detector: Datector,
    text: str,
    expected_month: str,
):
    result = pl_detector.find_months(text)

    assert expected_month in result


@pytest.mark.parametrize("text, expected_month", [
    ("See you in March", "March"),
    ("march", "march"),
])
def test_detects_english_months(
    en_detector: Datector,
    text: str,
    expected_month: str,
):
    result = en_detector.find_months(text)

    assert expected_month in result


@pytest.mark.parametrize("text, expected_month", [
    ("Treffen im März", "März"),
])
def test_detects_german_months(
    de_detector: Datector,
    text: str,
    expected_month: str,
):
    result = de_detector.find_months(text)

    assert expected_month in result


def test_does_not_detect_textual_months_without_locale():
    detector = Datector()

    result = detector.find_months(
        "Spotkanie 2 marca"
    )

    assert result == []


@pytest.mark.parametrize("text", [
    "marsjanin",
    "marketing",
    "demarche",
    "framework",
    "smartfon",
])
def test_does_not_match_partial_words(
    pl_detector: Datector,
    text: str,
):
    result = pl_detector.find_months(text)

    assert result == []


@pytest.mark.parametrize("text", [
    "2 marki koszul",
    "Sprzedano 3 marki aut",
    "marketing automation",
    "marsjanin przyleciał",
    "framework do testów",
    "demarche polityczne",
    "smartfon marki Samsung",
    "marching band competition",
    "Markus kupił komputer",
])
def test_does_not_detect_semantic_false_positives(
    pl_detector: Datector,
    text: str,
):
    result = pl_detector.find_months(text)

    assert result == []


@pytest.mark.parametrize("text", [
    "marcin",
    "marka",
    "marki",
    "marchew",
    "martwy",
    "marten",
])
def test_does_not_match_month_like_words(
    pl_detector: Datector,
    text: str,
):
    result = pl_detector.find_months(text)

    assert result == []