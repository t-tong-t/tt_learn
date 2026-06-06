from selenium.webdriver.chrome.options import Options # 用于设置谷歌浏览器
from selenium import webdriver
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
    a1.implicitly_wait(10)
    return a1

a1 = she()

# 打开指定网址
a1.get("D:/project/one/web/base/ttask.html")
# 单选框java
a1.find_element(By.XPATH, '//*[@id="surveyForm"]/div[1]/label[2]').click()

# 多选框 但我感觉这不就是叠加元素查找功能？
a1.find_element(By.XPATH, '//*[@id="surveyForm"]/div[2]/label[1]').click()
a1.find_element(By.XPATH, '//*[@id="surveyForm"]/div[2]/label[2]').click()

#下拉框 ps 快速复制当前行 ctrl+D
a1.find_element(By.XPATH, '//*[@id="city_select"]/option[3]').click()

# 日期
a1.find_element(By.XPATH, '//*[@id="date_picker"]').send_keys('20251111')
# 评星
a1.find_element(By.XPATH, '//*[@id="service_rating"]/span[4]').click()
a1.find_element(By.XPATH, '//*[@id="delivery_rating"]/span[3]').click()
# 上传文件
a1.find_element(By.XPATH, '//*[@id="file_upload"]').send_keys(r'D:\project\one\web\ask.png')