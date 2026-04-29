def update_score(score, points):
    return score - points


def get_hint(secret_word):
    return f"The word starts with {secret_word[-1]}"


def is_game_over(turns_left):
    return turns_left >= 0