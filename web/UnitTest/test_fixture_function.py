'''
unittest中的fixture用法
fixture本质上为两个函数 可以一起使用 也可以单独使用
初始化函数 def setup()
结束函数 def tearDown()
'''
import unittest

'''
# 函数级别
class Testfixture(unittest.TestCase):
    
    def setUp(self):
        print("setUp被执行")

    def tearDown(self):
        print("tearDown被执行")
        
    def test_01(self):
        print("test01被执行")

    def test_02(self):
        print("test02被执行")
'''


# 类级别 整类仅首尾执行一次例如浏览器最大化这样的
# 类方法必须使用修饰器 @classmethod
class Testfixture(unittest.TestCase):

    @classmethod
    def setUpClass(cls):
        print("setUpClass被执行")

    @classmethod
    def tearDownClass(cls):
        print("tearDownClass被执行")

    def test_01(self):
        print("test01被执行")

    def test_02(self):
        print("test02被执行")


'''
# 模块级别 适用每条用例环境独立隔离
# 使用频率较小

def setUpModule():
    print("setupmodel")

def tearDownModule():
    print("teardownmodel")

class Testfixture(unittest.TestCase):

    @classmethod
    def setUpClass(cls):
        print("setUpClass被执行")

    @classmethod
    def tearDownClass(cls):
        print("tearDownClass被执行")

    def test_01(self):
        print("test01被执行")

    def test_02(self):
        print("test02被执行")

class Testfixture1(unittest.TestCase):

    @classmethod
    def setUpClass(cls):
        print("setUpClass被执行")

    @classmethod
    def tearDownClass(cls):
        print("tearDownClass被执行")

    def test_01(self):
        print("test01被执行")

    def test_02(self):
        print("test02被执行")
'''