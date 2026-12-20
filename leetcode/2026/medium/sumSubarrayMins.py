


class Solution:
    def sumSubarrayMins(self, arr: list[int]) -> int:
        n = len(arr)
        stack = []
        prev_smaller = [-1] * n
        for i in range(n):
            while stack and arr[stack[-1]] >= arr[i]:
                stack.pop()
            if stack:
                prev_smaller[i] = stack[-1]
            stack.append(i)
        
        stack = []
        next_smaller = [n] * n
        for i in range(n - 1, -1, -1):
            while stack and arr[stack[-1]] > arr[i]:
                stack.pop()
            if stack:
                next_smaller[i] = stack[-1]
            stack.append(i)
        
        MOD = 10 ** 9 + 7
        res = 0
        for i in range(n):
            res += (arr[i] * ((i - prev_smaller[i]) * (next_smaller[i] - i))) % MOD
        return res % MOD

obj = Solution()
arr = [3,1,2,4]
print(obj.sumSubarrayMins(arr))
