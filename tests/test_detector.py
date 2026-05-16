import pytest
from datector import Datector

@pytest.fixture
def detector() -> Datector:
    return Datector()

@pytest.mark.parametrize("valid_text, expected_date", [
    # Standard formats
    ("Test 16.05.2026 test", "16.05.2026"),
    ("Made in: 01-12-2024", "01-12-2024"),
    ("29/02/2024", "29/02/2024"),
    ("31.12.2025.", "31.12.2025"),

    # Year first
    ("2025-03-09", "2025-03-09"),
    ("2025/03/09", "2025/03/09"),
    ("2025.03.09", "2025.03.09"),

    # Weird separators
    ("2025|03|09", "2025|03|09"),
    ("2025_03_09", "2025_03_09"),
    ("2025~03~09", "2025~03~09"),
    ("2025:03:09", "2025:03:09"),

    # Multiple separators
    ("2025---03---09", "2025---03---09"),
    ("2025   03   09", "2025   03   09"),

    # Two-digit year
    ("09-03-25", "09-03-25"),
    ("25/03/09", "25/03/09"),

    # Embedded in text
    ("Invoice date: 2025-03-09 included", "2025-03-09"),
    ("foo 16_05_2026 bar", "16_05_2026"),

    # Edge-ish but still structurally valid
    ("1/1/25", "1/1/25"),
    ("9999-12-31", "9999-12-31"),
])
def test_detects_valid_dates(detector: Datector, valid_text: str, expected_date: str):
    result = detector.find_dates(valid_text)
    assert expected_date in result

@pytest.mark.parametrize("invalid_text", [
    "30.02.2025",
    "31.11.2025",
    "12345678901234567890123456",
    "12-345-67-89",
    "20250215",
])
def test_ignores_invalid_dates_and_noise(detector: Datector, invalid_text: str):
    assert detector.find_dates(invalid_text) == []