"""
1992. Find All Groups of Farmland
https://leetcode.com/problems/find-all-groups-of-farmland/

You are given a 0-indexed m x n binary matrix land where a 0 represents a
hectare of forested land and a 1 represents a hectare of farmland.

To keep the land organized, there are designated rectangular areas of hectares
that consist entirely of farmland. These rectangular areas are called groups.
No two groups are adjacent, meaning farmland in one group is not
four-directionally adjacent to another farmland in a different group.

land can be represented by a coordinate system where the top left corner of
land is (0, 0) and the bottom right corner of land is (m-1, n-1). Find the
coordinates of the top left and bottom right corner of each group of farmland.
A group of farmland with a top left corner at (r1, c1) and a bottom right
corner at (r2, c2) is represented by the 4-length array [r1, c1, r2, c2].

Return a 2D array containing the 4-length arrays described above for each
group of farmland in land. If there are no groups of farmland, return an empty
array. You may return the answer in any order.

Example 1:
    Input:  land = [[1,0,0],[0,1,1],[0,1,1]]
    Output: [[0,0,0,0],[1,1,2,2]]
    Explanation: The first group has a top left corner at land[0][0] and a
    bottom right corner at land[0][0]. The second group has a top left corner
    at land[1][1] and a bottom right corner at land[2][2].

Example 2:
    Input:  land = [[1,1],[1,1]]
    Output: [[0,0,1,1]]
    Explanation: The first group has a top left corner at land[0][0] and a
    bottom right corner at land[1][1].

Example 3:
    Input:  land = [[0]]
    Output: []
    Explanation: There are no groups of farmland.

Constraints:
    - m == land.length
    - n == land[i].length
    - 1 <= m, n <= 300
    - land consists of only 0's and 1's.
    - Groups of farmland are rectangular in shape.
"""
from typing import List


class Solution:
    def findFarmland(self, land: List[List[int]]) -> List[List[int]]:
        m = len(land)  # rows
        n = len(land[0])  # cols
        visited = [[False] * n for _ in range(m)]
        answer = []
        corner = [0, 0]  # bottom-right of current group

        def dfs(i, j):
            if i < 0 or i >= m or j < 0 or j >= n or visited[i][j] or land[i][j] == 0:
                return
            visited[i][j] = True
            corner[0] = max(corner[0], i)
            corner[1] = max(corner[1], j)
            directions = [[1, 0], [-1, 0], [0, 1], [0, -1]]
            for x, y in directions:
                dfs(i + x, j + y)

        for i in range(m):
            for j in range(n):
                if land[i][j] == 1 and not visited[i][j]:
                    corner[0], corner[1] = i, j
                    dfs(i, j)
                    answer.append([i, j, corner[0], corner[1]])

        return answer


if __name__ == "__main__":
    s = Solution()
    print(s.findFarmland([[1, 0, 0], [0, 1, 1], [0, 1, 1]]))  # [[0,0,0,0],[1,1,2,2]]
    print(s.findFarmland([[1, 1], [1, 1]]))  # [[0,0,1,1]]
    print(s.findFarmland([[0]]))  # []
