"""
165. Compare Version Numbers
https://leetcode.com/problems/compare-version-numbers/

Given two version strings, version1 and version2, compare them. A version
string consists of revisions separated by dots '.'. The value of the revision
is its integer conversion ignoring leading zeros.

To compare version strings, compare their revision values in left-to-right
order. If one of the version strings has fewer revisions, treat the missing
revision values as 0.

Return the following:
    - If version1 < version2, return -1.
    - If version1 > version2, return 1.
    - Otherwise, return 0.

Example 1:
    Input:  version1 = "1.2", version2 = "1.10"
    Output: -1
    Explanation: version1's second revision is "2" and version2's second
    revision is "10": 2 < 10, so version1 < version2.

Example 2:
    Input:  version1 = "1.01", version2 = "1.001"
    Output: 0
    Explanation: Ignoring leading zeroes, both "01" and "001" represent the
    same integer "1".

Example 3:
    Input:  version1 = "1.0", version2 = "1.0.0.0"
    Output: 0
    Explanation: version1 has less revisions, which means every missing
    revision are treated as "0".

Constraints:
    - 1 <= version1.length, version2.length <= 500
    - version1 and version2 only contain digits and '.'.
    - version1 and version2 are valid version numbers.
    - All the given revisions in version1 and version2 can be stored in a
      32-bit integer.
"""
class Solution:
    def parseVersion(self, version: str) -> list[int]:
        ans = []
        temp = 0
        for i in version:
            if i == '.':
                ans.append(temp)
                temp = 0
            else:
                temp = 10*temp + (ord(i)-ord('0'))
        ans.append(temp)
        return ans
    def compareVersion(self, version1: str, version2: str) -> int:
        ans1 = self.parseVersion(version1)
        ans2 = self.parseVersion(version2)
        max_length = max(len(ans1), len(ans2))
        ans1 += [0] * (max_length - len(ans1))
        ans2 += [0] * (max_length - len(ans2))
        for i in range(max_length):
            if ans1[i] < ans2[i]:
                return -1
            elif ans1[i] > ans2[i]:
                return 1
        return 0

    def compareVersionTwoPointer(self, version1: str, version2: str) -> int:
        n1, n2 = len(version1), len(version2)
        i = j = 0
        while i < n1 or j < n2:
            # read one revision from each string; an exhausted string gives 0
            x1 = x2 = 0
            while i < n1 and version1[i] != '.':
                x1 = 10 * x1 + (ord(version1[i]) - ord('0'))
                i += 1
            while j < n2 and version2[j] != '.':
                x2 = 10 * x2 + (ord(version2[j]) - ord('0'))
                j += 1
            if x1 < x2:
                return -1
            if x1 > x2:
                return 1
            # skip the '.' separators
            i += 1
            j += 1
        return 0