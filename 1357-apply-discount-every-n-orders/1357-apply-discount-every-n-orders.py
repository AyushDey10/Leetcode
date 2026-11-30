class Cashier(object):

    def __init__(self, n, discount, products, prices):
        """
        :type n: int
        :type discount: int
        :type products: List[int]
        :type prices: List[int]
        """
        self.n = n
        self.discount = discount
        self.prices = dict(zip(products, prices))
        self.customer_count = 0

    def getBill(self, product, amount):
        self.customer_count += 1

        total = 0
        for p, a in zip(product, amount):
            total += self.prices[p] * a

        if self.customer_count % self.n == 0:
            total = total * (100 - self.discount) / 100.0

        return float(total)