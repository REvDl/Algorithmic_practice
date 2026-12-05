



class Solution:
    def candyDistribution(self, numAdults: int, numChildren: int) -> int:
        time_bob = 0
        numChildren += 1
        while numChildren > 0:
            to_child = 8
            to_adults = 4
            if to_adults > numAdults:
                to_child += to_adults - numAdults
            if to_child > numChildren:
                to_adults += to_child - numChildren
            numAdults = max(0, numAdults - to_adults)
            numChildren = max(0, numChildren - to_child)
            time_bob += 5
        return time_bob - 5


obj = Solution()
numAdults = 0
numChildren = 10
print(obj.candyDistribution(numAdults, numChildren))
