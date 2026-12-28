

class Solution:
    def minLights(self, lights: list[int]) -> int:
        n = len(lights)
        covered = [0] * n
        max_idx = -1
        for i, v in enumerate(lights):
            if v > 0 and i + v > max_idx:
                end = min(n - 1, i + v)
                for j in range(max(max_idx + 1, i), end + 1):
                    covered[j] = -1
                max_idx = end

        min_idx = n
        for i in range(n - 1, -1, -1):
            v = lights[i]
            if v > 0 and i - v < min_idx:
                start = max(0, i - v)
                for j in range(start, min(min_idx, i + 1)):
                    covered[j] = -1
                min_idx = start

        count = 0
        zero = 0
        for x in covered:
            if x == 0:
                if zero == 0:
                    count += 1
                zero = (zero + 1) % 3
            else:
                zero = 0
        return count


obj = Solution()
lights =[0,0,1,0,0,0,0,0,2,0,0,1,0,0,0]
print(obj.minLights(lights))
