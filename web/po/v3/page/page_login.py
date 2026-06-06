'''
页面对象编写技巧：
类名：使用大驼峰将模块名称抄进来，有下滑线去掉下划线
方法：根据业务需求每个操作步骤单独封装一个方法
方法名page_XXX
'''
from selenium import webdriver
from selenium.webdriver.common.by import By

class PageLogin:
    def __init__(self):
        # 获取driver对象
        self.driver = webdriver.Chrome()
        # 最大化浏览器
        self.driver.maximize_window()
        # 隐式等待
        self.driver.implicitly_wait(30)
        # 打开url
        self.driver.get("https://hmshop-test.itheima.net/")
# 点击登录链接
    def page_click_login_link(self):
        # 点击登录链接
        self.driver.find_element(By.XPATH, '/html/body/div[1]/div[1]/div/div/div[2]/a[1]').click()

# 输入用户名
    def page_input_username(self,username):
        self.driver.find_element(By.XPATH, '//*[@id="username"]').send_keys(username)

# 输入密码
    def page_input_pwd(self,pwd):
        self.driver.find_element(By.XPATH, '//*[@id="password"]').send_keys(pwd)

# 输入验证码
    def page_input_verify_code(self,code):
        self.driver.find_element(By.XPATH, '//*[@id="verify_code"]').send_keys(code)

# 点击登按钮
    def page_click_login_btn(self):
        self.driver.find_element(By.XPATH, '//*[@id="loginform"]/div/div[6]/a').click()

# 获取异常提示信息
    def page_get_text(self):
        return self.driver.find_element(By.XPATH, '//*[@id="layui-layer1"]/div[2]').text

# 点击提示框确认按钮
    def page_click_err_btn_ok(self):
        self.driver.find_element(By.XPATH, '//*[@id="layui-layer1"]/div[3]/a').click()

# 组装登录业务方法 给业务层调用
    def page_login(self,username,pwd,code):
        self.page_click_login_link()
        self.page_input_username(username)
        self.page_input_pwd(pwd)
        self.page_input_verify_code(code)
        self.page_click_login_btn()
        self.page_get_text()
        self.page_click_err_btn_ok()