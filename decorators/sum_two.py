# O(n)
from my_set.my_set import MySet


def is_sum_two1(numbers, sum):
    helper = set()
    indx = 0
    res = False
    length = len(numbers)
    while indx < length and not res:
        if sum - numbers[indx] in helper:
            res = True
        else:
            helper.add(numbers[indx])
            indx += 1
    return res

# O(n ^ 2)
def is_sum_two2(numbers, sum):
    helper = MySet()
    indx = 0
    res = False
    length = len(numbers)
    while indx < length and not res:
        if sum - numbers[indx] in helper:
            res = True
        else:
            helper.add(numbers[indx])
            indx += 1
    return res