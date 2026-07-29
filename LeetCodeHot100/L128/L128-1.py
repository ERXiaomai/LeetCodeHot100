class Solution:
    def longestConsecutive(self, nums: list[int]) -> int:
        # 边缘情况：空数组直接返回 0
        if not nums:
            return 0

        # 1. 数组转集合 (Set)，去重并获得 O(1) 的查找能力
        num_set = set(nums)
        max_length = 0

        # 2. 遍历集合中的每一个数字
        for num in num_set:
            # 3. 核心灵魂：判断是不是序列的起点
            if num - 1 not in num_set:
                current_num = num
                current_length = 1

                # 4. 既然是起点，就开始疯狂往后找
                while current_num + 1 in num_set:
                    current_num += 1  # 数字加1
                    current_length += 1  # 长度加1

                # 5. 挑战历史最长记录
                max_length = max(max_length, current_length)

        return max_length


# =========================================================
# 测试执行入口
# =========================================================
if __name__ == '__main__':
    solution = Solution()

    test1 = [100, 4, 200, 1, 3, 2]
    test2 = [0, 3, 7, 2, 5, 8, 4, 6, 0, 1]

    print("测试用例 1 输出:", solution.longestConsecutive(test1))  # 预期: 4
    print("测试用例 2 输出:", solution.longestConsecutive(test2))  # 预期: 9