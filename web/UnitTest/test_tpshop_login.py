'''
断言练习
案例：
输入：正确用户名和密码 验证码为空
断言：提示信息是否为“验证码不能为空！”
要求：如果断言出错 截屏保存
'''

# 导包
import unittest
from selenium import webdriver
import time
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

# 定义测试类并继承unittest.TestCase
class TestTpshopLogin(unittest.TestCase):
    # 定义初始化方法
    def setUp(self):
        # 获取浏览器驱动对象/打开URL/最大化浏览器/隐式等待
        self.driver = webdriver.Chrome()
        self.driver.get("https://hmshop-test.itheima.net/")
        self.driver.maximize_window()
        self.driver.implicitly_wait(10)
        pass

    # 定义teardown
    def tearDown(self):
        # 关闭浏览器驱动
        time.sleep(2)
        self.driver.quit()
        pass

    # 定义登录测试方法 验证码为空
    def test_login_code_null(self):
        driver = self.driver
        # 点击登录链接 / 输入用户名 / 输入密码 / 输入验证码 / 点击登录 / 获取登录后提示信息 / 断言
        driver.find_element(By.XPATH,'/html/body/div[1]/div[1]/div/div/div[2]/a[1]').click()
        driver.find_element(By.XPATH,'//*[@id="username"]').send_keys("admin")
        driver.find_element(By.XPATH,'//*[@id="password"]').send_keys("HM_2025_test")
        driver.find_element(By.XPATH,'//*[@id="verify_code"]').send_keys('')
        driver.find_element(By.XPATH,'//*[@id="loginform"]/div/div[6]/a').click()
        # 获取文本信息需要设置一个变量来承接
        result = driver.find_element(By.XPATH,'//*[@id="layui-layer1"]/div[2]').text
        # 定义预期结果
        expect_result = "账号格式不匹配！！"
        try:
            self.assertEqual(result,expect_result)
        except AssertionError:
            driver.get_screenshot_as_file("../{}.png".format(time.strftime("%Y%m%d%H%M%S")))
            # raise表示把捕获到的断言错误 重新抛出去 则断言失败时 标记用例不通过
            raise