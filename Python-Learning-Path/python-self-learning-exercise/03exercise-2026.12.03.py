"""第三道练习 · 判断闰年

题目
输入一个大于 1582 的公历年份。是闰年就输出 True，是平年就输出 False。

示例
输入 1900，输出 False。
输入 2000，输出 True。

来源
《Python 100 天从新手到大师》Day 04「运算符和表达式应用」例子 3
https://github.com/jackfrued/Python-100-Days/blob/master/Day01-20/04.Python%E8%AF%AD%E8%A8%80%E4%B8%AD%E7%9A%84%E8%BF%90%E7%AE%97%E7%AC%A6.md#%E4%BE%8B%E5%AD%903%E5%88%A4%E6%96%AD%E9%97%B0%E5%B9%B4
"""

year = int(input())

# 难点在整百年份。比如 1900 年是平年，2000 年能被 400 整除，所以是闰年。
# 思路是用 % 检查余数。能被 400 整除，或能被 4 整除且不能被 100 整除，都算闰年。
is_leap_year = (year % 400 == 0) or (year % 4 == 0 and year % 100 != 0)

# 最多做 3 次取余判断，时间复杂度为 O(1)。
print(is_leap_year)
