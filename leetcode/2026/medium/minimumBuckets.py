


class Solution:
    def minimumBuckets(self, hamsters_str: str) -> int:
        n = len(hamsters_str)
        hamsters = list("#" + hamsters_str + "#")
        for i in range(n + 1):
            if hamsters[i] == "H":
                if hamsters[i - 1] == "B" or hamsters[i + 1] == "B":
                    continue
                elif hamsters[i + 1] == ".":
                    hamsters[i + 1] = "B"
                elif hamsters[i - 1] == ".":
                    hamsters[i - 1] = "B"
                else:
                    return -1
        return hamsters.count("B")


obj = Solution()
hamsters = [".H.H.", ".HH.", ".HH"]
for hamster in hamsters:
    print(obj.minimumBuckets(hamster))
