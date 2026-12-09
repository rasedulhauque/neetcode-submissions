class Solution:
    def maxSubArray(self, nums: List[int]) -> int:
        cur_end = global_max = nums[0]

        for num in nums[1:]:
            cur_end = max(num, num+cur_end)
            global_max = max(cur_end, global_max)
        return global_max

        