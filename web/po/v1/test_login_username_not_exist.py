# 导包
import time

from selenium import webdriver
from selenium.webdriver.common.by import By

# 获取driver对象
driver =webdriver.Chrome()
# 最大化浏览器
driver.maximize_window()
# 隐式等待
driver.implicitly_wait(30)
# 打开url
driver.get("https://hmshop-test.itheima.net/")
# 点击登录链接
# 点击登录链接 / 输入用户名 / 输入密码 / 输入验证码 / 点击登录 / 获取登录后提示信息 / 点击提示框确认按钮 / 断言
driver.find_element(By.XPATH,'/html/body/div[1]/div[1]/div/div/div[2]/a[1]').click()
driver.find_element(By.XPATH,'//*[@id="username"]').send_keys("")
driver.find_element(By.XPATH,'//*[@id="password"]').send_keys("HM_2025_test")
driver.find_element(By.XPATH,'//*[@id="verify_code"]').send_keys('')
driver.find_element(By.XPATH,'//*[@id="loginform"]/div/div[6]/a').click()
time.sleep(3)
# 获取文本信息需要设置一个变量来承接
result = driver.find_element(By.XPATH,'//*[@id="layui-layer1"]/div[2]').text
print(result)
# assert result == "用户名不能为空！"
driver.find_element(By.XPATH,'//*[@id="layui-layer1"]/div[3]/a').click()
time.sleep(3)
