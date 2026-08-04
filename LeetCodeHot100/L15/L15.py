class Solution:
    def threeSum(self, nums: list[int]) -> list[list[int]]:
        # 1. 灵魂起手式：排序 (O(n log n))
        nums.sort()
        res = []
        n = len(nums)

        # 2. 遍历数组，固定第一个数 nums[i]
        for i in range(n - 2):  # 留出 left 和 right 的位置，所以是 n-2

            # 优化剪枝：如果当前最小的数都大于0，三数之和不可能等于0了，直接收工
            if nums[i] > 0:
                break

            # 大坑去重 1：固定位去重。如果当前数字和上一个数字相同，跳过它，防止产生重复组合
            if i > 0 and nums[i] == nums[i - 1]:
                continue

            # 初始化左右指针
            left = i + 1
            right = n - 1

            # 3. 对撞双指针开始寻找
            while left < right:
                total = nums[i] + nums[left] + nums[right]

                if total < 0:
                    # 和太小，左指针往右走，找更大的数
                    left += 1
                elif total > 0:
                    # 和太大，右指针往左走，找更小的数
                    right -= 1
                else:
                    # 运气不错，找到了和为0的一组！
                    res.append([nums[i], nums[left], nums[right]])

                    # 大坑去重 2：左指针去重。跳过相邻的相同数字
                    while left < right and nums[left] == nums[left + 1]:
                        left += 1
                    # 大坑去重 3：右指针去重。跳过相邻的相同数字
                    while left < right and nums[right] == nums[right - 1]:
                        right -= 1

                    # 找到一组后，左右指针必须同时往中间收缩，继续寻找下一个可能的组合
                    left += 1
                    right -= 1

        return res


# =========================================================
# 测试执行入口 (main 函数)
# =========================================================
if __name__ == '__main__':
    solution = Solution()

    test1 = [-1, 0, 1, 2, -1, -4]
    test2 = [0, 1, 1]
    test3 = [0, 0, 0]
    test4 = [-2, 0, 0, 2, 2]  # 专门用来测试去重的例子

    print(f"测试用例 1 输出: {solution.threeSum(test1)}")  # 预期: [[-1, -1, 2], [-1, 0, 1]]
    print(f"测试用例 2 输出: {solution.threeSum(test2)}")  # 预期: []
    print(f"测试用例 3 输出: {solution.threeSum(test3)}")  # 预期: [[0, 0, 0]]
    print(f"测试用例 4 输出: {solution.threeSum(test4)}")  # 预期: [[-2, 0, 2]]