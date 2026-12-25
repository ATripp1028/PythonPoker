BETTING_ACTIONS = ["decrease_bet", "increase_bet", "submit", "select_card"]


def is_betting_action(action: str):
    return action in BETTING_ACTIONS
