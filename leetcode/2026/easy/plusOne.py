

class Solution:
    def plusOne(self, digits: list[int]) -> list[int]:
        last_num = digits[-1]
        i = len(digits) - 1
        while last_num == 9 and i >= 0:
            digits[i] = 0
            i -= 1
            last_num = digits[i]
        if i < 0:
            return [1] + digits
        digits[i] += 1
        return digits


obj = Solution()
digits = [9,9,9,9]
print(obj.plusOne(digits))
