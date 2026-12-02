"""02 力扣 2806 · 取整购买后的账户余额（简单）

题目
账户起初有 100 元。给定一次计划支出的整数金额 purchaseAmount（0 到 100），
将它取整到最近的 10 的倍数。若两个倍数一样近，就选较大的那个。
从 100 元中扣除取整后的支出，返回剩余金额。

示例
purchaseAmount = 9，实际支出 10，返回 90。
purchaseAmount = 15，实际支出 20，返回 80。

来源
https://leetcode.cn/problems/account-balance-after-rounded-purchase/
"""


class Solution:
    def accountBalanceAfterPurchase(self, purchaseAmount: int) -> int:
        # 易错点是个位为 5 时必须进位。Python 的 round(25, -1) 会得到 20。
        # 先加 5 再整除 10，个位满 5 才进位。最后乘 10 得到实际支出。
        rounded_amount = ((purchaseAmount + 5) // 10) * 10

        # 用初始余额减去实际支出。时间和额外空间复杂度均为 O(1)。
        return 100 - rounded_amount
