# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def zigzagLevelOrder(self, root: TreeNode | None) -> list[list[int]]:
        if root is None:
                return []
        q = [root]
        res= []
        reverse = False
        while q:
            level = []
            for i in range(len(q)):
                cur = q.pop(0)
                if cur.left :
                    q.append(cur.left)
                if cur.right:
                    q.append(cur.right)

                level.append(cur.val)

            if reverse:
                level = level[::-1]
            reverse= not reverse
            res.append(level)
        return res
        