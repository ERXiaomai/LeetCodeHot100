class Solution:
    # 交换，最优解
    def moveZeroes(self, nums: list[int]) -> None:

        # slow 指针：记录下一个非零元素应该存放的位置
        slow = 0

        # fast 指针：负责遍历整个数组去找非零元素
        for fast in range(len(nums)):
            # 如果 fast 遇到了非零数字
            if nums[fast] != 0:
                # 将 fast 和 slow 指向的元素互换
                nums[slow], nums[fast] = nums[fast], nums[slow]
                # slow 指针往前移动一位
                slow += 1


# =========================================================
# 测试执行入口 (main 函数)
# =========================================================
if __name__ == '__main__':
    # 实例化 Solution 类
    solution = Solution()

    # 测试用例 1 (常规情况)
    nums1 = [0, 1, 0, 3, 12]
    print(f"测试用例 1 原数组: {nums1}")
    solution.moveZeroes(nums1)
    print(f"测试用例 1 移动后: {nums1}")
    print("-" * 30)

    # 测试用例 2 (只有一个零的情况)
    nums2 = [0]
    print(f"测试用例 2 原数组: {nums2}")
    solution.moveZeroes(nums2)
    print(f"测试用例 2 移动后: {nums2}")
    print("-" * 30)

    # 测试用例 3 (全是非零数字的情况，测试是否会出错)
    nums3 = [2, 1, 3, 4]
    print(f"测试用例 3 原数组: {nums3}")
    solution.moveZeroes(nums3)
    print(f"测试用例 3 移动后: {nums3}")
    print("-" * 30)

    # 测试用例 4 (多个连续零的情况)
    nums4 = [4, 0, 0, 0, 5, 6]
    print(f"测试用例 4 原数组: {nums4}")
    solution.moveZeroes(nums4)
    print(f"测试用例 4 移动后: {nums4}")