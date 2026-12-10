class Solution:
    def pivotIndex(self, nums: list[int]) -> int:
        rs = sum(nums)
        ls = 0
        for i in range(len(nums)):
            rs -= nums[i]
            if ls == rs:
                return i
            ls+=nums[i]
        return -1