from collections import defaultdict
import bisect


class Solution:
    def canMakeSubsequence(self, s: str, t: str) -> bool:
        if len(s) > len(t):
            return False
        indexes = defaultdict(list)
        for idx, char in enumerate(t):
            indexes[char].append(idx)
        count = 0
        last_idx = -1
        if not indexes[s[0]]:
            count += 1
        else:
            last_idx = indexes[s[0]][0]
        for i in range(1, len(s)):
            char = s[i]
            print(count)
            if not indexes[char]:
                count += 1
                last_idx += 1
                if last_idx >= len(t):
                    return False
            else:
                pos = bisect.bisect_right(indexes[char], last_idx)
                if pos < len(indexes[char]):
                    last_idx = indexes[char][pos]
                elif pos == len(indexes[char]):
                    count += 1
                    last_idx += 1
                    if last_idx >= len(t):
                        return False
                last_idx = indexes[char][0]
            if count > 1:
                return False
        return True



obj = Solution()
s = "plane"
t = "apple"
print(obj.canMakeSubsequence(s, t))
