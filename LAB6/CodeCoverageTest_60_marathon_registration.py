import pytest
from marathon_registration import entry_fee, start_wave, finisher_status


# entry_fee: invalid inputs
def test_unknown_race():
    with pytest.raises(ValueError, match="unknown race"):
        entry_fee("ultra", 25, False, False)


def test_too_young_for_any_race():
    with pytest.raises(ValueError, match="too young"):
        entry_fee("5k", 10, False, False)


def test_too_young_for_half():
    with pytest.raises(ValueError, match="too young for this distance"):
        entry_fee("half", 16, False, False)


# entry_fee: discounts and add-ons
def test_standard_fee():
    assert entry_fee("10k", 30, False, False) == 800


def test_all_fee_adjustments():
    # 1200 - 300 early bird = 900, halved for senior = 450, plus 300 t-shirt
    assert entry_fee("half", 70, True, True) == 750


# start_wave
def test_wave_without_best_time():
    assert start_wave(None, "full") == "D"


def test_wave_a():
    assert start_wave(170, "full") == "A"


def test_wave_b():
    assert start_wave(110, "10k") == "B"


def test_wave_c():
    assert start_wave(150, "half") == "C"


# finisher_status
def test_missed_checkpoint():
    assert finisher_status(100, "10k", 2) == "DSQ"


def test_full_finisher():
    assert finisher_status(300, "full", 0) == "finisher"


def test_half_finisher():
    assert finisher_status(150, "half", 0) == "finisher"


def test_short_race_did_not_finish():
    assert finisher_status(120, "5k", 0) == "DNF"
