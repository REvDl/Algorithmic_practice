


class Solution:
    def gcd(self, a: int, b: int) -> int:
        while b != 0:
            a, b = b, a % b
        return a

    def lcm(self, a: int, b: int):
        return (a * b) // self.gcd(a, b)
    def nthUglyNumber(self, n: int, a: int, b: int, c: int) -> int:
        first, second = min(a, b), max(a,b)
        nod_first = self.gcd(second, first)
                
        nok_first = (first * second) // nod_first
        first_two, second_two = min(nok_first, c), max(nok_first, c)
        nod_second = self.gcd(second_two, first_two)
        nok_second = (first_two * second_two) // nod_second


        left, right = 1, 10**19
        while left < right:
            mid = (left + right) // 2
            count = (
                mid // a
                + mid // b
                + mid // c
                - mid // self.lcm(a, b)
                - mid // self.lcm(a, c)
                - mid // self.lcm(b, c)
                + mid // nok_second 
            )
            if n > count:
                left = mid + 1
            else:
                right = mid
        return left



obj = Solution()
tests = [[3,2,3,5], [4,2,3,4], [5,2,11,13]]
for test in tests:
    print(obj.nthUglyNumber(test[0], test[1], test[2], test[3]))
