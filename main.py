from state import parse_state
from planner import choose_action


def agent(obs):
    """
    Kaggle entry point.
    """

    state = parse_state(obs)

    return choose_action(state)