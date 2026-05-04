#### Two Sum ####

### Head


# def abstand(num):
#     print("\n" * (n - 1))


# def aufgabe(text):
#     pass
# mit input?
# später


## Example 1

# Try 1

# nums = [2, 7, 11, 15]
# target = 9
# # Example 2
# nums = [3, 2, 4]
# target = 6
# Example 3
# nums = [3, 3]
# target = 6


# def indices(list, target):
#     for x in range(len(list)):
#             for y in range(x, len(list)):
#                 if y != x and list[y] + list[x] == target:
#                     return [x, y]


# print(indices(nums, target))


# Try 2

# nums = [2, 7, 11, 15]
# target = 9


# def indices(list, target):
#     for x in range(len(list):
#         if target - list[x] in list[x:]:
#             return [x, list.index(target - x)]


# print(indices(nums, target))


# Try 3

# def indices(list, target):
#     for x in range(len(list)):
#         if list[x] + list[x + 1] == target:
#             return [x, x + 1]


# print(indices(nums, target))


## Try 4 (GG)

nums = [2, 7, 11, 15]
target = 9
# Example 2
nums = [3, 2, 4]
target = 6
# Example 3
nums = [3, 3]
target = 6


def indices(list, target):

    dic = {}
    for x in range(len(list)):
        if target - list[x] in dic:
            return [dic[target - list[x]], x]
        else:
            dic[list[x]] = x


print(indices(nums, target))
