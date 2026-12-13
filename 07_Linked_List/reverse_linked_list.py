class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next


class Solution:
    def reverseList(self, head):

        temp = head
        prev = None

        while temp is not None:
            front = temp.next
            temp.next = prev
            prev = temp
            temp = front

        return prev


# Create linked list
def create_linked_list(nums):
    head = None
    tail = None

    for num in nums:
        new_node = ListNode(num)

        if head is None:
            head = new_node
            tail = new_node
        else:
            tail.next = new_node
            tail = new_node

    return head


# Display linked list
def print_linked_list(head):
    temp = head

    while temp is not None:
        print(temp.val, end=" -> ")
        temp = temp.next

    print("None")


# User input
nums = list(map(int, input("Enter elements: ").split()))

head = create_linked_list(nums)

print("Original Linked List:")
print_linked_list(head)

solution = Solution()
head = solution.reverseList(head)

print("Reversed Linked List:")
print_linked_list(head)