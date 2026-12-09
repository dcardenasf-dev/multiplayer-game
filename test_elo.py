from elo import update_ratings

def test_equal_ratings():
    assert update_ratings(1000, 1000) == (1016, 984)

def test_strong_beats_weak():
    assert update_ratings (1200, 800) == (1203, 797)

def test_upset():
    assert update_ratings (800, 1200) == (829, 1171)
