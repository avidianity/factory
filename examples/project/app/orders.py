class Orders:
    def __init__(self):
        self.orders = []

    def submit(self, account, key):
        order = (account, key, len(self.orders) + 1)
        self.orders.append(order)
        return order[2]
