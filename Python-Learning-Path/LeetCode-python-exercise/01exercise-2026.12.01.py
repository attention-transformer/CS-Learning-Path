"""01 力扣 2469 · 温度转换（简单）

题目
给定摄氏温度 celsius，它是一个最多有两位小数的非负浮点数，范围为 0 到 1000。
计算对应的开氏温度和华氏温度，按 [开氏温度, 华氏温度] 的顺序返回列表。
返回的每个值与标准答案的误差不得超过 10^-5。

示例
celsius = 36.50，返回 [309.65, 97.70]。
celsius = 122.11，返回 [395.26, 251.798]。

来源
https://leetcode.cn/problems/convert-the-temperature/
"""

from typing import List


class Solution:
    def convertTemperature(self, celsius: float) -> List[float]:
        # 思路是把力扣传入的摄氏温度分别代入两个换算公式。
        kelvin = celsius + 273.15
        fahrenheit = celsius * 1.8 + 32

        # 难点是返回顺序。开氏度在前，华氏度在后，两项都保留计算精度。
        # 时间复杂度和空间复杂度都是 O(1)，运算次数和结果长度都固定。
        return [kelvin, fahrenheit]
