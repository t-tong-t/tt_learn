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
a1.get("https://hmshop-test.itheima.net/")

# 获取文本框大小 注意 XPATH的引号不要同时用双引号 可用交叉使用
size = a1.find_element(By.XPATH,'//*[@id="searchForm"]').size
print("大小为：", size)

# 获取页面上第一个超链接的文本内容 输出为空很可能第一个a标签就是没文字的
first_link = a1.find_element(By.TAG_NAME,"a").text
print("第一个超链接的文本内容为：", first_link)
# 获取页面上第一个超链接的地址
att = a1.find_element(By.TAG_NAME,"a").get_attribute("href")
print("页面中第一个超链接的地址：",att)
# 判断页面中的span元素是否可见
span = a1.find_element(By.CSS_SELECTOR,"span").is_displayed()
print("span是否可见：",span)
# 判断页面中登录按钮是否可用
login = a1.find_element(By.XPATH,"/html/body/div[1]/div[1]/div/div/div[2]/a[1]").is_enabled()
print("登录按钮是否可用：",login)

time.sleep(2)
a1.close()