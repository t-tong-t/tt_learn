'''
目标：parameterized插件应用
步骤：
1 导包 2 修饰测试函数 @parameterized.expand(列表类型数据) 3 在测试函数中使用变量接收传递过来的值
单个参数：值为列表
多个参数：值为列表嵌套元组
'''

# 导包
import unittest
from parameterized import parameterized

# 编写求和函数
def add(x,y):
    return x+y

def get_data():
    return [(1, 5), (2, 5), (2, 6)]

# 定义测试类并继承 定义测试(以test开头) 如果非test开头 那么会无法测试那个用例
class Test01(unittest.TestCase):
    '''
    # 多个参数写法1
    @parameterized.expand([(1,5),(2,5),(2,6)])
    def test_add(self,n,m):
        result = add(n,m)
        print(result)
    '''

    '''
    # 多个参数写法2 但真正测试中的测试数据是不会出现在代码中的
    data = [(1, 5), (2, 5), (2, 6)]
    @parameterized.expand(data)
    def test_add(self, n, m):
        result = add(n, m)
        print(result)
    '''
    # 多个参数写法3 类外定义函数
    @parameterized.expand(get_data())
    def test_add(self, n, m):
        result = add(n, m)
        print(result)