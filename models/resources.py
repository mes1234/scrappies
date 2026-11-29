import random

from models.abstractions import Clamped, Resource


class FoodResource(Resource):
    amount = Clamped(0.0)

    def __init__(self, amount: float) -> None:
        super().__init__()
        self.amount = amount

    def split(self) -> Resource:
        amount = random.uniform(0, self.amount)
        self.amount = self.amount - amount
        return FoodResource(amount=amount)
