from selenium.webdriver.chrome.options import Options # 用于设置谷歌浏览器
from selenium import webdriver
from selenium.webdriver.common.by import By # 元素定位导包
import time

# 设置浏览器 启动浏览器
def she():
    # 这个Options是为了有更多自定义选项 像下面的沙盒模式 昨天可以运行是因为我直接使用默认的options选项成功了
    q1 = Options()
    # 禁用沙盒模式（增加兼容性）（有些时候不加这句会闪退 有时候不会）
    q1.add_argument('--no--sandbox')
    # 保持浏览器打开状态（默认是代码执行完毕后自动关闭）
    q1.add_experimental_option('detach', True)

    a1 = webdriver.Chrome(options=q1)
    a1.implicitly_wait(10)
    return a1

a1 = she()
# 打开指定网址1
a1.get("D:/project/one/web/base/ttask.html")
time.sleep(1)
a1.switch_to.new_window('tab')
a1.get("https:www.baidu.com")
time.sleep(3)
# 刷新 refresh 在后面的cookie会涉及到
a1.refresh()
# title获取页面title可以拿来核实信息(判断上步操作是否执行成功)做断言等
t = a1.title
print(t)
# current_url获取当前页面URL(网址）
url = a1.current_url
print(url)
# close只关闭当前窗口quit关闭所有程序启动的窗口
a1.close()