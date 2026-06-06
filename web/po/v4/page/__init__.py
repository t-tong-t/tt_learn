from selenium.webdriver.common.by import By

'''
以下为登录页面元素配置信息 临时存放地
'''
# 登录链接
login_link = By.XPATH,'/html/body/div[1]/div[1]/div/div/div[2]/a[1]'
# 用户名
login_username = By.XPATH,'//*[@id="username"]'
# 密码
login_pwd = By.XPATH,'//*[@id="password"]'
# 验证码
login_verify_code = By.XPATH,'//*[@id="verify_code"]'
# 登录按钮
login_btn = By.XPATH,'//*[@id="loginform"]/div/div[6]/a'
# 获取异常文本信息
login_get_text = By.XPATH,'//*[@id="layui-layer1"]/div[2]'
# 点击异常确认按钮
login_click_err_btn = By.XPATH,'//*[@id="layui-layer1"]/div[3]/a'

'''
以下为订单页面配置数据
'''