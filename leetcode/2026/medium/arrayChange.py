


class Solution:
    def arrayChange(self, nums: list[int], operations: list[list[int]]) -> list[int]:
        nums_dict = {num: idx for idx, num in enumerate(nums)}
        for old_num, new_num in operations:
            idx = nums_dict[old_num]
            del nums_dict[old_num]
            nums_dict[new_num] = idx
            nums[idx] = new_num
        return nums



obj = Solution()
nums = [1,2,4,6]
operations = [[1,3],[4,7],[6,1]]
print(obj.arrayChange(nums, operations))
