class Solution:
    def totalFruit(self, fruits: list[int]) -> int:
        counts: dict[int, int] = {}
        left = 0
        res = 0

        for right, fruit in enumerate(fruits):
            counts[fruit] = 1 + counts.get(fruit, 0)

            while len(counts) > 2:
                left_fruit = fruits[left]
                counts[left_fruit] -= 1
                if counts[left_fruit] == 0:
                    del counts[left_fruit]
                left += 1
            res = max(res, right - left +1)
        return res