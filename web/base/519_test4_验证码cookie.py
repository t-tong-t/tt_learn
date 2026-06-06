from selenium.webdriver.chrome.options import Options # 用于设置谷歌浏览器
from selenium import webdriver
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

# 打开指定网址
a1 = she()
a1.get("https://www.baidu.com")
a1.maximize_window()
time.sleep(3)

# 使用cookie绕过百度登录 百度cookie的name是'BDUSS'
# 手动获取登录后的cookies 'BDUSS' 已完成
# 使用selenium内的add_cookie(name='BDUSS', value 'xxxx')
# 设置cookie
a1.add_cookie({"name":"BDUSS",
               "value":"mUwZ3JTNWh1MVFxNGxnTW83dVl6UjNmaDRQcDg5Z3EyZldsfkFFaXU0fnlQRFZxRVFBQUFBJCQAAAAAAQAAAAEAAADDnbQodG96enp6bmcAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAPKvDWryrw1qa"})

# 获取所有的cookie信息
baidu_cookies = a1.get_cookies()
print(baidu_cookies)
# 必须刷新才能看到效果
a1.refresh()