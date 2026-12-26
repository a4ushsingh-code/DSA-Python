class Solution:
    def toggleLightBulbs(self, bulbs: list[int]) -> list[int]:
        res = [0]*101
        for bulb in bulbs:
            res[bulb] ^= 1
        return [bulb for bulb, state in enumerate(res) if state == 1]
        