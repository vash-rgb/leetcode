""" 
217. Contains Duplicate
https://leetcode.com/problems/contains-duplicate/
Pattern: Arrays & hashing
Date: 2026-12-07 | Solved alone: no | Time taken: 20 min
"""



"""My solution with a hint which was to count the number of duplicates. 
This solution is not optimal as it uses a list to store the seen numbers and checks for duplicates in O(n) time.
My approach was to iterate through nums and check if the number is already in the seen list.
If it is return true if not finish the loop and return false. 
This solution has a time complexity of O(n^2) and space complexity of O(n). So this solution isn't practical for large inputs.
Runtime will be exceeded for large inputs.



What i learned:
- Using a set to store seen numbers allows for O(1) average time complexity when checking for duplicates.
- The short paths in for loop and if statement are also useful to know.3
""" 
class Solution(object):
    def containsDuplicate(self, nums):
        seen = []
        duplicate = 0

        for x in nums:
            if x in seen:
                duplicate += 1
            else:
                seen.append(x)
        return duplicate >= 1


"""Solution using a set to store seen numbers and check for duplicates in O(1) time."""
class Solution(object):
    def containsDuplicate(self, nums):
        seen = set()
        for x in nums:
            if x in seen:
                return True
            seen.add(x)
        return False

    