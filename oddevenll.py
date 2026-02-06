#odd even linked list
class Node:
    def __init__(self, val: int, next: 'Node'):
        self.val = val
        self.next = next
    
    def to_string(self):
        print(f"val: {self.val}, next: {self.next}")

class Solution:
    def create_test_list(self):
        h = Node(1,None)
        output = h
        for i in range(2,6):
            h.next = Node(i, None)
            h = h.next
        return output

    def print_list(self, head):
        h = head
        list_string = ""
        while h != None:
            list_string += f"{h.val}->"
            h = h.next
        print(list_string)
        return list_string

    def odd_even_list(self, head):
        h = head
        if h == None:
            return None
        if h.next == None:
            return h
        odd_t = h
        even_t = h.next
        even_h = h.next
        h = h.next.next
        counter = 1
        while h != None:
            if counter%2 == 1:
                odd_t.next = h
                odd_t = h
            else:
                even_t.next = h
                even_t = h
            h = h.next
            counter += 1
        even_t.next = None
        odd_t.next = even_h
        return head

    def run_problem(self):
        head = self.create_test_list()
        self.print_list(head)
        self.odd_even_list(head)
        self.print_list(head)
        return head
    


Solution().run_problem()
    