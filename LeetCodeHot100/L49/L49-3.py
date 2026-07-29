import collections

# 暴力解法
# 1. 题解核心类
class Solution:
    def groupAnagrams(self, strs: list[str]) -> list[list[str]]:
        result = []
        n = len(strs)
        # 创建一个标记数组，初始全部为 False，代表都没被分组
        visited = [False] * n

        for i in range(n):
            # 如果当前单词已经被分过组了，直接跳过
            if visited[i]:
                continue

            # 以当前单词为队长，建立一个新队伍
            current_group = [strs[i]]
            visited[i] = True

            # 去后面挨个寻找还能入队的异位词
            for j in range(i + 1, n):
                if not visited[j]:
                    # 判断是不是异位词（用最简单的排序比较法）
                    if sorted(strs[i]) == sorted(strs[j]):
                        current_group.append(strs[j])
                        visited[j] = True  # 标记为已分组

            # 一轮寻找结束，把这支队伍加入最终结果
            result.append(current_group)

        return result

# =========================================================
# 下面是在 PyCharm 中运行需要的执行入口
# =========================================================
if __name__ == '__main__':
    # 1. 准备测试用例
    test_strs = ["eat", "tea", "tan", "ate", "nat", "bat"]

    # 2. 实例化对象
    solution = Solution()

    # 3. 调用方法并接收结果
    result = solution.groupAnagrams(test_strs)

    # 4. 打印结果
    print("输入:", test_strs)
    # 输出结果里的内部列表顺序可能和题目示例略有不同，但只要分组正确即可，题目说明了"按任意顺序返回"
    print("输出:", result)