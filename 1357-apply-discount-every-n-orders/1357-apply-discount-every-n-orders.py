class Cashier:

    def __init__(self, n: int, discount: int, products: list[int], prices: list[int]):
        self.n = n
        self.discount = discount
        self.price_of = dict(zip(products, prices))
        self.count = 0

    def getBill(self, product: list[int], amount: list[int]) -> float:
        self.count += 1
        subtotal = 0
        for p, a in zip(product, amount):
            subtotal += self.price_of[p] * a

        if self.count % self.n == 0:
            return subtotal * (100 - self.discount) / 100
        return float(subtotal)


