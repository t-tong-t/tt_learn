'''
目标：学习logging底层模块实现
1.logger
2.创建handler对象
'''
import logging
# 获取logger
logger = logging.getLogger()
# 设置级别
logger.setLevel(logging.INFO)

# 获取控制台 处理器
sh = logging.StreamHandler()

# 将处理器添加到logger
logger.addHandler(sh)

# 输入信息
logger.info("info")
logger.debug("debug")