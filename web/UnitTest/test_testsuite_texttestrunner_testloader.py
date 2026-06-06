'''
unittest框架 - TestSuite使用
'''

# 导包
# 如果文件名为数字开头会出错 应该是类似什么识别出错
import unittest
from UnitTest.test_testcase import Test01

# 实例化 suite
# suite = unittest.TestSuite()

# 调用添加方法
# 写法1 类名（“方法名”）
# suite.addTest(Test01("test_add"))
# suite.addTest(Test01("test_add2"))

# 自动化发现所有用例 默认的pattern也是test*.py
suite = unittest.defaultTestLoader.discover("./case", pattern="test*.py")

# 执行测试套件 TextTestRunner
runner = unittest.TextTestRunner()
runner.run(suite)