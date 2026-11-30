


class Cashier:

    def __init__(self, n: int, discount: int, products: list[int], prices: list[int]):
        self.n = n
        self.discount = discount
        self.products = products
        self.prices = prices
        self.count_client = 0

    def getBill(self, product: list[int], amount: list[int]) -> float:
        self.count_client += 1
        res = 0
        for idx, val in enumerate(product):
            res += amount[idx] * (self.prices[self.products.index(val)])
        if self.count_client % self.n == 0:
            return res * ((100 - self.discount) / 100)
        else:
            return res

