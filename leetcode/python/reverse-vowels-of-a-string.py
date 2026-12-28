"""
345. Reverse Vowels of a String
https://leetcode.com/problems/reverse-vowels-of-a-string/

Given a string s, reverse only all the vowels in the string and return it.

The vowels are 'a', 'e', 'i', 'o', and 'u', and they can appear in both cases.

Example 1:
    Input:  s = "IceCreAm"
    Output: "AceCreIm"
    Explanation: The vowels in s are ['I', 'e', 'e', 'A']. On reversing the
    vowels, s becomes "AceCreIm".

Example 2:
    Input:  s = "leetcode"
    Output: "leotcede"

Constraints:
    - 1 <= s.length <= 3 * 10^5
    - s consists of printable ASCII characters.
"""
vowels = set("aeiouAEIOU")

class Solution:
    def reverseVowels(self, s: str) -> str:
        arr = list(s)
        n = len(s)
        left, right = 0, n-1
        while left < right:
            while(left < right and s[left] not in vowels):
                left+=1
            while(left < right and s[right] not in vowels):
                right-=1
            arr[left], arr[right] = arr[right], arr[left]
            left+=1
            right-=1
        return "".join(arr)