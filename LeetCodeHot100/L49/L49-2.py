import collections


# 1. 题解核心类
class Solution:
    def groupAnagrams(self, strs: list[str]) -> list[list[str]]:
        hash_map = collections.defaultdict(list)

        for word in strs:
            # 创建一个长度为 26 的数组，初始值为 0，代表 a-z 的出现次数
            count = [0] * 26

            # 统计当前单词中每个字母的出现次数
            for char in word:
                # ord(char) 获取字符的 ASCII 码，减去 ord('a') 就映射到了 0-25 的索引
                count[ord(char) - ord('a')] += 1

            # 把记录频次的列表转换成元组(tuple)，作为哈希表的 Key
            hash_map[tuple(count)].append(word)

        return list(hash_map.values())


# =========================================================
# 下面是在 PyCharm 中运行需要的执行入口
# =========================================================
if __name__ == '__main__':
    # 1. 准备测试用例
    test_strs = ["eat", "tea", "tan", "ate", "nat", "bat"]

    # 2. 实例化对象w
    solution = Solution()

    # 3. 调用方法并接收结果
    result = solution.groupAnagrams(test_strs)

    # 4. 打印结果
    print("输入:", test_strs)
    # 输出结果里的内部列表顺序可能和题目示例略有不同，但只要分组正确即可，题目说明了"按任意顺序返回"
    print("输出:", result)