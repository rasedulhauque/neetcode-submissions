class Solution:
    def sortedSquares(self, nums: List[int]) -> List[int]:
        n = len(nums)
        res = [0] * n
        pointer = n-1
        l, r = 0, pointer
        while l<=r:
            if (nums[l]*nums[l]) > (nums[r]*nums[r]):
                res[pointer] = nums[l]*nums[l]
                l += 1
            else:
                res[pointer] = nums[r]*nums[r]
                r -= 1
            pointer -= 1
        return res
        