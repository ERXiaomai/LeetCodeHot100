# 1. 定义链表节点类 (LeetCode 后台提供的类，我们在本地必须自己写出来)
class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

# 2. 我们的核心解法
class Solution:
    def addTwoNumbers(self, l1: ListNode, l2: ListNode) -> ListNode:
        dummy = ListNode(0)
        curr = dummy
        carry = 0

        while l1 or l2 or carry:
            x = l1.val if l1 else 0
            y = l2.val if l2 else 0

            total = x + y + carry
            carry = total // 10

            curr.next = ListNode(total % 10)
            curr = curr.next

            if l1: l1 = l1.next
            if l2: l2 = l2.next

        return dummy.next

# =========================================================
# 下面是为了在 PyCharm 中运行而写的“辅助测试代码”
# =========================================================

# 辅助函数 1：把普通的 Python 列表变成链表
def build_linked_list(nums: list[int]) -> ListNode:
    if not nums:
        return None
    dummy = ListNode(0)
    curr = dummy
    for num in nums:
        curr.next = ListNode(num)
        curr = curr.next
    return dummy.next


# 辅助函数 2：把链表再转回普通的 Python 列表，方便我们打印查看
def print_linked_list(head: ListNode) -> list[int]:
    result = []
    curr = head
    while curr:
        result.append(curr.val)  # 把节点里的数字塞进列表
        curr = curr.next  # 走向下一个节点
    return result


# 3. 程序的执行入口 (相当于 Java 的 main 方法)
if __name__ == '__main__':
    # 示例 1 的输入数据
    list1 = [5]
    list2 = [5]

    # 将普通的列表转换为题目要求的链表
    l1 = build_linked_list(list1)
    l2 = build_linked_list(list2)

    # 实例化我们的题解类
    solution = Solution()

    # 调用方法，得到结果链表的头节点
    result_head = solution.addTwoNumbers(l1, l2)

    # 将结果链表转换回列表并打印
    print("输入 l1:", list1)
    print("输入 l2:", list2)
    print("输出:", print_linked_list(result_head))