'''
目标：将python中的字典和json字符串互相转换
操作：
1 导包
2.1 调用dumps（）方法 将字典转为json字符串
ps：json中还有一个方法dump（） 功能为写入json 注意区分
2.2 loads()将字符串转为字典
ps：load（）方法为读取json方法
'''
import json

'''将字典转换为json字符串'''

# data = {"name":"tt", "age":99}
# print(type(data))
# data_json = json.dumps(data)
# print(type(data_json))
# print(data_json)

'''将json字符串转换为字典'''
data = '{"name":"tt", "age":99}'
print(type(data))
data_dict = json.loads(data)
print(type(data_dict))