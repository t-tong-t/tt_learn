from selenium.webdriver.chrome.options import Options # 用于设置谷歌浏览器
from selenium import webdriver
from selenium.webdriver.common.by import By # 元素定位导包
import time
# 导入鼠标操作必需的包
from selenium.webdriver.common.action_chains import ActionChains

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

# a1 = she()
# # 打开指定网址1
# a1.get("https://hmshop-test.itheima.net/")
# # 创建鼠标对象
# action = ActionChains(a1)
# # 点击
# ele1 = a1.find_element(By.XPATH,'//*[@id="navitems"]/li[2]/a')
# action.click(ele1).perform()
# 双击 没找到合适的示例
# action.double_click(ele).perform()
# 拖动
a1 = she()
action = ActionChains(a1)
a1.get(r"D:\project\one\web\base\move.html")
source = a1.find_element(By.XPATH,'//*[@id="block1"]')
target = a1.find_element(By.XPATH,'//*[@id="block2"]')
action.drag_and_drop(source,target).perform()
# 拓展 以偏移量进行拖拽
action.drag_and_drop_by_offset(source,xoffset=360,yoffset=180).perform()
# # 悬停
# ele2 = a1.find_element(By.XPATH,'//*[@id="cata-nav"]/div[1]/div[1]/h3/div')
# action.move_to_element(ele2).perform()
# # 右击 没找到合适的示例
# action.context_click(element).perform()
# 执行