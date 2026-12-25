



class Solution:
    def flipLights(self, n: int, presses: int) -> int:
        if n == 1:
            answer = [1,2,2,2,2,2]
        elif n == 2:
            answer = [1,3,4,4,4,4]
        else:
            answer = [1,4,7,8,8,8]
        if presses >= 3:
            return answer[-1]
        return answer[presses]



obj = Solution()
for n in range(1, 7):
    print(n)
    print([obj.flipLights(n, p) for p in range(6)])
