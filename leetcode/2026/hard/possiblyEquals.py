from functools import cache



class Solution:
    @cache
    def possiblyEquals(self, s1: str, s2: str) -> bool:
        visited = set()
        queue = [(0,0,0)]
        n, m = len(s1), len(s2)
        def help_for_count(s: str, i: int):
            k = 0
            num = ""
            while i + k < len(s) and s[i + k].isdigit():
                num += s[i + k]
                k += 1
                yield i + k, int(num)
        while queue:
            i, j, diff = queue.pop()
            if (i, j, diff) in visited:
                continue
            visited.add((i, j, diff))
            if i == n and j == m and diff == 0:
                return True
            if i < n and s1[i].isdigit():
                for idx, num in help_for_count(s1, i):
                    if (idx, j, diff + num) not in visited:
                        queue.append((idx, j, diff + num))
            if j < m and s2[j].isdigit():
                for idx, num in help_for_count(s2, j):
                    if (i, idx, diff - num) not in visited:
                        queue.append((i, idx, diff - num))
            if diff > 0 and j < m and not s2[j].isdigit():
                queue.append((i, j + 1, diff - 1))
            if diff < 0 and i < n and not s1[i].isdigit():
                queue.append((i + 1, j, diff + 1))
            if diff == 0 and i < n and j < m and s1[i] == s2[j]:
                queue.append((i + 1, j + 1, diff))
        return False



obj = Solution()
s1 = "internationalization"
s2 = "i18n"
print(obj.possiblyEquals(s1, s2))
