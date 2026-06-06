from selenium import webdriver

from selenium.webdriver.support.wait import WebDriverWait


class Base:
    # 初始化
    def __init__(self):
        # 获取driver对象
        self.driver = webdriver.Chrome()
        # 最大化浏览器
        self.driver.maximize_window()
        # 隐式等待
        # self.driver.implicitly_wait(30)
        # 打开url
        self.driver.get("https://hmshop-test.itheima.net/")
    # 查找元素方法（提供：点击、输入、获取文本）使用
    def base_find_element(self,loc,timeout=30,poll=0.5):
        # 显式等待
        return WebDriverWait(self.driver,timeout=timeout,poll_frequency=poll).until(lambda x:x.find_element(*loc))

    # 点击方法
    def base_click(self, loc):
        self.base_find_element(loc).click()

    # 输入方法
    def base_input(self, loc, value):
        el = self.base_find_element(loc)
        # 清空
        el.clear()
        # 输入
        el.send_keys(value)
    # 获取文本方法
    def base_get_text(self, loc):
        return self.base_find_element(loc).text
    # 截图方法
    def base_get_screen(self):
        self.driver.get_screenshot_as_file("../image/fail.png")
