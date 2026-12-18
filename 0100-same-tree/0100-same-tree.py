# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def isSameTree(self, p: TreeNode | None, q: TreeNode | None) -> bool:
        def inorder(root, arr):
            if root == None:
                arr.append(None)
                return 
            arr.append(root.val)
            inorder(root.left, arr)
            inorder(root.right, arr)

        arr1 = []
        arr2 = []
        inorder(p,arr1)
        inorder(q,arr2)
        
        return arr1 == arr2