"""
242. Valid Anagram
https://leetcode.com/problems/valid-anagram/
Pattern: Arrays & hashing
Date: 2026-12-07 | Solved alone: no | Time taken: 22 min
"""

"""My solution with a hint was to sort both strings and compare them. 
This solution has a time complexity of O(n log n) and space complexity of O(n).
What I learned:
- sorting is always O(log n) for built in sort functions like sorted and sort in python. I need to know that.
- == on lists isn't free. it has to check each element in the list. So it is O(n) time complexity. It is a hidden loop
just like in on a list.
So the overall time complexity is O(n log n) + O(n log n) + O(n) = O(2n log n + n) = O(n log n) (after dropping the constants and lower order terms)
- space complexity is O(n) because we are creating two new lists when we sort the strings. 
so expands with the number of strings we are sorting.
"""
class Solution(object):
    def isAnagram(self, s, t): 
        return sorted(s) == sorted(t)



"""actual solution using a hash map to count the frequency of each character in both strings and compare them."""
class Solution(object):
    def isAnagram(self, s, t):
        if len(s) != len(t):
            return False
        
        count = {}
        for char in s:
            count[char] = count.get(char, 0) + 1
        
        for char in t:
            if char not in count:
                return False
            count[char] -= 1
            if count[char] == 0:
                del count[char]
        
        return len(count) == 0



"""review
Date: 11/12/2026 | Solved alone: no | Time taken: 20 min
What i learned, was the function of dictionaries in python., how to use the get() method to retrieve values from a dictionary, and how to check if a key exists in a dictionary.

"""


class Solution(object):
    def isAnagram(self, s, t):
        if len(s) != len(t):
            return False

        count = {}
        for char in s:
            count[char] = count.get(char,0)+1
        
        for char in t:
            if char not in count:
                return False
            count[char] = count.get(char)-1


            if count[char] <0:
                return False

        return True
    



"""Review:
Date: 13/12/2026 | Solved alone: no with hint but understand it more | Time taken: 15 min"""

class Solution(object):
    def isAnagram(self, s, t):
        if len(s) != len(t):
            return False
        
        count = {}
        for char in s:
            count[char] = count.get(char, 0) + 1
        
        for char in t:
            if char not in count:
                return False
            count[char] = count.get(char, 0) - 1
            if count[char] < 0:
                return False


        

        return True


"""Review:
Date: 16/12/2026 | Solved alone: yes | Time taken: 5 min"""
"""Fully solved without any hint,  only looked up dictionary features, next time work on solving without looking up dictionary features. I need to know the dictionary features by heart.
And be able to make flow charts before coding"""
class Solution(object):
    def isAnagram(self, s, t):
        if len(s) != len(t):
            return False
        
        count = {}

        for char in s:
            count[char] = count.get(char, 0) + 1

        for char in t:
            if char not in count:
                return False
            count[char] = count.get(char) - 1
            if count[char] < 0:
                return False
        return True
        