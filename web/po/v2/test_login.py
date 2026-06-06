# 导包
import unittest
from selenium import webdriver
from selenium.webdriver.common.by import By
import time
# 运行时按照命名的规则执行顺序

# 新建测试类并继承
class TestLogin(unittest.TestCase):
# 初始化setup
    def setUp(self):
        # 获取driver对象
        self.driver = webdriver.Chrome()
        # 最大化浏览器
        self.driver.maximize_window()
        # 隐式等待
        self.driver.implicitly_wait(30)
        # 打开url
        self.driver.get("https://hmshop-test.itheima.net/")
        # 点击登录链接
        self.driver.find_element(By.XPATH, '/html/body/div[1]/div[1]/div/div/div[2]/a[1]').click()
        pass
# 结束teardown
    def tearDown(self):
        # 关闭浏览器
        self.driver.quit()
        pass
# 新建测试方法1 用户名不能为空
    def test_login_username_not_exist(self):
        driver = self.driver
        driver.find_element(By.XPATH, '//*[@id="username"]').send_keys("")
        driver.find_element(By.XPATH, '//*[@id="password"]').send_keys("HM_2025_test")
        driver.find_element(By.XPATH, '//*[@id="verify_code"]').send_keys('')
        driver.find_element(By.XPATH, '//*[@id="loginform"]/div/div[6]/a').click()
        time.sleep(3)
        # 获取文本信息需要设置一个变量来承接
        result = driver.find_element(By.XPATH, '//*[@id="layui-layer1"]/div[2]').text
        print(result)
        # assert result == "用户名不能为空！"
        driver.find_element(By.XPATH, '//*[@id="layui-layer1"]/div[3]/a').click()
        time.sleep(3)
# 新建测试方法2 密码错误
    def test_login_error(self):
        driver = self.driver
        driver.find_element(By.XPATH,'//*[@id="username"]').send_keys("admin")
        driver.find_element(By.XPATH, '//*[@id="password"]').send_keys("HM_2025_test")
        driver.find_element(By.XPATH, '//*[@id="verify_code"]').send_keys('')
        driver.find_element(By.XPATH, '//*[@id="loginform"]/div/div[6]/a').click()
        time.sleep(3)
        # 获取文本信息需要设置一个变量来承接
        result = driver.find_element(By.XPATH, '//*[@id="layui-layer1"]/div[2]').text
        print(result)
        # assert result == "账号格式不匹配！"
        driver.find_element(By.XPATH, '//*[@id="layui-layer1"]/div[3]/a').click()
        time.sleep(3)