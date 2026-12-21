class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        cache = {}
        for i in range(len(nums)):
            number = target - nums[i]
            if number in cache:
                return [cache[number], i]
            cache[nums[i]] = i
        return []
        