# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def rightSideView(self, root: TreeNode | None) -> list[int]:
        self.element = []
        self.rightview(root,0)
        return self.element
        
    def rightview(self,root,level):
        if root is None:
            return
        
        if len(self.element)==level:
            self.element.append(root.val)

        self.rightview(root.right,level+1)
        self.rightview(root.left,level+1)