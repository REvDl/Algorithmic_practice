from collections import defaultdict



class Solution:
    def matchReplacement(self, s_str: str, sub: str, mappings: list[list[str]]) -> bool:
        k = len(sub)
        n = len(s_str)
        s = list(s_str)
        mappings_dict = defaultdict(set)
        for old_c, new_c in mappings:
            mappings_dict[old_c].add(new_c)

        for i in range(n - k + 1):
            window = s[i : i + k]
            for j in range(k):
                if sub[j] != window[j] and window[j] in mappings_dict[sub[j]]:
                    window[j] = sub[j]
                if window[j] != sub[j]:
                    break
            if "".join(window) == sub:
                return True
        return False


obj = Solution()
s = "fool3e7bar"
sub = "leet"
mappings = [["e","3"],["t","7"],["t","8"]]
print(obj.matchReplacement(s, sub, mappings))
