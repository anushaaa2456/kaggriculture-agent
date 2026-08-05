from dataclasses import dataclass
from typing import Dict, List, Any


@dataclass
class GameState:
    player: int
    day: int
    hour: int
    step: int

    money: int

    seeds: Dict[str, int]
    shed: Dict[str, int]

    market_prices: Dict[str, int]
    market_inventory: Dict[str, int]

    farmer_pos: List[int]
    hands: List[List[int]]

    tiles: List[List[Any]]


def parse_state(obs: dict) -> GameState:
    """
    Convert Kaggriculture observation into a cleaner object.

    The rest of the codebase should use GameState instead of
    accessing obs directly.
    """

    player = obs["player"]

    farm = obs["farms"][player]

    private = obs["private"]

    market = obs["market"]

    return GameState(
        player=player,
        day=obs["day"],
        hour=obs["hour"],
        step=obs["step"],

        money=farm["money"],

        seeds=private["seeds"],
        shed=private["shed"],

        market_prices=market["prices"],
        market_inventory=market["inventory"],

        farmer_pos=farm["farmer"],
        hands=farm["hands"],

        tiles=farm["tiles"],
    )