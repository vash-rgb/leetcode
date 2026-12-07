"""
1. Two Sum (Easy)
https://leetcode.com/problems/two-sum/
Pattern: Arrays & hashing
Date: 2026-12-06 | Solved alone: yes | Time taken: 10 min

Approach:

Store each number in a list and check if the remainder (target - current number) is already in the list. 
If it is, return the indices of the two numbers. If not, add the current number to the list and continue.

complexity analysis:
O(n) time | O(n) space
What i learned:
How the function enumerate() works in python. It returns both the index and the value of the list as we iterate through it.
Hash Map is basically a dictionary in python. It allows us to store key-value pairs and retrieve values based on their keys
in constant time.

Always check the number before you add it to the list. 
This way, we can avoid adding duplicates and ensure that we only return the first pair of indices that sum up to the target.

Key = what you search for
Value = what you want back
"""

class Solution(object):
    def twoSum(self, nums, target):
        """
        :type nums: List[int]
        :type target: int
        :rtype: List[int]
        """
        seen = []
        for i,x in enumerate(nums):
            remainder = target - x
            if remainder in seen:
                return seen.index(remainder), i
            else:
                seen.append(x)

        