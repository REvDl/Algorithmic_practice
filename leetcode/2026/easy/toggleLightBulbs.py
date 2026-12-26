from collections import Counter


class Solution:
    def toggleLightBulbs(self, bulbs: list[int]) -> list[int]:
        count = Counter(bulbs)
        return sorted(light for light, c in count.items() if c % 2 != 0)



obj = Solution()
bulbs = [10,30,20,10]
print(obj.toggleLightBulbs(bulbs))
