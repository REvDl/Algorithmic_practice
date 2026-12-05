


class Solution:
    def move_string(self, s: list[str], to: int) -> str:
        res = []
        for ch in s:
            res.append(chr(ord('a') + (ord(ch) - ord('a') - to) % 26))
        return "".join(res)

    def decryptMessage(self, s: str) -> str:
        res = []
        curr_s = []
        curr_num = []
        in_string = True
        for chr in s:
            if chr == " ":
                res.append(self.move_string(curr_s, int("".join(curr_num))))
                curr_num = []
                curr_s = []
                in_string = True
                continue
            if chr == "#":
                in_string = False
            if chr.isdigit():
                curr_num.append(chr)
            if in_string:
                curr_s.append(chr)
        res.append(self.move_string(curr_s, int("".join(curr_num))))
        return " ".join(res)


obj = Solution()
s = "abc#1"
print(obj.decryptMessage(s))
