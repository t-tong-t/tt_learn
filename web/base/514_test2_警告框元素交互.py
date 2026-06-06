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
a1.get("https://sahitest.com/demo/alertTest.htm")
time.sleep(1)
a1.find_element(By.XPATH,'/html/body/form/input[1]').clear()
a1.find_element(By.XPATH,'/html/body/form/input[1]').send_keys('tt')
a1.find_element(By.XPATH,'/html/body/form/input[2]').click()
# 获取弹窗内的文本内容
print(a1.switch_to.alert.text)
# 点击弹窗确定按钮 这种好像只适用标准类弹窗
a1.switch_to.alert.accept()
