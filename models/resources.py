import random

from models.abstractions import Resource


class FoodResource(Resource):
    def __init__(self, amount: float) -> None:
        super().__init__()
        self.amount = amount

    def split(self) -> Resource:
        amount = random.uniform(0, self.amount)
        self.amount = -amount
        return FoodResource(amount=amount)
