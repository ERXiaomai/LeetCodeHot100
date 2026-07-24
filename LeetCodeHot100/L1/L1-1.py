class Solution:
    def twoSum(self, nums: list[int], target: int) -> list[int]:
        n = len(nums)
        # 外层循环：遍历第一个数
        for i in range(n):
            # 内层循环：从 i 的下一个位置开始遍历第二个数
            for j in range(i + 1, n):
                if nums[i] + nums[j] == target:
                    return [i, j]
        return []



if __name__ == '__main__':
    # 1. 准备测试用例
    test_nums = [2, 7, 11, 15,13,4,5,6,7,8,9,10]
    test_target = 18

    # 2. 实例化对象
    solution = Solution()

    # 3. 调用方法并接收结果
    result = solution.twoSum(test_nums, test_target)

    # 4. 打印结果
    print("输出:", result)