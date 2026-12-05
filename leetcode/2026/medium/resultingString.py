



class Solution:
    def resultingString(self, s: str) -> str:
        stack = []
        for chr in s:
            if stack:
                prev = stack.pop()
                if abs(ord(prev) - ord(chr)) in [1, 25]:
                    continue
                else:
                    stack.append(prev)
            stack.append(chr)
        return "".join(stack)

obj = Solution()
s = "db"
print(obj.resultingString(s))
