"""第二道练习 · 计算圆的周长和面积

题目
输入圆的半径 r，可以是非负整数或小数。
先输出周长，再输出面积。每个结果占一行，保留两位小数。

示例
输入 2.5，第一行输出 15.71，第二行输出 19.63。

来源
《Python 100 天从新手到大师》Day 04「运算符和表达式应用」例子 2
https://github.com/jackfrued/Python-100-Days/blob/master/Day01-20/04.Python%E8%AF%AD%E8%A8%80%E4%B8%AD%E7%9A%84%E8%BF%90%E7%AE%97%E7%AC%A6.md#%E4%BE%8B%E5%AD%902%E8%AE%A1%E7%AE%97%E5%9C%86%E7%9A%84%E5%91%A8%E9%95%BF%E5%92%8C%E9%9D%A2%E7%A7%AF
"""

import math

# 思路是用 float() 读入半径，再用 math.pi 分别代入周长和面积的公式。
radius = float(input())

# 难点是区分两个公式。周长是 2πr，面积是 πr²，** 2 表示平方。
circumference = 2 * math.pi * radius
area = math.pi * radius ** 2

# 运算次数固定，时间复杂度为 O(1)。.2f 让结果显示两位小数。
print(f"{circumference:.2f}")
print(f"{area:.2f}")
