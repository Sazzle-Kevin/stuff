#### Linked Lists ####


# class Node:

#     def __init__(self, value):
#         self.value = value
#         self.next = None


# class LinkedList:

#     def __init__(self):
#         self.head = None

#     def append(self, value):
#         new_node = Node(value)

#         if not self.head:
#             self.head = new_node
#             return

#         current = self.head
#         while current.next:
#             current = current.next

#         current.next = new_node

#     def print_list(self):
#         current = self.head

#         while current:
#             print(current.value, end=" -> ")
#             current = current.next

#         print("None")

#     def reverse(self):

#         current = self.head
#         if current.next == None:
#             return

#         current = current.next
#         self.head = current

#         self.reverse()

#         if current.next.next != None:
#             self.next = current.next.next
#         else:
#             self.next = None


# teddy = LinkedList()

# teddy.append("braun")
# teddy.append("blau")
# teddy.append("rot")

# teddy.print_list()
# teddy.reverse()


### 2. Try


class Bananen_Node:

    def __init__(self, value):
        self.value = value
        self.next = None


class Bananen_List:

    def __init__(self):
        self.head = None

    def append(self, value):

        new_node = Bananen_Node(value)

        if not self.head:
            self.head = new_node
            return

        current = self.head
        while current.next:
            current = current.next

        current.next = new_node

    def print_banana(self):
        current = self.head

        while current:
            print(current.value, end=" -> ")
            current = current.next

        print("None")

    def reverse(self):
        current = self.head

        if not current.next:
            return
        current = current.next
        reverse()


bananen = Bananen_List()
bananen.append("bananen")
bananen.append("Bananen")
bananen.append("BaNaNeN")
bananen.print_banana()
