

__bad__ = 4


def isBadVersion(version: int) -> bool:
    return version >= __bad__


class Solution:
    def firstBadVersion(self, n: int) -> int:
        left, right = 0, n
        while (right - left) > 1:
            mid = left + (right - left) // 2
            if isBadVersion(mid):
                right = mid
            else:
                left = mid
        return right



obj = Solution()
n = 5
print(obj.firstBadVersion(n))
