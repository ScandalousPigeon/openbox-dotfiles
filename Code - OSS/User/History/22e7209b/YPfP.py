class Flower:
    def __init__(self, name: str, num_petals: int, price: float):
        self.name = name
        self.num_petals = num_petals
        self.price = price

    def get_name(self):
        return self.name
    def get_num_petals(self):
        return self.num_petals
    def get_price(self):
        return self.price
    def set_num_petals(self, petals):
        self.num_petals = petals