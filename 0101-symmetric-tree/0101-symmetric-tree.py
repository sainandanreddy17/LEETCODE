class Solution:
    def isSymmetric(self, root: TreeNode | None) -> bool:
        if not root:
            return True

        def leftPreorder(root, arr):
            if not root:
                arr.append(None)
                return

            arr.append(root.val)
            leftPreorder(root.left, arr)
            leftPreorder(root.right, arr)

        def rightPreorder(root, arr):
            if not root:
                arr.append(None)
                return

            arr.append(root.val)
            rightPreorder(root.right, arr)
            rightPreorder(root.left, arr)

        left = []
        right = []

        leftPreorder(root.left, left)
        rightPreorder(root.right, right)

        return left == right