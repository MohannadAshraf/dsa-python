# LeetCode 217 - Contains Duplicate
# Pattern: hash set for seen elements | Time O(n) | Space O(n)

class Solution:
    def containsDuplicate(self, nums: list[int]) -> bool:
        unique_set = set()
        for number in nums:
            if number in unique_set:
                return True
            unique_set.add(number)
        return False
