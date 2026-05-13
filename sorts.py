#### Sorts ####

### 1. Bubble Sort


# def bubble_sort(l):
# sorted = False
# while sorted == False:
#     sorted = True
#     for i in range(len(l) - 1):
#         if l[i + 1] < l[i]:
#             sorted = False
#             l[i], l[i + 1] = l[i + 1], l[i]
# return l


# or


def bubble_sort(l):
    for _ in range(len(l) - 1):
        sorted = True
        for j in range(len(l) - 1, _, -1):
            if l[j - 1] > l[j]:
                sorted = False
                l[j], l[j - 1] = l[j - 1], l[j]
        if sorted == True:
            break
    return l


bubble_list = [2, 4, 6, 1, 3, 5]
print("\nList: ", bubble_list)
print("Bubble Sort: ", bubble_sort(bubble_list))


### Selection Sort ###


def selection_sort(l):
    for i in range(len(l) - 1):
        smallest = i
        for j in range(i + 1, len(l)):
            if l[j] < l[smallest]:
                smallest = j
        l[i], l[smallest] = l[smallest], l[i]
    return l


selection_list = [2, 4, 6, 1, 3, 5]
print("\nList: ", selection_list)
print("Selection Sort: ", selection_sort(selection_list))


### Insertion Sort ###


def insertion_sort(l):
    for i in range(1, len(l)):
        for j in range(i, 0, -1):
            if l[j] < l[j - 1]:
                l[j], l[j - 1] = l[j - 1], l[j]
            else:
                break
    return l


insertion_list = [2, 4, 6, 1, 3, 5]
print("\nList: ", insertion_list)
print("Insertion List: ", insertion_sort(insertion_list))


### Quick Sort ###


def quick_sort(l, start=None, end=None):

    if start == None:
        start = 0

    if end == None:
        end = len(l) - 1

    pivot = end

    if len(l[start : end + 1]) <= 1:
        return

    for i in range(len(l)):
        if i >= pivot:
            break
        while l[i] > l[pivot]:
            l[pivot], l[pivot - 1] = l[pivot - 1], l[pivot]
            l[i], l[pivot] = l[pivot], l[i]
            pivot = pivot - 1

    quick_sort(l, start, pivot - 1)
    quick_sort(l, pivot, end)
    return l


quick_list = [2, 4, 6, 1, 3, 5]
print("\nList: ", quick_list)
print("Quick Sort: ", quick_sort(quick_list))


### Merge Sort ###


def merge_sort(l):

    if len(l) <= 1:
        return l

    pivot = len(l) // 2
    left = merge_sort(l[:pivot])
    right = merge_sort(l[pivot:])

    return merge(left, right)


def merge(left, right):
    m_list = []
    left_c = 0
    right_c = 0
    while left_c < len(left) and right_c < len(right):
        if left[left_c] <= right[right_c]:
            m_list.append(left[left_c])
            left_c += 1
        else:
            m_list.append(right[right_c])
            right_c += 1
    if left_c < len(left):
        m_list = m_list + left[left_c:]
    else:
        m_list = m_list + right[right_c:]

    return m_list


merge_list = [2, 4, 6, 1, 3, 5]
print("\nList: ", merge_list)
print("Merge sort: ", merge_sort(merge_list))


### Counting Sort (Abgeschrieben) ###


def counting_sort(l):
    pass
