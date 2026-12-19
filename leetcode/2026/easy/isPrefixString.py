

class Solution:
    def isPrefixString(self, s: str, words: list[str]) -> bool:
        word_compare = ""
        for word in words:
            word_compare += word
            if word_compare == s:
                return True
        return False

obj = Solution()
s = "iloveleetcode"
words = ["i","love","leetcode","apples"]
print(obj.isPrefixString(s, words))

