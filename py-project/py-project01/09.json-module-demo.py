import json


# json序列化
# user = {
#     "name": "爱丽丝",
#     "age": 25,
#     "city": "New York"
# }
#
# f = open("resources/user.json", "w", encoding="utf-8")
#
# # ensure_ascii=False: 确保中文不会被转义,默认为True，转义为ascii码
# # indent=2: 美化json,默认为None
# json.dump(user, f, ensure_ascii=False, indent=2)

# json反序列化
with open("resources/user.json", "r", encoding="utf-8") as f:
    user = json.load(f)
    print(user)
    print(type(user))
