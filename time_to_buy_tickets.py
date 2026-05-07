#### Time to Buy Tickets ####

# Example 1
# from collections import deque

# tickets1 = [2, 3, 2]
# k1 = 2
# # Example 2
# tickets2 = [5, 1, 1, 1]
# k2 = 0

# def time(list, k):

#     counter = 0
#     queue = deque(list)
#     while queue[k] != 0:
#         counter += 1
#         if queue[-1] != queue[0] and queue[-1] == 0:
#             queue.pop()
#         queue[0] -= 1
#         queue.append(queue.popleft())
#         if k > 0:
#             k -= 1
#         else:
#             k = len(queue) - 1
#         print(queue)

#     return counter


# print(time(tickets1, k1))
# print(time(tickets2, k2))


## Try 1

# # Example 1
# tickets1 = [2, 3, 2]
# k1 = 2
# # Example 2
# tickets2 = [5, 1, 1, 1]
# k2 = 0


# def buy_time(list, posi):

#     counter = 0
#     while list[posi] > 0:
#         counter += 1
#         list[0] -= 1
#         if list[0] == 0 and posi != 0:
#             list.pop(0)
#         # elif list[0] == 0 and posi == 0:
#         #     break
#         else:
#             list.append(list.pop(0))
#         if posi > 0:
#             posi -= 1
#         else:
#             posi = len(list) - 1
#         print(list)

#     return counter


# print(buy_time(tickets1, k1))
# print(buy_time(tickets2, k2))


## Try 2

# # Example 1
# tickets1 = [2, 3, 2]
# k1 = 2
# # Example 2
# tickets2 = [5, 1, 1, 1]
# k2 = 0


# def buy_time(list, posi):

#     pointer = 0
#     counter = 0

#     while list[posi] > 0:
#         counter += 1
#         list[pointer] -= 1
#         if pointer >= len(list) - 1:
#             pointer = 0
#         else:
#             pointer += 1
#         if list[posi] == 0:
#             return counter
#         if list[pointer] <= 0:
#             while list[pointer] <= 0:
#                 if pointer >= len(list) - 1:
#                     pointer = 0
#                 else:
#                     pointer += 1


# print(buy_time(tickets1, k1))
# print("\n", buy_time(tickets2, k2))


## Try 3 - Queue


# class Queue:

#     def __init__(self):
#         self.queue = []

#     def enqueue(self, element):
#         self.queue.apear(element)

#     def dequeue(self):
#         if self.isEmpty():
#             return "Queue is empty"
#         return self.queue.pop(0)

#     def peek(self):
#         if self.isEmpty():
#             return "Queue is empty"
#         return self.queue(0)

#     def isEmpty(self):
#         return len(self.cueue) == 0

#     def size(self):
#         return len(self.queue)


# Example 1
tickets1 = [2, 3, 2]
k1 = 2
# Example 2
tickets2 = [5, 1, 1, 1]
k2 = 0


def buy_time(list, posi):

    # return sum(x if x <= list[posi] else list[posi] for x in list[: posi + 1]) + sum(
    #     y if y < list[posi] else list[posi] - 1 for y in list[posi + 1 :]
    # )

    return sum(min(list[posi], x) for x in list[: posi + 1]) + sum(
        min(list[posi] - 1, y) for y in list[posi + 1 :]
    )

    return sum(
        min(list[posi], list[x]) if x <= posi else min(list[posi] - 1, list[x])
        for x in range(len(list))
    )


# return len(list) * list(posi) -

print(buy_time(tickets1, k1))
print(buy_time(tickets2, k2))
