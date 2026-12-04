import pytest
from marathon_registration import entry_fee, start_wave, finisher_status


@pytest.mark.parametrize("race, age, message", [
    ("ultra", 30, "unknown race"),
    ("5k", 11, "too young"),
    ("half", 17, "too young for this distance"),
    ("full", 17, "too young for this distance"),
])
def test_entry_fee_rejected(race, age, message):
    with pytest.raises(ValueError, match=message):
        entry_fee(race, age, False, False)


@pytest.mark.parametrize("race, age, early_bird, tshirt, fee", [
    ("5k", 12, False, False, 500),     # youngest allowed
    ("half", 18, False, False, 1200),  # youngest for half
    ("full", 18, False, False, 1800),  # youngest for full
    ("10k", 30, True, False, 600),     # early bird only
    ("10k", 64, False, False, 800),    # just below senior age
    ("10k", 65, False, False, 400),    # senior
    ("10k", 30, False, True, 1100),    # t-shirt only
])
def test_entry_fee_accepted(race, age, early_bird, tshirt, fee):
    assert entry_fee(race, age, early_bird, tshirt) == fee


@pytest.mark.parametrize("best_time, race, wave", [
    (None, "5k", "D"),
    (180, "full", "A"),
    (181, "full", "B"),
    (240, "full", "B"),
    (241, "full", "C"),
    (90, "10k", "A"),
    (91, "10k", "B"),
    (120, "half", "B"),
    (121, "half", "C"),
])
def test_start_wave(best_time, race, wave):
    assert start_wave(best_time, race) == wave


@pytest.mark.parametrize("minutes, race, missed, status", [
    (60, "5k", 1, "DSQ"),
    (360, "full", 0, "finisher"),
    (361, "full", 0, "DNF"),
    (180, "half", 0, "finisher"),
    (181, "half", 0, "DNF"),
    (90, "10k", 0, "finisher"),
    (91, "10k", 0, "DNF"),
])
def test_finisher_status(minutes, race, missed, status):
    assert finisher_status(minutes, race, missed) == status
