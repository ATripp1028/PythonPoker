def is_betting_action(action: str):
    return action == "decrease_bet" or action == "increase_bet" or action == "submit"
