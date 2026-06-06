# 导包
import unittest

from parameterized import parameterized

from po.v4.page.page_login import PageLogin

def get_data():
    return [("","HM_2025_test","8888","用户名不能为空!"),("admin","HM_2025_test","","账号格式不匹配!")]

# 新建测试类并继承
class TestLogin(unittest.TestCase):

# setup
    def setUp(self):
        # 实例化 获取页面对象 PageLogin
        self.login = PageLogin()
        # 点击登录链接
        self.login.page_click_login_link()

# teardown
    def tearDown(self):
        # 关闭driver驱动对象
        self.login.driver.quit()

# 登录测试方法
    @parameterized.expand(get_data())
    def test_login(self,username,pwd,code,expect_result):
        # 调用登录方法
        self.login.page_login(username,pwd,code)
        # 获取登录提示信息
        msg = self.login.page_get_text()
        try:
            # 断言
            self.assertEqual(msg,expect_result)
        except AssertionError:
            # 截图
            self.login.page_get_screenshot()