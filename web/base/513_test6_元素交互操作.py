# 元素交互操作（点击/输入/清空）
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

'''
# 元素交互操作
# 打开指定网址
a1.get("https:www.baidu.com")
# 定位一个元素 前面value设置为"input"为错误时 是因为我是在谷歌主页面找到的id值 我这里是百度网页测试:)
a2 = a1.find_element(By.ID, 'chat-textarea')
# 元素输入
a2.send_keys('ttonett')
time.sleep(2)
# 元素清空 (实际操作中 可能会有一些默认的内容 这时候先清空 方便测试)
a2.clear()
# 元素输入
a2.send_keys('ttonett')
time.sleep(2)
# 这个我尝试了百度的网页 不能点击 会有安全验证
a3 = a1.find_element(By.ID,'chat-submit-button')
# 元素点击
a3.click()
'''

'''
# 元素定位-ID
# 1.通过ID定位元素 一般比较准确
# 并不是所有网页或者元素都有ID值
a1.get("https:www.baidu.com")
a1.find_element(By.ID, 'chat-textarea')
'''

'''
# 元素定位-NAME
# 通过name定位元素 一般比较准确
# 但有时候没有name值
a1.get("https:www.baidu.com")
# 我看百度网页界面没看到有name的 先把语法放这儿
a1.find_element(By.NAME, '元素值').send_keys('tt')
'''

'''
# 元素定位-CLASS_NAME
# 1.class值不能有空格 否则会报错
a1.get("https:www.baidu.com")
a1.find_element(By.CLASS_NAME, 'chat-input-textarea').send_keys('tt')
'''

'''
# 元素定位-CLASS_NAME示例
a1.get("https:www.bilibili.com")
a1.find_element(By.CLASS_NAME, 'channel-icons').click()
'''

'''
# 元素定位TAG_NAME
# 1.找出<>中的标签名 一般格式为<标签名 ...>
# 2.基本上是没有唯一的tagname 重复的标签名字比较多 需要切片处理
a1.get("https:www.baidu.com")
a1.find_elements(By.TAG_NAME, 'textarea')[2].send_keys('tt')
'''

'''
# 元素定位-LINK_TEXT
# 通过精准链接文本找到标签a的元素 注意LINK_TEXT只能专门定位<a>超链接标签
# 有重复的文本需要进行切片
a1.get("https:www.baidu.com")
a1.find_element(By.LINK_TEXT, '新闻').click()
'''

'''
# 元素定位-PARTIAL_LINK_TEXT
# 通过模糊链接文本找到标签a的元素[模糊文本定位] 注意同样是标签a！！
# 有重复的模糊文本 同样使用切片进行处理
a1.get("https:www.baidu.com")
a1.find_element(By.PARTIAL_LINK_TEXT, '新').click()
'''

'''
# 元素定位-CSS_SELECTOR 
# 1.选择ID值进行定位：井号+id值(#id)
# 2.选择class值进行定位：点+class值(.class)
# 3.选择tagname值进行定位：不加任何修饰
# 4.选择任意类型定位(例如什么赋值项这样的)："[类型 ='精准值']" "[类型 *='模糊值']" "[类型 ^='开头值']" "[类型 $='结尾值']"
# 以上属于理论定位法
# 更简单的定位方式：在谷歌控制台直接复制 SELECTOR (但个别元素定位值会比较长)
a1.get("https:www.baidu.com")
a1.find_element(By.CSS_SELECTOR, '#chat-textarea').send_keys('tt')
# a1.find_element(By.CSS_SELECTOR, '.chat-input-textarea').send_keys('tt')
# a1.find_element(By.CSS_SELECTOR, 'textarea').send_keys('tt')
'''
'''
# 元素定位-XPATH
# 1.同样可通过谷歌控制台直接复制 XPATH(但有时候会失效)(通过属性+路径定位 属性如果是随机的 可能定位不到)
# 2.同样是通过谷歌控制台直接复制 但是复制FULL XPATH (完整路径)(缺点是定位值比较长 优点是基本上100%准确)
a1.get("https:www.baidu.com")
# a1.find_element(By.XPATH, '//*[@id="chat-textarea"]').send_keys('tt')
a1.find_element(By.XPATH, '/html/body/div[1]/div[2]/div[3]/div/div/div[2]/div/div/div/div/div[1]/div[4]/div[1]/div[2]/textarea').send_keys('tt')
'''

