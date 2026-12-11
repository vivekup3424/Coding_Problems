"""
524. Longest Word in Dictionary through Deleting
https://leetcode.com/problems/longest-word-in-dictionary-through-deleting/

Given a string s and a string array dictionary, return the longest string in
the dictionary that can be formed by deleting some of the given string
characters. If there is more than one possible result, return the longest word
with the smallest lexicographical order. If there is no possible result,
return the empty string.

Example 1:
    Input:  s = "abpcplea", dictionary = ["ale","apple","monkey","plea"]
    Output: "apple"

Example 2:
    Input:  s = "abpcplea", dictionary = ["a","b","c"]
    Output: "a"

Constraints:
    - 1 <= s.length <= 1000
    - 1 <= dictionary.length <= 1000
    - 1 <= dictionary[i].length <= 1000
    - s and dictionary[i] consist of lowercase English letters.
"""
from typing import List
class Solution:
    def isSubsequence(self, word: str, s: str) -> bool:
        # True if word can be formed by deleting characters from s
        j = 0
        for i in range(len(s)):
            if j == len(word):
                break
            if s[i] == word[j]:
                j += 1
        return j == len(word)
    def findLongestWord(self, s: str, dictionary: List[str]) -> str:
        print("sorting dictionary based on decreasing length and lexographical order:-")
        dictionary.sort(key = lambda x: (-len(x),x))
        print(dictionary)
        #greedily matching with first availabe word in dictionary
        for word in dictionary:
            if self.isSubsequence(word,s):
                return word
        return ""
