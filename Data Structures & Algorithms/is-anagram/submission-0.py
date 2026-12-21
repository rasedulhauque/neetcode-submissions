class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False
        bucket = {}
        for char in s:
            bucket[char] = bucket.get(char,0) + 1
        for char in t:
            if char not in bucket:
                return False
            bucket[char] -= 1
        for val in bucket.values():
            if val != 0:
                return False
        return True
            
            
        