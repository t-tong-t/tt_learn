'''
目标 unittest skip
'''

import unittest

version = 28
# 也可应用于类级别
# @unittest.skip("跳过")
class Test001(unittest.TestCase):
    # 可应用于函数级别
    @unittest.skip("跳过")
    def test001(self):
        print('001')
    @unittest.skipIf(version > 25, "version>25")
    def test002(self):
        print('002')