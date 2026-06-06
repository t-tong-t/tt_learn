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
a1.get("https://sahitest.com/demo/iframesTest.htm")
time.sleep(2)
# iframe 一个网页下嵌套另一个网页 在本网页中是不能进入到嵌套的网页中去的 所以需要的操作是进入到嵌套的那个网页中去
# 获取iframe元素
a2 = a1.find_element(By.XPATH,'/html/body/iframe')
# 进入iframe嵌套页面
a1.switch_to.frame(a2)
# 进入页面 操作点击
a1.find_element(By.XPATH,'/html/body/table/tbody/tr/td[1]/a[1]').click()
# 只要发现<iframe> 类比这样的标签头 里面含有iframe 就必须先获取这个嵌套元素 才能进一步去执行操作
# 退出操作 默认退出到进入前的那个页面
a1.switch_to.default_content()
a1.find_element(By.XPATH,'/html/body/input[2]').click()