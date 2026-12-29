#  Copyright (c) Microsoft Corporation. All rights reserved.
#  Licensed under the MIT License.

from datetime import datetime

import pytest

from recognizers_date_time import recognize_datetime


@pytest.mark.parametrize("phrase,reference,past,future", [
    ("on the 31st", datetime(2025, 11, 10), "2025-10-31", "2025-12-31"),
    ("on the 31st", datetime(2025, 12, 10), "2025-10-31", "2025-12-31"),
    ("on the 30th", datetime(2025, 1, 31), "2025-01-30", "2025-03-30"),
    ("on the 29th", datetime(2024, 3, 1), "2024-02-29", "2024-03-29"),
    ("on the 29th", datetime(2025, 3, 1), "2025-01-29", "2025-03-29"),
    ("on the 31st", datetime(2025, 12, 31), "2025-10-31", "2025-12-31"),
    ("on the 31st", datetime(2025, 12, 31, 12), "2025-12-31", "2026-01-31"),
])
def test_implicit_day_of_month(phrase, reference, past, future):
    result, = recognize_datetime(phrase, "en-us", reference=reference)
    values = result.resolution["values"]
    assert [entry["value"] for entry in values] == [past, future]
    assert all(entry["timex"] == "XXXX-XX-" + future[-2:] for entry in values)
