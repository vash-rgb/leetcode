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

    


"""Review 
Date:11/12/2026 | Solved alone: yes | Time taken: 5 min

What is wrong with my solution?
- I used a dictionary instead of a set to store seen numbers.
- i forgot the syntax for set which is seen = set() instead of seen = {} which is a dictionary.


"""

class Solution(object):
    def containsDuplicate(self, nums):
        seen = set() #used seen= {} which is a dictionary instead of a set
        for x in nums:         #O(n)time complexity for iterating through nums
            if x in seen:    #O(1) time complexity for checking if x is in seen
                return True
            seen.add(x)      #O(1) time complexity for adding x to seen
        return False

        #space complexity is O(n) because we are storing all the unique numbers in the seen set.


"""Review
Date: 16/12/2026 | Solved alone: yes | Time taken: 5 min

However i didn't beat the time execution time of 96% of python submissions. I didn't use a set to store seen numbers and check for duplicates in O(1) time.
 Instead i used a list which has O(n) time complexity for checking if x is in seen. 
 This is why my solution is slower than the optimal solution."""

class Solution(object):
    def containsDuplicate(self, nums):
        seen = []
        for x in nums:
            if x in seen:
                return True
            seen.append(x)
        return False
        
