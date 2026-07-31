
class Solution:
    # 覆盖解法
    def moveZeroes(self, nums: list[int]) -> None:
        slow = 0

        # 阶段一：把所有非零元素按顺序覆盖到数组前面
        for fast in range(len(nums)):
            if nums[fast] != 0:
                nums[slow] = nums[fast]
                slow += 1

        # 阶段二：slow 后面的位置，全部填上 0
        # 从 slow 开始，一直遍历到数组最后
        for i in range(slow, len(nums)):
            nums[i] = 0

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