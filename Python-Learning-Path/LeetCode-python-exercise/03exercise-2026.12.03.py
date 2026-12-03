"""03 力扣 231 · 2 的幂（简单）

题目
给定一个整数 n，范围是 -2 ** 31 到 2 ** 31 - 1。
判断 n 能否写成 2 ** x，其中 x 是非负整数。能就返回 True，否则返回 False。

示例
n = 1，返回 True，因为 2 ** 0 等于 1。
n = 16，返回 True，因为 2 ** 4 等于 16。
n = 3，返回 False。

来源
https://leetcode.cn/problems/power-of-two/
"""


class Solution:
    def isPowerOfTwo(self, n: int) -> bool:
        # 题目范围内最大的 2 的幂是 2 ** 30，因为 2 ** 31 已超过上界。
        largest_power_of_two = 2 ** 30

        # 思路是用取余检查 n 是否整除这个数。它的正因数恰好是 1、2、4、……、2 ** 30。
        # 易错点是 n = 0。先判断 n > 0，and 就会在 n 为 0 时跳过取余。
        # 最多做一次取余，时间和额外空间复杂度均为 O(1)。
        return n > 0 and largest_power_of_two % n == 0
