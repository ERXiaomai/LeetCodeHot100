class Solution:
    # ---------------------------------------------------------
    # 方法一：暴力解法 (O(n^2)) - 仅供理解，LeetCode 会超时
    # ---------------------------------------------------------
    def maxArea_brute_force(self, height: list[int]) -> int:
        max_area = 0
        n = len(height)

        # 穷举所有可能的两条柱子的组合
        for i in range(n):
            for j in range(i + 1, n):
                # 宽度是索引的差值
                current_width = j - i
                # 高度是两根柱子中较短的那根
                current_height = min(height[i], height[j])
                # 计算面积并更新最大值
                current_area = current_width * current_height
                max_area = max(max_area, current_area)

        return max_area

    # ---------------------------------------------------------
    # 方法二：最优解法 (双指针, O(n)) - 你的满分答案
    # ---------------------------------------------------------
    def maxArea_optimal(self, height: list[int]) -> int:
        left = 0
        right = len(height) - 1
        max_area = 0

        while left < right:
            # 计算当前面积
            current_width = right - left
            current_height = min(height[left], height[right])
            current_area = current_width * current_height

            # 更新最大面积
            max_area = max(max_area, current_area)

            # 贪心策略：移动较短的那根柱子去寻找更高的可能性
            if height[left] < height[right]:
                left += 1
            else:
                right -= 1

        return max_area


# =========================================================
# 测试执行入口 (main 函数)
# =========================================================
if __name__ == '__main__':
    solution = Solution()

    # 题目给定的测试用例
    test1 = [1, 8, 6, 2, 5, 4, 8, 3, 7]
    test2 = [1, 1]

    print("--- 运行测试用例 1 ---")
    print(f"输入: {test1}")
    print(f"暴力解法 输出: {solution.maxArea_brute_force(test1)}")  # 预期: 49
    print(f"最优解法 输出: {solution.maxArea_optimal(test1)}")  # 预期: 49

    print("\n--- 运行测试用例 2 ---")
    print(f"输入: {test2}")
    print(f"暴力解法 输出: {solution.maxArea_brute_force(test2)}")  # 预期: 1
    print(f"最优解法 输出: {solution.maxArea_optimal(test2)}")  # 预期: 1