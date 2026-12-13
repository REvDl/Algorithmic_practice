

class Solution:
    def replaceDigits(self, s: str) -> str:
        result = []
        for index, char in enumerate(s):
            if index % 2 == 0:
                result.append(char)
            else:
                result.append(chr(ord(result[-1]) + int(char)))
        return "".join(result)





obj = Solution()
s = "a1c1e1"
print(obj.replaceDigits(s))
