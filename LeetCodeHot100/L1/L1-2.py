class Solution:
    def twoSum(self, nums: list[int], target: int) -> list[int]:
        # 创建一个空字典，用于存储数字和对应的索引
        hash_map = {}
        for i, num in enumerate(nums):
            # 计算我们需要寻找的另一个数字
            complement = target - num
            # 检查这个数字是否已经在哈希表中
            if complement in hash_map:
                return [hash_map[complement], i]
            # 如果不在，就把当前数字和它的索引存入哈希表
            hash_map[num] = i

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