import heapq
class Solution:
    def findMaximizedCapital(self, k: int, w: int, profits: list[int], capital: list[int]) -> int:
        max_profits = [] #Will store potential profits that can bemade using the  current capital we have
        min_capital = [(c, p) for c,p in zip(capital, profits)]
        heapq.heapify(min_capital)

        for _ in range(k):
            while min_capital and min_capital[0][0] <= w:
                capital, profit = heapq.heappop(min_capital)
                heapq.heappush(max_profits, -profit)
            if not max_profits:
                break
            w += -1*heapq.heappop(max_profits)
        return w