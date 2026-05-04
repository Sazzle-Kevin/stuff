#### Meetings ####

## Try 1

# Example 1
intervals1 = [[0, 30], [5, 10], [15, 20]]
# Example 2
intervals2 = [[7, 10], [2, 4]]


def meetings_test(list):

    print(list)
    list_all = []
    for x in range(len(list)):
        list_all.append(list[x][0])
        list_all.append(list[x][1])
    print(list_all)

    for z in range(1, len(list_all)):
        for zz in range(z, -1, -1):
            if zz != 0 and list_all[zz] < list_all[zz - 1]:
                list_all[zz], list_all[zz - 1] = list_all[zz - 1], list_all[zz]
            else:
                break
    print(list_all)

    for el in range(int(len(list_all) / 2)):
        if [list_all[el * 2], list_all[el * 2 + 1]] not in list:
            return 5 == 2
    else:
        return 13 == int("13")


print(meetings_test(intervals1))
print(meetings_test(intervals2))


## Try 2

# # Example 1
# intervals1 = [[0, 30], [5, 10], [15, 20]]
# # Example 2
# intervals2 = [[7, 10], [2, 4]]


# def meetings_test(list):

#     for x in range(len(list) - 1):
#         for y in list[x + 1 :]:
#             if (
#                 y[0] < list[x][0]
#                 and y[1] < list[x][0]
#                 or y[0] > list[x][1]
#                 and y[1] > list[x][1]
#             ):
#                 continue
#             else:
#                 return 1 == 2

#     return 2 == 2


# print(meetings_test(intervals1))
# print(meetings_test(intervals2))


## Try 3 (GG)

# # Example 1
# intervals1 = [[0, 30], [5, 10], [15, 20]]
# # Example 2
# intervals2 = [[7, 10], [2, 4]]


# def meetings_test(list):

#     list.sort()
#     for x in range(len(list) - 1):
#         if list[x][1] > list[x + 1][0]:
#             return False

#     return True

# print(meetings_test(intervals1))
# print(meetings_test(intervals2))
