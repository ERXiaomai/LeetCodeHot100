import collections


# 1. 题解核心类
class Solution:
    def groupAnagrams(self, strs: list[str]) -> list[list[str]]:
        # 创建带有默认列表值的哈希表
        hash_map = collections.defaultdict(list)

        for word in strs:
            # 将单词打散、排序、再用空字符串拼成新字符串作为 Key
            sorted_word = "".join(sorted(word))

            # 将原单词追加到对应 Key 的列表里
            hash_map[sorted_word].append(word)

        # 提取字典中所有的 Value，并转换为列表返回
        return list(hash_map.values())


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