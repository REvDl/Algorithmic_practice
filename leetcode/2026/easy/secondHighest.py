


class Solution:
    def secondHighest(self, s: str) -> int:
        first = second = -1
        for char in s:
            if not char.isdigit():
                continue
            num = int(char)
            if num > first:
                second = first
                first = num
            elif num > second and num != first:
                second = num
        return second



obj = Solution()
s = "dfa12321afd"
print(obj.secondHighest(s))
