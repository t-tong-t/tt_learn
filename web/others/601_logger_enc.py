# 导包
import logging.handlers

from selenium.webdriver.common.bidi.cdp import logger

# 如果要使用单例封装 跟前面的driver一样 用class

def get_logger():
    # 获取日志器
    logger = logging.getLogger()
    # 设置日志器级别
    logger.setLevel(logging.INFO)
    # 获取处理器 控制台
    sh = logging.StreamHandler()
    # 获取处理器 文件_以时间分隔
    th = logging.handlers.TimedRotatingFileHandler(filename = "./log.log",
                                                   when="midnight",
                                                   interval=1,
                                                   backupCount=5,
                                                   encoding="utf-8")
    # 设置格式器
    fmt = "%(asctime)s | %(levelname)-8s | %(filename)s:%(lineno)d | %(message)s"
    fm = logging.Formatter(fmt)
    # 将格式器添加到 处理器_控制台 中
    sh.setFormatter(fm)
    # 将格式器添加到处理器_文件 中
    th.setFormatter(fm)
    # 将处理器添加到日志器
    logger.addHandler(sh)
    logger.addHandler(th)
    return logger

if __name__ == '__main__':
    logger = get_logger()
    logger.info("info错误信息")