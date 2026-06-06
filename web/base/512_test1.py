from selenium import webdriver
from time import sleep

# 打开谷歌浏览器对象
driver = webdriver.Chrome()

#打开百度
driver.get("https:www.baidu.com")

# 暂停三秒钟
sleep(3)

# 退出浏览器驱动
driver.quit()