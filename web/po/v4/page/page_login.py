import time

from po.v4 import page
from po.v4.base.base import Base
from selenium import webdriver

class PageLogin(Base):
    # 点击登录链接
    def page_click_login_link(self):
        # 点击登录链接
        self.base_click(page.login_link)

    # 输入用户名
    def page_input_username(self, username):
        self.base_input(page.login_username,username)

    # 输入密码
    def page_input_pwd(self, pwd):
        self.base_input(page.login_pwd,pwd)

    # 输入验证码
    def page_input_verify_code(self, code):
        self.base_input(page.login_verify_code,code)

    # 点击登录按钮
    def page_click_login_btn(self):
        self.base_click(page.login_btn)

    # 获取异常提示信息
    def page_get_text(self):
        return self.base_get_text(page.login_get_text)

    # 点击提示框确认按钮
    def page_click_err_btn_ok(self):
        self.base_click(page.login_click_err_btn)

    # 截图
    def page_get_screenshot(self):
        self.base_get_screen()

    # 组合业务方法
    def page_login(self,username,pwd,code):
        # self.page_click_login_link()
        self.page_input_username(username)
        self.page_input_pwd(pwd)
        self.page_input_verify_code(code)
        self.page_click_login_btn()
        self.page_get_text()
        self.page_click_err_btn_ok()