from abc import ABC, abstractmethod
from dataclasses import dataclass
from enum import Enum
import random


class GroundType(Enum):
    Plain = "plain"
    Wall = "wall"
    Water = "water"
    Home = "home"


class Direction(Enum):
    Here = "here"
    North = "north"
    North_East = "north_east"
    East = "east"
    South_East = "south_east"
    South = "south"
    South_West = "south_west"
    West = "west"
    North_West = "north_west"


class ResourcesType(Enum):
    Food = "food"
    Stuff = "stuff"
    Poison = "poison"


@dataclass
class Position:
    row: int
    col: int


class Clamped:
    def __init__(self, default: float = 1.0) -> None:
        self.default = default

    def __set_name__(self, owner: type, name: str) -> None:
        self.attr = f"_{name}"

    def __get__(self, obj: object, owner: type | None = None) -> float:
        if obj is None:
            return self.default
        return getattr(obj, self.attr, self.default)

    def __set__(self, obj: object, value: float) -> None:
        setattr(obj, self.attr, min(1.0, max(0.0, value)))


class PlayerDecision(Enum):

    Rest = "rest"
    Attack = "attack"

    Collect_Resource = "collect_resource"
    Store_Resource = "store_resource"
    Store_Resouce = Store_Resource

    Go_North = "go_north"
    Go_North_East = "go_north_east"
    Go_East = "go_east"
    Go_South_East = "go_south_east"
    Go_South = "go_south"
    Go_South_West = "go_south_west"
    Go_West = "go_west"
    Go_North_West = "go_north_west"


class PlayerType(Enum):
    Scrapper = "scrapper"
    Beast = "beast"


class PlayerState(Enum):
    Normal = "normal"
    Sleeping = "sleeping"
    Dead = "dead"


class Resource(ABC):
    amount: Clamped

    @abstractmethod
    def split(self) -> Resource: ...


class Player(ABC):
    state: PlayerState
    position: Position
    resources: Resource
    stamina: Clamped
    health: Clamped
    happiness: Clamped

    @abstractmethod
    def make_decision(
        self, surroundings: dict[Direction, tuple[Ground, list[Player]]]
    ) -> PlayerDecision: ...


class Ground(ABC):
    resources: Resource
    type: GroundType
    _wilderness: float

    @property
    def wilderness(self) -> float:
        """wilder the ground item, harder it is to get some resource from it"""
        return self._wilderness

    @property
    @abstractmethod
    def wealth(self) -> float:
        """
        Defines wealth of given ground item, most likely more wealth mean more resources, can be a trick of gods....
        """

    def add_resource(self, resource: Resource) -> None:
        """only gods can add resources to ground (aka World)"""
        self.resources.amount = +resource.amount

    def get_resource(self) -> Resource | None:
        """some players can try to obtain resource, but sometimes they fail"""
        if not self.resources:
            return None
        if random.random() < self.wilderness:
            return None

        return self.resources.split()


@dataclass
class WorldConfig:
    columns: int
    rows: int
    player_count: int
    speed: float  # frames per second
