from collections import defaultdict
from typing import List

class Solution:
    def longestSubarray(self, nums: List[int]) -> int:
        res = []
        n = len(nums)
        curr_sub = []
        curr_dist = 0
        for i in range(1, n):
            if nums[i] >= nums[i - 1]:
                curr_dist = 0
                curr_sub.append(nums[i - 1])
            else:
                curr_sub.append(nums[i - 1])
                res.append((curr_sub, curr_dist))
                curr_sub = []
            curr_dist += 1
        curr_sub.append(nums[-1])
        res.append((curr_sub, curr_dist))
        ans = float('-inf')
        for i in range(1, len(res)):
            curr_res_sub = res[i]
            prev_res_sub = res[i - 1]
            ans = max(len(prev_res_sub[0]), ans)
            if len(prev_res_sub[0]) == 1 or len(curr_res_sub[0]) == 1:
                ans = max(len(curr_res_sub[0]) + len(prev_res_sub[0]), ans)
            else:
                if prev_res_sub[0][-1] <= curr_res_sub[0][0] or prev_res_sub[0][-2] <= curr_res_sub[0][0] or prev_res_sub[0][-1] <= curr_res_sub[0][1]:
                    ans = max(len(curr_res_sub[0]) + len(prev_res_sub[0]), ans)
                else:
                    ans = max(len(curr_res_sub[0]) + 1, len(prev_res_sub[0]) + 1, ans)
        if res:
            ans = max(len(res[-1][0]), ans)
        return ans

obj = Solution()
nums =[999999999, -999999999, 500000000, -500000000, 250000000, -250000000, 0, 999999999, -500000000]
print(obj.longestSubarray(nums))
