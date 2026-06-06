'''
业务层实现时命名规范为“test_xxx”
'''

# 导包
import unittest

from parameterized import parameterized

from po.v3.page.page_login import PageLogin

# 新建测试类
class TestLogin(unittest.TestCase):
# 初始化方法
    def setUp(self):
        # 获取登录页面对象
        self.login = PageLogin()

# 结束方法
    def tearDown(self):
        # 关闭驱动对象
        self.login.driver.quit()

# 新建测试方法
    @parameterized.expand([("","HM_2025_test","8888","用户名不能为空!"),("admin","HM_2025_test","","账号格式不匹配!")])
    def test_login(self, username, pwd, code,expect):
        self.login.page_login(username, pwd, code)
        # 获取登录后的信息
        msg = self.login.page_get_text()
        # 断言
        self.assertEqual(msg,expect)
        # # 点击确定
        self.login.page_click_err_btn_ok()
