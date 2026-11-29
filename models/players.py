from enum import Enum
import random

from models.abstractions import (
    Clamped,
    Direction,
    Ground,
    GroundType,
    Player,
    PlayerDecision,
    PlayerState,
)
from models.resources import FoodResource


class PlayeBrain(Enum):
    Random = "random"
    Logic = "logic"
    Neural = "neural"


class Scrapper(Player):
    brain = PlayeBrain.Logic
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
        match self.brain:
            case PlayeBrain.Random:
                return random.choice(list(PlayerDecision))
            case PlayeBrain.Logic:
                return self._make_logic_decision(surroundings)
            case _:
                raise ValueError(f"Unsupported player brain: {self.brain}")

    def _make_logic_decision(
        self, surroundings: dict[Direction, tuple[Ground, list[Player]]]
    ) -> PlayerDecision:
        if (
            surroundings[Direction.Here][0].type == GroundType.Home
            and self.resources.amount > 0.5
        ):
            return PlayerDecision.Store_Resouce

        if (
            surroundings[Direction.Here][0].type != GroundType.Home
            and surroundings[Direction.Here][0].resources.amount > 0.1
        ):
            return PlayerDecision.Collect_Resource

        picked_direction = self._try_find_direction_with_most_resources(surroundings)

        if picked_direction != None:
            return picked_direction
        else:
            return self._try_random_direct()

    def _try_random_direct(self) -> PlayerDecision:
        decisions = [
            PlayerDecision.Go_North,
            PlayerDecision.Go_East,
            PlayerDecision.Go_South,
            PlayerDecision.Go_West,
        ]

        return random.choice(decisions)

    def _try_find_direction_with_most_resources(
        self, surroundings: dict[Direction, tuple[Ground, list[Player]]]
    ) -> PlayerDecision | None:
        decisions = {
            Direction.North: PlayerDecision.Go_North,
            Direction.North_East: PlayerDecision.Go_North_East,
            Direction.East: PlayerDecision.Go_East,
            Direction.South_East: PlayerDecision.Go_South_East,
            Direction.South: PlayerDecision.Go_South,
            Direction.South_West: PlayerDecision.Go_South_West,
            Direction.West: PlayerDecision.Go_West,
            Direction.North_West: PlayerDecision.Go_North_West,
        }
        candidates = [
            (ground.resources.amount, decision)
            for direction, decision in decisions.items()
            if direction in surroundings
            for ground in [surroundings[direction][0]]
            if ground.type not in (GroundType.Wall, GroundType.Water, GroundType.Home)
        ]
        if not candidates:
            return None

        most_resources, decision = max(candidates, key=lambda candidate: candidate[0])
        return decision if most_resources > 0.1 else None


class Beast(Player):
    brain = PlayeBrain.Logic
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
        match self.brain:
            case PlayeBrain.Random:
                return self._try_random_direct(surroundings)
            case PlayeBrain.Logic:
                return self._make_logic_decision(surroundings)
            case _:
                raise ValueError(f"Unsupported player brain: {self.brain}")

    def _make_logic_decision(
        self, surroundings: dict[Direction, tuple[Ground, list[Player]]]
    ) -> PlayerDecision:
        if self.stamina <= 0.5:
            return self._try_random_direct(surroundings)

        here_ground, here_players = surroundings[Direction.Here]
        if (
            here_ground.type != GroundType.Home
            and any(not isinstance(player, Beast) for player in here_players)
        ):
            return PlayerDecision.Attack

        directions = {
            Direction.North: PlayerDecision.Go_North,
            Direction.North_East: PlayerDecision.Go_North_East,
            Direction.East: PlayerDecision.Go_East,
            Direction.South_East: PlayerDecision.Go_South_East,
            Direction.South: PlayerDecision.Go_South,
            Direction.South_West: PlayerDecision.Go_South_West,
            Direction.West: PlayerDecision.Go_West,
            Direction.North_West: PlayerDecision.Go_North_West,
        }
        targets = [
            decision
            for direction, decision in directions.items()
            for ground, players in [surroundings[direction]]
            if ground.type != GroundType.Home
            and any(not isinstance(player, Beast) for player in players)
        ]
        return (
            random.choice(targets)
            if targets
            else self._try_random_direct(surroundings)
        )

    def _try_random_direct(
        self, surroundings: dict[Direction, tuple[Ground, list[Player]]]
    ) -> PlayerDecision:
        directions = {
            Direction.North: PlayerDecision.Go_North,
            Direction.East: PlayerDecision.Go_East,
            Direction.South: PlayerDecision.Go_South,
            Direction.West: PlayerDecision.Go_West,
        }
        candidates = [
            decision
            for direction, decision in directions.items()
            if surroundings[direction][0].type not in (
                GroundType.Home,
                GroundType.Wall,
                GroundType.Water,
            )
        ]
        return (
            random.choice(candidates)
            if candidates
            else PlayerDecision.Rest
        )
