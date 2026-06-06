'''
目标：读写json
操作：
1 导包
2.1 dump（写什么内容，往哪里写）
2.2 load（要读取的文件流）
'''

import json
# 定义写的内容
# data = {"name":"tt", "age":99}
# with open("./data/write.json","w",encoding = "utf-8") as f:
#     json.dump(data, f)

# 打开要读取的文件流 并调用load方法
with open("data/write.json", encoding="utf-8") as f:
    data = json.load(f)
    print(data)