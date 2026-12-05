


class Solution:
    def decryptMessage(self, s: str) -> str:
        res = []
        for token in s.split():
            word, shift = token.split("#")
            k = int(shift) % 26
            decrypted = "".join(chr((ord(c) - ord('a') - k) % 26 + ord('a')) for c in word)
            res.append(decrypted)
        return " ".join(res)


obj = Solution()
s = "abc#1"
print(obj.decryptMessage(s))
