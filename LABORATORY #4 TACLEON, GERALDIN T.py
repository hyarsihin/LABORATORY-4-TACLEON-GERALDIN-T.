class Node:
    def __init__(self, data):
        self.data = data
        self.next = None


class LinkedList:
    def __init__(self):
        self.head = None

    def insert_at_beginning(self, data):
        new_node = Node(data)
        new_node.next = self.head
        self.head = new_node

    def insert_at_end(self, data):
        new_node = Node(data)
        if self.head is None:
            self.head = new_node
            return
        itr = self.head
        while itr.next:
            itr = itr.next
        itr.next = new_node

    def search(self, data):
        current_node = self.head
        while current_node:
            if current_node.data == data:
                return True
            else:
                current_node = current_node.next
        return False

    # a. remove_beginning(self)
    def remove_beginning(self):
        if self.head is None:
            return None  # Empty list
        removed_data = self.head.data
        self.head = self.head.next
        return removed_data

    # b. remove_at_end(self)
    def remove_at_end(self):
        if self.head is None:
            return None  # Empty list
        if self.head.next is None:
            removed_data = self.head.data
            self.head = None
            return removed_data
        itr = self.head
        while itr.next.next:
            itr = itr.next
        removed_data = itr.next.data
        itr.next = None
        return removed_data

    # c. remove_at(self, data)
    def remove_at(self, data):
        if self.head is None:
            return None  # Empty list
        if self.head.data == data:
            self.head = self.head.next
            return data
        itr = self.head
        while itr.next:
            if itr.next.data == data:
                removed_data = itr.next.data
                itr.next = itr.next.next
                return removed_data
            itr = itr.next
        return None  # Data not found

    def print_list(self):
        if self.head is None:
            print("List is empty")
            return
        itr = self.head
        while itr:
            print(itr.data, end=" --> ")
            itr = itr.next
        print("None")

# Example usage:
sushi_preparation = LinkedList()
sushi_preparation.insert_at_end("prepare")
sushi_preparation.insert_at_end("roll")
sushi_preparation.insert_at_beginning("assemble")

print("Original list:")
sushi_preparation.print_list()

print("\nRemoved from beginning:", sushi_preparation.remove_beginning())
sushi_preparation.print_list()

print("\nRemoved from end:", sushi_preparation.remove_at_end())
sushi_preparation.print_list()

print("\nRemoved 'prepare':", sushi_preparation.remove_at("prepare"))
sushi_preparation.print_list()
