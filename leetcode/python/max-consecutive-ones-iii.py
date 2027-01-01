"""
1004. Max Consecutive Ones III
https://leetcode.com/problems/max-consecutive-ones-iii/

Given a binary array nums and an integer k, return the maximum number of
consecutive 1's in the array if you can flip at most k 0's.

Example 1:
    Input:  nums = [1,1,1,0,0,0,1,1,1,1,0], k = 2
    Output: 6
    Explanation: [1,1,1,0,0,1,1,1,1,1,1]
    The 0's at indices 5 and 10 were flipped from 0 to 1. The longest
    subarray is the last 6 elements.

Example 2:
    Input:  nums = [0,0,1,1,0,0,1,1,1,0,1,1,0,0,0,1,1,1,1], k = 3
    Output: 10
    Explanation: [0,0,1,1,1,1,1,1,1,1,1,1,0,0,0,1,1,1,1]
    The 0's at indices 4, 5 and 9 were flipped from 0 to 1. The longest
    subarray runs from index 2 to index 11.

Constraints:
    - 1 <= nums.length <= 10^5
    - nums[i] is either 0 or 1.
    - 0 <= k <= nums.length
"""
from typing import List
class Solution:
    def longestOnes(self, nums: List[int], k: int) -> int:
        i,j, max_length, n = 0, 0, 0, len(nums)
        count_zeroes = 0
        while(j < n):
            if(nums[j]==0):
                count_zeroes+=1
            while(count_zeroes > k):
                if(nums[i]==0):
                    count_zeroes-=
                    1
                i+=1
            max_length = max(max_length, j-i+1)
            j+=1
        return max_length

    def longestOnesShorter(self, nums: List[int], k: int) -> int:
        i = 0
        zeroes = 0
        for num in nums:
            if num == 0:
                zeroes += 1
            if zeroes > k:
                if nums[i] == 0:
                    zeroes -= 1
                i += 1
        return len(nums) - i