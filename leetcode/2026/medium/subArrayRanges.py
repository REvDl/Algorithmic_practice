

class Solution:
    def subArrayRanges(self, nums: list[int]) -> int:
        n = len(nums)
        prev_greater = [-1] * n
        prev_smaller = [-1] * n
        stack_min = []
        stack_max = []

        for i in range(n):
            while stack_min and nums[stack_min[-1]] >= nums[i]:
                stack_min.pop()
            while stack_max and nums[stack_max[-1]] <= nums[i]:
                stack_max.pop()
            
            if stack_min:
                prev_smaller[i] = stack_min[-1]
            if stack_max:
                prev_greater[i] = stack_max[-1]

            stack_min.append(i)
            stack_max.append(i)

        next_smaller = [n] * n
        next_greater = [n] * n
        stack_min = []
        stack_max = []

        for i in range(n - 1, -1, -1):
            while stack_min and nums[stack_min[-1]] > nums[i]:
                stack_min.pop()
            while stack_max and nums[stack_max[-1]] < nums[i]:
                stack_max.pop()
            
            if stack_min:
                next_smaller[i] = stack_min[-1]
            if stack_max:
                next_greater[i] = stack_max[-1]
            
            stack_min.append(i)
            stack_max.append(i)

        res = 0
        for i in range(n):
            res += nums[i] * ((i - prev_greater[i]) * (next_greater[i] - i))
            res -= nums[i] * ((i - prev_smaller[i]) * (next_smaller[i] - i))
        return res

obj = Solution()
nums = [1,2,3]
print(obj.subArrayRanges(nums))
