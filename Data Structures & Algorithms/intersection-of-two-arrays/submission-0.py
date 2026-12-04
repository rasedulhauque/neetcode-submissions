class Solution:
    def intersection(self, nums1: List[int], nums2: List[int]) -> List[int]:
        bucket = defaultdict(int)
        result = []
        for num in nums1:
            bucket[num] = 1
        for num in nums2:
            if bucket[num] == 1:
                bucket[num] = 0
                result.append(num)
        return result 


        