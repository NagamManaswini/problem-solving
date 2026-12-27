class Solution:
    def maxLevel(self, x: int, fastRate: int, slowRate: int, t: int) -> int:
        while t > 0 and x < 100:
            if x < 70:
                if t >= fastRate:
                    t -= fastRate
                    x += 1
                else:
                    break
            else:
                if t >= slowRate:
                    t -= slowRate
                    x += 1
                else:
                    break
        return x

        