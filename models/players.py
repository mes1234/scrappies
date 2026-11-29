import random

from models.abstractions import (
    Clamped,
    Direction,
    Ground,
    Player,
    PlayerDecision,
    PlayerState,
)
from models.resources import FoodResource


class Scrapper(Player):
    stamina = Clamped(1.0)
    health = Clamped(1.0)
    happiness = Clamped(1.0)

    def __init__(self, name: str = "Scrapper") -> None:
        super().__init__()
        self.name = name
        self.resources = FoodResource(amount=1.0)
        self.state = PlayerState.Normal

    def make_decision(
        self, surroundings: dict[Direction, tuple[Ground, list[Player]]]
    ) -> PlayerDecision:
        return random.choice(list(PlayerDecision))


class Beast(Player):
    stamina = Clamped(1.0)
    health = Clamped(1.0)
    happiness = Clamped(1.0)

    def __init__(self, name: str = "Beast") -> None:
        super().__init__()
        self.name = name
        self.resources = FoodResource(amount=1.0)
        self.state = PlayerState.Normal

    def make_decision(
        self, surroundings: dict[Direction, tuple[Ground, list[Player]]]
    ) -> PlayerDecision:
        return random.choice(list(PlayerDecision))
