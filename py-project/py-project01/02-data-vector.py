s = [1, 2, 3, 4, 5, 6]
print(s)
s.remove(6)
print(s)
s.insert(1, 7)
print(s)
s.reverse()
print(s)


# 输入一个字符串, 判断该字符串是否是回文(两边对称) 。
# str1 = input("请输入：")
# i = 0
# j = len(str1)-1
# while i < j:
#     if str1[i] == str1[j]:
#         i += 1
#         j -= 1
#     else:
#         print("非回文字符串")
#         break
# if i - j <= 2:
#     print("回文字符串")
str2 = input("请输入：")
def is_need_str(st, left, right):
    if right < left and left - right <= 2:
        return True
    if st[left] == st[right]:
        return is_need_str(st, left + 1, right - 1)
    else:
        return False
print(is_need_str(str2, 0, len(str2) - 1))

print(1 - 3 <= 2)
