from selenium.webdriver.chrome.options import Options # 用于设置谷歌浏览器
from selenium import webdriver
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
    return a1

a1 = she()

# 打开指定网址
a1.get("https:www.baidu.com")
# 浏览器打开位置
a1.set_window_position(500,300)
# 浏览器尺寸
a1.set_window_size(500,500)
