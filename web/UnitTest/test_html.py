import unittest
from UnitTest.test_testcase import Test01
import HtmlTestRunner

# 实例化 suite
suite = unittest.TestSuite()

# 调用添加方法
# 写法1 类名（“方法名”）
suite.addTest(Test01("test_add"))
# suite.addTest(Test01("test_add2"))


# 执行测试套件 TextTestRunner
runner = HtmlTestRunner.HTMLTestRunner(
    output="report",        # 报告存放文件夹
    report_name="测试报告",  # 报告名称
)
runner.run(suite)