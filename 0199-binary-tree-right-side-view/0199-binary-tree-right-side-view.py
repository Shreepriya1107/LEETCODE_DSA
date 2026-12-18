# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def rightSideView(self, root: TreeNode | None) -> list[int]:
        if root is None:
                return []
        q = [root]
        res= []
        
        while q:
            for i in range(len(q)):
                cur = q.pop(0)
                if cur.left :
                    q.append(cur.left)
                if cur.right:
                    q.append(cur.right)

                
            res.append(cur.val)
        return res