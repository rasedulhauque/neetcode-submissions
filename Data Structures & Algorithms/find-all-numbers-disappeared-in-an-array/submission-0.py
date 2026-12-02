class Solution:
    def findDisappearedNumbers(self, nums: List[int]) -> List[int]:
        bucket = [False] * (len(nums) + 1)
        for num in nums:
            bucket[num] = True
        result = []
        for i in range(1, len(nums) + 1):
            if not bucket[i]:
                result.append(i)
        return result



        