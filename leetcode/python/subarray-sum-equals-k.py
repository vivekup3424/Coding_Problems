"""
560. Subarray Sum Equals K
https://leetcode.com/problems/subarray-sum-equals-k/

Given an array of integers nums and an integer k, return the total number of
subarrays whose sum equals to k.

A subarray is a contiguous non-empty sequence of elements within an array.

Example 1:
    Input:  nums = [1,1,1], k = 2
    Output: 2

Example 2:
    Input:  nums = [1,2,3], k = 3
    Output: 2

Constraints:
    - 1 <= nums.length <= 2 * 10^4
    - -1000 <= nums[i] <= 1000
    - -10^7 <= k <= 10^7
"""
from typing import List
from collections import defaultdict

class Solution:
    def subarraySum(self, nums: List[int], k: int) -> int:
        prefix_sum : List[int] = []
        for num in nums:
            if len(prefix_sum) == 0:
                prefix_sum.append(num)
            else:
                prefix_sum.append(num+prefix_sum[-1])

        prefix_count = defaultdict(int)
        prefix_count[0]=1
        ans = 0
        for prefix in prefix_sum:
            complement = prefix - k
            ans += prefix_count[complement]
            prefix_count[prefix]+=1
        return ans
