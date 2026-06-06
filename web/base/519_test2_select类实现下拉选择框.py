from selenium.webdriver.support.select import Select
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
    return a1

a1 = she()
a1.get("D:/project/one/web/base/ttask.html")
s = Select(a1.find_element(By.XPATH,'//*[@id="city_select"]'))
time.sleep(2)
# 通过下标形式访问
# 切换上海
s.select_by_index(1)
time.sleep(2)
# 切换深圳
s.select_by_index(3)
time.sleep(2)
# 通过value形式访问
s.select_by_value("北京")
time.sleep(2)
# 通过文本形式访问
s.select_by_visible_text("深圳")
