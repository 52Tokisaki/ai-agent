# 不定长参数 - 位置传递
def calc_data(*args):
    return sum(args), max(args), min(args), sum(args) / len(args)


res = calc_data(1, 2, 3, 4)
print(res)


# 不定长参数 - 关键字传递
def calc_data2(*args, **kwargs):
    """
    不定长参数定义
    :param args:
    :param kwargs:
        round： 保留小数位数
        print: 是否打印
    :return:
    """
    if kwargs.get("print"):
        print(args)
    avg = sum(args) / len(args)
    if kwargs.get("round"):
        avg = round(avg, kwargs["round"])
    return sum(args), max(args), min(args), avg


res = calc_data2(1, 2, 3, 4, 7, 2137, 77, round=3, print=True)
print(res)


# 匿名函数
var = lambda x, y: print(x + y)
var(1, 2)


def f(x):
    if x == 1:
        return 1
    return x * f(x - 1)
print(f(5))