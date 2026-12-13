from collections import deque


class TreeNode:

    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


class Solution:

    def deleteNode(self, root, key):

        if root is None:
            return None

        if root.val == key:
            return self.deletion(root)

        temp = root

        while temp is not None:

            if temp.val > key:

                if temp.left is not None and temp.left.val == key:
                    temp.left = self.deletion(temp.left)
                    break

                else:
                    temp = temp.left

            else:

                if temp.right is not None and temp.right.val == key:
                    temp.right = self.deletion(temp.right)
                    break

                else:
                    temp = temp.right

        return root


    def deletion(self, node):

        if node.left is None:
            return node.right

        elif node.right is None:
            return node.left

        else:
            right_child = node.right
            last_right = self.findLastRight(node.left)
            last_right.right = right_child

            return node.left


    def findLastRight(self, node):

        while node.right is not None:
            node = node.right

        return node


# Create tree using level-order input
def create_tree(values):

    if not values or values[0] == "null":
        return None

    root = TreeNode(int(values[0]))
    queue = deque([root])
    i = 1

    while queue and i < len(values):

        node = queue.popleft()

        if i < len(values) and values[i] != "null":
            node.left = TreeNode(int(values[i]))
            queue.append(node.left)

        i += 1

        if i < len(values) and values[i] != "null":
            node.right = TreeNode(int(values[i]))
            queue.append(node.right)

        i += 1

    return root


# Display tree in level order
def print_tree(root):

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


# User input
values = input("Enter BST elements: ").split()
key = int(input("Enter node to delete: "))

root = create_tree(values)

print("Original BST:", print_tree(root))

solution = Solution()
root = solution.deleteNode(root, key)

print("BST after deletion:", print_tree(root))