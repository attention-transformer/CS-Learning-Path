"""01 华氏温度转摄氏温度

题目
读入一个华氏温度，可以是整数或小数。
输出换算后的摄氏温度，保留一位小数。

示例
输入 212，输出 100.0。

来源
《Python 100 天从新手到大师》Day 04「运算符和表达式应用」例子 1
https://github.com/jackfrued/Python-100-Days/blob/master/Day01-20/04.Python%E8%AF%AD%E8%A8%80%E4%B8%AD%E7%9A%84%E8%BF%90%E7%AE%97%E7%AC%A6.md#%E4%BE%8B%E5%AD%901%E5%8D%8E%E6%B0%8F%E6%B8%A9%E5%BA%A6%E8%BD%AC%E6%91%84%E6%B0%8F%E6%B8%A9%E5%BA%A6
"""

# 思路是先用 float() 读取带小数的温度，再按公式换算并格式化输出。
fahrenheit = float(input())

# 难点是运算顺序。0 摄氏度对应 32 华氏度，所以先减 32，再除以 1.8。
celsius = (fahrenheit - 32) / 1.8
print(f"{celsius:.1f}")

# 换算只处理一个温度，做固定次数的运算，时间复杂度为 O(1)。
