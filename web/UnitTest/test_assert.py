'''
    unnittest常用断言
    1 assertTrue：如果结果为True通过 否则失败
    2 assertFalse：和1相反
    3 assertEqual： 判断两者是否相等
    4 assertIn
    5 assertIsNone
'''
# 导包
import unittest

# 编写求和函数
def add(x,y):
    return x+y

# 定义测试类并继承 定义测试(以test开头) 如果非test开头 那么会无法测试那个用例
class Test01(unittest.TestCase):
    def test001(self):
        '''
        # 断言是否为True
        flag  = False
        self.assertTrue(flag)
        self.assertFalse(flag)
        '''

        # 断言是否相等
        self.assertEqual("yy","tt")

        # 判断后面的字符串是否包含前面的字符串
        self.assertIn("tt","ttyy")

        # 判断是否为None
        flag = None
        self.assertIsNone(flag)