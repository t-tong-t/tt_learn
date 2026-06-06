# 导包
from selenium import webdriver
from selenium.webdriver.common.by import By
from time import sleep

# 获取浏览器对象
driver = webdriver.Chrome()

# 打开url
url = "https://hmshop-test.itheima.net/Home/user/login.html"
driver.get(url)

# 查找用户名元素
username = driver.find_element(By.ID,"username")

# 查找密码元素
password = driver.find_element(By.ID,"password")

# 查找登录按钮
login_btn = driver.find_element(By.CLASS_NAME, "J-login-submit")

# 用户名输入 admin send_keys("内容")
username.send_keys("admin")

# 密码输入 123456
password.send_keys("123456")

# 点击登录 关键！不点就没任何反应
login_btn.click()

sleep(5)

# 暂停三秒
# 然后username那句改成username=driver.find_element(By.ID,"usernameA")