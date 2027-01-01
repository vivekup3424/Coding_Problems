"""
872. Leaf-Similar Trees
https://leetcode.com/problems/leaf-similar-trees/

Consider all the leaves of a binary tree, from left to right order, the values
of those leaves form a leaf value sequence.

For example, in the tree [3,5,1,6,2,9,8,null,null,7,4], the leaf value sequence is
(6, 7, 4, 9, 8).

Two binary trees are considered leaf-similar if their leaf value sequence is
the same.

Return true if and only if the two given trees with head nodes root1 and root2
are leaf-similar.

Example 1:
    Input:  root1 = [3,5,1,6,2,9,8,null,null,7,4],
            root2 = [3,5,1,6,7,4,2,null,null,null,null,null,null,9,8]
    Output: true

Example 2:
    Input:  root1 = [1,2,3], root2 = [1,3,2]
    Output: false

Constraints:
    - The number of nodes in each tree will be in the range [1, 200].
    - Both of the given trees will have values in the range [0, 200].
"""
from typing import Optional
# Definition for a binary tree node.
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right
def dfs(root: None | TreeNode, ans: list[int]):
    if root == None:
        return
    if(root.left == None and root.right == None):
        ans.append(root.val)
        return
    else:
        dfs(root.left, ans)
        dfs(root.right, ans)

class Solution:
            
    def leafSimilar(self, root1: Optional[TreeNode], root2: Optional[TreeNode]) -> bool:
        ans1, ans2 = [], []
        dfs(root1, ans1)
        dfs(root2, ans2)
        return ans1 == ans2
