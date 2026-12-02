class Solution:
    def asteroidCollision(self, asteroids: list[int]) -> list[int]:
        stack =  []

        for a in asteroids:
            while stack and stack[-1] > 0 and a < 0:
                diff = stack[-1] + a
                if diff > 0:
                    a = 0
                elif diff < 0:
                    stack.pop()
                else:
                    stack.pop()
                    a = 0
            if a != 0:
                stack.append(a)
        return stack

     
        