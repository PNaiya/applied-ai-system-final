from buggy_game.game import update_score, get_hint, is_game_over


def test_update_score():
    assert update_score(10, 5) == 15


def test_get_hint():
    assert get_hint("python") == "The word starts with p"


def test_is_game_over_false():
    assert is_game_over(3) is False


def test_is_game_over_true():
    assert is_game_over(0) is True