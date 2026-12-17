class Solution:
    def isRobotBounded(self, instructions: str) -> bool:
        #North, East, South, West
        dir = [(0,1),(1,0),(0,-1),(-1,0)]
        x = y = 0
        d = 0

        for ch in instructions:
            if ch == "G":
                dx, dy = dir[d]
                x += dx
                y += dy            
            elif ch == "L":
                d = (d + 1) % 4

            else:

                d = (d - 1)% 4
        return (x==0 and y==0) or (d != 0)

        