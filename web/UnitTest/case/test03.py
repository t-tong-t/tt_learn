'''
完成UnitTest框架中的TestCase使用
案例：编写求和测试函数
ps:可以人为切换多个测试框架 现在好像会自动检测 人为设置是在设置 --> 工具 --> python集成工具 -->测试
'''
# 导包
import unittest

# 编写求和函数
def add(x,y):
    return x+y

# 定义测试类并继承 定义测试(以test开头) 如果非test开头 那么会无法测试那个用例
class Test03(unittest.TestCase):
    def test_add(self):
        result = add(1,1)
        print(result)

    def test_add2(self):
        result = add(1,4)
        print(result)

    def test_add3(self):
        result = add(1,3)
        print(result)

    def test_add4(self):
        result = add(2,4)
        print(result)
