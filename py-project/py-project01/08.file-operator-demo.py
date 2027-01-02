# # 读取文件
# # 1. 打开文件
# f = open("resources/望庐山瀑布.txt", "r", encoding="utf-8")
#
# # 2. 读取文件内容
# # content = f.read() # 读取全部内容
# # print(content)
# # 循环读取文件一行内容
# content_list = f.readlines()
# for line in content_list:
#     print(line.strip())
#
# # 3. 关闭文件
# f.close()


# # 写入文件
# # 1. 打开文件
# f = open("resources/蛊真人.txt", "w", encoding="utf-8")
#
# # 2. 写入文件内容
# f.write("落魄谷中寒风吹，春秋蝉鸣少年归。\n")
# f.write("荡魂山处石人泪，定仙游去魔向北。\n")
# f.write("逆流河上万仙退，爱情不敌坚持泪。\n")
# f.write("宿命天成命中败。仙尊悔而我不悔。\n")
# f.write("早岁已知世事艰，仍许飞鸿荡云间。\n")
# f.write("一路寒风身如絮，命海沉浮客独行。\n")
# f.write("千磨万击心铸铁，殚精竭虑铸一剑。\n")
# f.write("今朝剑指叠云处，练蛊练人还练天。\n")
#
# # 3. 关闭文件
# f.close()

# 资源释放 --- 方式一
# # 写入文件
# # 1. 打开文件
# f = open("resources/蛊真人.txt", "w", encoding="utf-8")
#
# # 2. 写入文件内容
# try:
#     f.write("落魄谷中寒风吹，春秋蝉鸣少年归。\n")
#     f.write("荡魂山处石人泪，定仙游去魔向北。\n")
#     f.write("逆流河上万仙退，爱情不敌坚持泪。\n")
#     f.write("宿命天成命中败。仙尊悔而我不悔。\n")
#     f.write("早岁已知世事艰，仍许飞鸿荡云间。\n")
#     f.write("一路寒风身如絮，命海沉浮客独行。\n")
#     f.write("千磨万击心铸铁，殚精竭虑铸一剑。\n")
#     f.write("今朝剑指叠云处，练蛊练人还练天。\n")
#     a = 1 / 0
#
# # 3. 关闭文件
# finally:
#     print("文件已关闭")
#     f.close()


# 使用with 能保证文件一定会被关闭
# 写入文件
# 1. 打开文件
with open("resources/蛊真人.txt", "w", encoding="utf-8") as f:

    # 2. 写入文件内容
    f.write("落魄谷中寒风吹，春秋蝉鸣少年归。\n")
    f.write("荡魂山处石人泪，定仙游去魔向北。\n")
    f.write("逆流河上万仙退，爱情不敌坚持泪。\n")
    f.write("宿命天成命中败。仙尊悔而我不悔。\n")
    f.write("早岁已知世事艰，仍许飞鸿荡云间。\n")
    f.write("一路寒风身如絮，命海沉浮客独行。\n")
    f.write("千磨万击心铸铁，殚精竭虑铸一剑。\n")
    f.write("今朝剑指叠云处，练蛊练人还练天。\n")
