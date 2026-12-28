

class Solution:
    def minLights(self, lights: list[int]) -> int:
        n = len(lights)
        covered = [0] * n
        max_idx = - 1
        for i in range(n):
            v = lights[i]
            if v > 0 and (i + v) > max_idx:
                for j in range(max(max_idx + 1, i), min(n - 1, i + v) + 1):
                    covered[j] = -1
                max_idx = min(n - 1, i + v)
        min_idx = n
        for i in range(n - 1, -1, -1):
            v = lights[i]
            if v > 0 and (i - v) < min_idx:
                for j in range(min(min_idx - 1, i), max(0, i - v) - 1, -1):
                    covered[j] = -1
                min_idx = i - v
        count = 0
        zero = 0
        for i in range(len(covered)):
            if zero == 3:
                count += 1
                zero = 0
            if covered[i] == 0:
                zero += 1
            else:
                if zero > 0:
                    count += 1
                zero = 0
        if zero != 0:
            count += 1
        return count

obj = Solution()
lights =[0,0,1,0,0,0,0,0,2,0,0,1,0,0,0]
print(obj.minLights(lights))
