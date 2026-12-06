class Solution:
    def champagneTower(self, poured: int, query_row: int, query_glass: int) -> float:
        prev_row = [float(poured)]

        for row in range(1, query_row+1):
            new_row = [0.0] * (row+1)
            for c in range(row):
                excess = prev_row[c] -1.0
                if excess > 0:
                    half = 0.5 * excess
                    new_row[c] += half
                    new_row[c+1] += half
            prev_row = new_row
        return min(1.0, prev_row[query_glass])