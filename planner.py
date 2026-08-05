from state import GameState


def choose_action(state: GameState) -> dict:
    """
    Baseline strategy.

    For now, simply do nothing.

    This verifies that our project structure works before
    adding farming logic.
    """

    return {
        "farmer": ["PASS"],
        "hands": [],
        "market": [],
    }