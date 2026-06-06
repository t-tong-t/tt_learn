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
a1.get("https://news.cctv.com/2026/05/14/ARTIYCJoJrZnB7ExBCztB87I260514.shtml")
# 获取元素文本内容 text
a2 = a1.find_element(By.XPATH,'//*[@id="text_area"]/p[2]').text
print(a2)
# 元素是否可见 is_displayed() 可见返回true 不可见返回false
a3 = a1.find_element(By.XPATH,'//*[@id="text_area"]/p[2]').is_displayed()
print(a3)