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
    return a1

a1 = she()

# 打开指定网址
a1.get("https:www.baidu.com")
# 定位一个元素 前面value设置为"input"为错误时 是因为我是在谷歌主页面找到的id值 我这里是百度网页测试:)
a2 = a1.find_element(By.ID, 'kw')
# 定位多个元素(找到返回列表形式 找不到返回空列表 但注意语句是elements 加了s)(注意举例部分是id 但id通常来说是唯一的)
# 浏览器查找多个元素：document.getElenmentById('元素值')
a2 = a1.find_elements(By.ID, 'kw')
print(a2)