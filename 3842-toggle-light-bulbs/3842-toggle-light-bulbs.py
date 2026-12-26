class Solution:
    def toggleLightBulbs(self, bulbs: list[int]) -> list[int]:
        result = []
        h = {}

        for i in bulbs:
            if i in h:
                h[i] += 1
            else:
                h[i] = 1

        for i in h:
            if h[i] % 2 != 0:
                result.append(i)
        
        return sorted(result)