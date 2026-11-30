class TreeNode(object):
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


class Solution(object):
    def findTilt(self, root):
        self.total = 0

        def dfs(node):
            if node is None:
                return 0

            left = dfs(node.left)
            right = dfs(node.right)

            self.total += abs(left - right)

            return node.val + left + right

        dfs(root)
        return self.total


root = TreeNode(4)

root.left = TreeNode(2)
root.right = TreeNode(9)

root.left.left = TreeNode(3)
root.left.right = TreeNode(5)

root.right.right = TreeNode(7)

obj = Solution()
print(obj.findTilt(root))