from collections import deque


class TreeNode(object):
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


class Solution(object):
    def sortedArrayToBST(self, nums):

        def dfs(left, right):
            if left > right:
                return None

            mid = (left + right) // 2

            node = TreeNode(nums[mid])

            node.left = dfs(left, mid - 1)
            node.right = dfs(mid + 1, right)

            return node

        return dfs(0, len(nums) - 1)


def level_order(root):
    if root is None:
        return []

    result = []
    queue = deque([root])

    while queue:
        node = queue.popleft()

        if node is None:
            result.append(None)
        else:
            result.append(node.val)
            queue.append(node.left)
            queue.append(node.right)

    while result and result[-1] is None:
        result.pop()

    return result


nums = list(map(int, input("Enter sorted array: ").split()))

obj = Solution()
root = obj.sortedArrayToBST(nums)

print("Balanced BST:", level_order(root))