from selenium.webdriver.chrome.options import Options # 用于设置谷歌浏览器
from selenium import webdriver

# 显式等待必导入的包
from selenium.webdriver.support.ui import WebDriverWait

from selenium.webdriver.common.by import By # 元素定位导包
import time

# 设置浏览器 启动浏览器
def she():
    # 这个Options是为了有更多自定义选项 像下面的沙盒模式 昨天可以运行是因为我直接使用默认的options选项成功了
    q1 = Options()
    # 禁用沙盒模式（增加兼容性）（有些时候不加这句会闪退 有时候不会）
    q1.add_argument('--no-sandbox')
    # 保持浏览器打开状态（默认是代码执行完毕后自动关闭）
    q1.add_experimental_option('detach', True)

    a1 = webdriver.Chrome(options=q1)
    return a1

a1 = she()
a1.get("D:/project/one/web/base/ttask.html")
# 实例化webdriverwait（）并调用until方法
# 注意 调用until方法返回的一定是一个元素
wait = WebDriverWait(a1, 10).until(lambda x:x.find_element(By.XPATH,'//*[@id="su4rveyForm"]/div[1]/label[2]'))
wait.click()