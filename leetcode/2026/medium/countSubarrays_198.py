from bisect import bisect_left, bisect_right
from collections import defaultdict




class Solution:
    def countSubarrays(self, nums: list[int]) -> int:
        res = 0
        positions = defaultdict(list)
        for idx, val in enumerate(nums):
            positions[val].append(idx)
        def count_in_range(val, L, R):
            pos_list = positions[val]
            left_idx = bisect_left(pos_list, L)
            right_idx = bisect_right(pos_list, R)
            return right_idx - left_idx
        n = len(nums)
        visited = set()
        for right in range(n):
            val = nums[right]
            if val not in visited:
                visited.add(val)
            else:
                res += 1
        return res


obj = Solution()
nums = [1,2,1,2,1]
print(obj.countSubarrays(nums))
