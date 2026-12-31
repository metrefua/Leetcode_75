class StockSpanner:

    def __init__(self):
        self.stack = []
        

    def next(self, price: int) -> int:
        cur = 1
        while self.stack and self.stack[-1][0] <= price:
            pri, val = self.stack.pop()
            cur += val
        self.stack.append([price, cur])
        return self.stack[-1][1]